"""Tests for generated quality dashboard outputs."""

from __future__ import annotations

import json
import shutil
from copy import deepcopy
from pathlib import Path

import yaml

from cogsecskills.artifacts.dashboard import (
    _dashboard_payload,
    _payload_findings,
    check_dashboard,
    write_dashboard,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def source_count(relative: str, key: str) -> int:
    return len(yaml.safe_load((PROJECT_ROOT / relative).read_text())[key])


SKILL_COUNT = source_count("registry/skills.yaml", "skills")
GROUP_COUNT = source_count("registry/groups.yaml", "groups")
SCENARIO_COUNT = source_count("scenarios/defensive_readiness.yaml", "scenarios")
PLAYBOOK_DOC = yaml.safe_load(
    (PROJECT_ROOT / "registry" / "playbooks.yaml").read_text()
)
PLAYBOOK_COUNT = len(PLAYBOOK_DOC["playbooks"])
PLAYBOOK_STEP_COUNT = sum(
    len(playbook["steps"]) for playbook in PLAYBOOK_DOC["playbooks"]
)


def _copy_dashboard_fixture(tmp_path: Path) -> Path:
    for dirname in ("registry", "skills", "scenarios", "examples", "evals"):
        shutil.copytree(PROJECT_ROOT / dirname, tmp_path / dirname)
    shutil.copy2(PROJECT_ROOT / "TODO.md", tmp_path / "TODO.md")
    return tmp_path


def test_dashboard_write_and_check_on_repo_shaped_fixture(tmp_path):
    root = _copy_dashboard_fixture(tmp_path)

    result = write_dashboard(root)

    assert result["skills"] == SKILL_COUNT
    assert result["scenarios"] == SCENARIO_COUNT
    assert result["examples"] == SKILL_COUNT
    assert check_dashboard(root) == []

    markdown = (root / "docs" / "quality-dashboard.md").read_text(encoding="utf-8")
    html = (root / "docs" / "quality-dashboard.html").read_text(encoding="utf-8")
    payload = json.loads(
        (root / "output" / "data" / "quality_dashboard.json").read_text(
            encoding="utf-8"
        )
    )
    assert "# CogSecSkills Quality Dashboard" in markdown
    assert "<title>CogSecSkills Quality Dashboard</title>" in html
    assert "data-skill-id=" in html
    assert "not field validation or live runtime certification" in html
    assert "Evidence Ladder" in html
    assert "Quality capsule" in html
    assert "Answer kinds" in html
    assert "Source" in html
    assert "not field validation" in markdown
    assert payload["summary"]["skills"] == SKILL_COUNT
    assert payload["summary"]["groups"] == GROUP_COUNT
    assert payload["summary"]["expected_answers"] == SCENARIO_COUNT
    assert payload["summary"]["worked_examples"] == SKILL_COUNT
    assert payload["summary"]["offline_evaluations"] == SCENARIO_COUNT
    assert payload["summary"]["playbooks"] == PLAYBOOK_COUNT
    assert payload["summary"]["playbook_steps"] == PLAYBOOK_STEP_COUNT
    assert payload["summary"]["skills_with_playbooks"] == SKILL_COUNT
    assert payload["summary"]["handoff_edges"] > 0
    assert payload["summary"]["skills_with_handoff_targets"] > 0
    assert payload["summary"]["cross_group_handoffs"] > 0
    assert len(payload["skills"]) == SKILL_COUNT
    assert len(payload["worked_examples"]) == SKILL_COUNT
    assert len(payload["offline_evaluations"]) == SCENARIO_COUNT
    assert len({row["group"] for row in payload["skills"]}) == GROUP_COUNT
    assert all("claim_boundary_status" in row for row in payload["skills"])
    assert all("worked_example_id" in row for row in payload["skills"])
    assert all("expected_answer_kinds" in row for row in payload["skills"])
    assert all("evaluation_scenario_ids" in row for row in payload["skills"])
    assert all("playbook_ids" in row for row in payload["skills"])
    assert all("handoff_targets" in row for row in payload["skills"])
    assert all("quality_capsule" in row for row in payload["skills"])
    assert all("source_path" in row for row in payload["skills"])
    assert "Boundary" in html
    assert "Evidence" in html
    assert "Confidence" in html
    assert "Safe pattern" in html


def test_dashboard_json_and_markdown_cover_all_scenarios(tmp_path):
    root = _copy_dashboard_fixture(tmp_path)
    write_dashboard(root)

    markdown = (root / "docs" / "quality-dashboard.md").read_text(encoding="utf-8")
    html = (root / "docs" / "quality-dashboard.html").read_text(encoding="utf-8")
    payload = json.loads(
        (root / "output" / "data" / "quality_dashboard.json").read_text(
            encoding="utf-8"
        )
    )
    scenario_ids = {scenario["id"] for scenario in payload["scenarios"]}
    assert len(scenario_ids) == SCENARIO_COUNT
    for scenario_id in scenario_ids:
        assert f"`{scenario_id}`" in markdown
        assert scenario_id in html
    assert "Evidence Ladder" in markdown
    assert "Evidence Ladder" in html
    assert "Worked example" in markdown
    assert "Skill worked examples" in html
    assert "Offline output review" in markdown
    assert "Offline output review" in html
    assert "Operational playbooks" in markdown
    assert "Operational playbooks" in html
    assert "Top Handoffs" in markdown
    assert "Top Handoffs" in html
    assert "local deterministic fixture only" in html
    assert html.count("data-skill-id=") == SKILL_COUNT


def test_dashboard_check_detects_missing_and_stale_outputs(tmp_path):
    root = _copy_dashboard_fixture(tmp_path)
    write_dashboard(root)

    md_path = root / "docs" / "quality-dashboard.md"
    md_path.write_text(md_path.read_text(encoding="utf-8") + "\nmanual drift\n")
    findings = check_dashboard(root)
    assert any("stale generated dashboard file" in finding for finding in findings)

    data_path = root / "output" / "data" / "quality_dashboard.json"
    data_path.unlink()
    findings = check_dashboard(root)
    assert any("missing generated dashboard file" in finding for finding in findings)

    write_dashboard(root)
    html_path = root / "docs" / "quality-dashboard.html"
    html_path.write_text(
        html_path.read_text(encoding="utf-8").replace("Claim Boundary", "Drift"),
        encoding="utf-8",
    )
    findings = check_dashboard(root)
    assert any("stale generated dashboard file" in finding for finding in findings)


def test_dashboard_payload_findings_report_each_quality_gate(tmp_path):
    root = _copy_dashboard_fixture(tmp_path)
    payload = _dashboard_payload(root)

    assert payload["summary"]["skills_with_scenarios"] == payload["summary"]["skills"]
    assert all(row["scenario_ids"] for row in payload["skills"])
    assert _payload_findings(payload) == []

    # Total counts can stay unchanged even when a whole skill loses its case.
    misplaced = deepcopy(payload)
    only = next(row for row in misplaced["skills"] if len(row["scenario_ids"]) == 1)
    scenario = next(
        s for s in misplaced["scenarios"] if s["expected_skill"] == only["id"]
    )
    scenario["expected_skill"] = next(
        row["id"] for row in misplaced["skills"] if row["id"] != only["id"]
    )
    defects = _payload_findings(misplaced)
    assert "scenario coverage does not match the skill catalogue" in defects
    assert "scenario coverage count does not match distinct target skills" in defects
    assert "offline evaluations do not match scenario IDs and target skills" in defects

    swapped = deepcopy(payload)
    swapped["offline_evaluations"][0]["selected_skill"] = "sat.missing"
    assert (
        "offline evaluations do not match scenario IDs and target skills"
        in _payload_findings(swapped)
    )

    broken = deepcopy(payload)
    broken["summary"]["skills"] = 99
    broken["summary"]["groups"] = 6
    broken["summary"]["scenarios"] = 27
    broken["summary"]["worked_examples"] = 99
    broken["summary"]["offline_evaluations"] = 1
    broken["summary"]["expected_answers"] = 1
    broken["summary"]["scenario_summary_consistent"] = False
    broken["verified_state"] = []
    broken["scenarios"] = broken["scenarios"][:-1]
    covered_index = next(
        index for index, row in enumerate(broken["skills"]) if row["scenario_ids"]
    )
    broken["skills"][0]["quality_capsule_present"] = False
    broken["skills"][1]["worked_example_id"] = ""
    broken["summary"]["skills_with_playbooks"] = 1
    broken["skills"][2]["playbook_ids"] = []
    broken["skills"][covered_index]["evaluation_scenario_ids"] = []
    broken["skills"][3]["selected_skill_consistent"] = False
    broken["skills"][4]["claim_boundary_status"] = "unbounded"

    findings = "\n".join(_payload_findings(broken))

    for expected in (
        f"expected {SKILL_COUNT} skills",
        f"expected {GROUP_COUNT} groups",
        "expected at least one scenario fixture per skill",
        f"expected {SKILL_COUNT} worked examples",
        "offline evaluation fixtures do not match",
        "not every scenario has an expected answer",
        "one or more skills are missing a quality capsule",
        "one or more skills are missing a worked example",
        "playbook coverage does not match the skill catalogue",
        "one or more skills are missing playbook coverage",
        "one or more scenario-covered skills lack eval fixtures",
        "one or more scenario selected-skill checks are inconsistent",
        "scenario summary does not match dashboard scenario rows",
        "one or more skills are missing a local claim boundary",
        "verified-state lines are missing",
    ):
        assert expected in findings

    duplicated = deepcopy(payload)
    duplicated["scenarios"][1]["id"] = duplicated["scenarios"][0]["id"]
    assert "scenario ids are missing or duplicated" in "\n".join(
        _payload_findings(duplicated)
    )

    group_mismatch = deepcopy(payload)
    for row in group_mismatch["skills"]:
        if row["group"] == "sat":
            row["group"] = "cognitive_security"
    assert f"skill rows do not cover all {GROUP_COUNT} groups" in "\n".join(
        _payload_findings(group_mismatch)
    )


def test_cli_dashboard_write_and_check(tmp_path, capsys):
    from cogsecskills.cli import main

    root = _copy_dashboard_fixture(tmp_path)
    assert main(["--root", str(root), "dashboard", "--write"]) == 0
    assert "wrote quality dashboard" in capsys.readouterr().out
    assert main(["--root", str(root), "dashboard", "--check"]) == 0
    assert "quality dashboard is current" in capsys.readouterr().out
