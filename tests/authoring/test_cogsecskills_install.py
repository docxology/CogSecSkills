"""Tests for installing rendered skills into a Claude Code skills directory."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
import yaml

from cogsecskills.authoring.install import (
    install_skills,
    select_install_skills,
)
from cogsecskills.cli import build_parser, main


def _write_skill(
    root: Path,
    group: str,
    slug: str,
    *,
    skill_id: str | None = None,
    status: str = "implemented",
    skill_md: str | None = None,
) -> Path:
    skill_id = skill_id or f"{group}.{slug}"
    folder = root / "skills" / group / slug
    (folder / "harness").mkdir(parents=True, exist_ok=True)
    (folder / "skill.yaml").write_text(
        yaml.safe_dump(
            {
                "id": skill_id,
                "name": f"Skill {slug}",
                "group": group,
                "status": status,
                "summary": "A demo skill.",
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    if skill_md is None:
        skill_md = (
            "---\n"
            f"name: {skill_id}\n"
            "description: Demo description.\n"
            "---\n"
            "\n"
            "# Demo\n"
            "\n"
            "Body stays intact.\n"
        )
    (folder / "SKILL.md").write_text(skill_md, encoding="utf-8")
    (folder / "workflow.md").write_text("workflow body\n", encoding="utf-8")
    (folder / "harness" / "claude.adapter.md").write_text(
        "adapter body\n", encoding="utf-8"
    )
    return folder


def _run(tmp_path: Path, *args: str):
    return main(["--root", str(tmp_path), "install", *args])


def test_install_all_rewrites_frontmatter_and_copies_companions(tmp_path):
    source = _write_skill(tmp_path, "sat", "analysis_of_competing_hypotheses")
    dest = tmp_path / ".claude" / "skills"
    rc = _run(
        tmp_path,
        "--harness",
        "claude",
        "--dest",
        str(dest),
        "--all",
    )
    assert rc == 0
    installed = dest / "cogsec-sat-analysis-of-competing-hypotheses"
    assert sorted(p.name for p in installed.iterdir()) == [
        "SKILL.md",
        "harness",
        "skill.yaml",
        "workflow.md",
    ]
    skill_md = (installed / "SKILL.md").read_text(encoding="utf-8")
    assert skill_md.startswith(
        "---\nname: cogsec-sat-analysis-of-competing-hypotheses\n"
        "description: Demo description.\n---\n"
    )
    assert "Body stays intact." in skill_md
    assert "cogsec-sat-analysis-of-competing-hypotheses" not in (
        (source / "SKILL.md").read_text(encoding="utf-8")
    )
    workflow = installed / "workflow.md"
    adapter = installed / "harness" / "claude.adapter.md"
    assert workflow.read_text(encoding="utf-8") == "workflow body\n"
    assert adapter.read_text(encoding="utf-8") == "adapter body\n"
    assert (installed / "skill.yaml").is_file()


def test_install_filters_by_group(tmp_path):
    _write_skill(tmp_path, "sat", "alpha")
    _write_skill(tmp_path, "sat", "beta")
    _write_skill(tmp_path, "osint", "gamma")
    dest = tmp_path / "install-group"
    result = install_skills(dest, root=tmp_path, group="sat")
    assert [entry.skill_id for entry in result.installed] == ["sat.alpha", "sat.beta"]
    assert sorted(p.name for p in dest.iterdir()) == [
        "cogsec-sat-alpha",
        "cogsec-sat-beta",
    ]


def test_install_filters_repeated_skill_flags(tmp_path):
    _write_skill(tmp_path, "sat", "alpha")
    _write_skill(tmp_path, "sat", "beta")
    _write_skill(tmp_path, "osint", "gamma")
    dest = tmp_path / "install-skills"
    rc = _run(
        tmp_path,
        "--harness",
        "claude",
        "--dest",
        str(dest),
        "--skill",
        "sat.alpha",
        "--skill",
        "osint.gamma",
        "--skill",
        "sat.alpha",
    )
    assert rc == 0
    assert sorted(p.name for p in dest.iterdir()) == [
        "cogsec-osint-gamma",
        "cogsec-sat-alpha",
    ]


def test_install_json_payload(tmp_path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "install-json"
    rc = _run(
        tmp_path,
        "--harness",
        "claude",
        "--dest",
        str(dest),
        "--all",
        "--format",
        "json",
    )
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {
        "harness": "claude",
        "dest": str(dest),
        "dry_run": False,
        "count": 1,
        "installed": [
            {
                "skill_id": "sat.alpha",
                "name": "cogsec-sat-alpha",
                "path": str(dest / "cogsec-sat-alpha"),
            }
        ],
    }


def test_install_dry_run_writes_nothing(tmp_path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "install-dry"
    rc = _run(
        tmp_path,
        "--harness",
        "claude",
        "--dest",
        str(dest),
        "--all",
        "--dry-run",
    )
    assert rc == 0
    assert not dest.exists()
    out = capsys.readouterr().out
    assert "planned 1 skill(s)" in out
    assert "cogsec-sat-alpha" in out


def test_install_dry_run_json(tmp_path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "install-dry-json"
    rc = _run(
        tmp_path,
        "--harness",
        "claude",
        "--dest",
        str(dest),
        "--all",
        "--dry-run",
        "--format",
        "json",
    )
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["dry_run"] is True
    assert payload["count"] == 1
    assert not dest.exists()


def test_install_collision_preflight_leaves_tree_untouched(tmp_path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    _write_skill(tmp_path, "sat", "beta")
    dest = tmp_path / "install-collision"
    existing = dest / "cogsec-sat-beta"
    existing.mkdir(parents=True)
    (existing / "keep.txt").write_text("keep\n", encoding="utf-8")
    before = sorted(str(p.relative_to(dest)) for p in dest.rglob("*"))
    rc = _run(tmp_path, "--harness", "claude", "--dest", str(dest), "--all")
    assert rc == 1
    assert not (dest / "cogsec-sat-alpha").exists()
    after = sorted(str(p.relative_to(dest)) for p in dest.rglob("*"))
    assert after == before
    stderr = capsys.readouterr().err
    assert "destination already exists" in stderr
    assert "cogsec-sat-beta" in stderr


def test_install_rejects_symlink_destination(tmp_path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "install-symlink"
    dest.mkdir()
    (dest / "cogsec-sat-alpha").symlink_to(tmp_path / "elsewhere")
    rc = _run(tmp_path, "--harness", "claude", "--dest", str(dest), "--all")
    assert rc == 1
    assert "destination already exists" in capsys.readouterr().err
    assert not (dest / "cogsec-sat-alpha").is_dir()


def test_install_rejects_symlinked_source_entry(tmp_path):
    folder = _write_skill(tmp_path, "sat", "alpha")
    outside = tmp_path / "outside.md"
    outside.write_text("outside\n", encoding="utf-8")
    (folder / "workflow.md").unlink()
    (folder / "workflow.md").symlink_to(outside)
    dest = tmp_path / "install-source-symlink"
    with pytest.raises(ValueError, match="symlinked source"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_rejects_symlinked_source_tree(tmp_path):
    seed = tmp_path / "seed"
    _write_skill(seed, "sat", "alpha")
    (tmp_path / "skills").symlink_to(seed / "skills")
    dest = tmp_path / "install-tree-symlink"
    with pytest.raises(ValueError, match="symlinked source path"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_rejects_missing_canonical_skill_directory(tmp_path):
    _write_skill(tmp_path, "sat", "nested/alpha", skill_id="sat.alpha")
    dest = tmp_path / "install-missing-dir"
    with pytest.raises(ValueError, match="rendered skill directory is missing"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_rejects_unsupported_source_entry(tmp_path):
    folder = _write_skill(tmp_path, "sat", "alpha")
    os.mkfifo(folder / "pipe")
    dest = tmp_path / "install-fifo"
    with pytest.raises(ValueError, match="unsupported source entry"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_requires_implemented_skill(tmp_path):
    _write_skill(tmp_path, "sat", "alpha", status="stub")
    dest = tmp_path / "install-stub"
    with pytest.raises(ValueError, match="not implemented"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_requires_rendered_skill_md(tmp_path):
    folder = _write_skill(tmp_path, "sat", "alpha")
    (folder / "SKILL.md").unlink()
    dest = tmp_path / "install-no-md"
    with pytest.raises(ValueError, match="rendered SKILL.md is missing"):
        install_skills(dest, root=tmp_path, all_skills=True)


def test_install_rejects_missing_frontmatter_name(tmp_path):
    _write_skill(
        tmp_path,
        "sat",
        "alpha",
        skill_md="---\ndescription: no name here\n---\n\n# Demo\n",
    )
    dest = tmp_path / "install-no-name"
    with pytest.raises(ValueError, match="no name field"):
        install_skills(dest, root=tmp_path, all_skills=True)


def test_install_rejects_missing_frontmatter(tmp_path):
    _write_skill(tmp_path, "sat", "alpha", skill_md="# No frontmatter\n")
    dest = tmp_path / "install-no-frontmatter"
    with pytest.raises(ValueError, match="missing YAML frontmatter"):
        install_skills(dest, root=tmp_path, all_skills=True)


def test_install_rejects_frontmatter_without_name_line(tmp_path):
    _write_skill(tmp_path, "sat", "alpha", skill_md="---\n")
    dest = tmp_path / "install-empty-frontmatter"
    with pytest.raises(ValueError, match="no name field"):
        install_skills(dest, root=tmp_path, all_skills=True)


def test_install_rejects_symlinked_destination_root(tmp_path):
    _write_skill(tmp_path, "sat", "alpha")
    real_dest = tmp_path / "real-skills"
    real_dest.mkdir()
    dest = tmp_path / "linked-skills"
    dest.symlink_to(real_dest)
    with pytest.raises(ValueError, match="must not be a symlink"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert list(real_dest.iterdir()) == []


def test_install_selection_errors(tmp_path):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "install-errors"
    with pytest.raises(ValueError, match="exactly one"):
        select_install_skills(tmp_path)
    with pytest.raises(ValueError, match="exactly one"):
        select_install_skills(tmp_path, all_skills=True, group="sat")
    with pytest.raises(ValueError, match="no on-disk skills in group"):
        select_install_skills(tmp_path, group="osint")
    with pytest.raises(ValueError, match="unknown skill id"):
        select_install_skills(tmp_path, skill_ids=["sat.missing"])
    with pytest.raises(ValueError, match="safe non-empty path component"):
        select_install_skills(tmp_path, group="../sat")
    with pytest.raises(ValueError, match="unsupported harness"):
        install_skills(dest, root=tmp_path, harness="unknown", all_skills=True)


def test_install_unsafe_skill_id_error(tmp_path):
    _write_skill(tmp_path, "sat", "alpha", skill_id="sat.bad/../x")
    dest = tmp_path / "install-unsafe"
    with pytest.raises(ValueError, match="path component"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_empty_library_error(tmp_path):
    (tmp_path / "skills").mkdir()
    with pytest.raises(ValueError, match="no on-disk skills"):
        install_skills(tmp_path / "dest", root=tmp_path, all_skills=True)


def test_install_rejects_destination_file(tmp_path):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "dest-file"
    dest.write_text("not a directory\n", encoding="utf-8")
    with pytest.raises(ValueError, match="destination is not a directory"):
        install_skills(dest, root=tmp_path, all_skills=True)


def test_install_detects_destination_collision_within_selection(tmp_path):
    _write_skill(tmp_path, "sat_analysis", "foo")
    _write_skill(tmp_path, "sat-analysis", "foo")
    dest = tmp_path / "install-collide"
    with pytest.raises(ValueError, match="collision within selection"):
        install_skills(dest, root=tmp_path, all_skills=True)
    assert not dest.exists()


def test_install_cli_missing_selector_exits_two(tmp_path, capsys):
    with pytest.raises(SystemExit) as exc:
        _run(tmp_path, "--harness", "claude", "--dest", str(tmp_path / "d"))
    assert exc.value.code == 2
    assert "one of the arguments" in capsys.readouterr().err


def test_install_cli_unsupported_harness_exits_two(tmp_path, capsys):
    with pytest.raises(SystemExit) as exc:
        _run(
            tmp_path,
            "--harness",
            "unknown",
            "--dest",
            str(tmp_path / "d"),
            "--all",
        )
    assert exc.value.code == 2
    assert "invalid choice" in capsys.readouterr().err


@pytest.mark.parametrize("harness", ["codex", "hermes"])
def test_install_native_harness_variants(tmp_path, harness):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / f".{harness}" / "skills"
    result = install_skills(dest, root=tmp_path, harness=harness, all_skills=True)
    assert result.harness == harness
    assert result.count == 1
    assert (dest / "cogsec-sat-alpha" / "SKILL.md").is_file()


def test_install_cli_unknown_skill_exits_one(tmp_path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    rc = _run(
        tmp_path,
        "--harness",
        "claude",
        "--dest",
        str(tmp_path / "dest"),
        "--skill",
        "sat.missing",
    )
    assert rc == 1
    assert "unknown skill id" in capsys.readouterr().err


def test_install_cli_help_is_registered(capsys):
    parser = build_parser()
    assert "install" in parser.format_help()
    with pytest.raises(SystemExit) as exc:
        main(["install", "--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    for flag in (
        "--harness",
        "--dest",
        "--all",
        "--group",
        "--skill",
        "--dry-run",
        "claude",
        "codex",
        "hermes",
    ):
        assert flag in out
