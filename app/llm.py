"""LLM adapter for converting natural language to SQL."""


class LLMClient:
    """Placeholder LLM client with deterministic SQL mappings."""

    def generate_sql(self, question: str) -> str:
        # Map known user intents to safe SQL queries.
        lower_q = question.lower()
        if "total" in lower_q and "revenue" in lower_q:
            return "SELECT SUM(revenue) AS total_revenue FROM sales"
        if "region" in lower_q:
            return "SELECT region, revenue FROM sales ORDER BY revenue DESC"
        return "SELECT id, region, revenue FROM sales LIMIT 10"
