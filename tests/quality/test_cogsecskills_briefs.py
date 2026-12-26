"""Tests for composed operational briefs."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from cogsecskills.authoring.author import render_definition
from cogsecskills.quality.briefs import build_brief, render_brief_text


def _seed(root: Path) -> None:
    registry = root / "registry"
    registry.mkdir(parents=True, exist_ok=True)
    (registry / "skills.yaml").write_text(
        "skills:\n"
        "  - {id: sat.ach, name: Analysis of Competing Hypotheses, group: sat, "
        "status: implemented, ageint_topic: structured-analytic-techniques, "
        "summary: Score evidence by diagnosticity across competing hypotheses.}\n"
        "  - {id: osint_integrity.verify, name: Claim Verification, group: osint_integrity, "
        "status: implemented, ageint_topic: osint-integrity, "
        "summary: Verify a claim by tracing it to a primary source.}\n"
        "  - {id: sat.indicators, name: Indicators Generation, group: sat, "
        "status: implemented, ageint_topic: structured-analytic-techniques, "
        "summary: Derive observable indicators that can disconfirm a hypothesis.}\n",
        encoding="utf-8",
    )
    (registry / "groups.yaml").write_text(
        "groups:\n  - {id: sat, title: SAT}\n  - {id: osint_integrity, title: OSINT}\n",
        encoding="utf-8",
    )
    (registry / "playbooks.yaml").write_text(
        yaml.safe_dump(
            {
                "playbooks": [
                    {
                        "id": "analysis_flow",
                        "title": "Competing Hypotheses Review",
                        "group": "sat",
                        "summary": "Trace a claim, compare hypotheses, and state indicators.",
                        "triggers": ["competing hypotheses", "rule out explanations"],
                        "tags": ["analysis", "hypotheses"],
                        "steps": [
                            {"skill": "sat.ach", "action": "Score hypotheses."},
                            {
                                "skill": "osint_integrity.verify",
                                "action": "Verify evidence.",
                            },
                            {"skill": "sat.indicators", "action": "State indicators."},
                        ],
                    }
                ]
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )


def _definition(skill_id: str) -> dict:
    return {
        "id": skill_id,
        "description": "A real description.",
        "tags": ["diagnosticity", "evidence"],
        "triggers": ["competing hypotheses", "rule out explanations"],
        "tools": [
            {"verb": "read", "purpose": "ingest"},
            {"verb": "reason", "purpose": "apply"},
            {"verb": "write", "purpose": "emit"},
        ],
        "workflow_steps": [
            {"verbs": ["reason"], "title": f"Step {i}", "text": "do it"}
            for i in range(3)
        ],
        "anti_criteria": ["do not cheat", "do not skip evidence"],
    }


def _library(root: Path) -> None:
    _seed(root)
    for skill_id in ("sat.ach", "osint_integrity.verify", "sat.indicators"):
        render_definition(_definition(skill_id), root=root)


def test_build_brief_combines_routes_playbooks_and_handoffs(tmp_path):
    _library(tmp_path)

    brief = build_brief("rule out competing hypotheses", root=tmp_path)

    assert brief["query"] == "rule out competing hypotheses"
    assert brief["seeds"][0]["skill_id"] == "sat.ach"
    assert brief["seeds"][0]["score"] > 0
    assert brief["playbooks"][0]["id"] == "analysis_flow"
    assert brief["playbooks"][0]["steps"][0]["skill_name"] == (
        "Analysis of Competing Hypotheses"
    )
    assert {
        (row["source_id"], row["target_id"], row["count"]) for row in brief["handoffs"]
    } >= {
        ("sat.ach", "osint_integrity.verify", 1),
        ("osint_integrity.verify", "sat.indicators", 1),
    }
    assert brief["counts"] == {
        "seeds": len(brief["seeds"]),
        "playbooks": len(brief["playbooks"]),
        "handoffs": len(brief["handoffs"]),
    }


def test_render_brief_text_includes_sections_and_boundary(tmp_path):
    _library(tmp_path)
    brief = build_brief("rule out competing hypotheses", root=tmp_path)

    text = render_brief_text(brief)

    assert "Operational brief: 'rule out competing hypotheses'" in text
    assert "Route candidates:" in text
    assert "Operational playbooks:" in text
    assert "Next-step handoffs:" in text
    assert "sat.ach → osint_integrity.verify" in text
    assert "deterministic local navigation only" in text


def test_cli_brief_text_json_and_no_match(tmp_path, capsys):
    from cogsecskills import cli

    _library(tmp_path)

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "brief",
                "rule out competing hypotheses",
            ]
        )
        == 0
    )
    out = capsys.readouterr().out
    assert "Operational brief:" in out
    assert "analysis_flow" in out

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "brief",
                "rule out competing hypotheses",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["seeds"][0]["skill_id"] == "sat.ach"
    assert payload["playbooks"][0]["id"] == "analysis_flow"
    assert payload["counts"]["handoffs"] >= 1

    assert cli.main(["--root", str(tmp_path), "brief", "zzzz no match"]) == 1
    out = capsys.readouterr().out
    assert "(none)" in out

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "brief",
                "zzzz no match",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["seeds"] == []
    assert payload["playbooks"] == []


def test_brief_helpers_cover_group_and_invalid_skill_id(tmp_path):
    from cogsecskills.quality.briefs import _relative_skill_path

    assert _relative_skill_path(tmp_path, "sat.ach") == "skills/sat/ach/SKILL.md"
    assert _relative_skill_path(tmp_path, "broken") == "skills/broken/SKILL.md"
    text = render_brief_text(
        {
            "query": "demo",
            "group": "sat",
            "seeds": [],
            "playbooks": [],
            "handoffs": [],
            "counts": {"seeds": 0, "playbooks": 0, "handoffs": 0},
        }
    )
    assert "group: sat" in text
