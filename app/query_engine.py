"""Core query pipeline for the Conversational BI Agent."""

from app.db import DatabaseClient
from app.llm import LLMClient


class QueryEngine:
    """Coordinates question parsing and database execution."""

    def __init__(self, db_client: DatabaseClient, llm_client: LLMClient) -> None:
        # Keep dependencies injected for easier testing and extension.
        self.db_client = db_client
        self.llm_client = llm_client

    def run(self, question: str) -> tuple[str, list[dict]]:
        # Convert question to SQL, then execute it against the database.
        sql = self.llm_client.generate_sql(question)
        rows = self.db_client.execute(sql)
        return sql, rows
