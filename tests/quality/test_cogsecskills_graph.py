"""Tests for the deterministic skill handoff graph and generated graph doc."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from cogsecskills.quality.graph import (
    GENERATED_HEADER,
    GRAPH_JSON_PATH,
    GRAPH_MD_PATH,
    TOP_EDGE_LIMIT,
    build_graph,
    check_graph,
    graph_summary,
    render_graph_dot,
    render_graph_mermaid,
    render_graph_text,
    select_graph,
    write_graph,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _copy_graph_fixture(tmp_path: Path) -> Path:
    shutil.copytree(PROJECT_ROOT / "registry", tmp_path / "registry")
    return tmp_path


def _synthetic_payload() -> dict:
    summary = {
        "skills": 2,
        "groups": 1,
        "edges": 2,
        "cross_group_edges": 0,
        "internal_group_edges": 2,
        "group_edges": 1,
        "total_handoff_weight": 3,
        "skills_with_outgoing": 1,
        "skills_with_incoming": 1,
        "terminal_skills": 1,
        "root_skills": 1,
    }
    nodes = [
        {
            "id": "sat.alpha",
            "name": 'Alpha "quoted"',
            "group": "sat",
            "outgoing": 1,
            "incoming": 0,
            "outgoing_weight": 3,
            "incoming_weight": 0,
        },
        {
            "id": "sat.beta",
            "name": "Beta",
            "group": "sat",
            "outgoing": 0,
            "incoming": 1,
            "incoming_weight": 3,
            "outgoing_weight": 0,
        },
    ]
    edges = [
        {
            "source": "sat.alpha",
            "target": "sat.beta",
            "source_group": "sat",
            "target_group": "sat",
            "count": 2,
            "cross_group": False,
        },
        {
            "source": "sat.alpha",
            "target": "sat.beta",
            "source_group": "sat",
            "target_group": "sat",
            "count": 1,
            "cross_group": False,
        },
    ]
    group_edges = [
        {
            "source_group": "sat",
            "target_group": "sat",
            "edges": 2,
            "weight": 3,
            "cross_group": False,
        }
    ]
    return {
        "summary": summary,
        "groups": [{"id": "sat", "skills": 2}],
        "group_edges": group_edges,
        "nodes": nodes,
        "edges": edges,
        "top_edges": edges[:TOP_EDGE_LIMIT],
        "claim_boundary": "synthetic test graph",
    }


def test_graph_payload_on_repo_covers_every_skill():
    payload = build_graph(PROJECT_ROOT)
    summary = payload["summary"]

    assert summary == graph_summary(PROJECT_ROOT)
    assert summary["skills"] == 156
    assert summary["groups"] == 7
    assert summary["edges"] == 242
    assert summary["cross_group_edges"] == 50
    assert summary["internal_group_edges"] == 192
    assert summary["group_edges"] == len(payload["group_edges"]) == 32
    assert summary["total_handoff_weight"] == 265
    assert summary["skills_with_outgoing"] == 156
    assert summary["skills_with_incoming"] == 145
    assert summary["terminal_skills"] == 0
    assert summary["root_skills"] == 11

    assert len(payload["nodes"]) == 156
    assert len(payload["edges"]) == 242
    assert len(payload["top_edges"]) == TOP_EDGE_LIMIT
    assert payload["top_edges"] == payload["edges"][:TOP_EDGE_LIMIT]
    assert len({node["id"] for node in payload["nodes"]}) == 156
    assert sum(1 for edge in payload["edges"] if edge["cross_group"]) == 50
    assert sum(int(item["edges"]) for item in payload["group_edges"]) == 242
    assert sum(int(item["weight"]) for item in payload["group_edges"]) == 265
    assert {item["id"] for item in payload["groups"]} == {
        "cognitive_security",
        "critical_review",
        "counterintelligence",
        "information_environment",
        "osint_integrity",
        "research_methods",
        "sat",
    }


def test_select_graph_views_and_invalid_scopes():
    payload = build_graph(PROJECT_ROOT)
    overview = select_graph(payload)
    assert overview["view"] == "overview"
    assert overview["group"] is None and overview["skill"] is None
    assert overview["summary"] == payload["summary"]

    skill_view = select_graph(
        payload, skill="osint_integrity.claim_provenance_verification"
    )
    assert skill_view["view"] == "skill"
    assert (
        skill_view["summary"]["skill"]
        == "osint_integrity.claim_provenance_verification"
    )
    assert skill_view["summary"]["nodes"] == len(skill_view["nodes"])
    assert skill_view["summary"]["outgoing"] >= 1
    assert all(
        edge["source"] == skill_view["skill"] or edge["target"] == skill_view["skill"]
        for edge in skill_view["edges"]
    )

    group_view = select_graph(payload, group="sat")
    assert group_view["view"] == "group"
    assert group_view["summary"]["group"] == "sat"
    assert all(
        edge["source_group"] == "sat" or edge["target_group"] == "sat"
        for edge in group_view["group_edges"]
    )
    assert all(
        edge["source_group"] == "sat" or edge["target_group"] == "sat"
        for edge in group_view["edges"]
    )
    assert len(group_view["top_edges"]) <= TOP_EDGE_LIMIT

    with pytest.raises(ValueError, match="mutually exclusive"):
        select_graph(payload, group="sat", skill="sat.analysis_of_competing_hypotheses")
    with pytest.raises(ValueError, match="unknown skill id: missing.x"):
        select_graph(payload, skill="missing.x")
    with pytest.raises(ValueError, match="unknown group: missing"):
        select_graph(payload, group="missing")


def test_render_graph_text_mermaid_and_dot_for_all_views():
    payload = build_graph(PROJECT_ROOT)
    skill_view = select_graph(
        payload, skill="osint_integrity.claim_provenance_verification"
    )
    group_view = select_graph(payload, group="sat")
    overview = select_graph(payload)

    skill_text = render_graph_text(skill_view)
    assert (
        "Skill handoff graph: osint_integrity.claim_provenance_verification"
        in skill_text
    )
    assert "Outgoing handoffs:" in skill_text and "Incoming handoffs:" in skill_text
    assert "Boundary:" in skill_text

    group_text = render_graph_text(group_view)
    assert "Skill handoff graph for group: sat" in group_text
    assert "Group-level handoffs:" in group_text
    assert "Top skill handoffs:" in group_text

    overview_text = render_graph_text(overview)
    assert "Skill handoff graph: 156 skills across 7 groups" in overview_text
    assert "cross-group: 50" in overview_text
    assert "group edges: 32" in overview_text

    mermaid_skill = render_graph_mermaid(skill_view)
    assert mermaid_skill.startswith("flowchart LR")
    assert "-->" in mermaid_skill and "|1|" in mermaid_skill
    assert "osint_integrity.claim_provenance_verification" in mermaid_skill

    mermaid_group = render_graph_mermaid(group_view)
    assert "g0[" in mermaid_group and "-->|64|" in mermaid_group

    dot_skill = render_graph_dot(skill_view)
    assert dot_skill.startswith("digraph cogsecskills {")
    assert "->" in dot_skill and '[label="1"]' in dot_skill

    dot_group = render_graph_dot(group_view)
    assert '[label="64"]' in dot_group


def test_graph_renderers_cover_empty_and_escaping_branches():
    synthetic = _synthetic_payload()
    empty = {
        **synthetic,
        "summary": {
            **synthetic["summary"],
            "edges": 0,
            "group_edges": 0,
            "total_handoff_weight": 0,
            "skills_with_outgoing": 0,
            "skills_with_incoming": 0,
            "terminal_skills": 2,
            "root_skills": 2,
        },
        "group_edges": [],
        "edges": [],
        "top_edges": [],
        "nodes": [
            {
                "id": "sat.only",
                "name": 'Only "Skill"',
                "group": "sat",
                "outgoing": 0,
                "incoming": 0,
                "outgoing_weight": 0,
                "incoming_weight": 0,
            }
        ],
    }
    skill_empty = select_graph(empty, skill="sat.only")
    text = render_graph_text(skill_empty)
    assert text.count("(none)") == 2
    mermaid = render_graph_mermaid(skill_empty)
    assert "n0[" in mermaid and "-->" not in mermaid
    dot = render_graph_dot(skill_empty)
    assert '"sat.only"' in dot and "->" not in dot

    group_empty = select_graph(empty, group="sat")
    assert render_graph_text(group_empty).count("(none)") == 2
    assert "g0[" in render_graph_mermaid(group_empty)
    overview_empty = select_graph(empty)
    assert "edges: 0 directed" in render_graph_text(overview_empty)
    assert "digraph cogsecskills {" in render_graph_dot(overview_empty)

    multi = select_graph(synthetic, skill="sat.alpha")
    multi_text = render_graph_text(multi)
    assert "(2 playbooks)" in multi_text and "(1 playbook)" in multi_text
    assert "Alpha 'quoted'" in render_graph_mermaid(multi)
    assert 'Alpha \\"quoted\\"' in render_graph_dot(multi)
    group_multi = select_graph(synthetic, group="sat")
    assert "2 unique skill edges, weight 3" in render_graph_text(group_multi)
    assert "|3|" in render_graph_mermaid(group_multi)
    assert '[label="3"]' in render_graph_dot(group_multi)


def test_graph_write_check_and_cli_modes(tmp_path: Path, capsys):
    from cogsecskills import cli

    root = _copy_graph_fixture(tmp_path)
    result = write_graph(root)
    assert result["skills"] == 156
    assert result["edges"] == 242
    assert result["cross_group_edges"] == 50
    assert (root / GRAPH_MD_PATH).is_file()
    assert (root / GRAPH_JSON_PATH).is_file()
    assert check_graph(root) == []
    markdown = (root / GRAPH_MD_PATH).read_text(encoding="utf-8")
    assert markdown.startswith(GENERATED_HEADER)
    assert "# CogSecSkills Skill Handoff Graph" in markdown
    assert "```mermaid" in markdown
    assert "## Group edges" in markdown
    assert "## Top skill handoffs" in markdown
    assert "graph --write" in markdown

    assert cli.main(["--root", str(root), "graph", "--write"]) == 0
    assert "wrote skill handoff graph" in capsys.readouterr().out
    assert cli.main(["--root", str(root), "graph", "--check"]) == 0
    assert "skill handoff graph is current" in capsys.readouterr().out
    assert cli.main(["--root", str(root), "graph"]) == 0
    assert "Skill handoff graph: 156 skills across 7 groups" in capsys.readouterr().out
    assert cli.main(["--root", str(root), "graph", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["summary"]["edges"] == 242
    assert (
        cli.main(
            [
                "--root",
                str(root),
                "graph",
                "--group",
                "sat",
                "--format",
                "mermaid",
            ]
        )
        == 0
    )
    assert "flowchart LR" in capsys.readouterr().out
    assert (
        cli.main(
            [
                "--root",
                str(root),
                "graph",
                "--skill",
                "sat.analysis_of_competing_hypotheses",
                "--format",
                "dot",
            ]
        )
        == 0
    )
    assert "digraph cogsecskills" in capsys.readouterr().out

    assert cli.main(["--root", str(root), "graph", "--skill", "missing.skill"]) == 1
    assert "unknown skill id: missing.skill" in capsys.readouterr().err
    assert cli.main(["--root", str(root), "graph", "--group", "missing"]) == 1
    assert "unknown group: missing" in capsys.readouterr().err

    (root / GRAPH_MD_PATH).write_text(markdown + "\nmanual drift", encoding="utf-8")
    findings = check_graph(root)
    assert any("stale generated skill graph file" in finding for finding in findings)
    assert cli.main(["--root", str(root), "graph", "--check"]) == 1
    assert "GRAPH  stale generated skill graph file" in capsys.readouterr().out
    (root / GRAPH_JSON_PATH).unlink()
    findings = check_graph(root)
    assert any("missing generated skill graph file" in finding for finding in findings)
