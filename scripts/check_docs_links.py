#!/usr/bin/env python3
"""Check relative Markdown links in docs/ and root docs; ignore fenced code."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCED = re.compile(r"^\s*(```|~~~).*?^\s*\1\s*$", re.MULTILINE | re.DOTALL)


def broken_links(root: Path = ROOT) -> list[str]:
    broken: list[str] = []
    files = [
        root / "README.md",
        root / "AGENTS.md",
        root / "CONTRIBUTING.md",
        root / "STANDALONE.md",
    ]
    files.extend(sorted((root / "docs").rglob("*.md")))
    for path in files:
        if not path.is_file():
            continue
        text = FENCED.sub("", path.read_text(encoding="utf-8", errors="replace"))
        for match in LINK.finditer(text):
            target = match.group(1).strip().split()[0].strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            relative = target.split("#", 1)[0].split("?", 1)[0]
            if not relative:
                continue
            if not (path.parent / relative).exists():
                broken.append(f"{path.relative_to(root)} -> {target}")
    return broken


def main() -> int:
    broken = broken_links()
    for item in broken:
        print(item)
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
