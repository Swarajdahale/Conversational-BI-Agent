# Conversational BI Agent

Basic Python project structure for a modular Conversational BI Agent.

## Structure

- `app/main.py`: CLI entry point for running the agent.
- `app/db.py`: SQLite database client and sample data setup.
- `app/llm.py`: Simple LLM adapter that maps prompts to SQL.
- `app/query_engine.py`: Coordinates LLM SQL generation and DB execution.
- `app/visualization.py`: Formats query output into a text table.
- `requirements.txt`: Dependency list (minimal starter template).

## Run

```bash
python -m app.main
```
