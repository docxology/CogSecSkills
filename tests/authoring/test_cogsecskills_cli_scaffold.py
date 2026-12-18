"""Tests for the scaffold generator and the CLI, using real temp dirs."""

from __future__ import annotations

import json

from pathlib import Path

import pytest

from cogsecskills.authoring.scaffold import scaffold_skill
from cogsecskills.cli import main
from cogsecskills.core.loader import load_skill
from cogsecskills.core.spec import SpecError
from cogsecskills.quality.validate import validate_skill


def _seed_registry(root: Path, *rows: str) -> None:
    (root / "registry").mkdir(parents=True, exist_ok=True)
    (root / "registry" / "skills.yaml").write_text(
        "skills:\n" + "\n".join(rows) + "\n", encoding="utf-8"
    )
    (root / "registry" / "groups.yaml").write_text(
        "groups:\n  - {id: sat, title: SAT}\n", encoding="utf-8"
    )


_ROW = (
    "  - {id: sat.demo, name: Demo, group: sat, status: planned, summary: A demo area.}"
)


# --- scaffold ------------------------------------------------------------
def test_scaffold_creates_conforming_skill(tmp_path):
    _seed_registry(tmp_path, _ROW)
    created = scaffold_skill("sat.demo", root=tmp_path)
    assert len(created) == 6
    skill_yaml = tmp_path / "skills" / "sat" / "demo" / "skill.yaml"
    assert skill_yaml in created

    spec = load_skill(skill_yaml)
    assert spec.id == "sat.demo"
    assert spec.status == "stub"
    assert spec.tools  # scaffold gives a default tool plan
    # The scaffolded skill is structurally valid (stub status, all files present).
    result = validate_skill(spec, skill_yaml.parent)
    assert result.ok, [i.message for i in result.errors]
    assert spec.harness["claude"] == "harness/claude.adapter.md"
    for harness in ("claude", "codex", "hermes"):
        adapter = (skill_yaml.parent / spec.harness[harness]).read_text(
            encoding="utf-8"
        )
        assert "| `read` |" in adapter
        assert "| `reason` |" in adapter
        assert "| `write` |" in adapter


def test_scaffold_keeps_bindings_separate_from_instruction_files(tmp_path):
    _seed_registry(tmp_path, _ROW)
    created = scaffold_skill(
        "sat.demo", root=tmp_path, harnesses=("CLAUDE", "Agents", "custom_harness")
    )
    spec = load_skill(tmp_path / "skills" / "sat" / "demo" / "skill.yaml")
    assert spec.harness == {
        "CLAUDE": "harness/CLAUDE.adapter.md",
        "Agents": "harness/Agents.adapter.md",
        "custom_harness": "harness/custom_harness.md",
    }
    assert {p.name for p in created if p.parent.name == "harness"} == {
        Path(path).name for path in spec.harness.values()
    }


def test_scaffold_unknown_id(tmp_path):
    _seed_registry(tmp_path, _ROW)
    with pytest.raises(SpecError, match="not in the registry"):
        scaffold_skill("sat.missing", root=tmp_path)


def test_scaffold_refuses_overwrite(tmp_path):
    _seed_registry(tmp_path, _ROW)
    scaffold_skill("sat.demo", root=tmp_path)
    with pytest.raises(SpecError, match="already exists"):
        scaffold_skill("sat.demo", root=tmp_path)


def test_scaffold_overwrite_allowed(tmp_path):
    _seed_registry(tmp_path, _ROW)
    scaffold_skill("sat.demo", root=tmp_path)
    created = scaffold_skill("sat.demo", root=tmp_path, overwrite=True)
    assert len(created) == 6


# --- cli -----------------------------------------------------------------
def test_cli_list(tmp_path, capsys):
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
    )
    rc = main(["--root", str(tmp_path), "list"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "sat.demo" in out and "sat.two" in out
    assert "2 of 2 skill areas" in out


def test_cli_list_filtered(tmp_path, capsys):
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
    )
    main(["--root", str(tmp_path), "list", "--status", "implemented"])
    out = capsys.readouterr().out
    assert "sat.two" in out and "sat.demo" not in out


def test_cli_validate_json_ok(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "validate", "--format", "json"])
    out = capsys.readouterr().out
    payload = json.loads(out)
    assert rc == 0
    assert payload["ok"] is True
    assert payload["errors"] == 0 and payload["warnings"] == 0
    assert payload["issues"] == []


def test_cli_validate_json_reports_errors(tmp_path, capsys):
    # implemented registry row with no on-disk skill => error => exit 1
    _seed_registry(
        tmp_path,
        "  - {id: sat.ghost, name: Ghost, group: sat, status: implemented, summary: s}",
    )
    rc = main(["--root", str(tmp_path), "validate", "--format", "json"])
    out = capsys.readouterr().out
    payload = json.loads(out)
    assert rc == 1
    assert payload["ok"] is False
    assert payload["errors"] >= 1
    assert any(i["skill_id"] == "sat.ghost" for i in payload["issues"])


def test_cli_doctor_json_ok(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "doctor", "--format", "json"])
    out = capsys.readouterr().out
    payload = json.loads(out)
    assert rc == 0
    assert payload["ok"] is True
    assert payload["validation"]["errors"] == 0
    assert payload["quality"]["findings"] == 0


def test_cli_validate_reports_errors(tmp_path, capsys):
    # implemented registry row with no on-disk skill => error => exit 1
    _seed_registry(
        tmp_path,
        "  - {id: sat.ghost, name: Ghost, group: sat, status: implemented, summary: s}",
    )
    rc = main(["--root", str(tmp_path), "validate"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "error(s)" in out


def test_cli_report_json(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "report"])
    out = capsys.readouterr().out
    assert rc == 0
    assert json.loads(out)["registry_total"] == 1


def test_cli_scaffold_and_show(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    # Add a second skill on disk to test iterating past first match
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
    )
    assert main(["--root", str(tmp_path), "scaffold", "sat.demo"]) == 0
    assert main(["--root", str(tmp_path), "scaffold", "sat.two"]) == 0
    capsys.readouterr()

    rc = main(["--root", str(tmp_path), "show", "sat.two"])
    out = capsys.readouterr().out
    assert rc == 0
    payload = json.loads(out)
    assert payload["id"] == "sat.two"


def test_cli_scaffold_overwrite(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    assert main(["--root", str(tmp_path), "scaffold", "sat.demo"]) == 0
    capsys.readouterr()
    rc = main(["--root", str(tmp_path), "scaffold", "sat.demo", "--overwrite"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "scaffolded 6 files" in out


def test_cli_show_planned_entry_not_on_disk(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "show", "sat.demo"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "not yet built on disk" in out


def test_cli_show_unknown(tmp_path, capsys):
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "show", "sat.nope"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "unknown skill id" in out


def test_cli_version(capsys):
    import pytest as _pytest

    from cogsecskills.cli import main

    with _pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "cogsecskills" in capsys.readouterr().out


def test_cli_list_json_format(tmp_path, capsys):
    """list --format json emits a JSON payload with skill arrays."""
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
    )
    rc = main(["--root", str(tmp_path), "list", "--format", "json"])
    out = capsys.readouterr().out
    assert rc == 0

    payload = json.loads(out)
    assert payload["total"] == 2
    assert payload["count"] == 2
    assert len(payload["skills"]) == 2
    ids = {s["id"] for s in payload["skills"]}
    assert ids == {"sat.demo", "sat.two"}


def test_cli_list_limit(tmp_path, capsys):
    """list --limit N caps the number of results."""
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
        "  - {id: sat.three, name: Three, group: sat, status: implemented, summary: s}",
    )
    main(["--root", str(tmp_path), "list", "--limit", "2"])
    out = capsys.readouterr().out
    assert "2 of 3 skill areas" in out


def test_cli_list_limit_json(tmp_path, capsys):
    """list --limit N --format json caps the JSON array."""
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
        "  - {id: sat.three, name: Three, group: sat, status: implemented, summary: s}",
    )
    main(["--root", str(tmp_path), "list", "--limit", "1", "--format", "json"])
    out = capsys.readouterr().out
    payload = json.loads(out)
    assert payload["count"] == 1
    assert payload["total"] == 3
    assert len(payload["skills"]) == 1


def test_cli_groups_json_format(tmp_path, capsys):
    """groups --format json emits a JSON array of group summaries."""
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "groups", "--format", "json"])
    out = capsys.readouterr().out
    assert rc == 0
    groups = json.loads(out)
    assert isinstance(groups, list)
    assert len(groups) == 1
    assert groups[0]["id"] == "sat"
    assert groups[0]["count"] == 1


def test_cli_groups_text_format(tmp_path, capsys):
    """groups default text format still works."""
    _seed_registry(tmp_path, _ROW)
    rc = main(["--root", str(tmp_path), "groups"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "sat" in out
    assert "SAT" in out


def test_cli_route_json_format(tmp_path, capsys):
    """route --format json emits a JSON payload with match details."""
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
    )
    from cogsecskills.authoring.scaffold import scaffold_skill

    scaffold_skill("sat.demo", root=tmp_path)
    scaffold_skill("sat.two", root=tmp_path)
    rc = main(["--root", str(tmp_path), "route", "demo", "--format", "json"])
    out = capsys.readouterr().out
    assert rc == 0

    payload = json.loads(out)
    assert payload["query"] == "demo"
    assert payload["count"] >= 1
    assert any(m["skill_id"] == "sat.demo" for m in payload["matches"])
    assert all("score" in m for m in payload["matches"])


def test_cli_route_json_no_matches(tmp_path, capsys):
    """route --format json with no matches returns empty matches, exit 0."""
    _seed_registry(tmp_path, _ROW)
    from cogsecskills.authoring.scaffold import scaffold_skill

    scaffold_skill("sat.demo", root=tmp_path)
    rc = main(["--root", str(tmp_path), "route", "nonexistent", "--format", "json"])
    out = capsys.readouterr().out
    assert rc == 0

    payload = json.loads(out)
    assert payload["matches"] == []
    assert payload["count"] == 0


def test_show_missing_spec_distinguishes_planned_from_implemented(tmp_path, capsys):
    _seed_registry(
        tmp_path,
        _ROW,
        "  - {id: sat.two, name: Two, group: sat, status: implemented, summary: s}",
    )
    assert main(["--root", str(tmp_path), "show", "sat.demo"]) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "planned"
    scaffold_skill("sat.demo", root=tmp_path)
    assert main(["--root", str(tmp_path), "show", "sat.two"]) == 1
    result = json.loads(capsys.readouterr().out)
    assert result["id"] == "sat.two" and "missing" in result["error"]
