"""Shared UTF-8 input bounds and unambiguous JSON source parsing."""

from __future__ import annotations

import json
from math import isfinite
from pathlib import Path
from typing import Any

MAX_SOURCE_BYTES = 8 * 1024 * 1024


def read_source(path: Path, *, max_bytes: int = MAX_SOURCE_BYTES) -> str:
    """Read at most one byte past the limit, regardless of stat information."""
    if max_bytes < 1:
        raise ValueError("max_bytes must be positive")
    with path.open("rb") as stream:
        raw = stream.read(max_bytes + 1)
    if len(raw) > max_bytes:
        raise ValueError(f"source exceeds {max_bytes} bytes")
    return raw.decode("utf-8")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def _finite_number(text: str) -> float:
    number = float(text)
    if not isfinite(number):
        raise ValueError("non-finite JSON number")
    return number


def parse_json(text: str) -> object:
    """Use the same JSON policy for a staged snapshot and a standalone source."""
    try:
        return json.loads(
            text,
            object_pairs_hook=_unique_object,
            parse_float=_finite_number,
            parse_constant=_finite_number,
        )
    except RecursionError as exc:
        raise ValueError("JSON nesting limit exceeded") from exc


def read_json(path: Path) -> object:
    """Decode ordinary JSON objects without losing a repeated property."""
    try:
        return parse_json(read_source(path))
    except (OSError, ValueError) as exc:
        raise ValueError(f"{path}: cannot read JSON: {exc}") from exc
