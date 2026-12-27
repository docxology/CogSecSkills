"""Create deterministic portable zip bundles of rendered skills.

A bundle is an offline handoff artifact: it packages selected rendered skill
folders with a machine-readable manifest and a short README. It is not a
release archive and does not change the source tree or any installed harness.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
import zipfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from cogsecskills import __version__
from cogsecskills.authoring.install import select_install_skills
from cogsecskills.core.loader import skills_root
from cogsecskills.core.paths import contained_path, skill_components
from cogsecskills.core.spec import SkillSpec

BUNDLE_SCHEMA_VERSION = 1
BUNDLE_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
_ZIP_READ_BYTES = 65536


@dataclass(frozen=True)
class BundleSkill:
    """One selected skill in a bundle result."""

    skill_id: str
    name: str
    group: str
    path: str
    file_count: int

    def to_dict(self) -> dict[str, object]:
        return {
            "skill_id": self.skill_id,
            "name": self.name,
            "group": self.group,
            "path": self.path,
            "files": self.file_count,
        }


@dataclass(frozen=True)
class BundleResult:
    """Outcome of creating (or dry-running) a portable skill bundle."""

    dest: Path
    dry_run: bool
    skills: tuple[BundleSkill, ...]
    skill_files: int
    archive_entries: int
    archive_bytes: int | None
    sha256: str | None

    @property
    def count(self) -> int:
        return len(self.skills)

    def to_dict(self) -> dict[str, object]:
        return {
            "dest": str(self.dest),
            "dry_run": self.dry_run,
            "count": self.count,
            "skill_files": self.skill_files,
            "files": self.archive_entries,
            "bytes": self.archive_bytes,
            "sha256": self.sha256,
            "skills": [skill.to_dict() for skill in self.skills],
        }


@dataclass(frozen=True)
class _BundlePlan:
    spec: SkillSpec
    group: str
    path: str
    files: tuple[tuple[str, Path], ...]


def _bundle_source_files(source: Path) -> tuple[tuple[str, Path], ...]:
    """Return regular skill files in deterministic relative-path order."""
    files: list[tuple[str, Path]] = []
    stack = [source]
    while stack:
        current = stack.pop()
        for child in sorted(current.iterdir()):
            if child.is_symlink():
                raise ValueError(f"symlinked source entry is not allowed: {child}")
            relative = child.relative_to(source)
            contained_path(source, relative)
            if child.is_dir():
                stack.append(child)
            elif child.is_file():
                files.append((relative.as_posix(), child))
            else:
                raise ValueError(f"unsupported source entry: {child}")
    files.sort(key=lambda item: item[0])
    return tuple(files)


def _plan_skill(spec: SkillSpec, root: Path | None) -> _BundlePlan:
    group, slug = skill_components(spec.id, spec.group)
    tree = skills_root(root)
    group_dir = tree / group
    source = group_dir / slug
    for path in (tree, group_dir, source):
        if path.is_symlink():
            raise ValueError(f"symlinked source path is not allowed: {path}")
    source = contained_path(tree, Path(group) / slug)
    if not source.is_dir():
        raise ValueError(f"rendered skill directory is missing: {source}")
    if not contained_path(source, "SKILL.md").is_file():
        raise ValueError(f"rendered SKILL.md is missing for {spec.id}: {source}")
    files = _bundle_source_files(source)
    return _BundlePlan(
        spec=spec,
        group=group,
        path=f"skills/{group}/{slug}",
        files=files,
    )


def _zip_info(name: str) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=BUNDLE_TIMESTAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    return info


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(_ZIP_READ_BYTES), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _selection_payload(
    plans: Sequence[_BundlePlan],
    *,
    all_skills: bool,
    group: str | None,
) -> dict[str, object]:
    if all_skills:
        return {"kind": "all"}
    if group is not None:
        return {"kind": "group", "group": group}
    return {
        "kind": "skills",
        "skill_ids": sorted({plan.spec.id for plan in plans}),
    }


def _render_readme(
    plans: Sequence[_BundlePlan],
    skill_files: int,
    selection: dict[str, object],
) -> str:
    kind = selection["kind"]
    detail = ""
    if kind == "group":
        detail = f" for group `{selection['group']}`"
    elif kind == "skills":
        detail = " for an explicit skill selection"
    lines = [
        "# CogSecSkills portable skill bundle",
        "",
        f"This bundle was generated by `cogsecskills bundle` for CogSecSkills "
        f"v{__version__}{detail}.",
        "",
        f"It contains **{len(plans)}** rendered skill(s) and **{skill_files}** skill "
        "file(s). It is a portable copy of rendered skill folders, not a release "
        "archive; the canonical definitions, tests, and registry remain in the "
        "CogSecSkills repository.",
        "",
        "## Layout",
        "",
        "- `bundle.json` — machine-readable manifest with per-file sizes and "
        "SHA-256 hashes.",
        "- `skills/<group>/<slug>/` — rendered skill folders with `SKILL.md`, "
        "`workflow.md`, `skill.yaml`, and harness adapters.",
        "",
        "## Skills in this bundle",
        "",
        "| Skill | Name | Group | Path |",
        "|---|---|---|---|",
    ]
    for plan in plans:
        lines.append(
            f"| `{plan.spec.id}` | {plan.spec.name} | `{plan.group}` | `{plan.path}` |"
        )
    lines.extend(
        [
            "",
            "## Verification and use",
            "",
            "Read `bundle.json` for the exact file inventory and SHA-256 digests. "
            "Use each skill's `SKILL.md` as its entry point; the bundle does not "
            "install into a harness or execute any skill.",
            "",
            "Boundary: deterministic packaging of rendered defensive skill text "
            "only; no runtime certification, model evaluation, or field-effectiveness "
            "claim is implied.",
        ]
    )
    return "\n".join(lines) + "\n"


def _write_archive(
    path: Path,
    plans: Sequence[_BundlePlan],
    selection: dict[str, object],
) -> None:
    manifest_skills: list[dict[str, object]] = []
    skill_files = 0
    with zipfile.ZipFile(path, "w") as archive:
        for plan in plans:
            file_rows: list[dict[str, object]] = []
            for relative, source_path in plan.files:
                data = source_path.read_bytes()
                archive_name = f"{plan.path}/{relative}"
                archive.writestr(_zip_info(archive_name), data)
                file_rows.append(
                    {
                        "path": relative,
                        "bytes": len(data),
                        "sha256": _sha256_bytes(data),
                    }
                )
                skill_files += 1
            manifest_skills.append(
                {
                    "id": plan.spec.id,
                    "name": plan.spec.name,
                    "group": plan.group,
                    "path": plan.path,
                    "file_count": len(file_rows),
                    "files": file_rows,
                }
            )
        manifest = {
            "schema_version": BUNDLE_SCHEMA_VERSION,
            "generator": "cogsecskills",
            "version": __version__,
            "selection": selection,
            "skill_count": len(plans),
            "skill_files": skill_files,
            "archive_entries": skill_files + 2,
            "skills": manifest_skills,
        }
        manifest_text = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
        archive.writestr(_zip_info("bundle.json"), manifest_text.encode("utf-8"))
        readme_text = _render_readme(plans, skill_files, selection)
        archive.writestr(_zip_info("README.md"), readme_text.encode("utf-8"))


def create_bundle(
    dest: Path | str,
    *,
    root: Path | None = None,
    all_skills: bool = False,
    group: str | None = None,
    skill_ids: Sequence[str] | None = None,
    dry_run: bool = False,
    overwrite: bool = False,
) -> BundleResult:
    """Create a deterministic zip bundle for exactly one skill selection.

    Preflights every selected skill and the destination before writing. Dry-run
    performs the same planning without creating directories or a zip file.
    """
    destination = Path(dest)
    if destination.is_symlink():
        raise ValueError(f"destination must not be a symlink: {destination}")
    if destination.exists():
        if not destination.is_file():
            raise ValueError(f"destination is not a regular file: {destination}")
        if not overwrite:
            raise ValueError(
                f"destination already exists: {destination}; use --force to replace it"
            )
    specs = select_install_skills(
        root,
        all_skills=all_skills,
        group=group,
        skill_ids=skill_ids,
    )
    plans = tuple(_plan_skill(spec, root) for spec in specs)
    skill_files = sum(len(plan.files) for plan in plans)
    archive_entries = skill_files + 2
    result_skills = tuple(
        BundleSkill(
            skill_id=plan.spec.id,
            name=plan.spec.name,
            group=plan.group,
            path=plan.path,
            file_count=len(plan.files),
        )
        for plan in plans
    )
    if dry_run:
        return BundleResult(
            dest=destination,
            dry_run=True,
            skills=result_skills,
            skill_files=skill_files,
            archive_entries=archive_entries,
            archive_bytes=None,
            sha256=None,
        )
    selection = _selection_payload(plans, all_skills=all_skills, group=group)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        dir=destination.parent, prefix=".cogsec-bundle-"
    ) as temp_dir:
        temp_path = Path(temp_dir) / "bundle.zip"
        _write_archive(temp_path, plans, selection)
        temp_path.replace(destination)
    return BundleResult(
        dest=destination,
        dry_run=False,
        skills=result_skills,
        skill_files=skill_files,
        archive_entries=archive_entries,
        archive_bytes=destination.stat().st_size,
        sha256=_sha256_file(destination),
    )


def render_bundle_text(result: BundleResult) -> str:
    """Render a bundle result as concise terminal text."""
    verb = "planned" if result.dry_run else "bundled"
    first = (
        f"{verb} {result.count} skill(s), {result.skill_files} skill file(s) "
        f"({result.archive_entries} archive entries) -> {result.dest}"
    )
    if result.dry_run:
        return first
    return f"{first}\nbytes: {result.archive_bytes}\nsha256: {result.sha256}"


__all__ = [
    "BUNDLE_SCHEMA_VERSION",
    "BundleResult",
    "BundleSkill",
    "create_bundle",
    "render_bundle_text",
]
