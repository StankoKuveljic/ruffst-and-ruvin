## Ruffst & Ruvin — a modern Python project template (uv + ruff)

A minimal, batteries-included Copier template for Python projects that uses `uv` for dependency management/builds and `ruff` for formatting and linting. It comes pre-wired with strict `mypy`, `pytest` + coverage, and `pre-commit` hooks.

### Features

- **uv-based workflow**: `uv sync`, `uv run`, and `uv` build backend.
- **Ruff formatting + linting**: opinionated, fast checks with sensible defaults.
- **Strict MyPy**: useful defaults for catching issues early.
- **Pytest + coverage**: ready-to-run testing setup.
- **pre-commit**: installed automatically after generation.
- **Copier template**: asks a few questions, validates inputs, and can auto-init Git.

### Requirements

- **Python**: by default 3.12 (configurable when generating)
- **uv**: `>= 0.8`
- **Copier**: `>= 9.2.0`
- **git**: optional, used if you enable `init_git`

Install tools (one-time):

```bash
pipx install copier uv pre-commit
# or use pip if you prefer
python -m pip install --user copier uv pre-commit
```

### Generate a new project

From this template (local path):

```bash
copier copy ./ruffst-and-ruvin my-new-project
```

Or from a remote (adjust to your repo URL):

```bash
copier copy gh:StankoKuveljic/ruffst-and-ruvin my-new-project
```

Copier will ask for a few values. Defaults are shown in brackets.

### Template inputs

- **project_name**: Human-readable name. Default: "Example Project".
- **project_slug**: Kebab-case, used for dist/CLI name. Default: "example-project".
- **package_name**: Snake_case, top-level Python package. Default: "example_project".
- **description**: Short project description. Default: "A Python project using uv + ruff.".
- **author_name**: Your display name. Default: "Your Name".
- **author_email**: Your email. Default: "you@example.com".
- **license**: One of `MIT`, `Apache-2.0`, `BSD-3-Clause`, `Proprietary`. Default: `MIT`.
- **python_version**: Target Python version string. Default: `3.12`.
- **init_git**: Whether to initialize a Git repo and make the first commit. Default: `true`.

Input validation happens before generation:

- `project_slug` must be kebab-case (e.g. `my-lib`, `awesome-tool`).
- `package_name` must be a valid Python identifier (snake_case).

### What gets scaffolded

```
{project_slug}/
  {package_name}/
    __init__.py
  tests/
    __init__.py
  pyproject.toml
  README.md
```

Tooling is configured in `pyproject.toml`:

- **[build-system]**: `uv` as the build backend
- **[project.optional-dependencies].dev**: `pytest`, `pytest-cov`, `mypy`, `ruff`, `pre-commit`
- **Ruff**: line length 79, `py312` target, curated rule set
- **MyPy**: strict-ish defaults; `mypy_path` points to `{package_name}`
- **Pytest/Coverage**: basic options and coverage reporting

Note: `pyproject.toml` references `license = { file = "LICENSE" }`. Ensure a matching `LICENSE` file exists in the generated project (aligned with your selected license).

### Post-copy automation

After generation, the template runs:

```bash
uv sync --group dev
uv run pre-commit install
# if enabled via init_git=true
git init && git add -A && git commit -m 'chore: scaffold project'
```

### Quickstart (inside the generated project)

```bash
# format & lint
uv run ruff format .
uv run ruff check .

# type-check
uv run mypy

# test
uv run pytest
```

### Why uv + ruff?

- **uv** provides a fast, modern workflow for syncing and running tools without polluting your global environment.
- **ruff** unifies formatting and linting with excellent performance.

### License

This template is provided as-is. Projects generated from it should include a `LICENSE` file consistent with the selected license.

