"""Exercise the public routing report with real on-disk catalogues."""

import json
from pathlib import Path

import yaml

from cogsecskills.cli import main
from cogsecskills.core.loader import discover_skills
from cogsecskills.artifacts.scenarios import load_scenarios, routing_report
from tests.artifacts.test_cogsecskills_scenarios import _library

ROOT = Path(__file__).resolve().parents[2]


def test_routing_report_covers_the_full_catalogue_and_separates_name_cues(capsys):
    assert main(["--root", str(ROOT), "scenarios", "--routing"]) == 0
    report = json.loads(capsys.readouterr().out)
    scenarios = load_scenarios(ROOT)
    assert report["ok"] and report["findings"] == []
    assert set(report["scenarios_by_skill"]) == {
        spec.id for spec in discover_skills(ROOT)
    }
    assert report["skills_covered"] == len({s.expected_skill for s in scenarios})
    assert report["overall"]["top_5"] == report["overall"]["count"] == len(scenarios)
    assert report["with_display_name"]["count"] + report["without_display_name"][
        "count"
    ] == len(scenarios)
    for row in report["scenarios"]:
        assert row["shortlist"][row["rank"] - 1] == row["expected_skill"]
        assert row["id"] in report["scenarios_by_skill"][row["expected_skill"]]


def test_sixth_place_fails_the_default_shortlist_but_keeps_rank(tmp_path, capsys):
    _library(tmp_path)
    path = tmp_path / "scenarios/defensive_readiness.yaml"
    data = yaml.safe_load(path.read_text())
    case = data["scenarios"][0]
    case["query"] = "Defensive comparison of competing hypotheses metronome"
    path.write_text(yaml.safe_dump(data))
    for i in range(5):
        dest = tmp_path / f"skills/sat/rival{i}/skill.yaml"
        dest.parent.mkdir(parents=True)
        dest.write_text(
            yaml.safe_dump(
                {
                    "id": f"sat.rival{i}",
                    "group": "sat",
                    "status": "planned",
                    "name": "metronome " * 20,
                    "summary": "Comparison",
                }
            )
        )
    assert main(["--root", str(tmp_path), "scenarios", "--routing"]) == 1
    report = json.loads(capsys.readouterr().out)
    assert report["scenarios"][0]["rank"] == 6
    assert report["default_limit"] == 5
    assert any("not in top 5 route matches" in f for f in report["findings"])
    assert report["overall"]["top_10"] > report["overall"]["top_5"]


def test_unranked_cases_count_as_zero_and_uncovered_skills_remain_visible(tmp_path):
    _library(tmp_path)
    path = tmp_path / "scenarios/defensive_readiness.yaml"
    data = yaml.safe_load(path.read_text())
    data["scenarios"] = data["scenarios"][:1]
    data["scenarios"][0]["query"] = "qxzxq"
    path.write_text(yaml.safe_dump(data))
    report = routing_report(tmp_path)
    assert report["overall"]["mean_reciprocal_rank"] == 0
    assert report["with_display_name"]["mean_reciprocal_rank"] is None
    assert report["scenarios"][0]["rank"] is None
    assert report["scenarios_by_skill"]["osint_integrity.claim"] == []


def test_routing_report_preserves_source_diagnostics_as_json(tmp_path, capsys):
    _library(tmp_path)
    (tmp_path / "scenarios/defensive_readiness.yaml").write_text("scenarios: [")
    assert main(["--root", str(tmp_path), "scenarios", "--routing"]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert not payload["ok"] and payload["findings"]


def test_bad_registry_and_spec_return_structured_failures(tmp_path, capsys):
    _library(tmp_path)
    for damaged in ("skills/sat/ach/skill.yaml", "registry/skills.yaml"):
        (tmp_path / damaged).write_text("bad: [")
        assert main(["--root", str(tmp_path), "scenarios", "--routing"]) == 1
        payload = json.loads(capsys.readouterr().out)
        assert not payload["ok"] and damaged in payload["findings"][0]
