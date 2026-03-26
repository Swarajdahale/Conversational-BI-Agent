"""Visualization helpers for query results."""

from typing import Any


def format_table(rows: list[dict[str, Any]]) -> str:
    # Render query rows into a lightweight text table for console output.
    if not rows:
        return "No data returned."

    headers = list(rows[0].keys())
    lines = [" | ".join(headers), "-" * 40]
    for row in rows:
        lines.append(" | ".join(str(row.get(header, "")) for header in headers))
    return "\n".join(lines)
