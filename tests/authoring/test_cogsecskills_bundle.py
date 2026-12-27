"""Tests for deterministic portable skill bundles."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import zipfile

import pytest
import yaml

from cogsecskills import __version__
from cogsecskills.authoring.bundle import (
    BUNDLE_SCHEMA_VERSION,
    _plan_skill,
    create_bundle,
    render_bundle_text,
)
from cogsecskills.cli import main
from cogsecskills.core.loader import load_skill


def _write_skill(
    root: Path,
    group: str,
    slug: str,
    *,
    include_skill_md: bool = True,
) -> Path:
    skill_id = f"{group}.{slug}"
    folder = root / "skills" / group / slug
    (folder / "harness").mkdir(parents=True)
    (folder / "skill.yaml").write_text(
        yaml.safe_dump(
            {
                "id": skill_id,
                "name": f"Skill {slug}",
                "group": group,
                "status": "implemented",
                "summary": "A demo bundle skill.",
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    if include_skill_md:
        (folder / "SKILL.md").write_text(
            f"---\nname: {skill_id}\ndescription: Bundle demo.\n---\n\n# Bundle Demo\n",
            encoding="utf-8",
        )
    (folder / "workflow.md").write_text("workflow body\n", encoding="utf-8")
    (folder / "harness" / "claude.adapter.md").write_text(
        "adapter body\n", encoding="utf-8"
    )
    return folder


def test_bundle_all_is_deterministic_and_manifest_matches_zip(tmp_path: Path):
    _write_skill(tmp_path, "sat", "alpha")
    _write_skill(tmp_path, "osint_integrity", "gamma")
    dest = tmp_path / "out" / "nested" / "bundle.zip"
    result = create_bundle(dest, root=tmp_path, all_skills=True)

    assert result.dry_run is False
    assert result.count == 2
    assert result.skill_files == 8
    assert result.archive_entries == 10
    assert result.archive_bytes == dest.stat().st_size
    assert result.sha256 is not None and len(result.sha256) == 64
    assert [skill.skill_id for skill in result.skills] == [
        "osint_integrity.gamma",
        "sat.alpha",
    ]
    payload = result.to_dict()
    assert payload["count"] == 2
    assert payload["files"] == 10
    assert payload["sha256"] == result.sha256
    assert [row["path"] for row in payload["skills"]] == [
        "skills/osint_integrity/gamma",
        "skills/sat/alpha",
    ]

    with zipfile.ZipFile(dest) as archive:
        names = archive.namelist()
        assert "bundle.json" in names and "README.md" in names
        assert names[:4] == [
            "skills/osint_integrity/gamma/SKILL.md",
            "skills/osint_integrity/gamma/harness/claude.adapter.md",
            "skills/osint_integrity/gamma/skill.yaml",
            "skills/osint_integrity/gamma/workflow.md",
        ]
        manifest = json.loads(archive.read("bundle.json"))
        assert manifest["schema_version"] == BUNDLE_SCHEMA_VERSION
        assert manifest["generator"] == "cogsecskills"
        assert manifest["version"] == __version__
        assert manifest["selection"] == {"kind": "all"}
        assert manifest["skill_count"] == 2
        assert manifest["skill_files"] == 8
        assert manifest["archive_entries"] == 10
        assert [row["id"] for row in manifest["skills"]] == [
            "osint_integrity.gamma",
            "sat.alpha",
        ]
        for skill in manifest["skills"]:
            assert skill["file_count"] == len(skill["files"]) == 4
            for row in skill["files"]:
                data = archive.read(f"{skill['path']}/{row['path']}")
                assert row["bytes"] == len(data)
                assert row["sha256"] == hashlib.sha256(data).hexdigest()
        readme = archive.read("README.md").decode("utf-8")
        assert f"CogSecSkills v{__version__}" in readme
        assert "**2** rendered skill(s)" in readme
        assert "sat.alpha" in readme and "osint_integrity.gamma" in readme
        assert "no runtime certification" in readme
        for info in archive.infolist():
            assert info.date_time == (1980, 1, 1, 0, 0, 0)

    second = create_bundle(
        tmp_path / "out" / "second.zip", root=tmp_path, all_skills=True
    )
    assert second.sha256 == result.sha256
    assert (tmp_path / "out" / "second.zip").read_bytes() == dest.read_bytes()


def test_bundle_group_and_skill_selection(tmp_path: Path):
    _write_skill(tmp_path, "sat", "alpha")
    _write_skill(tmp_path, "sat", "beta")
    _write_skill(tmp_path, "context", "gamma")

    group_bundle = tmp_path / "group.zip"
    result = create_bundle(group_bundle, root=tmp_path, group="sat")
    assert [skill.skill_id for skill in result.skills] == ["sat.alpha", "sat.beta"]
    with zipfile.ZipFile(group_bundle) as archive:
        manifest = json.loads(archive.read("bundle.json"))
        assert manifest["selection"] == {"kind": "group", "group": "sat"}
        readme = archive.read("README.md").decode("utf-8")
        assert "for group `sat`" in readme

    skills_bundle = tmp_path / "skills.zip"
    result = create_bundle(
        skills_bundle,
        root=tmp_path,
        skill_ids=["sat.alpha", "context.gamma", "sat.alpha"],
    )
    assert [skill.skill_id for skill in result.skills] == [
        "context.gamma",
        "sat.alpha",
    ]
    with zipfile.ZipFile(skills_bundle) as archive:
        manifest = json.loads(archive.read("bundle.json"))
        assert manifest["selection"] == {
            "kind": "skills",
            "skill_ids": ["context.gamma", "sat.alpha"],
        }
        readme = archive.read("README.md").decode("utf-8")
        assert "for an explicit skill selection" in readme

    with pytest.raises(ValueError, match="exactly one of --all, --group, or --skill"):
        create_bundle(tmp_path / "none.zip", root=tmp_path)
    with pytest.raises(ValueError, match="unknown skill id"):
        create_bundle(
            tmp_path / "missing.zip", root=tmp_path, skill_ids=["sat.missing"]
        )
    with pytest.raises(ValueError, match="no on-disk skills in group"):
        create_bundle(tmp_path / "bad-group.zip", root=tmp_path, group="missing")


def test_bundle_dry_run_and_cli_modes(tmp_path: Path, capsys):
    _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "dry" / "bundle.zip"
    result = create_bundle(dest, root=tmp_path, all_skills=True, dry_run=True)
    assert result.dry_run is True
    assert result.archive_bytes is None and result.sha256 is None
    assert result.count == 1 and result.skill_files == 4 and result.archive_entries == 6
    assert not dest.exists() and not dest.parent.exists()
    text = render_bundle_text(result)
    assert text.startswith("planned 1 skill(s), 4 skill file(s) (6 archive entries)")
    assert "sha256" not in text

    assert (
        main(
            [
                "--root",
                str(tmp_path),
                "bundle",
                "--dest",
                str(dest),
                "--all",
                "--dry-run",
            ]
        )
        == 0
    )
    assert "planned 1 skill(s)" in capsys.readouterr().out
    assert not dest.exists()

    assert (
        main(
            [
                "--root",
                str(tmp_path),
                "bundle",
                "--dest",
                str(dest),
                "--all",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["dry_run"] is False
    assert payload["count"] == 1
    assert payload["files"] == 6
    assert payload["bytes"] == dest.stat().st_size
    assert len(payload["sha256"]) == 64

    assert main(["--root", str(tmp_path), "bundle", "--dest", str(dest), "--all"]) == 1
    assert "destination already exists" in capsys.readouterr().err


def test_bundle_overwrite_and_preflight_rejections(tmp_path: Path, capsys):
    alpha = _write_skill(tmp_path, "sat", "alpha")
    dest = tmp_path / "existing.zip"
    first = create_bundle(dest, root=tmp_path, all_skills=True)
    first_bytes = dest.read_bytes()

    (alpha / "workflow.md").write_text("updated workflow\n", encoding="utf-8")
    with pytest.raises(ValueError, match="destination already exists"):
        create_bundle(dest, root=tmp_path, all_skills=True)
    assert dest.read_bytes() == first_bytes

    second = create_bundle(dest, root=tmp_path, all_skills=True, overwrite=True)
    assert second.sha256 != first.sha256
    assert dest.read_bytes() != first_bytes
    assert (
        main(
            [
                "--root",
                str(tmp_path),
                "bundle",
                "--dest",
                str(dest),
                "--all",
                "--force",
            ]
        )
        == 0
    )
    assert "bundled 1 skill(s)" in capsys.readouterr().out

    target = tmp_path / "target.zip"
    target.write_text("target\n", encoding="utf-8")
    link = tmp_path / "link.zip"
    link.symlink_to(target)
    with pytest.raises(ValueError, match="must not be a symlink"):
        create_bundle(link, root=tmp_path, all_skills=True)
    directory = tmp_path / "directory.zip"
    directory.mkdir()
    with pytest.raises(ValueError, match="not a regular file"):
        create_bundle(directory, root=tmp_path, all_skills=True)

    missing_md = _write_skill(tmp_path, "sat", "beta", include_skill_md=False)
    with pytest.raises(ValueError, match="rendered SKILL.md is missing"):
        create_bundle(
            tmp_path / "missing-md.zip", root=tmp_path, skill_ids=["sat.beta"]
        )

    symlink_entry = alpha / "linked.md"
    symlink_entry.symlink_to(missing_md / "workflow.md")
    with pytest.raises(ValueError, match="symlinked source entry is not allowed"):
        create_bundle(tmp_path / "symlink-entry.zip", root=tmp_path, all_skills=True)
    symlink_entry.unlink()

    outside = tmp_path / "outside"
    outside_skill = _write_skill(outside, "sat", "gamma")
    symlink_source = tmp_path / "skills" / "sat" / "gamma"
    symlink_source.symlink_to(outside_skill, target_is_directory=True)
    outside_spec = load_skill(outside_skill / "skill.yaml")
    with pytest.raises(ValueError, match="symlinked source path is not allowed"):
        _plan_skill(outside_spec, tmp_path)
    symlink_source.unlink()

    fifo = _write_skill(tmp_path, "sat", "delta")
    pipe = fifo / "pipe"
    try:
        os.mkfifo(pipe)
    except (AttributeError, OSError):  # pragma: no cover - platform capability
        pytest.skip("named pipe creation is unavailable")
    with pytest.raises(ValueError, match="unsupported source entry"):
        create_bundle(tmp_path / "fifo.zip", root=tmp_path, skill_ids=["sat.delta"])
