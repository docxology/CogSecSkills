# Testing

The test suite is part of the tracked source and should run offline with real files or deterministic fixtures.

```bash
uv sync --locked
uv run --no-sync pytest -n auto --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99
```

## Related gates

```bash
uv run python -m cogsecskills validate
uv run python -m cogsecskills doctor
uv run python -m cogsecskills manuscript-assets --check
uv run --no-sync ruff check src tests scripts && uv run --no-sync mypy
```

See [../verification.md](../verification.md) for expected scope and
[../manuscript/README.md](../manuscript/README.md) for manuscript checks.
