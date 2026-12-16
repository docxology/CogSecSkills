"""Read source YAML without silently discarding duplicate mapping keys."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from cogsecskills.core.source_io import MAX_SOURCE_BYTES, read_source


class _UniqueKeyLoader(yaml.SafeLoader):
    def __init__(self, stream: str) -> None:
        super().__init__(stream)
        self._depth = 0
        self._aliases = 0
        self._open_anchors: set[str] = set()

    def compose_node(self, parent: Any, index: Any) -> Any:
        event = self.peek_event()
        if self._depth >= 96:
            raise ValueError("YAML nesting exceeds 96 levels")
        if isinstance(event, yaml.events.AliasEvent):
            self._aliases += 1
            if event.anchor in self._open_anchors:
                raise ValueError("recursive YAML alias")
            if self._aliases > 256:
                raise ValueError("YAML exceeds 256 aliases")
            return super().compose_node(parent, index)
        anchor = event.anchor
        if anchor:
            self._open_anchors.add(anchor)
        self._depth += 1
        try:
            return super().compose_node(parent, index)
        finally:
            self._depth -= 1
            if anchor:
                self._open_anchors.discard(anchor)

    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> Any:
        self.flatten_mapping(node)
        mapping: dict[Any, Any] = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            try:
                duplicate = key in mapping
            except TypeError as exc:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    "mapping key must be hashable",
                    key_node.start_mark,
                ) from exc
            if duplicate:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"duplicate mapping key {key!r}",
                    key_node.start_mark,
                )
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def read_yaml(path: Path, *, max_bytes: int = MAX_SOURCE_BYTES) -> object:
    """Return a safely parsed YAML document or a source-labelled ``ValueError``.

    A duplicate key is ambiguous source data, including a key inherited through
    a YAML merge. Reject it rather than silently choosing a different contract.
    """
    try:
        text = read_source(path, max_bytes=max_bytes)
    except (OSError, ValueError) as exc:
        raise ValueError(f"{path}: cannot read YAML: {exc}") from exc
    return parse_yaml(text, path)


def parse_yaml(text: str, path: Path) -> object:
    """Parse an already bounded source snapshot with file-labelled diagnostics."""
    try:
        return yaml.load(text, Loader=_UniqueKeyLoader)
    except yaml.MarkedYAMLError as exc:
        # PyYAML's normal formatter includes surrounding lines of source, which
        # can include local harness arguments. Report the location instead.
        mark = exc.problem_mark or exc.context_mark
        at = f" at line {mark.line + 1}, column {mark.column + 1}" if mark else ""
        problem = (
            exc.problem
            if isinstance(exc, yaml.constructor.ConstructorError)
            else "invalid YAML syntax"
        )
        raise ValueError(f"{path}: cannot read YAML{at}: {problem}") from exc
    except yaml.YAMLError as exc:
        raise ValueError(f"{path}: cannot read YAML: invalid YAML") from exc
    except (ValueError, RecursionError) as exc:
        raise ValueError(f"{path}: cannot read YAML: {exc}") from exc
