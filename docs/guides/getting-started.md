# Getting started

Agentic tool-use skills for Cognitive Security and analytic tradecraft, with a harness-neutral registry, validation gates, and manuscript evidence.

## Setup

```bash
uv sync --locked
```

## First checks

```bash
uv run --no-sync pytest -n auto --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99
```

Read [../verification.md](../verification.md) for every gate and what it proves, [../repository-standard.md](../repository-standard.md) for the repository contract, and the [documentation index](../documentation-index.md) for all documents.
