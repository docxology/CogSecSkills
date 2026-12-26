"""Tests for operational playbooks and their CLI surface."""

from __future__ import annotations

from pathlib import Path

import yaml

from cogsecskills.quality.playbooks import (
    check_playbooks,
    handoffs_for_skill_map,
    load_playbooks,
    match_playbooks,
    playbook_by_id,
    playbook_coverage,
    playbooks_for_skill,
    playbooks_for_skill_map,
    playbook_summary,
    playbooks_for_query,
    render_playbook_text,
)


def _write_library(root: Path) -> None:
    registry = root / "registry"
    registry.mkdir(parents=True)
    (registry / "groups.yaml").write_text(
        "groups:\n"
        "  - id: sat\n    title: Structured Analytic Techniques\n"
        "  - id: osint_integrity\n    title: OSINT & Source Integrity\n",
        encoding="utf-8",
    )
    (registry / "skills.yaml").write_text(
        "skills:\n"
        "  - {id: sat.ach, name: ACH, group: sat, status: implemented, summary: Test CH.}\n"
        "  - {id: osint_integrity.claim_provenance_verification, name: Claim Provenance, "
        "group: osint_integrity, status: implemented, summary: Trace claims.}\n"
        "  - {id: osint_integrity.source_vetting, name: Source Vetting, "
        "group: osint_integrity, status: implemented, summary: Grade sources.}\n"
        "  - {id: research_methods.evidence_grading, name: Evidence Grading, "
        "group: research_methods, status: implemented, summary: Grade evidence.}\n",
        encoding="utf-8",
    )
    document = {
        "playbooks": [
            {
                "id": "verify_claim",
                "title": "Verify a Claim",
                "group": "osint_integrity",
                "summary": "Trace a claim and grade its source.",
                "triggers": ["verify claim", "source check"],
                "tags": ["verification", "provenance"],
                "steps": [
                    {
                        "skill": "osint_integrity.claim_provenance_verification",
                        "action": "Trace the claim to its earliest source.",
                    },
                    {
                        "skill": "osint_integrity.source_vetting",
                        "action": "Grade source reliability.",
                    },
                    {
                        "skill": "research_methods.evidence_grading",
                        "action": "Grade supporting evidence.",
                    },
                ],
            },
            {
                "id": "analysis_sprint",
                "title": "Analysis Sprint",
                "group": "sat",
                "summary": "Compare hypotheses in a short sprint.",
                "triggers": ["run analysis sprint"],
                "tags": ["sat", "analysis"],
                "steps": [
                    {"skill": "sat.ach", "action": "Score hypotheses."},
                    {"skill": "sat.ach", "action": "Sensitivity check."},
                    {"skill": "sat.ach", "action": "State indicators."},
                ],
            },
            {
                "id": "coverage_review",
                "title": "Coverage Review",
                "group": "sat",
                "summary": "Review the full fixture library.",
                "triggers": ["coverage review"],
                "tags": ["coverage"],
                "steps": [
                    {"skill": "sat.ach", "action": "Check hypotheses."},
                    {
                        "skill": "osint_integrity.claim_provenance_verification",
                        "action": "Check claim provenance.",
                    },
                    {
                        "skill": "osint_integrity.source_vetting",
                        "action": "Check source quality.",
                    },
                    {
                        "skill": "research_methods.evidence_grading",
                        "action": "Check evidence grading.",
                    },
                ],
            },
        ]
    }
    (registry / "playbooks.yaml").write_text(
        yaml.safe_dump(document, sort_keys=False), encoding="utf-8"
    )


def test_load_search_and_summary(tmp_path):
    _write_library(tmp_path)
    playbooks = load_playbooks(tmp_path)
    assert [playbook.id for playbook in playbooks] == [
        "verify_claim",
        "analysis_sprint",
        "coverage_review",
    ]
    assert check_playbooks(tmp_path) == []
    assert playbook_summary(tmp_path) == {
        "count": 3,
        "groups": 2,
        "steps": 10,
        "skills": 4,
        "skills_total": 4,
    }
    assert playbook_by_id("verify_claim", tmp_path).title == "Verify a Claim"
    assert "verify_claim" in render_playbook_text(playbooks[0])
    matches = match_playbooks("verify a claim", root=tmp_path)
    assert matches[0][0].id == "verify_claim"
    assert match_playbooks("verify", root=tmp_path, group="sat") == []
    assert playbooks_for_query(tmp_path, group="sat")[0][0].id == "analysis_sprint"


def test_match_playbooks_empty_query_and_zero_limit(tmp_path):
    _write_library(tmp_path)
    assert match_playbooks("", root=tmp_path) == []
    assert match_playbooks("claim", root=tmp_path, limit=0) == []
    assert match_playbooks("zzzz-no-match", root=tmp_path) == []


def test_playbooks_for_skill_and_map(tmp_path):
    _write_library(tmp_path)
    rows = playbooks_for_skill("sat.ach", root=tmp_path)
    assert len(rows) == 2
    playbook, positions = rows[0]
    assert playbook.id == "analysis_sprint"
    assert positions == (1, 2, 3)
    assert rows[1][0].id == "coverage_review"
    assert rows[1][1] == (1,)
    assert playbooks_for_skill("sat.missing", root=tmp_path) == []

    mapping = playbooks_for_skill_map(tmp_path)
    assert mapping["sat.ach"] == (
        ("analysis_sprint", "Analysis Sprint"),
        ("coverage_review", "Coverage Review"),
    )
    assert mapping["osint_integrity.source_vetting"] == (
        ("verify_claim", "Verify a Claim"),
        ("coverage_review", "Coverage Review"),
    )
    assert "sat.missing" not in mapping
    assert playbooks_for_skill_map(tmp_path / "missing") == {}


def test_handoffs_for_skill_map(tmp_path):
    _write_library(tmp_path)
    mapping = handoffs_for_skill_map(tmp_path)
    assert mapping["osint_integrity.claim_provenance_verification"] == (
        ("osint_integrity.source_vetting", 2),
    )
    assert mapping["osint_integrity.source_vetting"] == (
        ("research_methods.evidence_grading", 2),
    )
    assert mapping["sat.ach"] == (("osint_integrity.claim_provenance_verification", 1),)
    assert handoffs_for_skill_map(tmp_path / "missing") == {}


def test_check_playbooks_reports_invalid_structure(tmp_path):
    _write_library(tmp_path)
    path = tmp_path / "registry" / "playbooks.yaml"
    document = yaml.safe_load(path.read_text(encoding="utf-8"))
    document["playbooks"][0]["id"] = "Bad ID"
    document["playbooks"][1]["group"] = "missing_group"
    document["playbooks"][1]["steps"][0]["skill"] = "sat.missing"
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
    findings = "\n".join(check_playbooks(tmp_path))
    assert "lowercase letters" in findings
    assert "unknown group" in findings
    assert "unknown skill" in findings


def test_playbook_coverage_reports_uncovered_skills(tmp_path):
    _write_library(tmp_path)
    coverage = playbook_coverage(tmp_path)
    assert coverage["total"] == 4
    assert coverage["covered"] == 4
    assert coverage["missing"] == []
    assert coverage["min_memberships"] == 2
    assert coverage["below_minimum"] == []
    assert coverage["cross_group_playbooks"] == 2
    assert coverage["by_group"]["sat"] == {
        "total": 1,
        "covered": 1,
        "missing": [],
    }

    path = tmp_path / "registry" / "playbooks.yaml"
    document = yaml.safe_load(path.read_text(encoding="utf-8"))
    document["playbooks"] = document["playbooks"][:1]
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")

    coverage = playbook_coverage(tmp_path)
    assert coverage["covered"] == 3
    assert coverage["missing"] == ["sat.ach"]
    assert coverage["min_memberships"] == 0
    assert coverage["below_minimum"] == [
        "osint_integrity.claim_provenance_verification",
        "osint_integrity.source_vetting",
        "research_methods.evidence_grading",
        "sat.ach",
    ]
    assert coverage["by_group"]["sat"]["missing"] == ["sat.ach"]
    findings = check_playbooks(tmp_path)
    assert any("uncovered implemented skills: sat.ach" in item for item in findings)
    assert any(
        "skills with fewer than 2 playbook memberships" in item for item in findings
    )


def test_cli_playbooks_list_show_query_json_and_errors(tmp_path, capsys):
    from cogsecskills import cli

    _write_library(tmp_path)
    assert cli.main(["--root", str(tmp_path), "playbooks"]) == 0
    assert "verify_claim" in capsys.readouterr().out

    assert cli.main(["--root", str(tmp_path), "playbooks", "verify claim"]) == 0
    assert "verify_claim" in capsys.readouterr().out

    assert cli.main(["--root", str(tmp_path), "playbooks", "--id", "verify_claim"]) == 0
    out = capsys.readouterr().out
    assert "1. osint_integrity.claim_provenance_verification" in out
    assert "Trace the claim" in out

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "playbooks",
                "--id",
                "verify_claim",
                "--format",
                "json",
            ]
        )
        == 0
    )
    import json

    payload = json.loads(capsys.readouterr().out)
    assert payload["id"] == "verify_claim"
    assert payload["step_count"] == 3

    assert cli.main(["--root", str(tmp_path), "playbooks", "--id", "missing"]) == 1
    assert "unknown playbook id" in capsys.readouterr().err

    assert cli.main(["--root", str(tmp_path), "playbooks", "--coverage"]) == 0
    out = capsys.readouterr().out
    assert "playbook coverage: 4/4 implemented skills" in out
    assert "sat" in out

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "playbooks",
                "--coverage",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["covered"] == 4
    assert payload["total"] == 4
    assert payload["min_memberships"] == 2
    assert payload["cross_group_playbooks"] == 2

    assert cli.main(["--root", str(tmp_path), "playbooks", "no match here"]) == 1
    assert "no playbook matches" in capsys.readouterr().out

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "playbooks",
                "verify claim",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["count"] == 2
    assert any(item["id"] == "verify_claim" for item in payload["playbooks"])
    assert payload["playbooks"][0]["score"] > 0


def test_cli_playbooks_skill_text_json_and_unknown(tmp_path, capsys):
    import json

    from cogsecskills import cli

    _write_library(tmp_path)
    assert cli.main(["--root", str(tmp_path), "playbooks", "--skill", "sat.ach"]) == 0
    out = capsys.readouterr().out
    assert "analysis_sprint" in out
    assert "coverage_review" in out
    assert "steps 1, 2, 3" in out
    assert "Analysis Sprint" in out

    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "playbooks",
                "--skill",
                "sat.ach",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["skill_id"] == "sat.ach"
    assert payload["count"] == 2
    assert payload["playbooks"][0]["id"] == "analysis_sprint"
    assert payload["playbooks"][0]["step_numbers"] == [1, 2, 3]
    assert payload["playbooks"][1]["id"] == "coverage_review"
    assert payload["playbooks"][1]["step_numbers"] == [1]

    assert cli.main(["--root", str(tmp_path), "playbooks", "--skill", "nope"]) == 1
    assert "unknown skill id" in capsys.readouterr().err

    skills_path = tmp_path / "registry" / "skills.yaml"
    skills_path.write_text(
        skills_path.read_text(encoding="utf-8")
        + "  - {id: sat.uncovered, name: Uncovered, group: sat, status: implemented, summary: Test.}\n",
        encoding="utf-8",
    )
    assert (
        cli.main(["--root", str(tmp_path), "playbooks", "--skill", "sat.uncovered"])
        == 1
    )
    assert "no playbooks include skill sat.uncovered" in capsys.readouterr().out
    assert (
        cli.main(
            [
                "--root",
                str(tmp_path),
                "playbooks",
                "--skill",
                "sat.uncovered",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["count"] == 0
    assert payload["playbooks"] == []


def test_load_playbooks_raises_on_invalid_document(tmp_path):
    path = tmp_path / "registry"
    path.mkdir()
    path.joinpath("playbooks.yaml").write_text("not: [valid", encoding="utf-8")
    assert any("invalid YAML" in item for item in check_playbooks(tmp_path))
    try:
        load_playbooks(tmp_path)
    except ValueError as exc:
        assert "playbooks registry" in str(exc)
    else:
        raise AssertionError("invalid registry should raise")


def test_cli_playbooks_check_text_json_and_failure(tmp_path, capsys):
    from cogsecskills import cli

    _write_library(tmp_path)
    assert cli.main(["--root", str(tmp_path), "playbooks", "--check"]) == 0
    assert "playbook registry is current" in capsys.readouterr().out

    assert (
        cli.main(["--root", str(tmp_path), "playbooks", "--check", "--format", "json"])
        == 0
    )
    import json

    assert json.loads(capsys.readouterr().out)["ok"] is True

    path = tmp_path / "registry" / "playbooks.yaml"
    path.write_text("playbooks: []\n", encoding="utf-8")
    assert cli.main(["--root", str(tmp_path), "playbooks", "--check"]) == 1
    assert "uncovered implemented skills" in capsys.readouterr().out
    _, findings = __import__(
        "cogsecskills.quality.playbooks", fromlist=["_collect_playbooks"]
    )._collect_playbooks(tmp_path)
    assert findings == ()
    path.write_text("bad: [", encoding="utf-8")
    assert cli.main(["--root", str(tmp_path), "playbooks", "--check"]) == 1
    assert "FAIL" in capsys.readouterr().out


def _valid_playbook(playbook_id: str = "valid") -> dict:
    return {
        "id": playbook_id,
        "title": "Valid Playbook",
        "group": "sat",
        "summary": "A valid minimal playbook.",
        "triggers": ["valid"],
        "tags": ["sat"],
        "steps": [
            {"skill": "sat.ach", "action": "One"},
            {"skill": "sat.ach", "action": "Two"},
            {"skill": "sat.ach", "action": "Three"},
        ],
    }


def test_check_playbooks_covers_structural_findings(tmp_path):
    _write_library(tmp_path)
    path = tmp_path / "registry" / "playbooks.yaml"
    document = {
        "playbooks": [
            "not a mapping",
            {"title": "Missing id"},
            _valid_playbook("duplicate"),
            _valid_playbook("duplicate"),
            {
                "id": "Bad ID",
                "title": " ",
                "group": 5,
                "summary": "",
                "triggers": [],
                "tags": [],
                "steps": "not a list",
            },
            {
                "id": "mixed",
                "title": "Mixed",
                "group": "sat",
                "summary": "Mixed step records.",
                "triggers": "not a list",
                "tags": ["sat", None],
                "steps": [
                    5,
                    {"skill": " ", "action": "action"},
                    {"skill": "sat.ach", "action": ""},
                ],
            },
        ]
    }
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
    findings = "\n".join(check_playbooks(tmp_path))
    assert "playbook #1 must be a mapping" in findings
    assert "playbook #2 is missing id" in findings
    assert "playbook duplicate: duplicate id" in findings
    assert "id must match lowercase letters" in findings
    assert "missing title" in findings
    assert "missing group" in findings
    assert "missing summary" in findings
    assert "needs at least one trigger" in findings
    assert "needs at least one tag" in findings
    assert "steps must contain 3-6 entries" in findings
    assert "step 1 must be a mapping" in findings
    assert "step 2 missing skill" in findings
    assert "step 3 missing action" in findings


def test_check_playbooks_handles_missing_and_wrong_root_shapes(tmp_path):
    missing = check_playbooks(tmp_path)
    assert any("missing" in item for item in missing)
    (tmp_path / "registry").mkdir()
    path = tmp_path / "registry" / "playbooks.yaml"
    path.write_text("- not a mapping\n", encoding="utf-8")
    assert "root must be a mapping" in check_playbooks(tmp_path)[0]
    path.write_text("playbooks: {}\n", encoding="utf-8")
    assert "must contain a playbooks list" in check_playbooks(tmp_path)[0]


def test_check_playbooks_registry_and_group_fallbacks(tmp_path):
    root = tmp_path / "repo"
    (root / "registry").mkdir(parents=True)
    (root / "definitions" / "sat").mkdir(parents=True)
    (root / "definitions" / "sat" / "ach.yaml").write_text(
        "id: sat.ach\n", encoding="utf-8"
    )
    (root / "registry" / "playbooks.yaml").write_text(
        yaml.safe_dump(
            {"playbooks": [_valid_playbook("valid_one"), _valid_playbook("valid_two")]},
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    # No groups.yaml or skills.yaml: both fall back to the definitions tree.
    assert check_playbooks(root) == []
    # groups.yaml as a plain mapping exercises the mapping-key fallback; the
    # numeric key drives the non-string-key branch.
    (root / "registry" / "groups.yaml").write_text(
        "1: {title: ignored}\nsat: {title: SAT}\n", encoding="utf-8"
    )
    assert check_playbooks(root) == []
    # groups list containing a string entry exercises the string branch.
    (root / "registry" / "groups.yaml").write_text(
        "groups:\n  - sat\n  - 7\n", encoding="utf-8"
    )
    assert check_playbooks(root) == []
    # categories list and malformed registry skill file take exception path.
    (root / "registry" / "groups.yaml").write_text(
        "categories:\n  - {id: sat, title: SAT}\n", encoding="utf-8"
    )
    (root / "registry" / "skills.yaml").write_text("skills: [bad", encoding="utf-8")
    assert check_playbooks(root) == []
