"""Command-line interface of the time series agent.

    uv run python main.py --dataset datasets/sample/data.csv
    uv run python main.py --dataset datasets/sample/data.csv "What's the mean of T50?"

With --dataset, the cleaning questions are asked first. Without a question,
starts a multi-turn conversation (type "exit" to quit).
"""

import argparse
import json
from pathlib import Path

from agent.builder import AgentSession, Turn, build_agent
from agent.config import Settings
from agent.graph import answer_interrupt_in_terminal


def run_turn(session: AgentSession, question: str, trace: list | None) -> Turn:
    from langgraph.errors import GraphRecursionError

    try:
        turn = session.send(question)

    except GraphRecursionError:

        print("\n--- LAST GRAPH MESSAGES ---")

        for message in session.state.get("messages", [])[-12:]:

            print("\nType:", type(message).__name__)

            if getattr(message, "tool_calls", None):
                print("Tool calls:", message.tool_calls)

            else:
                print("Content:", str(message.content)[:500])

        raise
    from langchain_core.messages import ToolMessage

    for message in session.state["messages"]:

        if (
            isinstance(message, ToolMessage)
            and message.name == "provide_passages"
        ):

            print("\n--- RAG TOOL MESSAGE ---")
            print(message.content)
            print("Characters:", len(message.content))


    print("\n--- FINAL ANSWER ---")
    print(turn.answer)


    print("\n--- TOTAL LATENCY ---")
    print(turn.latency_ms)
    print("Tools called:", turn.tool_calls)
    display_scientific_evidence(turn)
    return finish_turn(session, turn, question, trace)


def finish_turn(session: AgentSession, turn: Turn, question: str, trace: list | None) -> Turn:
    """Answer the cleaning questions in the terminal, then print the result."""
    calls = list(turn.tool_calls)
    figures = list(turn.figures)
    while turn.question:
        turn = session.resume(answer_interrupt_in_terminal(turn.question))
        calls += turn.tool_calls
        figures += turn.figures
    for call in calls:
        print(f"  [tool] {call['tool']}({json.dumps(call['arguments'], ensure_ascii=False)})")
    print(f"\n{turn.answer}")
    display_scientific_evidence(turn)
    for figure in figures:
        print(f"  [chart] {figure}")
    if trace is not None:
        trace.append({"question": question, "tool_calls": calls, "figures": figures, "answer": turn.answer})

    

   

    return turn


def display_scientific_evidence(turn) -> None:
    """Display original scientific passages and their
    bibliographic references."""

    if not turn.scientific_passages:
        return

    print("\n" + "=" * 70)
    print("SCIENTIFIC DOCUMENTATION")
    print("=" * 70)

    for passage in turn.scientific_passages:

        print(
            f"\n[{passage['evidence_id']}] "
            f"{passage.get('title', '')}"
        )

        print(f"Fiche: {passage.get('fiche_id')}")

        print("\n" + passage["content"])

        sources = passage.get("sources")

        if isinstance(sources, str):
            try:
                sources = json.loads(sources)
            except ValueError:
                sources = [sources]

        if isinstance(sources, dict):
            sources = [sources]

        if sources:

            print("\nReferences:")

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
                        details.append(source["locator"])

                    if details:
                        reference += " — " + ", ".join(details)

                    print(f"- {reference}")

                else:
                    print(f"- {source}")

        print("\n" + "-" * 70)

def main() -> None:
    parser = argparse.ArgumentParser(description="Time series analysis agent (Qwen + Ollama).")
    parser.add_argument("--dataset", help="CSV, Excel or Parquet file to analyse.")
    parser.add_argument("--trace", type=Path, help="Write questions, tool calls and answers to a JSON file.")
    parser.add_argument("question", nargs="?", help="Ask one question and exit.")
    args = parser.parse_args()

    settings = Settings.from_env()
    session = AgentSession(build_agent(settings), settings)

    
    if args.dataset:
        session.load_dataset(args.dataset)
    print(f"Model: {settings.ollama_model} @ {settings.ollama_host}")
    
    trace = [] if args.trace else None
    try:
        if args.dataset:
            finish_turn(session, session.start_cleaning(), "(cleaning after loading the dataset)", trace)
     
        if args.question:
            run_turn(session, args.question, trace)
            
        else:
            print("Ask your questions (type exit to quit).")
            while True:
                try:
                    question = input("\n> ").strip()
                except EOFError:
                    break
                if question.lower() in {"exit", "quit", "q"}:
                    break
                if question:
                    run_turn(session, question, trace)

    finally:
        if args.trace:
            args.trace.write_text(json.dumps(trace, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")



if __name__ == "__main__":
    main()

