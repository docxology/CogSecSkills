"""Relative Markdown links in docs and root documents must resolve."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_relative_documentation_links_resolve() -> None:
    spec = importlib.util.spec_from_file_location(
        "check_docs_links", ROOT / "scripts/check_docs_links.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.broken_links(ROOT) == []


def test_checker_ignores_links_in_fenced_code(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "README.md").write_text(
        "# Example\n\n```md\n[missing](does-not-exist.md)\n```\n\n[ok](docs/guide.md)\n",
        encoding="utf-8",
    )
    (tmp_path / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    spec = importlib.util.spec_from_file_location(
        "check_docs_links", ROOT / "scripts/check_docs_links.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.broken_links(tmp_path) == []
