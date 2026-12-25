"""Install rendered skills into a harness-native skill directory.

Claude Code, Codex, and Hermes discover skills as direct children of their
skills directory (for example ``.claude/skills/`` or ``.codex/skills/``) with a
kebab-case folder name. This module flattens the library's
``skills/<group>/<slug>/`` tree into that shape, rewriting each installed
``SKILL.md`` frontmatter ``name:`` to the installed folder name. The whole
selection is preflighted before any destination is written: existing
destinations, symlinked sources, unsafe paths, and missing rendered files all
fail before the destination tree is touched.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
import shutil

from cogsecskills.core.loader import discover_skills, skills_root
from cogsecskills.core.paths import (
    contained_path,
    skill_components,
    validate_component,
)
from cogsecskills.core.source_io import read_source
from cogsecskills.core.spec import SkillSpec

#: Harnesses with a flat native skill layout implemented here.
SUPPORTED_INSTALL_HARNESSES: tuple[str, ...] = ("claude", "codex", "hermes")


@dataclass(frozen=True)
class InstallEntry:
    """One skill selected for installation and its destination folder."""

    skill_id: str
    name: str
    source: Path
    path: Path
    skill_md: str


@dataclass(frozen=True)
class InstallResult:
    """Outcome of an install run (or dry-run plan)."""

    harness: str
    dest: Path
    dry_run: bool
    installed: tuple[InstallEntry, ...]

    @property
    def count(self) -> int:
        return len(self.installed)

    def to_dict(self) -> dict[str, object]:
        return {
            "harness": self.harness,
            "dest": str(self.dest),
            "dry_run": self.dry_run,
            "count": self.count,
            "installed": [
                {
                    "skill_id": entry.skill_id,
                    "name": entry.name,
                    "path": str(entry.path),
                }
                for entry in self.installed
            ],
        }


def _validate_harness(harness: str) -> str:
    if harness not in SUPPORTED_INSTALL_HARNESSES:
        allowed = ", ".join(SUPPORTED_INSTALL_HARNESSES)
        raise ValueError(f"unsupported harness {harness!r}; supported: {allowed}")
    return harness


def select_install_skills(
    root: Path | None = None,
    *,
    all_skills: bool = False,
    group: str | None = None,
    skill_ids: Sequence[str] | None = None,
) -> list[SkillSpec]:
    """Return the implemented on-disk skills matching exactly one selector."""
    modes = sum((bool(all_skills), group is not None, bool(skill_ids)))
    if modes != 1:
        raise ValueError("exactly one of --all, --group, or --skill is required")
    specs = discover_skills(root)
    if all_skills:
        selected = list(specs)
        if not selected:
            raise ValueError("no on-disk skills found")
    elif group is not None:
        validate_component(group, "skill group")
        selected = [spec for spec in specs if spec.group == group]
        if not selected:
            raise ValueError(f"no on-disk skills in group: {group}")
    else:
        by_id = {spec.id: spec for spec in specs}
        selected = []
        seen: set[str] = set()
        missing: list[str] = []
        for skill_id in skill_ids or ():
            if skill_id in seen:
                continue
            seen.add(skill_id)
            spec = by_id.get(skill_id)
            if spec is None:
                missing.append(skill_id)
            else:
                selected.append(spec)
        if missing:
            raise ValueError("unknown skill id(s): " + ", ".join(sorted(missing)))
    selected.sort(key=lambda spec: spec.id)
    for spec in selected:
        if not spec.is_implemented:
            raise ValueError(
                f"skill {spec.id} is not implemented (status: {spec.status})"
            )
    return selected


def _install_name(spec: SkillSpec) -> str:
    group, slug = skill_components(spec.id, spec.group)
    return f"cogsec-{group}-{slug}".replace("_", "-").lower()


def _source_files(source_dir: Path) -> list[Path]:
    """Preflight a skill folder and return its regular files in order."""
    files: list[Path] = []
    stack = [source_dir]
    while stack:
        current = stack.pop()
        for child in sorted(current.iterdir()):
            if child.is_symlink():
                raise ValueError(f"symlinked source entry is not allowed: {child}")
            contained_path(source_dir, child.relative_to(source_dir))
            if child.is_dir():
                stack.append(child)
            elif child.is_file():
                files.append(child)
            else:
                raise ValueError(f"unsupported source entry: {child}")
    return files


def _rewrite_frontmatter_name(text: str, name: str) -> str:
    """Replace the first frontmatter ``name:`` line, keeping everything else."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md is missing YAML frontmatter")
    for index in range(1, len(lines)):
        line = lines[index]
        if line.strip() == "---":
            break
        if line.startswith("name:"):
            ending = line[len(line.rstrip("\r\n")) :]
            lines[index] = f"name: {name}{ending}"
            return "".join(lines)
    raise ValueError("SKILL.md frontmatter has no name field")


def _plan_entry(spec: SkillSpec, root: Path | None, dest: Path) -> InstallEntry:
    group, slug = skill_components(spec.id, spec.group)
    tree = skills_root(root)
    source = contained_path(tree, Path(group) / slug)
    for path in (tree, tree / group, source):
        if path.is_symlink():
            raise ValueError(f"symlinked source path is not allowed: {path}")
    if not source.is_dir():
        raise ValueError(f"rendered skill directory is missing: {source}")
    _source_files(source)
    skill_md_path = contained_path(source, "SKILL.md")
    if not skill_md_path.is_file():
        raise ValueError(f"rendered SKILL.md is missing for {spec.id}: {skill_md_path}")
    name = _install_name(spec)
    target = dest / name
    if target.exists() or target.is_symlink():
        raise ValueError(
            f"destination already exists: {target}; review it before installing"
        )
    target = contained_path(dest, name)
    try:
        raw = read_source(skill_md_path)
        rewritten = _rewrite_frontmatter_name(raw, name)
    except ValueError as exc:
        raise ValueError(f"{skill_md_path}: {exc}") from exc
    return InstallEntry(
        skill_id=spec.id,
        name=name,
        source=source,
        path=target,
        skill_md=rewritten,
    )


def install_skills(
    dest: Path | str,
    *,
    root: Path | None = None,
    harness: str = "claude",
    all_skills: bool = False,
    group: str | None = None,
    skill_ids: Sequence[str] | None = None,
    dry_run: bool = False,
) -> InstallResult:
    """Install the selected rendered skills into ``dest`` for ``harness``.

    Preflights every source and destination before writing anything. A
    dry-run returns the same plan without creating ``dest`` or any folder.
    """
    _validate_harness(harness)
    destination = Path(dest)
    if destination.is_symlink():
        raise ValueError(f"destination directory must not be a symlink: {destination}")
    if destination.exists() and not destination.is_dir():
        raise ValueError(f"destination is not a directory: {destination}")
    specs = select_install_skills(
        root,
        all_skills=all_skills,
        group=group,
        skill_ids=skill_ids,
    )
    entries: list[InstallEntry] = []
    seen: set[str] = set()
    for spec in specs:
        entry = _plan_entry(spec, root, destination)
        if entry.name in seen:
            raise ValueError(f"destination collision within selection: {entry.path}")
        seen.add(entry.name)
        entries.append(entry)
    result = InstallResult(
        harness=harness,
        dest=destination,
        dry_run=dry_run,
        installed=tuple(entries),
    )
    if dry_run:
        return result
    destination.mkdir(parents=True, exist_ok=True)
    for entry in result.installed:
        shutil.copytree(entry.source, entry.path)
        (entry.path / "SKILL.md").write_text(entry.skill_md, encoding="utf-8")
    return result


__all__ = [
    "InstallEntry",
    "InstallResult",
    "SUPPORTED_INSTALL_HARNESSES",
    "install_skills",
    "select_install_skills",
]
