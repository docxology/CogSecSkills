# API reference — CogSecSkills

This directory documents the public Python API surface of CogSecSkills.

- [index.md](index.md) — generated module, class, and function reference with signatures and docstrings.

`index.md` is generated from the source by `scripts/build_api_docs.py` (AST-based, no imports or network required). Do not hand-edit it; regenerate after changing public modules or docstrings:

```bash
python scripts/build_api_docs.py --root . --write
python scripts/build_api_docs.py --root . --check
```
