"""Database utilities for the Conversational BI Agent."""

import sqlite3
from typing import Any


class DatabaseClient:
    """Simple SQLite client for running BI queries."""

    def __init__(self, db_path: str = ":memory:") -> None:
        # Open a connection to a local SQLite database.
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row

    def execute(self, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
        # Execute SQL and return rows as dictionaries.
        cursor = self.connection.cursor()
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]

    def setup_sample_data(self) -> None:
        # Create and seed a small sales table for quick demos.
        cursor = self.connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY,
                region TEXT NOT NULL,
                revenue REAL NOT NULL
            )
            """
        )
        cursor.execute("DELETE FROM sales")
        cursor.executemany(
            "INSERT INTO sales (region, revenue) VALUES (?, ?)",
            [
                ("North", 12000.0),
                ("South", 9800.0),
                ("East", 15050.0),
                ("West", 11020.0),
            ],
        )
        self.connection.commit()
