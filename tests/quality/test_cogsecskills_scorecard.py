"""Tests for the generated skill readiness scorecard."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from cogsecskills.quality.scorecard import (
    SCORECARD_JSON_PATH,
    SCORECARD_MD_PATH,
    build_scorecard,
    check_scorecard,
    write_scorecard,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _copy_scorecard_fixture(tmp_path: Path) -> Path:
    for dirname in ("registry", "definitions", "scenarios", "examples"):
        shutil.copytree(PROJECT_ROOT / dirname, tmp_path / dirname)
    return tmp_path


def test_scorecard_payload_on_repo_covers_every_skill():
    payload = build_scorecard(PROJECT_ROOT)
    summary = payload["summary"]
    rows = payload["skills"]

    assert summary["skills"] == len(rows)
    assert summary["skills"] == 156
    assert summary["groups"] == 7
    assert summary["score_max"] == 10
    assert sum(summary["bands"].values()) == len(rows)
    assert set(summary["bands"]) == {"deep", "solid", "core", "thin"}
    assert set(summary["criteria"]) == {
        "references",
        "workflow_steps",
        "outputs",
        "inputs",
        "triggers",
        "scenario",
        "worked_example",
        "playbook_depth",
        "handoff",
        "quality_capsule",
    }
    assert all(
        criterion["total"] == len(rows) for criterion in summary["criteria"].values()
    )
    assert len(payload["groups"]) == 7
    assert sum(group["skills"] for group in payload["groups"]) == len(rows)

    bands = {band["id"]: band["minimum_score"] for band in payload["bands"]}
    for row in rows:
        assert len(row["checks"]) == 10
        assert row["score"] == sum(1 for passed in row["checks"].values() if passed)
        assert row["missing"] == [
            name for name, passed in row["checks"].items() if not passed
        ]
        expected_band = next(
            band for band, minimum in bands.items() if row["score"] >= minimum
        )
        assert row["band"] == expected_band
        assert row["source_path"].startswith("definitions/")


def test_scorecard_write_check_and_drift_on_fixture(tmp_path):
    root = _copy_scorecard_fixture(tmp_path)

    result = write_scorecard(root)

    assert result["skills"] == 156
    assert result["average_score"] > 0
    assert (root / SCORECARD_MD_PATH).is_file()
    assert (root / SCORECARD_JSON_PATH).is_file()
    assert check_scorecard(root) == []

    markdown = (root / SCORECARD_MD_PATH).read_text(encoding="utf-8")
    assert "# CogSecSkills Skill Readiness Scorecard" in markdown
    assert "## Score Bands" in markdown
    assert "## Criterion Coverage" in markdown
    assert "## Group Summary" in markdown
    assert "## Lowest-scoring skills" in markdown
    assert "## All Skill Scores" in markdown
    assert "not runtime certification" in markdown

    payload = json.loads((root / SCORECARD_JSON_PATH).read_text(encoding="utf-8"))
    assert payload["summary"]["skills"] == 156
    assert payload["claim_boundary"].startswith("Local completeness")

    (root / SCORECARD_MD_PATH).write_text(markdown + "\nmanual drift", encoding="utf-8")
    findings = check_scorecard(root)
    assert any("stale generated scorecard file" in finding for finding in findings)

    (root / SCORECARD_JSON_PATH).unlink()
    findings = check_scorecard(root)
    assert any("missing generated scorecard file" in finding for finding in findings)


def test_scorecard_summary_and_cli_modes(tmp_path, capsys):
    from cogsecskills import cli

    root = _copy_scorecard_fixture(tmp_path)
    assert cli.main(["--root", str(root), "scorecard", "--write"]) == 0
    assert "wrote skill readiness scorecard" in capsys.readouterr().out

    assert cli.main(["--root", str(root), "scorecard", "--check"]) == 0
    assert "skill readiness scorecard is current" in capsys.readouterr().out

    assert cli.main(["--root", str(root), "scorecard"]) == 0
    summary = capsys.readouterr().out
    assert "skill readiness scorecard: 156 skills" in summary
    assert "deep" in summary and "solid" in summary

    assert cli.main(["--root", str(root), "scorecard", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["summary"]["skills"] == 156

    (root / SCORECARD_MD_PATH).unlink()
    assert cli.main(["--root", str(root), "scorecard", "--check"]) == 1
    assert "SCORECARD  missing generated scorecard file" in capsys.readouterr().out
