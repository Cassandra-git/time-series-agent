"""
Implementation of the RAG tools used to provide relevant
technical documentation passages to the Qwen agent.
"""

import logging

from src.services.rag import (
    create_embeddings,
    get_vector_store,
    enrich_query,
)

from src.services.rag import build_bm25_index
from src.services.rag import hybrid_search


logger = logging.getLogger(__name__)


def store_embeddings() -> dict:
    """Index documentation and report the collection status."""

    vector_store = get_vector_store()

    count_before = len(vector_store.get(include=[])["ids"])

    create_embeddings()

    count_after = len(vector_store.get(include=[])["ids"])

    return {
        "status": "available" if count_after > 0 else "empty",
        "chunks_before": count_before,
        "chunks_after": count_after,
        "new_chunks": count_after - count_before,
    }


def provide_passages(question: str) -> list[dict]:
    """
    Retrieve relevant technical documentation passages
    using hybrid vector and lexical search.
    """

    if not question.strip():
        return []

    logger.info("[RAG] Original question: %s", question)

    enriched_question = enrich_query(question)

    logger.info(
        "[RAG] Enriched question: %s",
        enriched_question,
    )

    bm25, data = build_bm25_index()

    documents = hybrid_search(
        enriched_question,
        bm25,
        data,
    )

    passages = []

    for i, doc in enumerate(documents, start=1):

        logger.info("\n--- Passage %s ---", i)
        logger.info("Metadata: %s", doc.metadata)
        logger.info("%s", doc.page_content)

        page = doc.metadata.get("page")

        passage = {
            "chunk_id": doc.id,
            "fiche_id": doc.metadata.get("fiche_id"),
            "content": doc.page_content,
            "source": doc.metadata.get("source", "unknown"),
            "page": page + 1 if page is not None else "unknown",
            "type": doc.metadata.get("type", "text"),
            "relative_path": doc.metadata.get("relative_path"),
            "chunk_index": doc.metadata.get("chunk_index"),
        }

        passages.append(passage)

    logger.info(
        "[RAG] %s passages retrieved",
        len(passages),
    )

    return passages