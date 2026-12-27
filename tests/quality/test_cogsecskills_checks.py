"""Tests for the composite repo-wide check command."""

from __future__ import annotations

import json
from types import SimpleNamespace

from cogsecskills.quality import checks
from cogsecskills.quality.checks import (
    ChecksReport,
    GateResult,
    catalogue_findings,
    run_library_checks,
)
from cogsecskills.quality.insights import render_catalogue_markdown


class _ValidationResult:
    def __init__(self, ok: bool, issues: tuple[object, ...] = ()) -> None:
        self.ok = ok
        self.issues = list(issues)
        self.errors = [item for item in self.issues if item.severity == "error"]
        self.warnings = [item for item in self.issues if item.severity != "error"]


def _patch_healthy(monkeypatch) -> None:
    monkeypatch.setattr(
        checks,
        "validate_library",
        lambda root, harnesses: _ValidationResult(True),
    )
    monkeypatch.setattr(checks, "doctor", lambda root, config: [])
    monkeypatch.setattr(checks, "check_definitions", lambda root, harnesses: [])
    monkeypatch.setattr(checks, "check_playbooks", lambda root: [])
    monkeypatch.setattr(
        checks,
        "playbook_summary",
        lambda root: {
            "count": 40,
            "groups": 7,
            "steps": 175,
            "skills": 156,
            "skills_total": 156,
        },
    )
    monkeypatch.setattr(checks, "check_scenarios", lambda root: [])
    monkeypatch.setattr(
        checks,
        "scenario_summary",
        lambda root: {
            "count": 157,
            "by_group": {"sat": 42},
            "expected_answers": 157,
        },
    )
    monkeypatch.setattr(checks, "check_examples", lambda root: [])
    monkeypatch.setattr(checks, "check_evals", lambda root: [])
    monkeypatch.setattr(checks, "check_dashboard", lambda root: [])
    monkeypatch.setattr(checks, "check_scorecard", lambda root: [])
    monkeypatch.setattr(
        checks,
        "scorecard_summary",
        lambda root: {
            "skills": 156,
            "score_max": 10,
            "average_score": 8.5,
            "bands": {"deep": 32, "solid": 113, "core": 11, "thin": 0},
        },
    )
    monkeypatch.setattr(checks, "check_graph", lambda root: [])
    monkeypatch.setattr(
        checks,
        "graph_summary",
        lambda root: {
            "skills": 156,
            "edges": 242,
            "cross_group_edges": 50,
            "group_edges": 32,
        },
    )
    monkeypatch.setattr(checks, "check_release_metadata", lambda root: [])
    monkeypatch.setattr(checks, "check_assets", lambda root: [])
    monkeypatch.setattr(checks, "catalogue_findings", lambda root: [])


def test_run_library_checks_all_pass(tmp_path, monkeypatch):
    _patch_healthy(monkeypatch)
    report = run_library_checks(tmp_path)
    assert report.ok
    assert report.failed == ()
    assert report.passed_count == 13
    payload = report.to_dict()
    assert payload["ok"] is True
    assert payload["passed"] == 13
    assert payload["failed"] == 0
    gates = payload["gates"]
    assert isinstance(gates, list)
    names = [gate["name"] for gate in gates]
    assert names == [
        "validate",
        "doctor",
        "definitions",
        "playbooks",
        "scenarios",
        "examples",
        "evals",
        "dashboard",
        "scorecard",
        "graph",
        "release-metadata",
        "catalogue",
        "manuscript-assets",
    ]
    playbooks = gates[names.index("playbooks")]
    assert "156/156 skills covered" in playbooks["detail"]
    scenarios = gates[names.index("scenarios")]
    assert "157 scenarios" in scenarios["detail"]
    scorecard = gates[names.index("scorecard")]
    assert "156 skills scored" in scorecard["detail"]
    graph = gates[names.index("graph")]
    assert "242 handoff edges" in graph["detail"]
    assert "50 cross-group" in graph["detail"]


def test_run_library_checks_aggregates_failures_and_exceptions(tmp_path, monkeypatch):
    _patch_healthy(monkeypatch)
    issue = SimpleNamespace(severity="error", skill_id="sat.x", message="broken")
    monkeypatch.setattr(
        checks,
        "validate_library",
        lambda root, harnesses: _ValidationResult(False, (issue,)),
    )
    monkeypatch.setattr(
        checks,
        "doctor",
        lambda root, config: [
            {"level": "error", "skill_id": "sat.x", "message": "thin"}
        ],
    )
    monkeypatch.setattr(checks, "check_definitions", lambda root, harnesses: ["drift"])
    monkeypatch.setattr(checks, "check_playbooks", lambda root: ["bad playbook"])
    monkeypatch.setattr(checks, "check_scenarios", lambda root: ["bad scenario"])
    monkeypatch.setattr(
        checks,
        "scenario_summary",
        lambda root: (_ for _ in ()).throw(AssertionError("summary must not run")),
    )
    monkeypatch.setattr(
        checks,
        "check_examples",
        lambda root: (_ for _ in ()).throw(RuntimeError("kaboom")),
    )
    monkeypatch.setattr(checks, "check_evals", lambda root: ["bad eval"])
    monkeypatch.setattr(checks, "check_dashboard", lambda root: ["bad dashboard"])
    monkeypatch.setattr(checks, "check_scorecard", lambda root: ["bad scorecard"])
    monkeypatch.setattr(checks, "check_graph", lambda root: ["bad graph"])
    monkeypatch.setattr(checks, "check_release_metadata", lambda root: ["bad release"])
    monkeypatch.setattr(checks, "check_assets", lambda root: ["bad assets"])
    monkeypatch.setattr(checks, "catalogue_findings", lambda root: ["stale catalogue"])
    report = run_library_checks(tmp_path)
    assert not report.ok
    assert report.passed_count == 0
    failed = {gate.name: gate for gate in report.failed}
    assert list(failed) == [
        "validate",
        "doctor",
        "definitions",
        "playbooks",
        "scenarios",
        "examples",
        "evals",
        "dashboard",
        "scorecard",
        "graph",
        "release-metadata",
        "catalogue",
        "manuscript-assets",
    ]
    assert "error: sat.x: broken" in failed["validate"].findings[0]
    assert "error: sat.x: thin" in failed["doctor"].findings[0]
    assert failed["definitions"].detail == "1 finding(s)"
    assert failed["playbooks"].detail == "1 finding(s)"
    assert "examples gate failed: kaboom" in failed["examples"].detail
    assert failed["graph"].detail == "1 finding(s)"
    assert failed["graph"].findings == ("bad graph",)
    payload = report.to_dict()
    assert payload["failed"] == 13
    assert payload["passed"] == 0


def test_catalogue_findings_missing_current_and_stale(tmp_path):
    (tmp_path / "registry").mkdir()
    (tmp_path / "registry" / "skills.yaml").write_text(
        "skills:\n"
        "  - {id: sat.ach, name: Analysis of Competing Hypotheses, group: sat, "
        "status: implemented, summary: Score hypotheses.}\n",
        encoding="utf-8",
    )
    (tmp_path / "registry" / "groups.yaml").write_text(
        "groups:\n  - {id: sat, title: SAT}\n", encoding="utf-8"
    )
    assert any("missing" in item for item in catalogue_findings(tmp_path))
    (tmp_path / "docs").mkdir()
    doc = tmp_path / "docs" / "catalogue.md"
    doc.write_text(render_catalogue_markdown(tmp_path) + "\n", encoding="utf-8")
    assert catalogue_findings(tmp_path) == []
    doc.write_text("stale\n", encoding="utf-8")
    assert any("stale" in item for item in catalogue_findings(tmp_path))


def test_cli_check_text_failure_truncates_findings(tmp_path, capsys, monkeypatch):
    from cogsecskills import cli

    failing = GateResult(
        "examples",
        False,
        "21 finding(s)",
        tuple(f"finding {index}" for index in range(21)),
    )
    second = GateResult("doctor", False, "1 finding(s)", ("only one",))
    report = ChecksReport(
        gates=(
            GateResult("validate", True, "0 error(s), 0 warning(s)"),
            failing,
            second,
        )
    )
    monkeypatch.setattr(cli, "run_library_checks", lambda root: report)
    assert cli.main(["--root", str(tmp_path), "check"]) == 1
    out = capsys.readouterr().out
    assert "PASS  validate" in out
    assert "FAIL  examples" in out
    assert "finding 0" in out
    assert "… 1 more" in out
    assert "only one" in out
    assert "1/3 gates passed" in out
    assert cli.main(["--root", str(tmp_path), "check", "--format", "json"]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is False
    assert payload["failed"] == 2


def test_cli_check_text_and_json_success(tmp_path, capsys, monkeypatch):
    from cogsecskills import cli

    report = ChecksReport(gates=(GateResult("validate", True, "clean"),))
    monkeypatch.setattr(cli, "run_library_checks", lambda root: report)
    assert cli.main(["--root", str(tmp_path), "check"]) == 0
    assert "1/1 gates passed" in capsys.readouterr().out
    assert cli.main(["--root", str(tmp_path), "check", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["gates"][0]["name"] == "validate"
