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

from agent.builder import AgentSession, build_agent
from agent.config import Settings

HISTORY_DB = Path(__file__).resolve().parents[1] / "runtime" / "ui_history.sqlite3"

CHECKPOINT_DB = HISTORY_DB.with_name("agent_checkpoints.sqlite3")

SAMPLE_DATASET = HISTORY_DB.parent.parent / "datasets" / "sample" / "ASE4.csv"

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
            str(SAMPLE_DATASET),
        )

        state = session.state
        if not state.get("dataset_path") or state.get("source_path") != source_path:
            session.load_dataset(source_path)

        sessions[conversation_id] = session

    return sessions[conversation_id]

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

def save_conversation(conversation_id, messages):
    title_text = next(
        (message["text"] for message in messages if message["role"] == "user"),
        messages[0]["text"] if messages else "New conversation",
    )
    title = " ".join(title_text.split())
    if len(title) > 40:
        title = title[:39].rstrip() + "…"

    with closing(sqlite3.connect(HISTORY_DB)) as connection, connection:
        connection.execute(
            """
            INSERT INTO conversations (id, title, messages)
            VALUES (?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                title = excluded.title,
                messages = excluded.messages,
                updated_at = CURRENT_TIMESTAMP
            """,
            (conversation_id, title, json.dumps(messages, ensure_ascii=False)),
        )

def delete_conversation(conversation_id):
    get_checkpointer().delete_thread(conversation_id)
    with closing(sqlite3.connect(HISTORY_DB)) as connection, connection:
        connection.execute(
            "DELETE FROM conversations WHERE id = ?",
            (conversation_id,),
        )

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
                conversations = read_conversations()

conversations = read_conversations()

if question and question.strip():
    question_text = question.strip()
    conversation_id = st.session_state.conversation_id

    try:
        with st.spinner("Analysis in progress…"):
            session = get_agent_session(conversation_id)
            turn = session.send(question_text)
    except (ConnectError, TimeoutException):
        st.session_state.get("agent_sessions", {}).pop(conversation_id, None)
        st.error("Connection to Ollama unavailable. Check OLLAMA_HOST and try again.")
    else:
        if turn.question is not None:
            st.session_state.get("agent_sessions", {}).pop(conversation_id, None)
            st.warning(
                "The agent needs clarification to prepare the file. "
                "For this test, try calculating the average of a column in ASE4.csv."
            )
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
            save_conversation(conversation_id, messages)
            st.session_state.messages = messages
            conversations = read_conversations()
        else:
            st.warning("The agent has returned an empty response.")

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
        name_column, delete_column = st.columns([5, 1])

        with name_column:
            if st.button(
                title,
                key=f"conversation-{conversation_id}",
                type="primary" if is_active else "secondary",
            ):
                st.session_state.conversation_id = conversation_id
                st.session_state.messages = json.loads(saved_messages)
                st.session_state.pop("pending_delete", None)
                st.rerun()

        with delete_column:
            if st.button("-", key=f"delete-{conversation_id}", help="Delete this conversation"):
                st.session_state.pending_delete = conversation_id
                st.rerun()

        if st.session_state.get("pending_delete") == conversation_id:
            st.caption(f"Delete « {title} » ?")
            confirm_column, cancel_column = st.columns(2)

            with confirm_column:
                if st.button("Delete", key=f"confirm-{conversation_id}"):
                    delete_conversation(conversation_id)
                    st.session_state.get("agent_sessions", {}).pop(conversation_id, None)

                    if is_active:
                        st.session_state.conversation_id = uuid4().hex
                        st.session_state.messages = []

                    st.session_state.pop("pending_delete", None)
                    st.rerun()

            with cancel_column:
                if st.button("Cancel", key=f"cancel-{conversation_id}"):
                    st.session_state.pop("pending_delete", None)
                    st.rerun()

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