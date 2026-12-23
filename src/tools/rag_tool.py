"""Documentary evidence retrieval and per-question RAG budgets.

Adapt retrieval Documents into dictionaries, retain their original content
and bibliography, and accumulate unique evidence with stable short IDs.
The same Python search function is used for automatic and agent-requested
queries. No LangGraph messages or conversational model calls belong here.
"""

import logging
from time import perf_counter
import json

from services.rag import (
    create_embeddings,
    get_vector_store,
    retrieve_scientific_knowledge,
    MAX_RAG_TOP_K,
)


logger = logging.getLogger(__name__)


# --- Index management and raw passage formatting ---

def store_embeddings() -> dict:
    """Index the Markdown corpus and report counts before and after the operation."""

    vector_store = get_vector_store()

    count_before = len(
        vector_store.get(include=[])["ids"]
    )

    create_embeddings()

    # create_embeddings invalidates the cached BM25 index.

    count_after = len(
        vector_store.get(include=[])["ids"]
    )

    return {
        "status": "available" if count_after > 0 else "empty",
        "chunks_before": count_before,
        "chunks_after": count_after,
        "new_chunks": count_after - count_before,
    }


def provide_passages(question: str,top_k: int = MAX_RAG_TOP_K) -> list[dict]:
    """Retrieve ranked Documents and convert them into dictionaries retaining text and source metadata."""

    question = question.strip()

    if not question:
        return []

    logger.info("[RAG] Question: %s", question)

    start = perf_counter()

    documents = retrieve_scientific_knowledge(
        question=question,
        top_k=top_k,
    )

    latency_ms = (perf_counter() - start) * 1000

    passages = []

    for rank, doc in enumerate(documents, start=1):

        metadata = doc.metadata
        page = metadata.get("page")

        passage = {
            "rank": rank,
            "chunk_id": doc.id,
            "fiche_id": (
                doc.metadata.get("fiche_id")
                or doc.metadata.get("id")
            ),
            "title": metadata.get("title"),
            "content": doc.page_content,
            "sources": metadata.get("sources"),
            "source": metadata.get("source"),
            "page": page + 1 if page is not None else None,
            "type": metadata.get("type", "text"),
            "relative_path": metadata.get("relative_path"),
            "chunk_index": metadata.get("chunk_index"),
        }

        passages.append(passage)

        logger.debug(
            "[RAG] Rank %s | Chunk %s | Title %s",
            rank,
            doc.id,
            metadata.get("title"),
        )

        logger.debug(
            "[RAG] Content: %s",
            doc.page_content,
        )

    logger.info(
        "[RAG] %s passages retrieved in %.2f ms",
        len(passages),
        latency_ms,
    )

    return passages


# --- Per-question state and query eligibility ---

def initialize_rag_state() -> dict:
    """Reset documentation, evidence identifiers and metrics at the start of each user question."""
    return {
        "rag_passages": [],
        "rag_query_count": 0,
        "rag_queries": [],
        "rag_retrieved_chunk_ids": [],
        "rag_context_chars": 0,
        "rag_latency_ms": 0.0,
        "rag_last_status": "not_run",
        "rag_query_generation_ms": 0.0,
    }


def validate_rag_query(
    question: str,
    state: dict,
    max_queries: int,
    max_documents: int,
    max_context_chars: int,
) -> tuple[bool, str | None]:
    """Reject empty, duplicate or over-budget queries before doing any retrieval."""
    if not question.strip():
        return False, "Empty query."

    if state.get("rag_query_count", 0) >= max_queries:
        return False, "Maximum number of queries reached."

    retrieved_ids = state.get(
        "rag_retrieved_chunk_ids", []
    )

    if len(retrieved_ids) >= max_documents:
        return False, "Maximum number of passages reached."

    if state.get("rag_context_chars", 0) >= max_context_chars:
        return False, "Documentation context budget exhausted."

    normalized_query = " ".join(
        question.casefold().split()
    )

    previous_queries = {
        " ".join(query.casefold().split())
        for query in state.get("rag_queries", [])
    }

    if normalized_query in previous_queries:
        return False, "Query already executed."

    return True, None


def filter_new_passages(
    passages: list[dict],
    retrieved_chunk_ids: list[str],
) -> list[dict]:
    """Drop passages with missing IDs, empty content or chunk IDs already retained."""
    seen_ids = set(retrieved_chunk_ids)

    new_passages = []

    for passage in passages:

        chunk_id = passage.get("chunk_id")

        if not chunk_id:
            continue

        if chunk_id in seen_ids:
            continue

        if not passage.get("content", "").strip():
            continue

        new_passages.append(passage)

        seen_ids.add(chunk_id)

    return new_passages


# --- Compact context and capacity checks ---

def compact_passages(passages: list[dict]) -> list[dict]:
    """Keep only evidence ID, fiche ID, title and original content for the LLM."""

    return [
        {
            "evidence_id": passage["evidence_id"],
            "fiche_id": passage.get("fiche_id"),
            "title": passage.get("title"),
            "content": passage["content"],
        }
        for passage in passages
    ]


def serialize_scientific_passages(passages: list[dict]) -> str:
    """Serialize exactly the compact evidence that the builder injects into Qwen."""
    return json.dumps(compact_passages(passages), ensure_ascii=False, default=str)


def count_rag_chars(
    passages: list[dict],
) -> int:
    """Measure the compact serialized evidence; return zero when no passages are present."""
    if not passages:
        return 0

    return len(serialize_scientific_passages(passages))


def select_passages_within_budget(
    passages: list[dict],
    existing_passages: list[dict],
    max_documents: int,
    max_context_chars: int,
) -> list[dict]:
    """Add whole unique passages in rank order, assigning stable E-identifiers within both limits."""

    selected_passages = []

    for passage in passages:

        total_documents = (
            len(existing_passages)
            + len(selected_passages)
        )

        if total_documents >= max_documents:
            break

        candidate = {
            **passage,
            "evidence_id": f"E{total_documents + 1}",
        }

        all_passages = [
            *existing_passages,
            *selected_passages,
            candidate,
        ]

        # Do not truncate a scientific statement; try the next ranked chunk.
        if count_rag_chars(all_passages) > max_context_chars:
            continue

        selected_passages.append(candidate)

    return selected_passages


# --- Shared execution and metrics ---

def build_rag_state_update(
    state: dict,
    question: str,
    passages: list[dict],
    latency_ms: float,
) -> dict:
    """Build a new accumulated RAG state without mutating the caller's existing state."""
    previous_ids = state.get(
        "rag_retrieved_chunk_ids", []
    )

    previous_passages = state.get(
        "rag_passages", []
    )

    new_ids = [
        passage["chunk_id"]
        for passage in passages
    ]

    all_passages = [
        *previous_passages,
        *passages,
    ]

    return {
        "rag_query_count": (
            state.get("rag_query_count", 0) + 1
        ),

        "rag_queries": [
            *state.get("rag_queries", []),
            question,
        ],

        "rag_retrieved_chunk_ids": [
            *previous_ids,
            *new_ids,
        ],

        "rag_passages": all_passages,

        "rag_context_chars": (
            count_rag_chars(all_passages)
        ),

        "rag_latency_ms": (
            state.get("rag_latency_ms", 0.0)
            + latency_ms
        ),
    }


def execute_rag_search(
    question: str,
    state: dict,
    *,
    top_k: int = MAX_RAG_TOP_K,
    max_queries: int = 4,
    max_documents: int = 10,
    max_context_chars: int = 10_000,
) -> tuple[dict, dict]:
    """Run one budgeted retrieval and return a compact report plus a state patch.

    The caller applies the patch. Rejected requests do not consume a search;
    executed requests count even when the retriever fails or adds no evidence.
    """
    question = question.strip()
    valid, reason = validate_rag_query(
        question, state, max_queries, max_documents, max_context_chars
    )
    if top_k <= 0:
        valid, reason = False, "top_k must be strictly positive."
    if not valid:
        return {
            "status": "rejected",
            "question": question,
            "reason": reason,
            "number_of_new_passages": 0,
            "new_evidence_ids": [],
        }, {}

    # Only one actual retrieval, whether called before the graph or by a tool.
    start = perf_counter()
    status = "success"
    try:
        passages = provide_passages(question, top_k=min(top_k, MAX_RAG_TOP_K))
    except Exception:
        logger.exception("RAG retrieval failed")
        passages = []
        status = "retrieval_error"
    latency_ms = (perf_counter() - start) * 1000

    # These are different filters: deduplication, then capacity for new evidence.
    passages = filter_new_passages(
        passages, state.get("rag_retrieved_chunk_ids", [])
    )
    passages = select_passages_within_budget(
        passages=passages,
        existing_passages=state.get("rag_passages", []),
        max_documents=max_documents,
        max_context_chars=max_context_chars,
    )
    if not passages and status == "success":
        status = "no_new_passages"

    update = build_rag_state_update(state, question, passages, latency_ms)
    update["rag_last_status"] = status

    # Full content and source metadata live in the state patch, not the tool reply.
    result = {
        "status": status,
        "question": question,
        "number_of_new_passages": len(passages),
        "new_evidence_ids": [p["evidence_id"] for p in passages],
    }
    return result, update


def extract_rag_metrics(state: dict) -> dict:
    """Expose cumulative per-question retrieval and query-generation metrics from graph state."""
    retrieved_ids = state.get(
        "rag_retrieved_chunk_ids", []
    )

    return {
        "query_count": state.get(
            "rag_query_count", 0
        ),

        "queries": state.get(
            "rag_queries", []
        ),

        "unique_chunks": len(
            set(retrieved_ids)
        ),

        "retrieved_chunk_ids": retrieved_ids,

        "context_chars": state.get(
            "rag_context_chars", 0
        ),

        "retrieval_latency_ms": state.get(
            "rag_latency_ms", 0.0
        ),
        "query_generation_latency_ms": state.get("rag_query_generation_ms", 0.0),
        "last_status": state.get("rag_last_status", "not_run"),
    }
