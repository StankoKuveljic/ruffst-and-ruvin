# {{ project_name }}

{{ description }}

## Quickstart

```bash
uv sync --group dev
uv run pre-commit install

uv run ruff format .
uv run ruff check .
uv run mypy
uv run pytest -q
```
