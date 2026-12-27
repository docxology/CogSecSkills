"""Command-line interface for the CogSecSkills runner.

Thin orchestrator over the library API. Logic lives in the core, authoring, quality, artifacts, and runtime packages;
this file only parses arguments, calls them, and prints results.

Usage::

    python -m cogsecskills list [--group G] [--status S]
    python -m cogsecskills show <skill-id> [--markdown]
    python -m cogsecskills validate
    python -m cogsecskills report
    python -m cogsecskills route "free text need" [--group G] [--limit N] [--details]
    python -m cogsecskills plan "free text need" [--group G] [--limit N] [--related-limit N] [--format F]
    python -m cogsecskills brief "free text need" [--group G] [--limit N] [--playbook-limit N] [--format F]
    python -m cogsecskills playbooks [query] [--group G] [--id ID] [--skill SKILL_ID] [--limit N] [--check|--coverage] [--format F]
    python -m cogsecskills search "free text query" [--group G] [--limit N]
    python -m cogsecskills related <skill-id> [--limit N] [--format F]
    python -m cogsecskills graph [--group G | --skill ID] [--format text|json|mermaid|dot]
    python -m cogsecskills graph --write|--check
    python -m cogsecskills check
    python -m cogsecskills catalogue --markdown [--output docs/catalogue.md]
    python -m cogsecskills doctor
    python -m cogsecskills definitions --write|--check
    python -m cogsecskills scenarios [--check]
    python -m cogsecskills examples --write|--check
    python -m cogsecskills evals --write|--check
    python -m cogsecskills dashboard --write|--check
    python -m cogsecskills scorecard --write|--check [--format text|json]
    python -m cogsecskills release-metadata --write|--check
    python -m cogsecskills manuscript-assets --write|--check
    python -m cogsecskills [--root PATH] scaffold <skill-id>
    python -m cogsecskills author <definition.(json|yaml)>
    python -m cogsecskills author-batch [--keep-defs]
    python -m cogsecskills install --harness {claude,codex,hermes} --dest DIR (--all | --group GROUP | --skill ID [--skill ID ...]) [--dry-run] [--format F]
    python -m cogsecskills bundle --dest FILE.zip (--all | --group GROUP | --skill ID [--skill ID ...]) [--dry-run] [--force] [--format F]
    python -m cogsecskills eval-live --harness H [--scenario ID] [--mode M]
    python -m cogsecskills export
    python -m cogsecskills stats
    python -m cogsecskills groups [--format F]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from cogsecskills.artifacts.dashboard import check_dashboard, write_dashboard
from cogsecskills.artifacts.evals import check_evals, write_evals
from cogsecskills.artifacts.examples import check_examples, write_examples
from cogsecskills.artifacts.manuscript_assets import check_assets, write_assets
from cogsecskills.artifacts.release_metadata import (
    check_release_metadata,
    check_release_policy,
    write_release_metadata,
)
from cogsecskills.artifacts.scenarios import (
    check_scenarios,
    routing_report,
    scenario_summary,
)
from cogsecskills.authoring.author import (
    author_batch,
    load_definition_file,
    render_definition,
)
from cogsecskills.authoring.bundle import create_bundle, render_bundle_text
from cogsecskills.authoring.definitions import (
    check_definitions,
    load_definitions,
    write_definitions,
)
from cogsecskills.authoring.install import (
    SUPPORTED_INSTALL_HARNESSES,
    install_skills,
)
from cogsecskills.authoring.relations import EntriesInput, related_skill_map
from cogsecskills.authoring.scaffold import scaffold_skill
from cogsecskills.core.config import load_config
from cogsecskills.core.loader import discover_skills, skills_root
from cogsecskills.core.locate import resolve_root
from cogsecskills.core.paths import contained_path, skill_components
from cogsecskills.core.registry import load_registry
from cogsecskills.core.spec import SkillSpec
from cogsecskills.quality.briefs import (
    DEFAULT_BRIEF_LIMIT,
    DEFAULT_BRIEF_PLAYBOOK_LIMIT,
    build_brief,
    render_brief_text,
)
from cogsecskills.quality.checks import run_library_checks
from cogsecskills.quality.graph import (
    build_graph,
    check_graph,
    render_graph_dot,
    render_graph_mermaid,
    render_graph_text,
    select_graph,
    write_graph,
)
from cogsecskills.quality.insights import (
    DEFAULT_ROUTE_LIMIT,
    DEFAULT_SEARCH_LIMIT,
    doctor,
    library_stats,
    render_catalogue_markdown,
    route_query,
    search_library,
)
from cogsecskills.quality.playbooks import (
    DEFAULT_PLAYBOOK_LIMIT,
    check_playbooks,
    match_playbooks,
    playbook_by_id,
    playbook_coverage,
    playbooks_for_skill,
    playbook_summary,
    playbooks_for_query,
    render_playbook_text,
)
from cogsecskills.quality.scorecard import (
    build_scorecard,
    check_scorecard,
    scorecard_summary,
    write_scorecard,
)
from cogsecskills.runtime_eval import (
    MODES,
    format_report,
    run_live_eval,
)
from cogsecskills.quality.validate import (
    ValidationResult,
    conformance_report,
    validate_library,
)

from . import __version__


def _print_validation(result: ValidationResult) -> None:
    """Print one line per validation issue (shared by validate and doctor)."""
    for issue in result.issues:
        print(f"{issue.severity.upper():7}  {issue.skill_id:40}  {issue.message}")


def _cmd_list(args: argparse.Namespace) -> int:
    registry = load_registry(args.root)
    rows = registry.entries
    if args.group:
        rows = tuple(e for e in rows if e.group == args.group)
    if args.status:
        rows = tuple(e for e in rows if e.status == args.status)
    if args.limit is not None:
        rows = rows[: args.limit]
    if args.format == "json":
        payload = {
            "count": len(rows),
            "total": len(registry),
            "status_counts": registry.status_counts(),
            "skills": [
                {"id": e.id, "name": e.name, "group": e.group, "status": e.status}
                for e in rows
            ],
        }
        print(json.dumps(payload, indent=2))
        return 0
    for entry in rows:
        print(f"{entry.status:11}  {entry.id:48}  {entry.name}")
    print(
        f"\n{len(rows)} of {len(registry)} skill areas "
        f"({', '.join(f'{k}={v}' for k, v in registry.status_counts().items())})"
    )
    return 0


def _cmd_show(args: argparse.Namespace) -> int:
    if getattr(args, "markdown", False):
        for spec in discover_skills(args.root):
            if spec.id == args.skill_id:
                group, slug = skill_components(spec.id, spec.group)
                path = contained_path(
                    skills_root(args.root), Path(group) / slug / "SKILL.md"
                )
                print(path.read_text(encoding="utf-8"), end="")
                return 0
        print(f"skill {args.skill_id} has no rendered SKILL.md")
        return 1
    for spec in discover_skills(args.root):
        if spec.id == args.skill_id:
            print(json.dumps(_spec_dict(spec), indent=2))
            return 0
    registry = load_registry(args.root)
    entry = registry.get(args.skill_id)
    if entry is not None:
        if entry.status == "implemented":
            print(
                json.dumps(
                    {"id": entry.id, "error": "implemented skill is missing on disk"}
                )
            )
            return 1
        print(json.dumps({**entry.__dict__, "note": "not yet built on disk"}, indent=2))
        return 0
    print(json.dumps({"error": f"unknown skill id: {args.skill_id}"}))
    return 1


def _cmd_validate(args: argparse.Namespace) -> int:
    config = load_config(args.root)
    result = validate_library(args.root, harnesses=config.harnesses)
    if getattr(args, "format", "text") == "json":
        print(
            json.dumps(
                {
                    "ok": result.ok,
                    "errors": len(result.errors),
                    "warnings": len(result.warnings),
                    "issues": [
                        {
                            "severity": issue.severity,
                            "skill_id": issue.skill_id,
                            "message": issue.message,
                        }
                        for issue in result.issues
                    ],
                },
                indent=2,
            )
        )
        return 0 if result.ok else 1
    _print_validation(result)
    print(f"\n{len(result.errors)} error(s), {len(result.warnings)} warning(s)")
    return 0 if result.ok else 1


def _skill_relative_doc(spec: SkillSpec) -> str:
    group, slug = skill_components(spec.id, spec.group)
    return f"skills/{group}/{slug}/SKILL.md"


def _cmd_route(args: argparse.Namespace) -> int:
    matches = route_query(
        args.query,
        root=args.root,
        limit=args.limit,
        group=getattr(args, "group", None),
    )
    if not matches:
        if args.format == "json":
            print(json.dumps({"query": args.query, "matches": [], "count": 0}))
            return 0
        print(f"no skill matches: {args.query!r}")
        return 1
    if args.format == "json":
        rows = []
        for spec, score in matches:
            row: dict[str, object] = {
                "skill_id": spec.id,
                "name": spec.name,
                "group": spec.group,
                "score": score,
            }
            if getattr(args, "details", False):
                row.update(
                    {
                        "path": _skill_relative_doc(spec),
                        "summary": spec.summary,
                        "triggers": list(spec.triggers),
                    }
                )
            rows.append(row)
        payload = {"query": args.query, "count": len(matches), "matches": rows}
        print(json.dumps(payload, indent=2))
        return 0
    print(f"skills matching {args.query!r}:")
    for spec, score in matches:
        print(f"  [{score:3}] {spec.id:48}  {spec.name}")
        if getattr(args, "details", False):
            print(f"        group: {spec.group} · path: {_skill_relative_doc(spec)}")
            print(f"        {spec.summary}")
    return 0


def _cmd_search(args: argparse.Namespace) -> int:
    hits = search_library(
        args.query, root=args.root, group=args.group, limit=args.limit
    )
    if args.format == "json":
        payload = {
            "query": args.query,
            "count": len(hits),
            "matches": [
                {
                    "skill_id": hit.spec.id,
                    "name": hit.spec.name,
                    "group": hit.spec.group,
                    "score": hit.score,
                    "matched_fields": list(hit.matched_fields),
                    "summary": hit.spec.summary,
                    "path": _skill_relative_doc(hit.spec),
                }
                for hit in hits
            ],
        }
        print(json.dumps(payload, indent=2))
        return 0
    if not hits:
        print(f"no skill matches: {args.query!r}")
        return 1
    print(f"search results for {args.query!r}:")
    for hit in hits:
        fields = ", ".join(hit.matched_fields)
        print(f"  [{hit.score:3}] {hit.spec.id:48}  {hit.spec.name}")
        print(f"        matched: {fields} · path: {_skill_relative_doc(hit.spec)}")
    return 0


def _cmd_related(args: argparse.Namespace) -> int:
    definitions = load_definitions(args.root)
    if args.skill_id not in definitions:
        print(f"unknown skill id: {args.skill_id}", file=sys.stderr)
        return 1
    relation_map = related_skill_map(definitions, load_registry(args.root).entries)
    related = relation_map.get(args.skill_id, ())
    if args.limit is not None:
        related = related[: args.limit]
    specs = {spec.id: spec for spec in discover_skills(args.root)}
    rows = []
    for related_id, name in related:
        spec = specs.get(related_id)
        rows.append(
            {
                "skill_id": related_id,
                "name": name,
                "group": spec.group
                if spec is not None
                else related_id.split(".", 1)[0],
                "summary": spec.summary if spec is not None else "",
                "path": _skill_relative_doc(spec) if spec is not None else "",
            }
        )
    if args.format == "json":
        payload = {
            "skill_id": args.skill_id,
            "count": len(rows),
            "related": rows,
        }
        print(json.dumps(payload, indent=2))
        return 0
    if not rows:
        print(f"no related skills for {args.skill_id}")
        return 0
    print(f"skills related to {args.skill_id}:")
    for row in rows:
        print(f"  {row['skill_id']:48}  {row['name']}")
        print(f"        {row['path']}")
    return 0


def _related_rows(
    skill_id: str,
    definitions: dict[str, dict],
    registry_entries: EntriesInput,
    specs: dict[str, SkillSpec],
    limit: int | None = None,
) -> list[dict[str, str]]:
    relation_map = related_skill_map(definitions, registry_entries)
    related = relation_map.get(skill_id, ())
    if limit is not None:
        related = related[:limit]
    rows: list[dict[str, str]] = []
    for related_id, name in related:
        spec = specs.get(related_id)
        rows.append(
            {
                "skill_id": related_id,
                "name": name,
                "group": spec.group
                if spec is not None
                else related_id.split(".", 1)[0],
                "summary": spec.summary if spec is not None else "",
                "path": _skill_relative_doc(spec) if spec is not None else "",
            }
        )
    return rows


def _cmd_plan(args: argparse.Namespace) -> int:
    matches = route_query(
        args.query,
        root=args.root,
        limit=args.limit,
        group=getattr(args, "group", None),
    )
    if not matches:
        if args.format == "json":
            print(
                json.dumps(
                    {"query": args.query, "count": 0, "seeds": []},
                    indent=2,
                )
            )
            return 0
        print(f"no skill matches: {args.query!r}")
        return 1
    definitions = load_definitions(args.root)
    registry = load_registry(args.root)
    specs = {spec.id: spec for spec in discover_skills(args.root)}
    seeds: list[dict[str, Any]] = []
    for spec, score in matches:
        seeds.append(
            {
                "skill_id": spec.id,
                "name": spec.name,
                "group": spec.group,
                "score": score,
                "path": _skill_relative_doc(spec),
                "summary": spec.summary,
                "related": _related_rows(
                    spec.id,
                    definitions,
                    registry.entries,
                    specs,
                    args.related_limit,
                ),
            }
        )
    if args.format == "json":
        print(
            json.dumps(
                {"query": args.query, "count": len(seeds), "seeds": seeds},
                indent=2,
            )
        )
        return 0
    print(f"plan for {args.query!r}:")
    for index, seed in enumerate(seeds, start=1):
        print(f"  {index}. {seed['skill_id']} — {seed['name']} (score {seed['score']})")
        print(f"     path: {seed['path']}")
        print(f"     {seed['summary']}")
        if seed["related"]:
            print("     next:")
            for item in seed["related"]:
                print(f"       - {item['skill_id']} — {item['name']}  ({item['path']})")
    return 0


def _cmd_brief(args: argparse.Namespace) -> int:
    brief = build_brief(
        args.query,
        root=args.root,
        limit=args.limit,
        playbook_limit=args.playbook_limit,
        group=getattr(args, "group", None),
    )
    if args.format == "json":
        print(json.dumps(brief, indent=2))
        return 0
    print(render_brief_text(brief))
    if not brief["seeds"] and not brief["playbooks"]:
        return 1
    return 0


def _cmd_graph(args: argparse.Namespace) -> int:
    if args.write:
        result = write_graph(args.root)
        print(
            "wrote skill handoff graph: "
            f"{result['skills']} skills, {result['edges']} edges, "
            f"{result['cross_group_edges']} cross-group, "
            f"{result['markdown']}, {result['data']}"
        )
        return 0
    if args.check:
        findings = check_graph(args.root)
        if findings:
            for finding in findings:
                print(f"GRAPH  {finding}")
            print(f"\n{len(findings)} graph issue(s)")
            return 1
        print("skill handoff graph is current")
        return 0
    view = select_graph(
        build_graph(args.root),
        group=getattr(args, "group", None),
        skill=getattr(args, "skill", None),
    )
    if args.format == "json":
        print(json.dumps(view, indent=2))
    elif args.format == "mermaid":
        print(render_graph_mermaid(view))
    elif args.format == "dot":
        print(render_graph_dot(view))
    else:
        print(render_graph_text(view))
    return 0


def _cmd_bundle(args: argparse.Namespace) -> int:
    result = create_bundle(
        args.dest,
        root=args.root,
        all_skills=args.all,
        group=args.group,
        skill_ids=args.skills,
        dry_run=args.dry_run,
        overwrite=args.force,
    )
    if args.format == "json":
        print(json.dumps(result.to_dict(), indent=2))
    else:
        print(render_bundle_text(result))
    return 0


def _cmd_playbooks(args: argparse.Namespace) -> int:
    if getattr(args, "check", False):
        findings = check_playbooks(args.root)
        if args.format == "json":
            print(
                json.dumps(
                    {"ok": not findings, "findings": findings},
                    indent=2,
                )
            )
            return 0 if not findings else 1
        if findings:
            for finding in findings:
                print(f"FAIL  {finding}")
            return 1
        summary = playbook_summary(args.root)
        coverage = playbook_coverage(args.root)
        print(
            "playbook registry is current: "
            f"{summary['count']} playbooks across {summary['groups']} groups; "
            f"{summary['steps']} steps; "
            f"{summary['skills']}/{summary['skills_total']} skills covered; "
            f"minimum {coverage['min_memberships']} memberships; "
            f"{coverage['cross_group_playbooks']} cross-group playbooks"
        )
        return 0
    if getattr(args, "coverage", False):
        coverage = playbook_coverage(args.root)
        if args.format == "json":
            print(json.dumps(coverage, indent=2))
            return 0
        print(
            f"playbook coverage: {coverage['covered']}/{coverage['total']} "
            "implemented skills"
        )
        print(
            f"minimum memberships: {coverage['min_memberships']}; "
            f"cross-group playbooks: {coverage['cross_group_playbooks']}"
        )
        for group, stats in sorted(coverage["by_group"].items()):
            print(
                f"  {group:24} {stats['covered']:3}/{stats['total']:3}  "
                f"missing {len(stats['missing'])}"
            )
        if coverage["missing"]:
            print("missing: " + ", ".join(coverage["missing"]))
        if coverage["below_minimum"]:
            print(f"below minimum memberships: {', '.join(coverage['below_minimum'])}")
        return 0
    skill_id = getattr(args, "skill", None)
    if skill_id:
        registry = load_registry(args.root)
        entry = registry.get(skill_id)
        if entry is None or entry.status != "implemented":
            print(f"unknown skill id: {skill_id}", file=sys.stderr)
            return 1
        try:
            memberships = playbooks_for_skill(skill_id, args.root)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        if args.format == "json":
            payload = {
                "skill_id": skill_id,
                "count": len(memberships),
                "playbooks": [
                    {
                        "id": playbook.id,
                        "title": playbook.title,
                        "group": playbook.group,
                        "step_numbers": list(positions),
                    }
                    for playbook, positions in memberships
                ],
            }
            print(json.dumps(payload, indent=2))
            return 0
        if not memberships:
            print(f"no playbooks include skill {skill_id}")
            return 1
        for playbook, positions in memberships:
            steps = ", ".join(str(position) for position in positions)
            print(
                f"{playbook.id:32}  {playbook.group:22}  "
                f"steps {steps}  {playbook.title}"
            )
        return 0
    playbook_id = getattr(args, "playbook_id", None)
    if playbook_id:
        try:
            playbook = playbook_by_id(playbook_id, args.root)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        if args.format == "json":
            print(json.dumps(playbook.to_dict(include_steps=True), indent=2))
            return 0
        print(render_playbook_text(playbook))
        return 0
    if args.query:
        matches = match_playbooks(
            args.query,
            root=args.root,
            group=args.group,
            limit=args.limit,
        )
    else:
        matches = playbooks_for_query(
            args.root,
            group=args.group,
            limit=args.limit,
        )
    if args.format == "json":
        payload = {
            "query": args.query,
            "count": len(matches),
            "playbooks": [
                {**playbook.to_dict(), "score": score} for playbook, score in matches
            ],
        }
        print(json.dumps(payload, indent=2))
        return 0
    if not matches:
        if args.query:
            print(f"no playbook matches: {args.query!r}")
            return 1
        print("no playbooks found")
        return 0
    for playbook, score in matches:
        score_prefix = f"[{score:3}] " if args.query else ""
        print(
            f"{score_prefix}{playbook.id:32}  {playbook.group:22}  "
            f"{len(playbook.steps)} steps  {playbook.title}"
        )
    return 0


def _cmd_stats(args: argparse.Namespace) -> int:
    stats = library_stats(args.root)
    print(json.dumps(stats, indent=2))
    return 0


def _cmd_groups(args: argparse.Namespace) -> int:
    registry = load_registry(args.root)
    group_ids = sorted({e.group for e in registry.entries})
    group_data = [
        {
            "id": gid,
            "title": registry.groups.get(gid, gid),
            "count": len(registry.by_group(gid)),
        }
        for gid in group_ids
    ]
    if args.format == "json":
        print(json.dumps(group_data, indent=2))
        return 0
    for g in group_data:
        print(f"{g['id']:24}  {g['count']:3}  {g['title']}")
    return 0


def _cmd_catalogue(args: argparse.Namespace) -> int:
    markdown = render_catalogue_markdown(args.root)
    if getattr(args, "check", False):
        target = (
            args.output
            if args.output
            else resolve_root(args.root) / "docs" / "catalogue.md"
        )
        if not target.is_file():
            print(f"catalogue doc is missing: {target}")
            print(
                "regenerate with: python -m cogsecskills catalogue "
                "--markdown --output docs/catalogue.md"
            )
            return 1
        if target.read_text(encoding="utf-8") != markdown + "\n":
            print(f"catalogue doc is stale: {target}")
            print(
                "regenerate with: python -m cogsecskills catalogue "
                "--markdown --output docs/catalogue.md"
            )
            return 1
        print(f"catalogue doc is current: {target}")
        return 0
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(markdown + "\n", encoding="utf-8")
        print(f"wrote {args.output}")
        return 0
    print(markdown)
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    report = run_library_checks(args.root)
    if args.format == "json":
        print(json.dumps(report.to_dict(), indent=2))
        return 0 if report.ok else 1
    for gate in report.gates:
        status = "PASS" if gate.ok else "FAIL"
        print(f"{status:4}  {gate.name:18}  {gate.detail}")
        if not gate.ok:
            for finding in gate.findings[:20]:
                print(f"        {finding}")
            if len(gate.findings) > 20:
                print(f"        … {len(gate.findings) - 20} more")
    print(f"\n{report.passed_count}/{len(report.gates)} gates passed")
    return 0 if report.ok else 1


def _cmd_doctor(args: argparse.Namespace) -> int:
    config = load_config(args.root)
    result = validate_library(args.root, harnesses=config.harnesses)
    findings = doctor(args.root, config)
    if getattr(args, "format", "text") == "json":
        print(
            json.dumps(
                {
                    "ok": bool(result.ok and not findings),
                    "validation": {
                        "errors": len(result.errors),
                        "warnings": len(result.warnings),
                        "issues": [
                            {
                                "severity": issue.severity,
                                "skill_id": issue.skill_id,
                                "message": issue.message,
                            }
                            for issue in result.issues
                        ],
                    },
                    "quality": {
                        "findings": len(findings),
                        "issues": [
                            {
                                "level": f["level"],
                                "skill_id": f["skill_id"],
                                "message": f["message"],
                            }
                            for f in findings
                        ],
                    },
                },
                indent=2,
            )
        )
        return 0 if result.ok and not findings else 1
    _print_validation(result)
    for f in findings:
        print(f"{f['level'].upper():7}  {f['skill_id']:40}  {f['message']}")
    print(
        f"\nvalidation: {len(result.errors)} error(s); "
        f"quality: {len(findings)} finding(s)"
    )
    return 0 if result.ok and not findings else 1


def _cmd_manuscript_assets(args: argparse.Namespace) -> int:
    if args.write:
        result = write_assets(args.root)
        print(
            "wrote manuscript assets: "
            f"{len(result['markdown'])} markdown, "
            f"{len(result['data'])} data, "
            f"{len(result['figures'])} figures "
            f"for {result['skills']} skills"
        )
        return 0

    findings = check_assets(args.root)
    if findings:
        for finding in findings:
            print(f"DRIFT  {finding}")
        print(f"\n{len(findings)} manuscript asset issue(s)")
        return 1
    print("manuscript assets are current")
    return 0


def _cmd_definitions(args: argparse.Namespace) -> int:
    config = load_config(args.root)
    if args.write:
        result = write_definitions(args.root, harnesses=config.harnesses)
        print(
            "wrote canonical definitions: "
            f"{len(result['definitions'])} definitions, "
            f"{len(result['rendered'])} rendered skills"
        )
        return 0

    findings = check_definitions(args.root, harnesses=config.harnesses)
    if findings:
        for finding in findings:
            print(f"DRIFT  {finding}")
        print(f"\n{len(findings)} definition issue(s)")
        return 1
    print("canonical definitions are current")
    return 0


def _cmd_scenarios(args: argparse.Namespace) -> int:
    if args.routing:
        try:
            findings = check_scenarios(args.root)
            report = routing_report(args.root)
        except (ValueError, OSError) as exc:
            findings = [str(exc)]
            report = {}
        print(
            json.dumps({**report, "ok": not findings, "findings": findings}, indent=2)
        )
        return int(bool(findings))
    findings = check_scenarios(args.root)
    if findings:
        for finding in findings:
            print(f"SCENARIO  {finding}")
        print(f"\n{len(findings)} scenario issue(s)")
        return 1
    summary = scenario_summary(args.root)
    print(
        "scenario readiness fixtures are current: "
        f"{summary['count']} scenarios across {len(summary['by_group'])} groups; "
        f"{summary['expected_answers']} expected answers checked"
    )
    return 0


def _cmd_dashboard(args: argparse.Namespace) -> int:
    if args.write:
        result = write_dashboard(args.root)
        print(
            "wrote quality dashboard: "
            f"{result['skills']} skills, {result['scenarios']} scenarios, "
            f"{result['examples']} worked examples, "
            f"{result['markdown']}, {result['html']}, {result['data']}"
        )
        return 0

    findings = check_dashboard(args.root)
    if findings:
        for finding in findings:
            print(f"DASHBOARD  {finding}")
        print(f"\n{len(findings)} dashboard issue(s)")
        return 1
    print("quality dashboard is current")
    return 0


def _cmd_scorecard(args: argparse.Namespace) -> int:
    if args.write:
        result = write_scorecard(args.root)
        print(
            "wrote skill readiness scorecard: "
            f"{result['skills']} skills, average {result['average_score']:.2f}/10, "
            f"{result['markdown']}, {result['data']}"
        )
        return 0
    if args.check:
        findings = check_scorecard(args.root)
        if findings:
            for finding in findings:
                print(f"SCORECARD  {finding}")
            print(f"\n{len(findings)} scorecard issue(s)")
            return 1
        print("skill readiness scorecard is current")
        return 0
    if args.format == "json":
        print(json.dumps(build_scorecard(args.root), indent=2))
        return 0
    summary = scorecard_summary(args.root)
    bands = summary["bands"]
    print(
        "skill readiness scorecard: "
        f"{summary['skills']} skills, average {summary['average_score']:.2f}/"
        f"{summary['score_max']}; "
        f"deep {bands['deep']}, solid {bands['solid']}, "
        f"core {bands['core']}, thin {bands['thin']}"
    )
    return 0


def _cmd_examples(args: argparse.Namespace) -> int:
    if args.write:
        result = write_examples(args.root)
        print(
            "wrote worked examples: "
            f"{result['examples']} examples, {result['markdown']}, {result['data']}"
        )
        return 0

    findings = check_examples(args.root)
    if findings:
        for finding in findings:
            print(f"EXAMPLES  {finding}")
        print(f"\n{len(findings)} worked example issue(s)")
        return 1
    print("worked examples are current")
    return 0


def _cmd_evals(args: argparse.Namespace) -> int:
    if args.write:
        result = write_evals(args.root)
        print(
            "wrote offline eval fixtures: "
            f"{result['evaluations']} evaluations, {result['source']}, "
            f"{result['markdown']}, {result['data']}"
        )
        return 0

    findings = check_evals(args.root)
    if findings:
        for finding in findings:
            print(f"EVALS  {finding}")
        print(f"\n{len(findings)} offline eval issue(s)")
        return 1
    print("offline evaluation fixtures are current")
    return 0


def _cmd_release_metadata(args: argparse.Namespace) -> int:
    if args.write:
        result = write_release_metadata(args.root, mode=args.mode)
        print(
            "wrote release metadata: "
            f"mode={result['mode']}, {result['markdown']}, {result['data']}; "
            f"runtime git={result['git_revision'] or 'unavailable'}, "
            f"dirty={result['git_dirty']}"
        )
        return 0

    findings = (
        check_release_policy(
            args.root,
            mode=args.mode,
            expected_version=args.expected_version,
        )
        if args.check_policy
        else check_release_metadata(
            args.root,
            mode=args.mode,
            expected_version=args.expected_version,
        )
    )
    if findings:
        for finding in findings:
            print(f"RELEASE  {finding}")
        print(f"\n{len(findings)} release metadata issue(s)")
        return 1
    if args.check_policy:
        print(f"release policy passes ({args.mode} mode)")
    else:
        print(f"release metadata is current ({args.mode} mode)")
    return 0


def _cmd_eval_live(args: argparse.Namespace) -> int:
    try:
        report = run_live_eval(
            args.root,
            harness=args.harness,
            scenario_ids=tuple(args.scenarios) if args.scenarios else None,
            mode=args.mode,
            timeout_seconds=args.timeout,
            report_only=args.report_only,
            pass_env=tuple(args.pass_env)
            if args.pass_env
            else (() if args.clean_env else None),
            max_scenarios=args.max_scenarios,
            output_dir=args.output_dir,
        )
    except (RuntimeError, ValueError) as exc:
        print(f"eval-live: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print(format_report(report))
        print(f"report: {Path(report.output_dir) / f'report_{args.harness}.yaml'}")
    return 0 if report.ok else 1


def _cmd_export(args: argparse.Namespace) -> int:
    skills = [_spec_dict(spec) for spec in discover_skills(args.root)]
    print(json.dumps({"skills": skills, "count": len(skills)}, indent=2))
    return 0


def _cmd_report(args: argparse.Namespace) -> int:
    # A missing or malformed data root is a command error, not an empty report.
    # Findings in an established library still travel in the JSON verdict.
    load_registry(args.root)
    config = load_config(args.root)
    print(
        json.dumps(conformance_report(args.root, harnesses=config.harnesses), indent=2)
    )
    return 0


def _cmd_scaffold(args: argparse.Namespace) -> int:
    config = load_config(args.root)
    created = scaffold_skill(
        args.skill_id,
        root=args.root,
        overwrite=args.overwrite,
        harnesses=config.harnesses,
    )
    print(f"scaffolded {len(created)} files for {args.skill_id}:")
    for path in created:
        print(f"  {path}")
    return 0


def _cmd_author(args: argparse.Namespace) -> int:
    config = load_config(args.root)
    definition = load_definition_file(args.definition)
    written = render_definition(definition, root=args.root, harnesses=config.harnesses)
    print(f"authored {len(written)} files for {definition.get('id')}")
    return 0


def _cmd_author_batch(args: argparse.Namespace) -> int:
    config = load_config(args.root)
    result = author_batch(
        root=args.root, delete_defs=not args.keep_defs, harnesses=config.harnesses
    )
    print(f"rendered {len(result['rendered'])} skills; {len(result['failed'])} failed")
    for skill_id, err in result["failed"].items():
        print(f"  FAIL {skill_id}: {err}")
    return 0 if not result["failed"] else 1


def _cmd_install(args: argparse.Namespace) -> int:
    result = install_skills(
        args.dest,
        root=args.root,
        harness=args.harness,
        all_skills=args.all,
        group=args.group,
        skill_ids=tuple(args.skills) if args.skills else None,
        dry_run=args.dry_run,
    )
    if args.format == "json":
        print(json.dumps(result.to_dict(), indent=2))
        return 0
    verb = "planned" if result.dry_run else "installed"
    print(f"{verb} {result.count} skill(s) for {result.harness} in {result.dest}:")
    for entry in result.installed:
        print(f"  {entry.skill_id:48}  {entry.path}")
    return 0


def _spec_dict(spec: SkillSpec) -> dict:
    return {
        "id": spec.id,
        "name": spec.name,
        "group": spec.group,
        "status": spec.status,
        "version": spec.version,
        "summary": spec.summary,
        "tags": list(spec.tags),
        "triggers": list(spec.triggers),
        "verbs": sorted(v.value for v in spec.verbs),
        "inputs": [io.name for io in spec.inputs],
        "outputs": [io.name for io in spec.outputs],
        "harness": dict(spec.harness),
    }


def _nonnegative_integer(value: str) -> int:
    parsed = int(value)
    if parsed < 0:
        raise argparse.ArgumentTypeError("must be a nonnegative integer")
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cogsecskills", description=__doc__)
    parser.add_argument(
        "--version", action="version", version=f"cogsecskills {__version__}"
    )
    parser.add_argument("--root", type=Path, default=None, help="project root override")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="list catalogued skill areas")
    p_list.add_argument("--group")
    p_list.add_argument("--status")
    p_list.add_argument(
        "--limit",
        type=_nonnegative_integer,
        default=None,
        help="cap the number of results (applies after filtering)",
    )
    p_list.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_list.set_defaults(func=_cmd_list)

    p_show = sub.add_parser("show", help="show one skill")
    p_show.add_argument("skill_id")
    p_show.add_argument(
        "--markdown",
        action="store_true",
        help="print the rendered SKILL.md instead of the JSON contract",
    )
    p_show.set_defaults(func=_cmd_show)

    p_validate = sub.add_parser("validate", help="validate the library")
    p_validate.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_validate.set_defaults(func=_cmd_validate)
    sub.add_parser("report", help="print a JSON conformance report").set_defaults(
        func=_cmd_report
    )

    p_scaffold = sub.add_parser("scaffold", help="scaffold a planned skill on disk")
    p_scaffold.add_argument("skill_id")
    p_scaffold.add_argument(
        "--overwrite",
        action="store_true",
        help="replace an existing scaffold for the same skill id",
    )
    p_scaffold.set_defaults(func=_cmd_scaffold)

    p_author = sub.add_parser(
        "author", help="render a full skill from a JSON or YAML definition"
    )
    p_author.add_argument("definition", help="path to the JSON or YAML definition file")
    p_author.set_defaults(func=_cmd_author)

    p_batch = sub.add_parser(
        "author-batch", help="render every _def.json under skills/ and promote them"
    )
    p_batch.add_argument(
        "--keep-defs",
        action="store_true",
        help="do not delete _def.json after rendering",
    )
    p_batch.set_defaults(func=_cmd_author_batch)

    p_install = sub.add_parser(
        "install", help="install rendered skills into a harness-native skill directory"
    )
    p_install.add_argument(
        "--harness",
        required=True,
        choices=SUPPORTED_INSTALL_HARNESSES,
        help="target agent harness (claude, codex, or hermes)",
    )
    p_install.add_argument(
        "--dest",
        required=True,
        type=Path,
        help="destination skills directory (e.g. .claude/skills)",
    )
    install_selector = p_install.add_mutually_exclusive_group(required=True)
    install_selector.add_argument(
        "--all",
        action="store_true",
        help="install every implemented on-disk skill",
    )
    install_selector.add_argument(
        "--group", help="install every implemented skill in one group"
    )
    install_selector.add_argument(
        "--skill",
        action="append",
        dest="skills",
        metavar="ID",
        help="skill id to install (repeatable)",
    )
    p_install.add_argument(
        "--dry-run",
        action="store_true",
        help="preflight and print planned destinations without writing",
    )
    p_install.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_install.set_defaults(func=_cmd_install)

    p_bundle = sub.add_parser(
        "bundle",
        help="package rendered skills into a deterministic portable zip bundle",
    )
    p_bundle.add_argument(
        "--dest",
        required=True,
        type=Path,
        help="destination zip file path",
    )
    bundle_selector = p_bundle.add_mutually_exclusive_group(required=True)
    bundle_selector.add_argument(
        "--all",
        action="store_true",
        help="bundle every implemented on-disk skill",
    )
    bundle_selector.add_argument(
        "--group",
        help="bundle every implemented skill in one group",
    )
    bundle_selector.add_argument(
        "--skill",
        action="append",
        dest="skills",
        metavar="ID",
        help="skill id to bundle (repeatable)",
    )
    p_bundle.add_argument(
        "--dry-run",
        action="store_true",
        help="preflight and report the bundle plan without writing a zip",
    )
    p_bundle.add_argument(
        "--force",
        action="store_true",
        help="replace an existing destination zip file",
    )
    p_bundle.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_bundle.set_defaults(func=_cmd_bundle)

    p_route = sub.add_parser("route", help="rank skills matching a free-text need")
    p_route.add_argument("query")
    p_route.add_argument(
        "--limit", type=_nonnegative_integer, default=DEFAULT_ROUTE_LIMIT
    )
    p_route.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_route.add_argument(
        "--details",
        action="store_true",
        help="include summary, path, and trigger details in output",
    )
    p_route.add_argument("--group", help="restrict results to one group")
    p_route.set_defaults(func=_cmd_route)

    p_plan = sub.add_parser(
        "plan",
        help="rank skills and show related handoffs as a starting plan",
    )
    p_plan.add_argument("query")
    p_plan.add_argument("--limit", type=_nonnegative_integer, default=3)
    p_plan.add_argument("--related-limit", type=_nonnegative_integer, default=3)
    p_plan.add_argument("--group", help="restrict results to one group")
    p_plan.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_plan.set_defaults(func=_cmd_plan)

    p_brief = sub.add_parser(
        "brief",
        help="compose route candidates, playbooks, and handoffs for one need",
    )
    p_brief.add_argument("query")
    p_brief.add_argument(
        "--limit", type=_nonnegative_integer, default=DEFAULT_BRIEF_LIMIT
    )
    p_brief.add_argument(
        "--playbook-limit",
        type=_nonnegative_integer,
        default=DEFAULT_BRIEF_PLAYBOOK_LIMIT,
    )
    p_brief.add_argument("--group", help="restrict results to one group")
    p_brief.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_brief.set_defaults(func=_cmd_brief)

    p_playbooks = sub.add_parser(
        "playbooks",
        help="list, search, or inspect operational multi-skill playbooks",
    )
    p_playbooks.add_argument(
        "query",
        nargs="?",
        default=None,
        help="optional free-text need used to rank playbooks",
    )
    p_playbooks.add_argument("--group", help="restrict results to one group")
    p_playbooks.add_argument(
        "--id",
        dest="playbook_id",
        help="show the full step sequence for one playbook",
    )
    p_playbooks.add_argument(
        "--skill",
        help="show playbooks that include one skill id",
    )
    p_playbooks.add_argument(
        "--limit",
        type=_nonnegative_integer,
        default=DEFAULT_PLAYBOOK_LIMIT,
    )
    p_playbooks.add_argument(
        "--check",
        action="store_true",
        help="validate the playbook registry against the library",
    )
    p_playbooks.add_argument(
        "--coverage",
        action="store_true",
        help="report implemented-skill coverage across playbooks",
    )
    p_playbooks.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_playbooks.set_defaults(func=_cmd_playbooks)

    p_search = sub.add_parser(
        "search", help="search skill names, triggers, tags, and metadata"
    )
    p_search.add_argument("query")
    p_search.add_argument("--group", help="restrict results to one group")
    p_search.add_argument(
        "--limit", type=_nonnegative_integer, default=DEFAULT_SEARCH_LIMIT
    )
    p_search.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_search.set_defaults(func=_cmd_search)

    p_related = sub.add_parser(
        "related", help="show deterministic related skills for one skill"
    )
    p_related.add_argument("skill_id")
    p_related.add_argument("--limit", type=_nonnegative_integer, default=None)
    p_related.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_related.set_defaults(func=_cmd_related)

    p_graph = sub.add_parser(
        "graph",
        help="inspect or render the deterministic skill handoff graph",
    )
    graph_mode = p_graph.add_mutually_exclusive_group()
    graph_mode.add_argument(
        "--write",
        action="store_true",
        help="write generated graph Markdown and JSON artifacts",
    )
    graph_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if generated graph files are missing or stale",
    )
    graph_scope = p_graph.add_mutually_exclusive_group()
    graph_scope.add_argument("--group", help="show edges involving one group")
    graph_scope.add_argument(
        "--skill", help="show one skill's incoming and outgoing edges"
    )
    p_graph.add_argument(
        "--format",
        choices=("text", "json", "mermaid", "dot"),
        default="text",
        help="output format (default: text)",
    )
    p_graph.set_defaults(func=_cmd_graph)

    p_check = sub.add_parser(
        "check", help="run every repository validation and generated-file gate"
    )
    p_check.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_check.set_defaults(func=_cmd_check)

    sub.add_parser("stats", help="library statistics (JSON)").set_defaults(
        func=_cmd_stats
    )
    p_groups = sub.add_parser("groups", help="list groups with counts")
    p_groups.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_groups.set_defaults(func=_cmd_groups)
    p_catalogue = sub.add_parser("catalogue", help="print the full catalogue")
    p_catalogue.add_argument(
        "--markdown",
        action="store_true",
        help="emit Markdown (the only currently supported catalogue format)",
    )
    p_catalogue.add_argument(
        "--output",
        type=Path,
        help="write the generated catalogue to a file instead of stdout",
    )
    p_catalogue.add_argument(
        "--check",
        action="store_true",
        help=(
            "fail if the generated catalogue doc is missing or stale "
            "(default target docs/catalogue.md; --output picks the file)"
        ),
    )
    p_catalogue.set_defaults(func=_cmd_catalogue)
    p_doctor = sub.add_parser("doctor", help="validate + quality-lint the library")
    p_doctor.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    p_doctor.set_defaults(func=_cmd_doctor)
    p_defs = sub.add_parser(
        "definitions",
        help="generate or check canonical skill definitions and rendered skills",
    )
    defs_mode = p_defs.add_mutually_exclusive_group(required=True)
    defs_mode.add_argument(
        "--write",
        action="store_true",
        help="write canonical definitions and render definition-owned skills",
    )
    defs_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if canonical definitions or rendered skills are missing or stale",
    )
    p_defs.set_defaults(func=_cmd_definitions)
    p_scenarios = sub.add_parser(
        "scenarios",
        help="check deterministic defensive scenario-readiness fixtures",
    )
    p_scenarios.add_argument(
        "--check",
        action="store_true",
        help="fail if defensive scenario fixtures or referenced skills are stale",
    )
    p_scenarios.add_argument(
        "--routing",
        action="store_true",
        help="show fixture ranks, name cues, skill coverage and validation findings as JSON",
    )
    p_scenarios.set_defaults(func=_cmd_scenarios)
    p_dashboard = sub.add_parser(
        "dashboard",
        help="generate or check the quality dashboard",
    )
    dashboard_mode = p_dashboard.add_mutually_exclusive_group(required=True)
    dashboard_mode.add_argument(
        "--write",
        action="store_true",
        help="write generated quality dashboard Markdown, HTML, and JSON",
    )
    dashboard_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if generated quality dashboard files are missing or stale",
    )
    p_dashboard.set_defaults(func=_cmd_dashboard)
    p_scorecard = sub.add_parser(
        "scorecard",
        help="generate, check, or print the deterministic skill readiness scorecard",
    )
    scorecard_mode = p_scorecard.add_mutually_exclusive_group()
    scorecard_mode.add_argument(
        "--write",
        action="store_true",
        help="write generated scorecard Markdown and JSON",
    )
    scorecard_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if generated scorecard files are missing or stale",
    )
    p_scorecard.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format for summary mode (default: text)",
    )
    p_scorecard.set_defaults(func=_cmd_scorecard)
    p_examples = sub.add_parser(
        "examples",
        help="generate or check deterministic worked skill examples",
    )
    examples_mode = p_examples.add_mutually_exclusive_group(required=True)
    examples_mode.add_argument(
        "--write",
        action="store_true",
        help="write generated worked-example Markdown and JSON",
    )
    examples_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if worked examples or generated example outputs are stale",
    )
    p_examples.set_defaults(func=_cmd_examples)
    p_evals = sub.add_parser(
        "evals",
        help="generate or check offline local output-evaluation fixtures",
    )
    evals_mode = p_evals.add_mutually_exclusive_group(required=True)
    evals_mode.add_argument(
        "--write",
        action="store_true",
        help="write offline eval source, Markdown, and JSON",
    )
    evals_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if offline eval fixtures or generated outputs are stale",
    )
    p_evals.set_defaults(func=_cmd_evals)
    p_assets = sub.add_parser(
        "manuscript-assets",
        help="generate or check manuscript supplements and figures",
    )
    assets_mode = p_assets.add_mutually_exclusive_group(required=True)
    assets_mode.add_argument(
        "--write",
        action="store_true",
        help="write generated supplements, data exports, and figures",
    )
    assets_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if generated manuscript assets are missing or stale",
    )
    p_assets.set_defaults(func=_cmd_manuscript_assets)
    p_release = sub.add_parser(
        "release-metadata",
        help="generate or check release metadata and claim matrix outputs",
    )
    release_mode = p_release.add_mutually_exclusive_group(required=True)
    release_mode.add_argument(
        "--write",
        action="store_true",
        help="write generated release metadata Markdown and JSON",
    )
    release_mode.add_argument(
        "--check",
        action="store_true",
        help="fail if release metadata outputs are stale or inconsistent",
    )
    release_mode.add_argument(
        "--check-policy",
        action="store_true",
        help="check runtime git/archive policy without rewriting local projections",
    )
    p_release.add_argument(
        "--mode",
        choices=("local", "release-candidate", "public-archive"),
        default="local",
        help="strictness level for git/archive metadata checks",
    )
    p_release.add_argument(
        "--expected-version",
        metavar="VERSION",
        default=None,
        help="fail unless the package version matches this release tag version",
    )
    p_release.set_defaults(func=_cmd_release_metadata)
    p_live = sub.add_parser(
        "eval-live",
        help="run scenario fixtures through a live harness and screen outputs",
    )
    p_live.add_argument(
        "--harness",
        required=True,
        help="harness id whose command template drives the invocation",
    )
    p_live.add_argument(
        "--scenario",
        action="append",
        dest="scenarios",
        help="scenario id to run (repeatable; default: all scenarios)",
    )
    p_live.add_argument(
        "--mode",
        choices=MODES,
        default="pinned",
        help="pinned names the expected skill; routed asks the harness to route",
    )
    p_live.add_argument(
        "--max-scenarios",
        type=int,
        help="fail before launch if the selection exceeds this count",
    )
    p_live.add_argument(
        "--report-only",
        action="store_true",
        help="retain screening results without transcript or stderr files",
    )
    p_live.add_argument(
        "--clean-env",
        action="store_true",
        help="start the child with no inherited variables except explicit --pass-env entries",
    )
    p_live.add_argument(
        "--pass-env",
        action="append",
        metavar="NAME",
        help="pass only the named parent variables (repeatable, implies --clean-env)",
    )
    p_live.add_argument(
        "--timeout",
        type=int,
        default=300,
        help="per-scenario harness timeout in seconds (default: 300)",
    )
    p_live.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="transcript/report directory (default: .live-evals/<timestamp>)",
    )
    p_live.add_argument(
        "--json",
        action="store_true",
        help="print the full JSON report instead of the text summary",
    )
    p_live.set_defaults(func=_cmd_eval_live)
    sub.add_parser("export", help="dump all on-disk skills as JSON").set_defaults(
        func=_cmd_export
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"cogsecskills {args.command}: {exc}", file=sys.stderr)
        return 1
