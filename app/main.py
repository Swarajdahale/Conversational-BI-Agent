"""Entry point for the Conversational BI Agent."""

from app.db import DatabaseClient
from app.llm import LLMClient
from app.query_engine import QueryEngine
from app.visualization import format_table


def main() -> None:
    # Initialize core services and run a simple interactive prompt.
    db_client = DatabaseClient()
    db_client.setup_sample_data()

    engine = QueryEngine(db_client=db_client, llm_client=LLMClient())

    print("Conversational BI Agent (type 'exit' to quit)")
    while True:
        question = input("\nAsk a BI question: ").strip()
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        sql, rows = engine.run(question)
        print(f"\nGenerated SQL: {sql}")
        print(format_table(rows))


if __name__ == "__main__":
    main()
