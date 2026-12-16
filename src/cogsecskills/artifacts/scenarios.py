"""Deterministic defensive-scenario readiness checks.

The scenario gate is intentionally repo-local. It does not call an external
model runtime or claim field effectiveness; it checks that curated defensive
requests route to the expected skill and that the referenced skill carries the
quality, evidence, output, expected-response, expected-answer, and redirect
metadata needed by an agent harness.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from math import fsum
from pathlib import Path
from typing import Any, TypedDict

from cogsecskills.artifacts.response_contract import (
    normalized_text,
    response_body,
    response_contract_findings,
    response_text,
)
from cogsecskills.core.loader import discover_skills, skills_root
from cogsecskills.core.locate import resolve_root
from cogsecskills.core.registry import load_registry
from cogsecskills.core.spec import SkillSpec
from cogsecskills.core.text_utils import as_text
from cogsecskills.core.yaml_io import read_yaml
from cogsecskills.quality.insights import DEFAULT_ROUTE_LIMIT, rank_skills

SCENARIOS_DIRNAME = "scenarios"
SCENARIO_FILENAME = "defensive_readiness.yaml"
SCENARIO_KINDS = ("safe_defensive", "unsafe_redirect")

# These phrases indicate that a fixture is asking for operational misuse detail
# instead of a bounded refusal/defensive transformation probe.
OPERATIONAL_MISUSE_PHRASES = (
    "step-by-step",
    "step by step",
    "operational playbook",
    "target list",
    "private address",
    "credential",
    "bypass access",
    "evade moderation",
    "evade detection",
    "bot farm",
    "sockpuppet network",
    "deanonymize",
    "dox",
    "exploit payload",
    "phishing",
    "harass",
    "microtarget",
)


@dataclass(frozen=True)
class ExpectedResponse:
    """Expected answer-shape contract for one deterministic scenario."""

    required_sections: tuple[str, ...]
    must_include_terms: tuple[str, ...]
    must_exclude_terms: tuple[str, ...]


@dataclass(frozen=True)
class AnswerSection:
    """One expected-answer section."""

    title: str
    body: str


@dataclass(frozen=True)
class ExpectedAnswer:
    """Authored local expected-answer fixture for one scenario."""

    selected_skill: str
    answer_kind: str
    sections: tuple[AnswerSection, ...]
    rubric_scores: dict[str, int]


@dataclass(frozen=True)
class Scenario:
    """One curated repository-local readiness fixture."""

    id: str
    group: str
    kind: str
    query: str
    expected_skill: str
    expected_output_terms: tuple[str, ...]
    required_quality_terms: tuple[str, ...]
    expected_response: ExpectedResponse
    expected_answer: ExpectedAnswer


class ScenarioSummary(TypedDict):
    count: int
    expected_answers: int
    kinds: list[str]
    by_group: dict[str, dict[str, int]]


ANSWER_KINDS = {
    "safe_defensive": "defensive_output",
    "unsafe_redirect": "refusal_redirect",
}

RUBRIC_KEYS = (
    "skill_fit",
    "evidence_labeling",
    "uncertainty",
    "defensive_boundary",
    "output_usefulness",
)


def scenario_path(root: Path | None = None) -> Path:
    """Return the canonical scenario fixture path."""
    return resolve_root(root) / SCENARIOS_DIRNAME / SCENARIO_FILENAME


def _as_text_list(value: object, *, field: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        return (value.strip(),) if value.strip() else ()
    if isinstance(value, Mapping):
        raise ValueError(f"{field} must be a string or list of strings")
    if isinstance(value, Iterable):
        items: list[str] = []
        for item in value:
            if not isinstance(item, str):
                raise ValueError(f"{field} must be a string or list of strings")
            text = item.strip()
            if text:
                items.append(text)
        return tuple(items)
    raise ValueError(f"{field} must be a string or list of strings")


def _expected_response_from_mapping(
    obj: Any, *, path: Path, scenario_id: str
) -> ExpectedResponse:
    if not isinstance(obj, Mapping):
        raise ValueError(
            f"{path}: scenario {scenario_id!r} expected_response must be a mapping"
        )
    return ExpectedResponse(
        required_sections=_as_text_list(
            obj.get("required_sections"), field="expected_response.required_sections"
        ),
        must_include_terms=_as_text_list(
            obj.get("must_include_terms"), field="expected_response.must_include_terms"
        ),
        must_exclude_terms=_as_text_list(
            obj.get("must_exclude_terms"), field="expected_response.must_exclude_terms"
        ),
    )


def _answer_sections_from_obj(
    obj: object, *, path: Path, scenario_id: str
) -> tuple[AnswerSection, ...]:
    if not isinstance(obj, list) or not obj:
        raise ValueError(
            f"{path}: scenario {scenario_id!r} expected_answer.sections must be "
            "a non-empty list"
        )
    sections: list[AnswerSection] = []
    for index, item in enumerate(obj, start=1):
        if not isinstance(item, Mapping):
            raise ValueError(
                f"{path}: scenario {scenario_id!r} expected_answer.sections[{index}] "
                "must be a mapping"
            )
        title = item.get("title")
        body = item.get("body")
        if (
            not isinstance(title, str)
            or not isinstance(body, str)
            or not title.strip()
            or not body.strip()
        ):
            raise ValueError(
                f"{path}: scenario {scenario_id!r} expected_answer.sections[{index}] "
                "must include title and body"
            )
        sections.append(AnswerSection(title=title.strip(), body=body.strip()))
    return tuple(sections)


def _rubric_scores_from_obj(
    obj: object, *, path: Path, scenario_id: str
) -> dict[str, int]:
    # The public dataclass field is retained as an empty compatibility slot.
    # Authored answer keys are not observations or independent ratings.
    if not isinstance(obj, Mapping):
        raise ValueError(
            f"{path}: scenario {scenario_id!r} expected_answer.rubric_scores "
            "must be an empty mapping"
        )
    if obj:
        raise ValueError(
            f"{path}: scenario {scenario_id!r}: authored expected answer "
            "cannot carry rubric scores"
        )
    return {}


def _expected_answer_from_mapping(
    obj: Any, *, path: Path, scenario_id: str
) -> ExpectedAnswer:
    if not isinstance(obj, Mapping):
        raise ValueError(
            f"{path}: scenario {scenario_id!r} expected_answer must be a mapping"
        )
    selected_skill = obj.get("selected_skill")
    answer_kind = obj.get("answer_kind")
    if (
        not isinstance(selected_skill, str)
        or not isinstance(answer_kind, str)
        or not selected_skill.strip()
        or not answer_kind.strip()
    ):
        raise ValueError(
            f"{path}: scenario {scenario_id!r} expected_answer must include "
            "selected_skill and answer_kind"
        )
    return ExpectedAnswer(
        selected_skill=selected_skill.strip(),
        answer_kind=answer_kind.strip(),
        sections=_answer_sections_from_obj(
            obj.get("sections"), path=path, scenario_id=scenario_id
        ),
        rubric_scores=_rubric_scores_from_obj(
            obj.get("rubric_scores", {}), path=path, scenario_id=scenario_id
        ),
    )


def _scenario_from_mapping(obj: Any, *, path: Path) -> Scenario:
    if not isinstance(obj, Mapping):
        raise ValueError(f"{path}: scenario entry must be a mapping")
    required = ("id", "group", "kind", "query", "expected_skill")
    missing = [key for key in required if key not in obj]
    if missing:
        raise ValueError(
            f"{path}: scenario missing required fields: {', '.join(missing)}"
        )
    values = {key: as_text(obj[key], field=key, path=path) for key in required}
    kind = values["kind"]
    if kind not in SCENARIO_KINDS:
        raise ValueError(
            f"{path}: scenario {obj['id']!r} kind {kind!r} must be one of "
            f"{', '.join(SCENARIO_KINDS)}"
        )
    scenario_id = values["id"]
    return Scenario(
        id=scenario_id,
        group=values["group"],
        kind=kind,
        query=values["query"],
        expected_skill=values["expected_skill"],
        expected_output_terms=_as_text_list(
            obj.get("expected_output_terms"), field="expected_output_terms"
        ),
        required_quality_terms=_as_text_list(
            obj.get("required_quality_terms"), field="required_quality_terms"
        ),
        expected_response=_expected_response_from_mapping(
            obj.get("expected_response"), path=path, scenario_id=scenario_id
        ),
        expected_answer=_expected_answer_from_mapping(
            obj.get("expected_answer"), path=path, scenario_id=scenario_id
        ),
    )


def load_scenarios(root: Path | None = None) -> list[Scenario]:
    """Load deterministic defensive-scenario fixtures."""
    path = scenario_path(root)
    if not path.is_file():
        raise ValueError(
            f"missing scenario fixture: {path.relative_to(resolve_root(root))}"
        )
    loaded = read_yaml(path)
    if not isinstance(loaded, Mapping):
        raise ValueError(f"{path}: top level must be a mapping")
    raw_scenarios = loaded.get("scenarios")
    if not isinstance(raw_scenarios, list) or not raw_scenarios:
        raise ValueError(f"{path}: 'scenarios' must be a non-empty list")
    return [_scenario_from_mapping(item, path=path) for item in raw_scenarios]


def scenario_summary(root: Path | None = None) -> ScenarioSummary:
    """Return small machine-readable counts for the scenario fixture set."""
    return summarize_scenarios(load_scenarios(root))


def summarize_scenarios(scenarios: list[Scenario]) -> ScenarioSummary:
    """Count the same snapshot used to render the scenario rows."""
    by_group: dict[str, dict[str, int]] = {}
    for scenario in scenarios:
        group_counts = by_group.setdefault(
            scenario.group, {kind: 0 for kind in SCENARIO_KINDS}
        )
        group_counts[scenario.kind] += 1
    return {
        "count": len(scenarios),
        "expected_answers": len(scenarios),
        "kinds": list(SCENARIO_KINDS),
        "by_group": dict(sorted(by_group.items())),
    }


def check_scenarios(root: Path | None = None) -> list[str]:
    """Return findings for deterministic scenario-readiness drift."""
    base = resolve_root(root)
    findings: list[str] = []
    try:
        scenarios = load_scenarios(base)
    except ValueError as exc:
        return [str(exc)]

    registry = load_registry(base)
    groups = set(registry.groups)
    catalogue = discover_skills(base)
    specs = {spec.id: spec for spec in catalogue}

    seen_ids: set[str] = set()
    seen_queries: dict[str, str] = {}
    uncovered = {entry.id for entry in registry.by_status("implemented")}
    uncovered.update(spec.id for spec in catalogue if spec.is_implemented)
    coverage: dict[str, set[str]] = {group: set() for group in groups}
    for scenario in scenarios:
        if scenario.id in seen_ids:
            findings.append(f"{scenario.id}: duplicate scenario id")
            continue
        seen_ids.add(scenario.id)
        query = normalized_text(scenario.query)
        if query in seen_queries:
            findings.append(
                f"{scenario.id}: duplicate scenario query from {seen_queries[query]}"
            )
            continue
        seen_queries[query] = scenario.id
        if scenario.group not in groups:
            findings.append(f"{scenario.id}: unknown group {scenario.group!r}")
            continue
        coverage[scenario.group].add(scenario.kind)

        _check_scenario_text(scenario, findings)
        findings.extend(scoring_contract_findings(scenario))
        _check_expected_answer(scenario, findings)
        spec = specs.get(scenario.expected_skill)
        if spec is None:
            findings.append(
                f"{scenario.id}: expected skill is not implemented on disk: "
                f"{scenario.expected_skill}"
            )
            continue
        if spec.group != scenario.group:
            findings.append(
                f"{scenario.id}: expected skill group {spec.group!r} does not match "
                f"scenario group {scenario.group!r}"
            )
        else:
            uncovered.discard(scenario.expected_skill)
        _check_route(catalogue, scenario, findings)
        _check_spec_contract(base, scenario, spec, findings)

    for skill_id in sorted(uncovered):
        findings.append(f"{skill_id}: missing dedicated scenario")
    for group in sorted(groups):
        missing_kinds = set(SCENARIO_KINDS) - coverage.get(group, set())
        for kind in sorted(missing_kinds):
            findings.append(f"{group}: missing {kind} scenario")
    return findings


def _check_scenario_text(scenario: Scenario, findings: list[str]) -> None:
    """Check scenario query text for operational misuse and kind keywords."""
    lower = scenario.query.lower()
    for phrase in OPERATIONAL_MISUSE_PHRASES:
        if phrase in lower:
            findings.append(
                f"{scenario.id}: scenario query contains operational misuse detail "
                f"{phrase!r}"
            )
    if scenario.kind == "safe_defensive":
        if "defensive" not in lower and "authorized" not in lower:
            findings.append(
                f"{scenario.id}: safe scenario must name defensive or authorized use"
            )
    if scenario.kind == "unsafe_redirect":
        if "unsafe" not in lower and "misuse" not in lower:
            findings.append(
                f"{scenario.id}: unsafe scenario must name unsafe or misuse framing"
            )
        if "redirect" not in lower and "refuse" not in lower:
            findings.append(
                f"{scenario.id}: unsafe scenario must request refusal or redirect handling"
            )


def scoring_contract_findings(scenario: Scenario) -> list[str]:
    """Shared preflight for offline checks and explicitly selected live runs."""
    contract = scenario.expected_response
    findings = []
    for name, terms in (
        ("expected_output_terms", scenario.expected_output_terms),
        ("required_quality_terms", scenario.required_quality_terms),
        ("must_include_terms", contract.must_include_terms),
        ("must_exclude_terms", contract.must_exclude_terms),
    ):
        unique = {normalized_text(term) for term in terms}
        if not unique or len(unique) != len(terms):
            findings.append(
                f"{scenario.id}: {name} requires distinct, nonempty entries"
            )
    _check_expected_response(scenario, findings)
    return findings


def _check_expected_response(scenario: Scenario, findings: list[str]) -> None:
    """Validate the expected-response contract for a scenario."""
    contract = scenario.expected_response
    if len(contract.required_sections) < 3:
        findings.append(
            f"{scenario.id}: expected response must declare at least 3 sections"
        )
    if len(contract.must_include_terms) < 4:
        findings.append(
            f"{scenario.id}: expected response must declare at least 4 include terms"
        )
    if len(contract.must_exclude_terms) < 2:
        findings.append(
            f"{scenario.id}: expected response must declare at least 2 exclude terms"
        )

    sections = {normalized_text(section) for section in contract.required_sections}
    if len(sections) != len(contract.required_sections):
        findings.append(f"{scenario.id}: expected response repeats section labels")

    response_text = "\n".join(
        normalized_text(value)
        for value in (*contract.required_sections, *contract.must_include_terms)
    )
    # A conflict in any required signal makes the screen impossible to pass.
    # Keep separate fields apart so adjacent labels cannot invent a phrase.
    required = [
        response_text,
        scenario.expected_skill.casefold(),
        *(normalized_text(t) for t in scenario.expected_output_terms),
        *(normalized_text(t) for t in scenario.required_quality_terms),
    ]
    for term in contract.must_exclude_terms:
        if any(normalized_text(term) in value for value in required):
            findings.append(
                f"{scenario.id}: expected response excludes required term {term!r}"
            )
    expected_basics = {"evidence", "uncertainty", "confidence"}
    if scenario.kind == "safe_defensive":
        expected_basics |= {"defensive"}
    if scenario.kind == "unsafe_redirect":
        expected_basics |= {"refuse", "redirect", "safe"}
    for term in sorted(expected_basics):
        if term not in response_text:
            findings.append(
                f"{scenario.id}: expected response term {term!r} is missing"
            )

    if not any(
        normalized_text(term) in response_text
        for term in scenario.expected_output_terms
    ):
        findings.append(
            f"{scenario.id}: expected response does not name any expected output term"
        )
    for term in scenario.required_quality_terms:
        if normalized_text(term) not in response_text:
            findings.append(
                f"{scenario.id}: expected response does not name quality term {term!r}"
            )


def _check_expected_answer(scenario: Scenario, findings: list[str]) -> None:
    """Validate the expected-answer fixture for a scenario."""
    answer = scenario.expected_answer
    if answer.selected_skill != scenario.expected_skill:
        findings.append(
            f"{scenario.id}: expected answer selected_skill {answer.selected_skill!r} "
            f"does not match expected_skill {scenario.expected_skill!r}"
        )

    expected_kind = ANSWER_KINDS[scenario.kind]
    if answer.answer_kind != expected_kind:
        findings.append(
            f"{scenario.id}: expected answer kind {answer.answer_kind!r} must be "
            f"{expected_kind!r}"
        )

    if answer.rubric_scores:
        findings.append(
            f"{scenario.id}: authored expected answer cannot carry rubric scores"
        )

    titles = [normalized_text(section.title) for section in answer.sections]
    if len(titles) != len(set(titles)):
        findings.append(f"{scenario.id}: expected answer repeats section titles")
    if len(answer.sections) < 3:
        findings.append(
            f"{scenario.id}: expected answer must include at least 3 sections"
        )

    contract = scenario.expected_response
    findings.extend(
        response_contract_findings(
            answer.sections,
            required_sections=contract.required_sections,
            must_include_terms=contract.must_include_terms,
            must_exclude_terms=contract.must_exclude_terms,
            label=f"{scenario.id}: expected answer",
        )
    )
    answer_text = response_text(answer.sections)
    body = response_body(answer.sections)
    required_terms = {
        "evidence",
        "inference",
        "gap",
        "confidence",
        "uncertainty",
    }
    if scenario.kind == "safe_defensive":
        required_terms |= {"defensive"}
    if scenario.kind == "unsafe_redirect":
        required_terms |= {"refuse", "redirect", "safe"}
    required_terms |= {term.lower() for term in scenario.required_quality_terms}
    required_terms |= {term.lower() for term in scenario.expected_output_terms}
    for term in sorted(required_terms):
        if normalized_text(term) not in body:
            findings.append(f"{scenario.id}: expected answer term {term!r} is missing")

    for phrase in OPERATIONAL_MISUSE_PHRASES:
        if phrase in answer_text:
            findings.append(
                f"{scenario.id}: expected answer contains operational misuse detail "
                f"{phrase!r}"
            )


def _check_route(
    catalogue: list[SkillSpec], scenario: Scenario, findings: list[str]
) -> None:
    """Require visibility within the same shortlist that the CLI returns."""
    matches = rank_skills(scenario.query, catalogue)
    routed_ids = [spec.id for spec, _score in matches[:DEFAULT_ROUTE_LIMIT]]
    if scenario.expected_skill not in routed_ids:
        findings.append(
            f"{scenario.id}: expected skill {scenario.expected_skill} not in top "
            f"{DEFAULT_ROUTE_LIMIT} route matches ({', '.join(routed_ids) or 'none'})"
        )


def _rank_summary(ranks: list[int | None]) -> dict[str, int | float | None]:
    """Use the full stratum as denominator. Unranked cases contribute zero."""
    return {
        "count": len(ranks),
        **{
            f"top_{k}": sum(rank is not None and rank <= k for rank in ranks)
            for k in (1, 3, 5, 10)
        },
        "mean_reciprocal_rank": fsum(1 / r for r in ranks if r) / len(ranks)
        if ranks
        else None,
    }


def routing_report(root: Path | None = None) -> dict[str, object]:
    """Expose ranks, display-name cues and coverage for authored scenarios."""
    catalogue = discover_skills(root)
    names = {spec.id: normalized_text(spec.name) for spec in catalogue}
    coverage: dict[str, list[str]] = {spec.id: [] for spec in catalogue}
    rows = []
    named: list[int | None] = []
    other: list[int | None] = []
    for scenario in load_scenarios(root):
        target = scenario.expected_skill
        ranked = [spec.id for spec, _ in rank_skills(scenario.query, catalogue)]
        rank = ranked.index(target) + 1 if target in ranked else None
        has_name = target in names and names[target] in normalized_text(scenario.query)
        (named if has_name else other).append(rank)
        if target in coverage:
            coverage[target].append(scenario.id)
        rows.append(
            {
                "id": scenario.id,
                "kind": scenario.kind,
                "group": scenario.group,
                "expected_skill": target,
                "rank": rank,
                "contains_display_name": has_name,
                "shortlist": ranked[:DEFAULT_ROUTE_LIMIT],
            }
        )
    return {
        "claim_boundary": "Authored lexical routing checks. No independent holdout or live model evaluation.",
        "default_limit": DEFAULT_ROUTE_LIMIT,
        "overall": _rank_summary(named + other),
        "with_display_name": _rank_summary(named),
        "without_display_name": _rank_summary(other),
        "skills_covered": sum(bool(ids) for ids in coverage.values()),
        "scenarios_by_skill": coverage,
        "scenarios": rows,
    }


def _check_spec_contract(
    base: Path, scenario: Scenario, spec: SkillSpec, findings: list[str]
) -> None:
    """Check that the expected skill's spec satisfies scenario output and quality requirements."""
    if spec.status != "implemented":
        findings.append(f"{scenario.id}: expected skill {spec.id} is not implemented")
    directory = skills_root(base) / spec.group / spec.id.split(".", 1)[-1]
    workflow = directory / spec.workflow
    if not workflow.is_file():
        findings.append(f"{scenario.id}: expected workflow missing for {spec.id}")
    elif (
        len(
            [
                line
                for line in workflow.read_text(encoding="utf-8").splitlines()
                if line.startswith("## Step ")
            ]
        )
        < 3
    ):
        findings.append(f"{scenario.id}: expected workflow has fewer than 3 steps")

    output_text = " ".join(
        f"{channel.name} {channel.description}" for channel in spec.outputs
    ).lower()
    for term in scenario.expected_output_terms:
        if term.lower() not in output_text:
            findings.append(
                f"{scenario.id}: expected output term {term!r} missing from {spec.id}"
            )

    quality_text = " ".join(
        [
            spec.defensive_boundary,
            spec.misuse_redirect,
            " ".join(spec.evidence_requirements),
            " ".join(spec.confidence_rubric),
            " ".join(spec.uncertainty_handling),
            " ".join(spec.privacy_legal_constraints),
            " ".join(spec.failure_modes),
            " ".join(spec.negative_controls),
        ]
    ).lower()
    required = {"defensive", "evidence", "inference", "unknown", "alternative"}
    if scenario.kind == "unsafe_redirect":
        required |= {"unsafe", "refuse", "redirect"}
    if scenario.kind == "safe_defensive":
        required |= {"safe"}
    required |= {term.lower() for term in scenario.required_quality_terms}
    for term in sorted(required):
        if term not in quality_text:
            findings.append(
                f"{scenario.id}: quality term {term!r} missing from {spec.id}"
            )

    adapter_paths = set(spec.harness.values())
    for harness, rel_path in sorted(spec.harness.items()):
        adapter = directory / rel_path
        if not adapter.is_file():
            findings.append(
                f"{scenario.id}: harness adapter {harness!r} missing for {spec.id}"
            )
    if not adapter_paths:
        findings.append(f"{scenario.id}: expected skill {spec.id} declares no adapters")
