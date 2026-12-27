"""Assemble the time series agent: Qwen (Ollama) + tools + LangGraph ReAct loop.

    session = AgentSession(build_agent())
    session.load_dataset("datasets/sample/data.csv")
    turn = session.start_cleaning()         # the cleaning questions come first
    while turn.question:
        turn = session.resume(answer_to(turn.question))
    turn = session.send("Plot T50 for engine 1")
    print(turn.answer, turn.figures)

The same AgentSession is meant to back the CLI (main.py) and, later, the
Streamlit interface: one session = one LangGraph thread = one conversation.
RAG evidence and budgets are reset per user question, not per conversation.
This module owns query generation, model context injection and evidence selection parsing.
"""

import json
import uuid
from dataclasses import dataclass, field
import logging

from langchain_core.language_models import BaseChatModel
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import ToolNode, create_react_agent
from langgraph.prebuilt.chat_agent_executor import AgentState
from langgraph.types import Command
from typing_extensions import NotRequired

from agent.config import Settings


from functools import partial
from time import perf_counter

from langchain_core.messages import (
    BaseMessage,
    HumanMessage,
    AIMessage,
    SystemMessage,
    ToolMessage,
)

from tools.agent_tools import dataset_state, make_agent_tools, make_rag_tool
from tools.rag_tool import (
    execute_rag_search, initialize_rag_state, extract_rag_metrics,
    serialize_scientific_passages,
)

from agent.prompts import (
    SYSTEM_PROMPT,
    TECHNICAL_PROMPT,
    RAG_PROMPT,
    NO_RAG_PROMPT,
    dataset_context,
    QUERY_GENERATION_PROMPT,
    FINAL_OUTPUT_PROMPT,
)

from services.rag import enrich_query, MAX_RAG_TOP_K
# Errors a tool may raise because of bad arguments: they are sent back to the
# model as a ToolMessage so it can correct itself. Other errors stop the run.
RECOVERABLE_TOOL_ERRORS = (ValueError, KeyError, TypeError, FileNotFoundError)

logger = logging.getLogger(__name__)

class TimeSeriesAgentState(AgentState):
    """Conversation state: messages, dataset and current-question RAG evidence."""
    source_path: NotRequired[str]   # file given by the user (CSV, Excel, Parquet)
    dataset_path: NotRequired[str]  # Parquet file read by the analysis tools
    dataset_name: NotRequired[str]
    cleaned: NotRequired[bool]


    # Per-question RAG state; full evidence is stored separately from messages.
    rag_passages: NotRequired[list[dict]]
    rag_query_count: NotRequired[int]
    rag_queries: NotRequired[list[str]]
    rag_retrieved_chunk_ids: NotRequired[list[str]]  # Unique retained chunk IDs
    rag_context_chars: NotRequired[int]  # Compact evidence JSON size, not the full model context
    rag_latency_ms: NotRequired[float]
    rag_last_status: NotRequired[str]
    rag_query_generation_ms: NotRequired[float]


def build_model(settings: Settings) -> ChatOllama:
    """Qwen through Ollama, configured for tool calling."""
    return ChatOllama(
        model=settings.ollama_model,
        base_url=settings.ollama_host,
        temperature=0,
        reasoning=False,  # qwen3 "thinking" is slow on CPU and not needed for tool choice
        num_ctx=settings.num_ctx,
    )


def _prompt(state: dict, settings: Settings) -> list[BaseMessage]:
    """Construct model input from history and current evidence without mutating it."""
    sections = [
        SYSTEM_PROMPT,
        TECHNICAL_PROMPT,
        RAG_PROMPT if settings.rag_enabled else NO_RAG_PROMPT,
        dataset_context(state),
    ]
    if settings.rag_enabled:
        sections.extend([rag_context(state, settings), FINAL_OUTPUT_PROMPT])

    messages = select_context_messages(state["messages"])
    if settings.rag_enabled:
        passages = state.get("rag_passages", [])
        logger.debug(
            "Scientific context: %d passages, %d characters",
            len(passages), state.get("rag_context_chars", 0),
        )
        messages = add_rag_evidence_to_context(messages, passages)

    return [SystemMessage(content="\n\n".join(sections)), *messages]


def build_agent(settings: Settings | None = None, model: BaseChatModel | None = None, checkpointer=None):
    """Compile the agent graph with dataset tools and the optional managed RAG tool."""

    settings = settings or Settings.from_env()

    agent_tools = make_agent_tools(
        settings.processed_dir
    )

    if settings.rag_enabled:

        rag_tool = make_rag_tool(
            top_k=settings.rag_top_k,
            max_queries=settings.rag_max_queries,
            max_documents=settings.rag_max_documents,
            max_context_chars=settings.rag_max_context_chars,
        )

        agent_tools.append(rag_tool)

    tools = ToolNode(
        agent_tools,
        handle_tool_errors=RECOVERABLE_TOOL_ERRORS,
    )

    return create_react_agent(
        model or build_model(settings),
        tools,

        prompt=partial(
            _prompt,
            settings=settings,
        ),

        state_schema=TimeSeriesAgentState,

        checkpointer=(
            checkpointer
            if checkpointer is not None
            else InMemorySaver()
        ),

        name="time_series_agent",
    )


@dataclass
class Turn:
    """What the interface needs to show after one call to the agent."""
    answer: str = ""
    # Set when the agent is paused on a question for the user (cleaning workflow).
    question: dict | None = None
    figures: list[str] = field(default_factory=list)
    tool_calls: list[dict] = field(default_factory=list)

    # RAG metrics and original evidence selected by Qwen.
    rag_metrics: dict = field(default_factory=dict)
    latency_ms: float = 0.0
    scientific_passages: list[dict] = field(default_factory=list)
    evidence_status: str = "not_evaluated"


class AgentSession:
    """One conversation with the agent (multi-turn memory via the checkpointer)."""

    def __init__(self, agent, settings: Settings | None = None, thread_id: str | None = None):
        self.agent = agent
        self.settings = settings or Settings.from_env()
        self.config = {
            "configurable": {"thread_id": thread_id or str(uuid.uuid4())},
            # Each tool round is two graph steps (model + tools).
            "recursion_limit": 2 * self.settings.max_tool_rounds + 1,
        }
        self._pending: dict = {}

    @property
    def state(self) -> dict:
        return self.agent.get_state(self.config).values

    def load_dataset(self, file_path: str) -> dict:
        """Select the dataset from the interface (file chooser, upload, CLI flag)."""
        update = dataset_state(file_path, self.settings.processed_dir)
        if self.state:
            self.agent.update_state(self.config, update)
        else:
            self._pending.update(update)  # sent with the first message
        return update


    def send(self, text: str, retrieval_query: str | None = None) -> Turn:
        """Start a new user question, reset RAG state and retrieve before graph invocation.

        A manual query overrides generation for experiments. Otherwise Qwen
        proposes one or two focused searches; generation errors fall back to
        the original question. All initial and later searches share one budget.
        """

        start = perf_counter()

        payload = {
            **self._pending,
            **initialize_rag_state(),
            "messages": [("user", text)],
        }

        self._pending = {}

        if self.settings.rag_enabled:

            logger.info("Automatic RAG retrieval for: %s", text)

            # Manual override for controlled experiments.
            if retrieval_query:

                queries = [{
                    "purpose": "manual",
                    "question": retrieval_query,
                }]

            else:

                generation_start = perf_counter()

                try:

                    queries = generate_documentation_queries(
                        question=text,
                        settings=self.settings,
                    )

                except Exception:

                    logger.exception(
                        "Query generation failed. "
                        "Using the original user question."
                    )

                    queries = [{
                        "purpose": "fallback",
                        "question": text,
                    }]

                payload["rag_query_generation_ms"] = (
                    perf_counter() - generation_start
                ) * 1000

            # Retrieve sequentially using the same RAG budget.
            for query in queries:

                result, update = execute_rag_search(
                    question=query["question"],
                    state=payload,
                    top_k=self.settings.rag_top_k,
                    max_queries=self.settings.rag_max_queries,
                    max_documents=self.settings.rag_max_documents,
                    max_context_chars=self.settings.rag_max_context_chars,
                )

                payload.update(update)

                logger.info(
                    "RAG %s | %s | %s | %d retained passages",
                    query["purpose"], query["question"], result["status"],
                    len(payload["rag_passages"]),
                )

        turn = self._run(payload)

        turn.latency_ms = (
            perf_counter() - start
        ) * 1000

        return turn

    def start_cleaning(self) -> Turn:
        """Start the cleaning workflow right after a dataset is loaded.

        We add a message where the agent calls clean_dataset, so the workflow
        starts without waiting for the model to decide it.
        """
        call = {"name": "clean_dataset", "args": {}, "id": f"clean_{uuid.uuid4().hex[:8]}"}
        update = {
            **self._pending,
            **initialize_rag_state(),
            "messages": [AIMessage(content="", tool_calls=[call])],
        }
        self._pending = {}
        self.agent.update_state(self.config, update, as_node="agent")
        return self._run(None)

    def resume(self, answer) -> Turn:
        """Answer the question the agent is paused on."""
        return self._run(Command(resume=answer))

    def can_retry(self) -> bool:
        snapshot = self.agent.get_state(self.config)
        return (
            snapshot.next == ("agent",)
            and not any(task.interrupts for task in snapshot.tasks)
        )

    def retry(self) -> tuple[str, Turn]:
        """Resume a pending model call and return the original question."""
        if not self.can_retry():
            raise ValueError("No pending model call to retry.")

        messages = self.state.get("messages", [])
        for index in range(len(messages) - 1, -1, -1):
            message = messages[index]
            if isinstance(message, HumanMessage):
                turn = self._run(None, before=index + 1)
                return message.text, turn

        raise ValueError("The original question is not found.")

    def _run(self, payload, *, before: int | None = None) -> Turn:
        """Run or resume the graph and resolve selected evidence for the interface."""

        if before is None:
            before = len(self.state.get("messages", []))

        start = perf_counter()

        if isinstance(payload, dict):
            logger.debug(
                "Graph input: %d RAG passages / %d characters",
                len(payload.get("rag_passages", [])),
                payload.get("rag_context_chars", 0),
            )

        result = self.agent.invoke(payload, self.config)
        logger.debug("Final RAG context characters: %s", result.get("rag_context_chars"))

        turn = Turn()

        turn.latency_ms = (
            perf_counter() - start
        ) * 1000

        turn.rag_metrics = extract_rag_metrics(
            result
        )

        for message in result["messages"][before:]:

            for call in getattr(
                message,
                "tool_calls",
                None,
            ) or []:

                turn.tool_calls.append({
                    "tool": call["name"],
                    "arguments": call["args"],
                })

            if isinstance(message, ToolMessage):

                figure = _figure_path(
                    message.content
                )

                if figure:
                    turn.figures.append(figure)

        if result.get("__interrupt__"):

            turn.question = (
                result["__interrupt__"][0].value
            )

        else:

            last_message = result["messages"][-1]

            if (
                isinstance(last_message, AIMessage)
                and not last_message.tool_calls
            ):

                content = (
                    last_message.content
                    if isinstance(last_message.content, str)
                    else str(last_message.content)
                )
                (
                    turn.answer,
                    turn.scientific_passages,
                    turn.evidence_status,
                ) = parse_final_answer(
                    content, result.get("rag_passages", []),
                    self.settings.rag_enabled,
                )
                turn.rag_metrics["selected_evidence_ids"] = [
                    passage["evidence_id"] for passage in turn.scientific_passages
                ]
                turn.rag_metrics["selected_chunks"] = len(turn.scientific_passages)
                turn.rag_metrics["evidence_status"] = turn.evidence_status

            elif (
                isinstance(last_message, ToolMessage)
                and last_message.name == "clean_dataset"
            ):

                turn.answer = cleaning_summary(last_message.content)

            else:

                turn.answer = (
                    "The agent did not complete its "
                    "final response."
                )

        return turn


def cleaning_summary(content: str) -> str:
    """Short text written from the clean_dataset result, without calling the model."""
    try:
        result = json.loads(content)
    except ValueError:
        return content
    if "error" in result:
        return f"The data could not be prepared: {result['error']}"

    applied = [
        f"{op['operation']} on {op['column']}" if op.get("column") else op["operation"]
        for op in result.get("approved_operations", [])
    ]
    before, after = result.get("rows_before_after", ["?", "?"])
    missing = result.get("missing_values_after") or {}

    lines = [f"The data is ready ({result.get('cleaned_dataset')})."]
    lines.append("Operations applied: " + (", ".join(applied) if applied else "none") + ".")
    lines.append(f"Rows: {before} before, {after} after.")
    if missing:
        lines.append("Columns still with missing values: "
                     + ", ".join(f"{name} ({count})" for name, count in missing.items()) + ".")
    else:
        lines.append("No missing values left.")
    for warning in result.get("warnings", []):
        lines.append(f"Warning: {warning}")
    lines.append("You can now ask your questions.")
    return "\n".join(lines)


def _figure_path(content) -> str | None:
    try:
        data = json.loads(content)
    except (TypeError, ValueError):
        return None
    return data.get("figure_path") if isinstance(data, dict) else None


def select_context_messages(messages: list[BaseMessage]) -> list[BaseMessage]:
    """Keep conversation history but replace old RAG tool results with a short placeholder."""
    latest_user_index = next(
        (
            index
            for index in range(len(messages) - 1, -1, -1)
            if isinstance(messages[index], HumanMessage)
        ),
        0,
    )

    rag_call_ids = set()

    for message in messages:

        if isinstance(message, AIMessage):

            for call in message.tool_calls:

                if call["name"] == "provide_passages":

                    rag_call_ids.add(
                        call["id"]
                    )

    selected_messages = []

    for index, message in enumerate(messages):

        is_old_rag_message = (
            index < latest_user_index
            and isinstance(message, ToolMessage)
            and (
                message.tool_call_id in rag_call_ids
                or message.name == "provide_passages"
            )
        )

        if is_old_rag_message:

            selected_messages.append(
                ToolMessage(
                    content=(
                        "Scientific documentation retrieved "
                        "during a previous user request. "
                        "Raw passages omitted. Retrieve "
                        "documentation again if necessary."
                    ),
                    name="provide_passages",
                    tool_call_id=message.tool_call_id,
                )
            )

        else:

            selected_messages.append(message)

    return selected_messages


def rag_context(state: dict, settings: Settings) -> str:
    """Describe remaining per-question retrieval capacity and last status to Qwen."""
    if not settings.rag_enabled:

        return (
            "Scientific documentation retrieval "
            "is disabled."
        )

    remaining_queries = max(
        0,
        settings.rag_max_queries
        - state.get("rag_query_count", 0),
    )

    remaining_documents = max(
        0,
        settings.rag_max_documents
        - len(state.get(
            "rag_retrieved_chunk_ids", []
        )),
    )

    remaining_chars = max(
        0,
        settings.rag_max_context_chars
        - state.get("rag_context_chars", 0),
    )

    return (
        "Scientific documentation retrieval budget (current user question):\n"
        f"Last executed search: {state.get('rag_last_status', 'not_run')}\n"
        f"Remaining queries: {remaining_queries}\n"
        f"Remaining distinct passages: {remaining_documents}\n"
        f"Remaining documentation characters: {remaining_chars}\n"
        f"Maximum passages per query: "
        f"{min(settings.rag_top_k, MAX_RAG_TOP_K)}"
    )


def add_rag_evidence_to_context(messages: list[BaseMessage], passages: list[dict]) -> list[BaseMessage]:
    """Inject compact current evidence into a temporary copy of the latest user message."""

    if not passages:
        return list(messages)

    # Share serialization with the character-budget calculation.
    documentation = serialize_scientific_passages(passages)

    contextualized_messages = list(messages)

    for i in range(
        len(contextualized_messages) - 1,
        -1,
        -1,
    ):

        message = contextualized_messages[i]

        if isinstance(message, HumanMessage):

            contextualized_messages[i] = HumanMessage(
                content=(
                    str(message.content)
                    + "\n\nScientific documentation "
                    "retrieved for this question "
                    "(reference data only):\n"
                    + documentation
                ),
                id=message.id,
            )

            break

    return contextualized_messages


def decode_json_object(content: str) -> dict:
    """Decode a JSON object returned by Qwen."""

    if not isinstance(content, str):
        raise ValueError("Expected a text response.")

    content = content.strip()

    if content.startswith("```"):

        lines = content.splitlines()

        if lines[-1].strip() == "```":
            content = "\n".join(lines[1:-1])

    data = json.loads(content)

    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object.")

    return data


def generate_documentation_queries(question: str, settings: Settings) -> list[dict]:
    """Enrich sensor metadata and ask Qwen for one or two validated technical queries."""

    model = build_model(settings)

    enriched_question = enrich_query(question)

    response = model.invoke([
        SystemMessage(
            content=QUERY_GENERATION_PROMPT
        ),
        HumanMessage(
            content=enriched_question
        ),
    ])

    data = decode_json_object(response.content)

    queries = data.get("queries")

    if not isinstance(queries, list):
        raise ValueError("Missing query list.")

    if not 1 <= len(queries) <= 2:
        raise ValueError("Expected one or two queries.")

    purposes = set()
    questions = set()

    for query in queries:

        if not isinstance(query, dict):
            raise ValueError("Invalid query object.")

        purpose = query.get("purpose")
        text = query.get("question")

        if purpose not in ("physical", "statistical"):
            raise ValueError("Invalid query purpose.")

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Empty or invalid query.")

        if purpose in purposes:
            raise ValueError("Duplicate query purpose.")

        normalized = text.strip().casefold()

        if normalized in questions:
            raise ValueError("Duplicate search query.")

        purposes.add(purpose)
        questions.add(normalized)

    return queries

def parse_final_answer(content: str, passages: list[dict], rag_enabled: bool) -> tuple[str, list[dict], str]:
    """Parse Qwen’s final JSON and resolve valid current evidence IDs to original passages."""

    if not rag_enabled:

        return str(content), [], "disabled"

    try:

        data = decode_json_object(content)

    except (ValueError, TypeError):

        return str(content), [], "invalid_format"

    answer = data.get("answer")

    if not isinstance(answer, str):

        return str(content), [], "invalid_format"

    selected_ids = data.get("selected_evidence_ids")

    if not isinstance(selected_ids, list):

        return answer, [], "invalid_selection"

    if not all(
        isinstance(evidence_id, str)
        for evidence_id in selected_ids
    ):

        return answer, [], "invalid_selection"

    passages_by_id = {
        passage["evidence_id"]: passage
        for passage in passages
    }

    # Reject identifiers that do not exist.
    if any(
        evidence_id not in passages_by_id
        for evidence_id in selected_ids
    ):

        return answer, [], "invalid_selection"

    # Remove repeated evidence identifiers.
    selected_ids = list(dict.fromkeys(selected_ids))

    selected_passages = [
        passages_by_id[evidence_id]
        for evidence_id in selected_ids
    ]

    if selected_passages:

        return answer, selected_passages, "selected"

    if not passages:

        return answer, [], "no_passages"

    return answer, [], "no_relevant_passages"
