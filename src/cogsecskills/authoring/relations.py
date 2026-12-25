"""Deterministic cross-skill relation scoring for rendered SKILL.md navigation.

Relations use only canonical definition substance plus registry names. They are
purely derived data: explicit valid skill IDs mentioned in the definition text
rank first, then shared non-generic tags, then shared trigger/name tokens. A
deterministic same-group fallback supplies navigation only when no textual
signal exists.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import TypeAlias

from cogsecskills.core.registry import RegistryEntry, SkillRegistry

MAX_RELATED_SKILLS = 4

RelatedSkill: TypeAlias = tuple[str, str]
RelatedSkillMap: TypeAlias = dict[str, tuple[RelatedSkill, ...]]
EntriesInput: TypeAlias = Iterable[RegistryEntry] | Mapping[str, object] | SkillRegistry

_GENERIC_TAGS = frozenset(
    {"cognitive-security", "cognitive_security", "cogsec", "cogsecskills"}
)
_GENERIC_TOKENS = frozenset(
    """
    a an the and or nor not no of to in on at by for with from as is are was were be
    been being this that these those it its their there here we you your our they
    them he she his her what which who whom whose when where why how can could should
    would will shall may might must do does did done if then than so such into over
    under about after before between during without within across per via use used
    using uses skill skills technique techniques method methods approach approaches
    analysis analyse analyze analytic analytics review reviews assessment assessments
    evaluate evaluation evaluating structured cognitive security defense defensive
    """.split()
)
_MENTION_RE = re.compile(
    r"(?<![A-Za-z0-9_.-])"
    r"([A-Za-z0-9][A-Za-z0-9_-]*(?:\.[A-Za-z0-9][A-Za-z0-9_-]*)+)"
    r"(?![A-Za-z0-9_-])"
)
_TOKEN_RE = re.compile(r"[a-z0-9]+")


@dataclass(frozen=True)
class _CatalogueEntry:
    id: str
    name: str
    group: str


def _entry_from_item(item: object) -> _CatalogueEntry | None:
    if isinstance(item, str):
        item = {"id": item}
    if isinstance(item, Mapping):
        skill_id = item.get("id")
        name = item.get("name")
        group = item.get("group")
    else:
        skill_id = getattr(item, "id", None)
        name = getattr(item, "name", None)
        group = getattr(item, "group", None)
    if not isinstance(skill_id, str) or not skill_id.strip():
        return None
    normalized_id = skill_id.strip()
    normalized_group = (
        group.strip()
        if isinstance(group, str) and group.strip()
        else normalized_id.split(".", 1)[0]
    )
    display_name = (
        name.strip()
        if isinstance(name, str) and name.strip()
        else normalized_id.split(".", 1)[-1].replace("_", " ").title()
    )
    return _CatalogueEntry(normalized_id, display_name, normalized_group)


def _catalogue(entries: EntriesInput) -> dict[str, _CatalogueEntry]:
    source: object = entries
    if isinstance(entries, SkillRegistry):
        source = entries.entries
    rows: list[object] = []
    if isinstance(source, Mapping) and isinstance(source.get("skills"), list):
        rows = list(source["skills"])
    elif isinstance(source, Mapping):
        for key, value in source.items():
            if isinstance(value, Mapping):
                mapping_row = dict(value)
                mapping_row.setdefault("id", key)
                rows.append(mapping_row)
            elif isinstance(value, str):
                rows.append({"id": key, "name": value})
            else:
                rows.append(value)
    elif isinstance(source, Iterable) and not isinstance(source, (str, bytes)):
        rows = [item for item in source]
    result: dict[str, _CatalogueEntry] = {}
    for row in rows:
        entry = _entry_from_item(row)
        if entry is not None and entry.id not in result:
            result[entry.id] = entry
    return result


def _normalize_tag(value: object) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(value).strip().casefold()).strip("-")


def _definition_tags(definition: Mapping[str, object] | None) -> set[str]:
    if not isinstance(definition, Mapping):
        return set()
    raw = definition.get("tags")
    if isinstance(raw, str):
        raw_values: list[object] = [raw]
    elif isinstance(raw, (list, tuple, set, frozenset)):
        raw_values = list(raw)
    else:
        return set()
    tags = {_normalize_tag(item) for item in raw_values if str(item).strip()}
    tags.discard("")
    return tags


def _tokens(text: str) -> set[str]:
    return {
        token
        for token in _TOKEN_RE.findall(text.casefold())
        if len(token) >= 3 and token not in _GENERIC_TOKENS
    }


def _trigger_tokens(
    definition: Mapping[str, object] | None, entry: _CatalogueEntry
) -> set[str]:
    parts = [entry.name]
    if isinstance(definition, Mapping):
        raw = definition.get("triggers")
        if isinstance(raw, str):
            parts.append(raw)
        elif isinstance(raw, (list, tuple, set, frozenset)):
            parts.extend(str(item) for item in raw if str(item).strip())
    tokens: set[str] = set()
    for part in parts:
        tokens.update(_tokens(part))
    return tokens


def _definition_text(definition: Mapping[str, object] | None) -> str:
    if not isinstance(definition, Mapping):
        return ""
    parts: list[str] = []

    def visit(value: object) -> None:
        if isinstance(value, str):
            parts.append(value)
        elif isinstance(value, Mapping):
            for item in value.values():
                visit(item)
        elif isinstance(value, (list, tuple, set, frozenset)):
            for item in value:
                visit(item)

    for key, value in definition.items():
        if key != "id":
            visit(value)
    return "\n".join(parts)


def _mentioned_ids(text: str, catalogue: Mapping[str, _CatalogueEntry]) -> set[str]:
    if not text:
        return set()
    by_lower = {skill_id.casefold(): skill_id for skill_id in catalogue}
    return {
        by_lower[token.casefold()]
        for token in _MENTION_RE.findall(text)
        if token.casefold() in by_lower
    }


def _generic_tags(catalogue: Mapping[str, _CatalogueEntry]) -> set[str]:
    generic = {_normalize_tag(tag) for tag in _GENERIC_TAGS}
    for entry in catalogue.values():
        generic.add(_normalize_tag(entry.group))
        generic.add(_normalize_tag(entry.id.split(".", 1)[0]))
    generic.discard("")
    return generic


def related_skill_map(
    definitions: Mapping[str, Mapping[str, object]],
    entries: EntriesInput,
) -> RelatedSkillMap:
    """Return deterministic related ``(skill_id, display_name)`` entries per skill."""
    catalogue = _catalogue(entries)
    all_ids = sorted(catalogue)
    generic_tags = _generic_tags(catalogue)
    prepared: dict[str, tuple[set[str], set[str], set[str]]] = {}
    for skill_id in all_ids:
        definition = (
            definitions.get(skill_id) if isinstance(definitions, Mapping) else None
        )
        entry = catalogue[skill_id]
        prepared[skill_id] = (
            _definition_tags(definition) - generic_tags,
            _trigger_tokens(definition, entry),
            _mentioned_ids(_definition_text(definition), catalogue),
        )

    result: RelatedSkillMap = {}
    definition_ids = (
        sorted(skill_id for skill_id in definitions if skill_id in catalogue)
        if isinstance(definitions, Mapping)
        else []
    )
    for skill_id in definition_ids:
        if len(all_ids) <= 1:
            result[skill_id] = ()
            continue
        source_entry = catalogue[skill_id]
        source_tags, source_tokens, mentions = prepared[skill_id]
        scored: list[tuple[int, int, int, str, str]] = []
        for candidate_id in all_ids:
            if candidate_id == skill_id:
                continue
            candidate_tags, candidate_tokens, _ = prepared[candidate_id]
            explicit = 1 if candidate_id in mentions else 0
            shared_tags = len(source_tags & candidate_tags)
            shared_tokens = len(source_tokens & candidate_tokens)
            if explicit or shared_tags or shared_tokens:
                scored.append(
                    (
                        explicit,
                        shared_tags,
                        shared_tokens,
                        candidate_id,
                        catalogue[candidate_id].name,
                    )
                )
        if scored:
            scored.sort(key=lambda row: (-row[0], -row[1], -row[2], row[3]))
            chosen = scored[:MAX_RELATED_SKILLS]
        else:
            same_group = [
                candidate_id
                for candidate_id in all_ids
                if candidate_id != skill_id
                and catalogue[candidate_id].group == source_entry.group
            ]
            fallback = same_group or [
                candidate_id for candidate_id in all_ids if candidate_id != skill_id
            ]
            chosen = [
                (0, 0, 0, candidate_id, catalogue[candidate_id].name)
                for candidate_id in fallback[:MAX_RELATED_SKILLS]
            ]
        result[skill_id] = tuple((row[3], row[4]) for row in chosen)
    return result
