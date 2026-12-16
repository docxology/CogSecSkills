"""Preflight source-owned text files and publish each complete file atomically."""

from __future__ import annotations

import os
from pathlib import Path
from secrets import token_hex


def check_destination(path: Path) -> None:
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"expected a regular output file: {path}")
    for parent in path.parents:
        if parent.exists() or parent.is_symlink():
            if not parent.is_dir():
                raise ValueError(f"expected an output directory: {parent}")
            break


def write_text_files(files: dict[Path, str]) -> None:
    """Reject conflicting paths before writing. Atomicity is per file."""
    for path in files:
        check_destination(path)
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        existing = path.stat() if path.exists() else None
        data = text.encode("utf-8")
        if existing and existing.st_size == len(data):
            with path.open("rb") as current:
                if current.read(len(data) + 1) == data:
                    continue
        temp = path.with_name(f".cogsec-{token_hex(12)}.tmp")
        fd = os.open(
            temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600 if existing else 0o666
        )
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(data)
                if existing and os.name == "posix":
                    os.fchmod(fd, existing.st_mode & 0o777)
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)
