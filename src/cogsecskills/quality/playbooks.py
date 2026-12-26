"""Operational playbooks that compose skills into bounded workflows.

A playbook is a short, authored sequence of existing skills with a specific
handoff action. Playbooks are navigation and sequencing aids, not new skill
definitions and not evidence of live harness performance.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict

import yaml

from cogsecskills.core.locate import resolve_root
from cogsecskills.core.registry import load_registry

PLAYBOOKS_PATH = Path("registry/playbooks.yaml")
DEFAULT_PLAYBOOK_LIMIT = 10
MAX_PLAYBOOK_STEPS = 6
MIN_PLAYBOOK_STEPS = 3
MIN_PLAYBOOK_MEMBERSHIPS = 2
_PLAYBOOK_ID = re.compile(r"^[a-z][a-z0-9_]+$")
_TOKEN = re.compile(r"[a-z0-9_]+")


class GroupCoverage(TypedDict):
    """Coverage counters for one skill group."""

    total: int
    covered: int
    missing: list[str]


class PlaybookCoverage(TypedDict):
    """Skill coverage achieved by the operational playbook registry."""

    total: int
    covered: int
    missing: list[str]
    min_memberships: int
    below_minimum: list[str]
    cross_group_playbooks: int
    by_group: dict[str, GroupCoverage]


@dataclass(frozen=True)
class Playbook:
    """One authored sequence of skills for a recurring defensive task."""

    id: str
    title: str
    group: str
    summary: str
    triggers: tuple[str, ...]
    tags: tuple[str, ...]
    steps: tuple[dict[str, str], ...]

    def to_dict(self, *, include_steps: bool = False) -> dict[str, object]:
        payload: dict[str, object] = {
            "id": self.id,
            "title": self.title,
            "group": self.group,
            "summary": self.summary,
            "triggers": list(self.triggers),
            "tags": list(self.tags),
            "step_count": len(self.steps),
        }
        if include_steps:
            payload["steps"] = [dict(step) for step in self.steps]
        return payload


def playbooks_path(root: Path | None = None) -> Path:
    return resolve_root(root) / PLAYBOOKS_PATH


def _string_list(value: object) -> tuple[str, ...]:
    if not isinstance(value, list):
        return ()
    items: list[str] = []
    for item in value:
        if isinstance(item, str) and item.strip():
            items.append(item.strip())
    return tuple(items)


def _collect_playbooks(
    root: Path | None = None,
) -> tuple[tuple[Playbook, ...], tuple[str, ...]]:
    path = playbooks_path(root)
    findings: list[str] = []
    if not path.is_file():
        return (), (f"playbooks registry is missing: {path}",)
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return (), (f"playbooks registry is invalid YAML: {exc}",)
    if not isinstance(document, dict):
        return (), ("playbooks registry root must be a mapping",)
    raw_items = document.get("playbooks")
    if not isinstance(raw_items, list):
        return (), ("playbooks registry must contain a playbooks list",)

    playbooks: list[Playbook] = []
    seen: set[str] = set()
    for index, raw in enumerate(raw_items, start=1):
        if not isinstance(raw, dict):
            findings.append(f"playbook #{index} must be a mapping")
            continue
        raw_id = raw.get("id")
        playbook_id = raw_id.strip() if isinstance(raw_id, str) else ""
        if not playbook_id:
            findings.append(f"playbook #{index} is missing id")
            continue
        if not _PLAYBOOK_ID.fullmatch(playbook_id):
            findings.append(
                f"playbook {playbook_id}: id must match lowercase letters, digits, underscores"
            )
        if playbook_id in seen:
            findings.append(f"playbook {playbook_id}: duplicate id")
            continue
        seen.add(playbook_id)

        title = raw.get("title")
        group = raw.get("group")
        summary = raw.get("summary")
        if not isinstance(title, str) or not title.strip():
            findings.append(f"playbook {playbook_id}: missing title")
            title = ""
        if not isinstance(group, str) or not group.strip():
            findings.append(f"playbook {playbook_id}: missing group")
            group = ""
        if not isinstance(summary, str) or not summary.strip():
            findings.append(f"playbook {playbook_id}: missing summary")
            summary = ""
        triggers = _string_list(raw.get("triggers"))
        tags = _string_list(raw.get("tags"))
        if not triggers:
            findings.append(f"playbook {playbook_id}: needs at least one trigger")
        if not tags:
            findings.append(f"playbook {playbook_id}: needs at least one tag")

        raw_steps = raw.get("steps")
        steps: list[dict[str, str]] = []
        if not isinstance(raw_steps, list) or not (
            MIN_PLAYBOOK_STEPS <= len(raw_steps) <= MAX_PLAYBOOK_STEPS
        ):
            findings.append(
                f"playbook {playbook_id}: steps must contain "
                f"{MIN_PLAYBOOK_STEPS}-{MAX_PLAYBOOK_STEPS} entries"
            )
        else:
            for step_index, raw_step in enumerate(raw_steps, start=1):
                if not isinstance(raw_step, dict):
                    findings.append(
                        f"playbook {playbook_id}: step {step_index} must be a mapping"
                    )
                    continue
                skill = raw_step.get("skill")
                action = raw_step.get("action")
                if not isinstance(skill, str) or not skill.strip():
                    findings.append(
                        f"playbook {playbook_id}: step {step_index} missing skill"
                    )
                    continue
                if not isinstance(action, str) or not action.strip():
                    findings.append(
                        f"playbook {playbook_id}: step {step_index} missing action"
                    )
                    continue
                steps.append({"skill": skill.strip(), "action": action.strip()})

        playbooks.append(
            Playbook(
                id=playbook_id,
                title=title.strip(),
                group=group.strip(),
                summary=summary.strip(),
                triggers=triggers,
                tags=tags,
                steps=tuple(steps),
            )
        )
    return tuple(playbooks), tuple(findings)


def _registry_groups_and_skills(root: Path | None) -> tuple[set[str], set[str]]:
    registry_dir = resolve_root(root) / "registry"
    groups_raw: object = None
    groups_path = registry_dir / "groups.yaml"
    if groups_path.is_file():
        groups_raw = yaml.safe_load(groups_path.read_text(encoding="utf-8"))
    groups: set[str] = set()
    if isinstance(groups_raw, dict):
        for key in ("groups", "categories"):
            items = groups_raw.get(key)
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict) and isinstance(item.get("id"), str):
                        groups.add(item["id"])
                    elif isinstance(item, str):
                        groups.add(item)
        if not groups:
            for key in groups_raw:
                if isinstance(key, str):
                    groups.add(key)
    if not groups:
        groups = {
            path.name
            for path in (resolve_root(root) / "definitions").glob("*")
            if path.is_dir()
        }
    try:
        registry = load_registry(root)
    except (OSError, ValueError):
        skills: set[str] = set()
    else:
        skills = {
            entry.id for entry in registry.entries if entry.status == "implemented"
        }
    if not skills:
        skills = {
            f"{group_dir.name}.{path.stem}"
            for group_dir in (resolve_root(root) / "definitions").glob("*")
            if group_dir.is_dir()
            for path in group_dir.glob("*.yaml")
        }
    return groups, skills


def load_playbooks(root: Path | None = None) -> tuple[Playbook, ...]:
    """Load playbooks, raising a bounded error when the registry is invalid."""
    playbooks, findings = _collect_playbooks(root)
    if findings:
        raise ValueError("; ".join(findings))
    return playbooks


def _membership_counts(playbooks: tuple[Playbook, ...]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for playbook in playbooks:
        for skill in {step["skill"] for step in playbook.steps}:
            counts[skill] = counts.get(skill, 0) + 1
    return counts


def check_playbooks(root: Path | None = None) -> list[str]:
    """Return findings for invalid playbook metadata or unknown skill ids."""
    playbooks, findings = _collect_playbooks(root)
    issues = list(findings)
    groups, skills = _registry_groups_and_skills(root)
    for playbook in playbooks:
        if groups and playbook.group not in groups:
            issues.append(f"playbook {playbook.id}: unknown group {playbook.group!r}")
        for index, step in enumerate(playbook.steps, start=1):
            skill = step["skill"]
            if skills and skill not in skills:
                issues.append(
                    f"playbook {playbook.id}: step {index} unknown skill {skill!r}"
                )
    if skills:
        used = {step["skill"] for playbook in playbooks for step in playbook.steps}
        missing = sorted(skills - used)
        if missing:
            issues.append("uncovered implemented skills: " + ", ".join(missing))
        memberships = _membership_counts(playbooks)
        shallow = sorted(
            skill
            for skill in skills
            if 0 < memberships.get(skill, 0) < MIN_PLAYBOOK_MEMBERSHIPS
        )
        if shallow:
            issues.append(
                f"skills with fewer than {MIN_PLAYBOOK_MEMBERSHIPS} "
                "playbook memberships: " + ", ".join(shallow)
            )
    return sorted(set(issues))


def playbook_coverage(root: Path | None = None) -> PlaybookCoverage:
    """Return how many implemented skills appear in at least one playbook."""
    playbooks = load_playbooks(root)
    _, skills = _registry_groups_and_skills(root)
    used = {step["skill"] for playbook in playbooks for step in playbook.steps}
    covered = len(used & skills)
    missing = sorted(skills - used)
    memberships = _membership_counts(playbooks)
    below_minimum = sorted(
        skill
        for skill in skills
        if memberships.get(skill, 0) < MIN_PLAYBOOK_MEMBERSHIPS
    )
    cross_group_playbooks = sum(
        1
        for playbook in playbooks
        if len({step["skill"].split(".", 1)[0] for step in playbook.steps}) > 1
    )
    by_group: dict[str, GroupCoverage] = {}
    for group in sorted({skill.split(".", 1)[0] for skill in skills}):
        group_skills = sorted(
            skill for skill in skills if skill.split(".", 1)[0] == group
        )
        group_missing = [skill for skill in group_skills if skill not in used]
        by_group[group] = {
            "total": len(group_skills),
            "covered": len(group_skills) - len(group_missing),
            "missing": group_missing,
        }
    return {
        "total": len(skills),
        "covered": covered,
        "missing": missing,
        "min_memberships": min(
            (memberships.get(skill, 0) for skill in skills), default=0
        ),
        "below_minimum": below_minimum,
        "cross_group_playbooks": cross_group_playbooks,
        "by_group": by_group,
    }


def playbook_summary(root: Path | None = None) -> dict[str, object]:
    playbooks = load_playbooks(root)
    groups = sorted({playbook.group for playbook in playbooks})
    _, skills = _registry_groups_and_skills(root)
    used = {step["skill"] for playbook in playbooks for step in playbook.steps}
    return {
        "count": len(playbooks),
        "groups": len(groups),
        "steps": sum(len(playbook.steps) for playbook in playbooks),
        "skills": len(used & skills),
        "skills_total": len(skills),
    }


def playbook_by_id(playbook_id: str, root: Path | None = None) -> Playbook:
    for playbook in load_playbooks(root):
        if playbook.id == playbook_id:
            return playbook
    raise ValueError(f"unknown playbook id: {playbook_id}")


def playbooks_for_skill(
    skill_id: str, root: Path | None = None
) -> list[tuple[Playbook, tuple[int, ...]]]:
    """Return playbooks that include ``skill_id`` with 1-based step numbers."""
    rows: list[tuple[Playbook, tuple[int, ...]]] = []
    for playbook in load_playbooks(root):
        positions = tuple(
            index
            for index, step in enumerate(playbook.steps, start=1)
            if step["skill"] == skill_id
        )
        if positions:
            rows.append((playbook, positions))
    return rows


def playbooks_for_skill_map(
    root: Path | None = None,
) -> dict[str, tuple[tuple[str, str], ...]]:
    """Map each skill id to its playbook ``(id, title)`` memberships."""
    mapping: dict[str, list[tuple[str, str]]] = {}
    if not playbooks_path(root).is_file():
        return {}
    for playbook in load_playbooks(root):
        membership = (playbook.id, playbook.title)
        for step in playbook.steps:
            rows = mapping.setdefault(step["skill"], [])
            if membership not in rows:
                rows.append(membership)
    return {skill_id: tuple(rows) for skill_id, rows in mapping.items()}


def handoffs_for_skill_map(
    root: Path | None = None,
) -> dict[str, tuple[tuple[str, int], ...]]:
    """Map each skill id to its deterministic next-step handoffs.

    An edge is an adjacent pair of different skills within one playbook. Each
    playbook contributes at most one count per directed edge. Targets are
    ordered by descending playbook count, then by target skill id.
    """
    if not playbooks_path(root).is_file():
        return {}
    counts: dict[str, dict[str, int]] = {}
    for playbook in load_playbooks(root):
        seen: set[tuple[str, str]] = set()
        for current, following in zip(playbook.steps, playbook.steps[1:], strict=False):
            source = current["skill"]
            target = following["skill"]
            if source == target or (source, target) in seen:
                continue
            seen.add((source, target))
            targets = counts.setdefault(source, {})
            targets[target] = targets.get(target, 0) + 1
    return {
        source: tuple(sorted(targets.items(), key=lambda item: (-item[1], item[0])))
        for source, targets in counts.items()
    }


def _tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


def _score_playbook(playbook: Playbook, query: str, tokens: list[str]) -> int:
    fields: tuple[tuple[str, int], ...] = (
        (playbook.id.replace("_", " "), 7),
        (playbook.title, 6),
        (" ".join(playbook.triggers), 5),
        (playbook.summary, 3),
        (" ".join(playbook.tags), 2),
        (" ".join(step["skill"] for step in playbook.steps), 2),
        (" ".join(step["action"] for step in playbook.steps), 1),
    )
    score = 0
    normalized_query = query.strip().lower()
    for field, weight in fields:
        field_tokens = set(_tokens(field))
        score += weight * sum(1 for token in tokens if token in field_tokens)
    if (
        normalized_query
        and normalized_query
        in " ".join(
            (playbook.title, playbook.summary, *playbook.triggers, *playbook.tags)
        ).lower()
    ):
        score += 8
    return score


def match_playbooks(
    query: str,
    root: Path | None = None,
    *,
    group: str | None = None,
    limit: int = DEFAULT_PLAYBOOK_LIMIT,
) -> list[tuple[Playbook, int]]:
    """Rank playbooks for a free-text query by deterministic token overlap."""
    if limit <= 0:
        return []
    tokens = _tokens(query)
    if not tokens:
        return []
    playbooks = load_playbooks(root)
    if group is not None:
        playbooks = tuple(playbook for playbook in playbooks if playbook.group == group)
    ranked = [
        (playbook, _score_playbook(playbook, query, tokens)) for playbook in playbooks
    ]
    ranked = [(playbook, score) for playbook, score in ranked if score > 0]
    ranked.sort(key=lambda item: (-item[1], item[0].id))
    return ranked[:limit]


def playbooks_for_query(
    root: Path | None = None,
    *,
    group: str | None = None,
    limit: int = DEFAULT_PLAYBOOK_LIMIT,
) -> list[tuple[Playbook, int]]:
    playbooks = load_playbooks(root)
    if group is not None:
        playbooks = tuple(playbook for playbook in playbooks if playbook.group == group)
    return [(playbook, 0) for playbook in playbooks][:limit]


def render_playbook_text(playbook: Playbook) -> str:
    lines = [
        f"{playbook.id} — {playbook.title}",
        f"  group: {playbook.group}",
        f"  summary: {playbook.summary}",
        "  steps:",
    ]
    for index, step in enumerate(playbook.steps, start=1):
        lines.append(f"    {index}. {step['skill']}")
        lines.append(f"       {step['action']}")
    return "\n".join(lines)
