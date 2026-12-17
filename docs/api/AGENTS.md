# AGENTS.md — API references

Follow the [public documentation rules](../AGENTS.md) and the
[runner maintenance guide](../../src/cogsecskills/AGENTS.md).

- Keep [the interface index](README.md) aligned with the Python export list,
  CLI parser, and maintained integration entry points.
- Keep command syntax and output detail in the [CLI reference](../cli.md).
  Link to it from this directory.
- Identify local writes and configuration prerequisites. Keep structural
  conformance, optional runtime evaluation, and connector behavior separate.
- Run the [documentation contract check](../../tests/contract/test_cogsecskills_docs_contract.py)
  after changing the interface map.
