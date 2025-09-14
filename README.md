## Ruffst & Ruvin (uv + ruff)

A tiny Copier template for Python projects using uv for deps/builds and ruff for format + lint. It scaffolds a src/ package, mypy, pytest + coverage, pre-commit, and CI.

### Requirements

- Python 3.12+ (configurable)
- uv >= 0.8, copier >= 9.2.0

### Generate

```bash
copier copy ./ruffst-and-ruvin my-new-project
# or
copier copy gh:StankoKuveljic/ruffst-and-ruvin my-new-project
```

### Develop (inside the generated project)

```bash
uv sync --group dev
uv run pre-commit install
uv run ruff format . && uv run ruff check .
uv run mypy
uv run pytest -q
```

### What you get

- src layout at `src/{{ package_module }}`
- ruff formatter + linter
- mypy (strict-ish defaults)
- pytest + coverage
- pre-commit hooks
- GitHub Actions CI

