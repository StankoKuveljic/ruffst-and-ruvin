# {{ project_name }}

{{ description }}

## Quickstart

```bash
uv sync --group dev
uv run pre-commit install
uv run ruff format . && uv run ruff check .
uv run mypy
uv run pytest -q
```

## Includes

- src layout at `src/{{ package_module }}`
- ruff formatter + linter
- mypy (strict-ish defaults)
- pytest + coverage
- pre-commit hooks
