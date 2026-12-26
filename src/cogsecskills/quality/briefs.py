"""Assemble deterministic operational briefs from routes, playbooks, and handoffs.

A brief is a local navigation product: it composes existing deterministic
surfaces (free-text routing, playbook ranking, and next-step handoff edges) for
one request. It does not invoke a harness or claim field effectiveness.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from cogsecskills.core.locate import resolve_root
from cogsecskills.core.registry import load_registry
from cogsecskills.quality.insights import route_query
from cogsecskills.quality.playbooks import handoffs_for_skill_map, match_playbooks

DEFAULT_BRIEF_LIMIT = 3
DEFAULT_BRIEF_PLAYBOOK_LIMIT = 2


def _relative_skill_path(root: Path, skill_id: str) -> str:
    group, separator, slug = skill_id.partition(".")
    if not separator or not group or not slug:
        return f"skills/{skill_id}/SKILL.md"
    return str(Path("skills") / group / slug / "SKILL.md")


def build_brief(
    query: str,
    root: Path | None = None,
    *,
    limit: int = DEFAULT_BRIEF_LIMIT,
    playbook_limit: int = DEFAULT_BRIEF_PLAYBOOK_LIMIT,
    group: str | None = None,
) -> dict[str, Any]:
    """Return one deterministic route+playbook+handoff brief for ``query``."""
    base = resolve_root(root)
    matches = route_query(
        query,
        root=base,
        limit=limit,
        group=group,
    )
    registry = load_registry(base)
    names = {entry.id: entry.name for entry in registry.entries}
    handoff_map = handoffs_for_skill_map(base)

    seeds: list[dict[str, Any]] = []
    handoffs: list[dict[str, Any]] = []
    for spec, score in matches:
        seeds.append(
            {
                "skill_id": spec.id,
                "name": spec.name,
                "group": spec.group,
                "score": score,
                "path": _relative_skill_path(base, spec.id),
                "summary": spec.summary,
            }
        )
        for target, count in handoff_map.get(spec.id, ()):
            handoffs.append(
                {
                    "source_id": spec.id,
                    "source_name": spec.name,
                    "target_id": target,
                    "target_name": names.get(target, target),
                    "count": count,
                }
            )
    playbook_rows = match_playbooks(
        query,
        root=base,
        group=group,
        limit=playbook_limit,
    )
    playbooks: list[dict[str, Any]] = []
    for playbook, score in playbook_rows:
        payload = playbook.to_dict(include_steps=True)
        payload["score"] = score
        payload["steps"] = [
            {**step, "skill_name": names.get(step["skill"], step["skill"])}
            for step in playbook.steps
        ]
        playbooks.append(payload)

    return {
        "query": query,
        "group": group,
        "seeds": seeds,
        "playbooks": playbooks,
        "handoffs": handoffs,
        "counts": {
            "seeds": len(seeds),
            "playbooks": len(playbooks),
            "handoffs": len(handoffs),
        },
    }


def render_brief_text(brief: dict[str, Any]) -> str:
    """Render an operational brief in readable text."""
    lines = [f"Operational brief: {brief['query']!r}"]
    if brief.get("group"):
        lines.append(f"group: {brief['group']}")
    lines.append("")

    seeds = brief.get("seeds", [])
    lines.append("Route candidates:")
    if not seeds:
        lines.append("  (none)")
    for index, seed in enumerate(seeds, start=1):
        lines.append(
            f"  {index}. {seed['skill_id']} — {seed['name']} (score {seed['score']})"
        )
        lines.append(f"     path: {seed['path']}")
        lines.append(f"     {seed['summary']}")

    lines.append("")
    lines.append("Operational playbooks:")
    playbooks = brief.get("playbooks", [])
    if not playbooks:
        lines.append("  (none)")
    for index, playbook in enumerate(playbooks, start=1):
        lines.append(
            f"  {index}. {playbook['id']} — {playbook['title']} "
            f"(score {playbook['score']})"
        )
        lines.append(f"     group: {playbook['group']}")
        lines.append(f"     {playbook['summary']}")
        for step_index, step in enumerate(playbook.get("steps", []), start=1):
            lines.append(f"       {step_index}. {step['skill']} — {step['skill_name']}")
            lines.append(f"          {step['action']}")

    lines.append("")
    lines.append("Next-step handoffs:")
    handoffs = brief.get("handoffs", [])
    if not handoffs:
        lines.append("  (none)")
    for item in handoffs:
        playbooks_word = "playbook" if item["count"] == 1 else "playbooks"
        lines.append(
            f"  - {item['source_id']} → {item['target_id']} "
            f"({item['count']} {playbooks_word})"
        )

    lines.append("")
    lines.append(
        "Boundary: deterministic local navigation only; verify evidence and "
        "apply the named skills' defensive contracts before acting."
    )
    return "\n".join(lines)
