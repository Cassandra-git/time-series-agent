import streamlit as st
from html import escape
import json
import plotly.io as pio
import sqlite3
from contextlib import closing
from pathlib import Path
from uuid import uuid4
from httpx import ConnectError, TimeoutException
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_core.messages import AIMessage, HumanMessage

from agent.builder import AgentSession, build_agent, build_model
from agent.conversation import generate_conversation_title
from agent.config import Settings
from agent.graph import TEMPORAL_TYPES

HISTORY_DB = Path(__file__).resolve().parents[1] / "runtime" / "ui_history.sqlite3"

CHECKPOINT_DB = HISTORY_DB.with_name("agent_checkpoints.sqlite3")


@st.cache_resource
def get_checkpointer():
    CHECKPOINT_DB.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(
        CHECKPOINT_DB,
        timeout=5.0,
        check_same_thread=False,
    )
    checkpointer = SqliteSaver(connection)
    checkpointer.setup()
    return checkpointer


def get_agent_session(conversation_id):
    sessions = st.session_state.setdefault("agent_sessions", {})

    if conversation_id not in sessions:
        settings = Settings.from_env()
        session = AgentSession(
            build_agent(settings, checkpointer=get_checkpointer()),
            settings,
            thread_id=conversation_id,
        )

        source_path = next(
            (
                message["path"]
                for message in reversed(st.session_state.messages)
                if message["role"] == "source"
            ),
            None,
        )

        state = session.state
        if source_path and (not state.get("dataset_path") or state.get("source_path") != source_path):
            session.load_dataset(source_path)

        sessions[conversation_id] = session

    return sessions[conversation_id]

# English choices shown to the user -> words expected by the cleaning workflow (agent/graph.py).
MISSING_CAUSES = {
    "A sensor or system failure": "panne",
    "Some measurements were not taken": "mesure",
    "I don't know": "inconnue",
}
OUTLIER_MEANINGS = {
    "Real events, keep them": "pics réels",
    "Measurement errors": "erreurs",
    "I don't know": "inconnus",
}
TIME_KINDS = {
    "datetime": "Date and time (2026-01-01 14:30:00)",
    "date": "Date only (2026-01-01)",
    "time": "Time only (14:30:00)",
    "unix_s": "Seconds since 1970 (Unix time)",
    "unix_ms": "Milliseconds since 1970 (Unix time)",
    "elapsed_s": "Seconds since the start of the recording",
    "sample_index": "A counter: cycle, step or row number",
    "implicit": "No time column, measurements at a fixed rate",
    "none": "No notion of time",
}
MISSING_METHODS = {
    "median": "the median of the column",
    "mean": "the mean of the column",
    "linear": "a straight line between the neighbouring values",
    "forward": "the previous value",
    "backward": "the next value",
    "unknown": "the category 'unknown'",
}


def describe_operation(rec):
    """Plain English sentence for one proposed cleaning operation."""
    column = rec.get("column")
    parameters = rec.get("parameters", {})
    method = parameters.get("method")
    if rec["operation"] == "handle_missing" and method == "drop":
        return f"Remove the rows where {column} is missing"
    if rec["operation"] in {"handle_missing", "handle_nan", "interpolate"}:
        return f"Fill the missing values of {column} with {MISSING_METHODS.get(method, method)}"
    if rec["operation"] == "handle_outliers":
        return f"Remove the rows where {column} has an unusual value (outlier)"
    if rec["operation"] == "remove_duplicates":
        return "Remove the duplicated rows"
    return f"{rec['operation']} on {column} {parameters}"


def cleaning_form(payload):
    """Show one question of the cleaning workflow. Return the answer once sent, else None."""
    kind = payload.get("type")
    with st.form(key=f"cleaning-{kind}"):
        st.markdown("**Data preparation**")

        if kind == "completeness_requirement":
            choices = {"Yes": "yes", "No": "no", "I don't know": "unknown"}
            choice = st.radio(
                "Do the next steps need a file with no missing values at all?",
                list(choices), index=1, horizontal=True,
                help="Charts and statistics work with missing values. Some models do not.",
            )
            answer = choices[choice]
        elif kind == "temporal_clarification":
            st.caption("No date column was found. Tell the agent how time is stored in the file.")
            names = [column["name"] for column in payload["columns"]]
            temporal_kind = st.selectbox(
                "How is time represented?", payload["temporal_kinds"],
                format_func=lambda kind: TIME_KINDS.get(kind, kind),
            )
            column = st.selectbox("Which column holds the time?", [None, *names],
                                  format_func=lambda name: name or "(no column)")
            rate = st.number_input(
                "Measurements per second, in Hz (only needed without a time column)", min_value=0.0)
            answer = {
                "column": column,
                "temporal_kind": temporal_kind,
                "target_dtype": TEMPORAL_TYPES[temporal_kind],
                "format": None,
                "sampling_rate_hz": rate or None,
            }
        elif kind == "cleaning_clarification":
            st.caption("Some values are missing or unusual. Your answers help choose how to treat them.")
            cause = st.radio("Why are some values missing?", list(MISSING_CAUSES))
            meaning = st.radio("Are the unusual values (outliers) real events or errors?",
                               list(OUTLIER_MEANINGS))
            adjustments = st.text_input(
                "Optional: choose the treatment of some columns yourself",
                placeholder="e.g. temperature=median, pressure=linear, humidity=outlier_drop",
            )
            st.caption(
                "Write column=method, separated by commas. Leave empty to keep the proposals.  \n"
                "Columns with missing values: " + (", ".join(payload.get("missing_columns", [])) or "none")
                + ". Columns with unusual values: " + (", ".join(payload.get("outlier_columns", [])) or "none")
                + ".  \nMethods for missing values: keep (leave them), median, mean, "
                "linear (straight line between neighbours), forward (previous value), "
                "backward (next value), drop (remove the rows), unknown (text columns only).  \n"
                "Method for unusual values: outlier_drop (remove the rows)."
            )
            answer = {
                "question_1": MISSING_CAUSES[cause],
                "question_2": OUTLIER_MEANINGS[meaning],
                "question_3": adjustments,
            }
        elif kind == "cleaning_approval":
            proposed = {
                rec["id"]: describe_operation(rec)
                for rec in payload["recommendations"]
                if rec.get("technical_status") == "valid"
                and rec.get("parameters", {}).get("method") != "keep"
            }
            kept = [
                rec["column"] for rec in payload["recommendations"]
                if rec.get("parameters", {}).get("method") == "keep"
            ]
            if proposed:
                st.caption("Untick an operation to skip it. The original file is never changed.")
            else:
                st.write("No cleaning operation is proposed.")
            if kept:
                st.caption(
                    "Missing values left as they are in: " + ", ".join(kept)
                    + ". To treat them, answer the previous step with column=method."
                )
            chosen = st.multiselect(
                "Operations to apply", list(proposed), default=list(proposed), format_func=proposed.get
            )
            answer = {"approved_ids": chosen, "extra_recommendations": []}
        else:
            st.json(payload)
            answer = None

        if not st.form_submit_button("Send"):
            return None

    # "column=method" pairs are expected in the optional adjustments.
    adjustments = answer.get("question_3", "") if isinstance(answer, dict) else ""
    if any(part.strip() and "=" not in part for part in adjustments.split(",")):
        st.error("Write the adjustments as column=method, separated by commas.")
        return None
    return answer


def display_scientific_evidence(passages):
    """Display selected scientific passages and their references."""

    if not passages:
        return

    st.markdown("#### Scientific documentation")

    for passage in passages:

        st.markdown(
            f"**[{passage['evidence_id']}] "
            f"{passage.get('title', '')}**"
        )

        st.caption(f"Fiche: {passage.get('fiche_id')}")

        st.markdown(passage["content"])

        sources = passage.get("sources")

        if isinstance(sources, str):
            try:
                sources = json.loads(sources)
            except ValueError:
                sources = [sources]

        if isinstance(sources, (dict, str)):
            sources = [sources]

        if sources:

            st.markdown("**References:**")

            for source in sources:

                if isinstance(source, dict):

                    reference = (
                        source.get("reference")
                        or source.get("document")
                        or "Unknown reference"
                    )

                    details = []

                    if source.get("pdf_page") is not None:
                        details.append(
                            f"PDF page {source['pdf_page']}"
                        )

                    if source.get("locator"):
                        details.append(str(source["locator"]))

                    if details:
                        reference += " — " + ", ".join(details)

                    st.markdown(f"- {reference}")

                else:
                    st.markdown(f"- {source}")

        st.divider()


def read_conversations():
    HISTORY_DB.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(HISTORY_DB)) as connection, connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                messages TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        return connection.execute("""
            SELECT id, title, messages
            FROM conversations
            ORDER BY updated_at DESC, title
        """).fetchall()


def save_conversation(conversation_id, messages, new_title=None):
    title_text = next(
        (message["text"] for message in messages if message["role"] == "user"),
        messages[0]["text"] if messages else "New conversation",
    )
    title = " ".join(title_text.split())
    if len(title) > 40:
        title = title[:39].rstrip() + "…"
    
    title = new_title or title

    with closing(sqlite3.connect(HISTORY_DB)) as connection, connection:
        connection.execute(
            """
            INSERT INTO conversations (id, title, messages)
            VALUES (?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                title = COALESCE(?, conversations.title),
                messages = excluded.messages,
                updated_at = CURRENT_TIMESTAMP
            """,
            (conversation_id, title, json.dumps(messages, ensure_ascii=False), new_title),
        )


def rename_conversation(conversation_id, title):
    with closing(sqlite3.connect(HISTORY_DB)) as connection, connection:
        connection.execute(
            "UPDATE conversations SET title = ? WHERE id = ?",
            (title, conversation_id),
        )


def delete_conversation(conversation_id):
    get_checkpointer().delete_thread(conversation_id)
    with closing(sqlite3.connect(HISTORY_DB)) as connection, connection:
        connection.execute(
            "DELETE FROM conversations WHERE id = ?",
            (conversation_id,),
        )


@st.dialog("Rename conversation")
def show_rename_dialog(conversation_id, current_title):
    with st.form(f"rename-form-{conversation_id}"):
        title = st.text_input("Title", value=current_title, max_chars=80)

        if st.form_submit_button("Save", type="primary"):
            title = " ".join(title.split())
            if not title:
                st.warning("Please enter a title.")
                return

            rename_conversation(conversation_id, title)
            st.rerun()

st.set_page_config(page_title="Time Series Agent", layout="wide")

st.markdown(
    """
    <style>
    .question-row {
        display: flex;
        justify-content: flex-end;
        margin: 0.75rem 0 0.25rem;
    }

    .question-bubble {
        width: fit-content;
        max-width: min(85%, 38rem);
        padding: 0.7rem 1rem;
        border-radius: 1.2rem 1.2rem 0.3rem 1.2rem;
        background-color: rgba(99, 102, 241, 0.14);
        border: 1px solid rgba(99, 102, 241, 0.25);
        line-height: 1.5;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
    }

    .st-key-chat_header,
    [data-testid="stLayoutWrapper"]:has(> .st-key-chat_header) {
        position: sticky;
        top: 3.75rem;
        z-index: 20;
        background-color: var(--background-color, #181716);
    }

    .st-key-chat_header {
        padding: 0.5rem 0;
    }
    [data-testid="stSidebar"] [class*="st-key-conversation-row-"] {
        border-radius: 0.5rem;
        padding: 0.15rem 0.25rem;
    }

    [data-testid="stSidebar"] [class*="st-key-conversation-row-active-"],
    [data-testid="stSidebar"] [class*="st-key-conversation-row-"]:hover {
        background: rgba(128, 128, 128, 0.16);
    }

    [data-testid="stSidebar"] [class*="st-key-conversation-"] button {
        justify-content: flex-start;
    }

    [data-testid="stSidebar"] [class*="st-key-conversation-"] button p {
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    /* Centre le bouton dans sa colonne. */
    [data-testid="stSidebar"] [class*="st-key-conversation-menu-"] {
        display: flex;
        justify-content: center;
    }

    /* Donne au bouton une taille fixe et retire le padding natif. */
    [data-testid="stSidebar"] [class*="st-key-conversation-menu-"]
    button[data-testid="stPopoverButton"] {
        position: relative;
        box-sizing: border-box;
        width: 2rem;
        min-width: 2rem;
        height: 2rem;
        min-height: 2rem;
        padding: 0;
        border: 0;
        border-radius: 0.4rem;
        background: transparent;
        color: #fff;
    }

    /* Masque le texte d'origine et la flèche. */
    [data-testid="stSidebar"] [class*="st-key-conversation-menu-"]
    button[data-testid="stPopoverButton"] > * {
        display: none;
    }

    /* Centre le point du milieu et place les deux autres à distance égale. */
    [data-testid="stSidebar"] [class*="st-key-conversation-menu-"]
    button[data-testid="stPopoverButton"]::after {
        content: "";
        position: absolute;
        top: 50%;
        left: 50%;
        width: 3px;
        height: 3px;
        transform: translate(-50%, -50%);
        border-radius: 50%;
        background: currentColor;
        box-shadow: -6px 0 currentColor, 6px 0 currentColor;
        pointer-events: none;
    }

    [data-testid="stSidebar"] [class*="st-key-conversation-menu-"]
    button[data-testid="stPopoverButton"]:hover {
        background: rgba(128, 128, 128, 0.2);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container(key="chat_header"):
    title_column, sources_column = st.columns([5, 1])

    with title_column:
        st.title("Time Series Agent")

    with sources_column:
        with st.popover("Sources"):
            sources_panel = st.empty()

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = uuid4().hex
    st.session_state.messages = []

submission = st.chat_input(
    "Ask a question about the dataset.",
    accept_file=True,
    file_type=["csv", "xlsx"],
    key=f"chat-{st.session_state.conversation_id}",
)

question = ""

if submission is not None:
    question = submission.text or ""

    if submission.files:
        uploaded_file = submission.files[0]
        filename = Path(uploaded_file.name.replace("\\", "/")).name

        if Path(filename).suffix.lower() not in {".csv", ".xlsx"}:
            st.error("Please upload a CSV or Excel (.xlsx) file.")
            question = ""
        else:
            upload_dir = (
                HISTORY_DB.parent / "uploads"
                / st.session_state.conversation_id / uuid4().hex
            )
            source_path = upload_dir / filename

            try:
                upload_dir.mkdir(parents=True, exist_ok=True)
                source_path.write_bytes(uploaded_file.getbuffer())

                messages = [
                    *st.session_state.messages,
                    {
                        "role": "source",
                        "text": filename,
                        "path": str(source_path),
                    },
                ]
                save_conversation(st.session_state.conversation_id, messages)
            except (OSError, sqlite3.Error):
                st.error("The file could not be saved. Please try uploading again.")
                question = ""
            else:
                st.session_state.messages = messages
                st.session_state.get("agent_sessions", {}).pop(
                    st.session_state.conversation_id, None
                )
                st.session_state.start_cleaning = True
                conversations = read_conversations()

conversations = read_conversations()

pending = st.session_state.get("pending_question")
cleaning_waits = st.session_state.get("start_cleaning") or (
    pending is not None and pending[0] == st.session_state.conversation_id
)
if question and question.strip() and cleaning_waits:
    st.info("The file is being prepared: answer the questions below, then ask your question.")
    question = ""

current_evidence = {}

if question and question.strip():
    question_text = question.strip()
    conversation_id = st.session_state.conversation_id

    try:
        with st.spinner("Analysis in progress…"):
            session = get_agent_session(conversation_id)

            if question_text == "/retry":
                question_text, turn = session.retry()
            else:
                if session.can_retry():
                    raise ValueError(
                        "An existing model call is pending. Send /retry to resume it."
                    )

                # Rend aussi la première conversation réouvrable si Ollama échoue.
                if not any(row[0] == conversation_id for row in conversations):
                    save_conversation(conversation_id, st.session_state.messages)
                    conversations = read_conversations()

                turn = session.send(question_text)
                
    except (ConnectError, TimeoutException):
        if session.can_retry():
            st.error("Ollama is unavailable. Start it, then send /retry.")
        else:
            st.error("Ollama is unavailable. Start it, then resend your question.")
    except ValueError as error:
        st.warning(str(error))
    else:
        if turn.question is not None:
            st.session_state.pending_question = (conversation_id, turn.question)
        elif turn.answer or turn.figures:
            messages = [
                *st.session_state.messages,
                {"role": "user", "text": question_text},
                {
                    "role": "assistant",
                    "text": turn.answer,
                    "figures": turn.figures,
                },
            ]
            new_title = None
            first_exchange = not any(
                message["role"] == "user" for message in st.session_state.messages
            )

            if first_exchange:
                new_title = " ".join(question_text.split())
                if len(new_title) > 40:
                    new_title = new_title[:39].rstrip() + "…"

                if isinstance(turn.answer, str) and turn.answer.strip():
                    try:
                        new_title = generate_conversation_title(
                            build_model(session.settings),
                            [HumanMessage(question_text), AIMessage(turn.answer)],
                        )
                    except Exception:
                        st.caption("Automatic title unavailable. The question serves as the title.")

            save_conversation(conversation_id, messages, new_title=new_title)
            st.session_state.messages = messages
            current_evidence[
                (conversation_id, len(messages) - 1)
            ] = turn.scientific_passages
            conversations = read_conversations()
        else:
            st.warning("The agent has returned an empty response.")

rename_target = None

with st.sidebar:
    heading, action = st.columns([4, 1])

    with heading:
        st.subheader("Conversations")

    with action:
        if st.button("+", help="Start a new conversation"):
            st.session_state.conversation_id = uuid4().hex
            st.session_state.messages = []
            st.session_state.pop("pending_delete", None)

    for conversation_id, title, saved_messages in conversations:
        is_active = conversation_id == st.session_state.conversation_id
        row_state = "active" if is_active else "inactive"

        with st.container(key=f"conversation-row-{row_state}-{conversation_id}"):
            name_column, menu_column = st.columns(
                [6, 1],
                gap="small",
                vertical_alignment="center",
            )

            with name_column:
                if st.button(
                    title,
                    key=f"conversation-{conversation_id}",
                    type="tertiary",
                    width="stretch",
                ):
                    st.session_state.conversation_id = conversation_id
                    st.session_state.messages = json.loads(saved_messages)
                    st.session_state.pop("pending_delete", None)
                    st.rerun()

            with menu_column:
                with st.popover(
                    "⋯",
                    key=f"conversation-menu-{conversation_id}",
                    type="tertiary",
                    help="Actions for this conversation",
                ):
                    has_exchange = any(
                        message["role"] == "user"
                        for message in json.loads(saved_messages)
                    )

                    if st.button(
                        "Rename",
                        key=f"rename-action-{conversation_id}",
                        disabled=not has_exchange,
                        width="stretch",
                    ):
                        rename_target = (conversation_id, title)

                    if st.button(
                        "Delete",
                        key=f"delete-action-{conversation_id}",
                        width="stretch",
                    ):
                        st.session_state.pending_delete = conversation_id
                        st.rerun()

            if st.session_state.get("pending_delete") == conversation_id:
                st.caption("Delete this conversation ?")
                confirm, cancel = st.columns(2)

                if confirm.button("Delete", key=f"confirm-{conversation_id}"):
                    delete_conversation(conversation_id)
                    st.session_state.get("agent_sessions", {}).pop(
                        conversation_id, None
                    )

                    if is_active:
                        st.session_state.conversation_id = uuid4().hex
                        st.session_state.messages = []

                    st.session_state.pop("pending_delete", None)
                    st.rerun()

                if cancel.button("Cancel", key=f"cancel-{conversation_id}"):
                    st.session_state.pop("pending_delete", None)
                    st.rerun()

if rename_target is not None:
    show_rename_dialog(*rename_target)

with sources_panel.container():
    for message_index, message in enumerate(st.session_state.messages):
        if message["role"] == "source":
            st.button(
                message["text"],
                key=f"source-{st.session_state.conversation_id}-{message_index}",
                type="tertiary",
                disabled=True,
            )

for message_index, message in enumerate(st.session_state.messages):
    if message["role"] == "source":
        continue
    if message["role"] == "user":
        question_text = escape(message["text"])
        st.markdown(
            '<div class="question-row">'
            f'<div class="question-bubble">{question_text}</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        with st.container():
            st.caption("Analysis Agent")

            if message["text"]:
                st.markdown(message["text"])

            for figure_index, figure_path in enumerate(message.get("figures", [])):
                try:
                    figure = pio.read_json(figure_path)
                except (OSError, ValueError):
                    st.warning("This chart is not found or not readable.")
                    continue

                st.plotly_chart(
                    figure,
                    key=(
                        f"chart-{st.session_state.conversation_id}-"
                        f"{message_index}-{figure_index}"
                    ),
                )

            display_scientific_evidence(
                current_evidence.get(
                    (st.session_state.conversation_id, message_index),
                    []
                )
            )


# Cleaning workflow: it starts after an upload, then shows one form per question.
conversation_id = st.session_state.conversation_id
pending = st.session_state.get("pending_question")
cleaning_turn = None
try:
    if st.session_state.pop("start_cleaning", False):
        with st.spinner("Checking the file…"):
            cleaning_turn = get_agent_session(conversation_id).start_cleaning()
    elif pending is not None and pending[0] == conversation_id:
        answer = cleaning_form(pending[1])
        if answer is not None:
            with st.spinner("Preparing the file…"):
                cleaning_turn = get_agent_session(conversation_id).resume(answer)
except (ConnectError, TimeoutException):
    st.error("Ollama is unavailable. Start it, then upload the file again.")

if cleaning_turn is not None:
    if cleaning_turn.question is not None:
        st.session_state.pending_question = (conversation_id, cleaning_turn.question)
    else:
        st.session_state.pop("pending_question", None)
        messages = [
            *st.session_state.messages,
            {"role": "assistant", "text": cleaning_turn.answer, "figures": cleaning_turn.figures},
        ]
        save_conversation(conversation_id, messages)
        st.session_state.messages = messages
    st.rerun()
