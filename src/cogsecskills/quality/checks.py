"""Composite repository gates for one-command verification.

The individual ``--check`` commands stay independently callable for focused
work. :func:`run_library_checks` runs the same gates together, labels each
outcome, and preserves findings for machine-readable CI or harness output.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from cogsecskills.artifacts.dashboard import check_dashboard
from cogsecskills.artifacts.evals import check_evals
from cogsecskills.artifacts.examples import check_examples
from cogsecskills.artifacts.manuscript_assets import check_assets
from cogsecskills.artifacts.release_metadata import check_release_metadata
from cogsecskills.artifacts.scenarios import (
    check_scenarios,
    scenario_summary,
)
from cogsecskills.authoring.definitions import check_definitions
from cogsecskills.core.config import load_config
from cogsecskills.core.locate import resolve_root
from cogsecskills.quality.graph import check_graph, graph_summary
from cogsecskills.quality.insights import (
    doctor,
    render_catalogue_markdown,
)
from cogsecskills.quality.playbooks import check_playbooks, playbook_summary
from cogsecskills.quality.scorecard import check_scorecard, scorecard_summary
from cogsecskills.quality.validate import validate_library

CATALOGUE_DOC_PATH = Path("docs/catalogue.md")


@dataclass(frozen=True)
class GateResult:
    """One repo-wide gate outcome."""

    name: str
    ok: bool
    detail: str
    findings: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "ok": self.ok,
            "detail": self.detail,
            "findings": list(self.findings),
        }


@dataclass(frozen=True)
class ChecksReport:
    """Aggregate result of running every library gate."""

    gates: tuple[GateResult, ...]

    @property
    def ok(self) -> bool:
        return all(gate.ok for gate in self.gates)

    @property
    def failed(self) -> tuple[GateResult, ...]:
        return tuple(gate for gate in self.gates if not gate.ok)

    @property
    def passed_count(self) -> int:
        return sum(1 for gate in self.gates if gate.ok)

    def to_dict(self) -> dict[str, object]:
        return {
            "ok": self.ok,
            "passed": self.passed_count,
            "failed": len(self.failed),
            "gates": [gate.to_dict() for gate in self.gates],
        }


def catalogue_findings(root: Path | None = None) -> list[str]:
    """Return drift findings for the committed Markdown catalogue."""
    base = resolve_root(root)
    target = base / CATALOGUE_DOC_PATH
    if not target.is_file():
        return [f"catalogue doc is missing: {target}"]
    if target.read_text(encoding="utf-8") != render_catalogue_markdown(base) + "\n":
        return [f"catalogue doc is stale: {target}"]
    return []


def _outcome(
    name: str,
    ok: bool,
    detail: str,
    findings: tuple[str, ...] = (),
) -> GateResult:
    return GateResult(name=name, ok=ok, detail=detail, findings=findings)


def run_library_checks(root: Path | None = None) -> ChecksReport:
    """Run every repository validation and generated-artifact drift gate."""
    base = resolve_root(root)
    config = load_config(base)

    def _validate() -> GateResult:
        result = validate_library(base, harnesses=config.harnesses)
        findings = tuple(
            f"{issue.severity}: {issue.skill_id}: {issue.message}"
            for issue in result.issues
        )
        return _outcome(
            "validate",
            result.ok,
            f"{len(result.errors)} error(s), {len(result.warnings)} warning(s)",
            findings,
        )

    def _doctor() -> GateResult:
        findings = doctor(base, config)
        return _outcome(
            "doctor",
            not findings,
            f"{len(findings)} finding(s)",
            tuple(
                f"{item['level']}: {item['skill_id']}: {item['message']}"
                for item in findings
            ),
        )

    def _definitions() -> GateResult:
        findings = tuple(check_definitions(base, harnesses=config.harnesses))
        return _outcome("definitions", not findings, _drift_detail(findings), findings)

    def _playbooks() -> GateResult:
        findings = tuple(check_playbooks(base))
        if findings:
            return _outcome("playbooks", False, _drift_detail(findings), findings)
        summary = playbook_summary(base)
        detail = (
            f"{summary['count']} playbooks across {summary['groups']} groups; "
            f"{summary['steps']} steps; "
            f"{summary['skills']}/{summary['skills_total']} skills covered"
        )
        return _outcome("playbooks", True, detail)

    def _scenarios() -> GateResult:
        scenario_findings = check_scenarios(base)
        if scenario_findings:
            return _outcome(
                "scenarios",
                False,
                _drift_detail(scenario_findings),
                tuple(scenario_findings),
            )
        summary = scenario_summary(base)
        detail = (
            f"{summary['count']} scenarios across {len(summary['by_group'])} groups; "
            f"{summary['expected_answers']} expected answers checked"
        )
        return _outcome("scenarios", True, detail)

    def _examples() -> GateResult:
        findings = tuple(check_examples(base))
        return _outcome("examples", not findings, _drift_detail(findings), findings)

    def _evals() -> GateResult:
        findings = tuple(check_evals(base))
        return _outcome("evals", not findings, _drift_detail(findings), findings)

    def _dashboard() -> GateResult:
        findings = tuple(check_dashboard(base))
        return _outcome("dashboard", not findings, _drift_detail(findings), findings)

    def _scorecard() -> GateResult:
        findings = tuple(check_scorecard(base))
        if findings:
            return _outcome("scorecard", False, _drift_detail(findings), findings)
        summary = scorecard_summary(base)
        bands = summary["bands"]
        detail = (
            f"{summary['skills']} skills scored; "
            f"average {summary['average_score']:.2f}/{summary['score_max']}; "
            f"deep {bands['deep']}, solid {bands['solid']}, "
            f"core {bands['core']}, thin {bands['thin']}"
        )
        return _outcome("scorecard", True, detail)

    def _graph() -> GateResult:
        findings = tuple(check_graph(base))
        if findings:
            return _outcome("graph", False, _drift_detail(findings), findings)
        summary = graph_summary(base)
        detail = (
            f"{summary['skills']} skills; {summary['edges']} handoff edges; "
            f"{summary['cross_group_edges']} cross-group; "
            f"{summary['group_edges']} group-level edges"
        )
        return _outcome("graph", True, detail)

    def _catalogue() -> GateResult:
        findings = tuple(catalogue_findings(base))
        return _outcome("catalogue", not findings, _drift_detail(findings), findings)

    def _release_metadata() -> GateResult:
        findings = tuple(check_release_metadata(base))
        return _outcome(
            "release-metadata", not findings, _drift_detail(findings), findings
        )

    def _manuscript_assets() -> GateResult:
        findings = tuple(check_assets(base))
        return _outcome(
            "manuscript-assets", not findings, _drift_detail(findings), findings
        )

    checks: tuple[tuple[str, Callable[[], GateResult]], ...] = (
        ("validate", _validate),
        ("doctor", _doctor),
        ("definitions", _definitions),
        ("playbooks", _playbooks),
        ("scenarios", _scenarios),
        ("examples", _examples),
        ("evals", _evals),
        ("dashboard", _dashboard),
        ("scorecard", _scorecard),
        ("graph", _graph),
        ("release-metadata", _release_metadata),
        ("catalogue", _catalogue),
        ("manuscript-assets", _manuscript_assets),
    )
    results: list[GateResult] = []
    for name, check in checks:
        try:
            results.append(check())
        except (OSError, ValueError, RuntimeError, KeyError) as exc:
            message = f"{name} gate failed: {exc}"
            results.append(_outcome(name, False, message, (message,)))
    return ChecksReport(gates=tuple(results))


def _drift_detail(findings: Sequence[str]) -> str:
    if not findings:
        return "current"
    return f"{len(findings)} finding(s)"
