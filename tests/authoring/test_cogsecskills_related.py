"""Tests for deterministic cross-skill related navigation."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from cogsecskills.authoring.author import (
    _io_contract,
    _minimum_quality_gate,
    _playbooks_section,
    _related_skills_section,
    render_definition,
    rendered_definition_files,
)
from cogsecskills.authoring.definitions import (
    check_definitions,
    load_definitions,
    write_definitions,
)
from cogsecskills.authoring.relations import MAX_RELATED_SKILLS, related_skill_map
from cogsecskills.core.registry import RegistryEntry, SkillRegistry


def _entry(skill_id: str, name: str) -> RegistryEntry:
    return RegistryEntry(
        id=skill_id,
        name=name,
        group=skill_id.split(".", 1)[0],
        status="implemented",
        summary=f"Summary for {name}.",
    )


def _entries(*rows: tuple[str, str]) -> dict[str, RegistryEntry]:
    return {skill_id: _entry(skill_id, name) for skill_id, name in rows}


def _seed_registry(root: Path, skills: list[tuple[str, str]]) -> None:
    registry = root / "registry"
    registry.mkdir(parents=True, exist_ok=True)
    rows = []
    for skill_id, name in skills:
        group = skill_id.split(".", 1)[0]
        rows.append(
            f"  - {{id: {skill_id}, name: {name}, group: {group}, "
            f"status: stub, ageint_topic: structured-analytic-techniques, "
            f"summary: Summary for {name}.}}"
        )
    (registry / "skills.yaml").write_text(
        "skills:\n" + "\n".join(rows) + "\n", encoding="utf-8"
    )
    groups = sorted({skill_id.split(".", 1)[0] for skill_id, _ in skills})
    (registry / "groups.yaml").write_text(
        "groups:\n"
        + "".join(f"  - {{id: {group}, title: {group.upper()}}}\n" for group in groups),
        encoding="utf-8",
    )


def _definition(skill_id: str, **overrides: object) -> dict:
    definition: dict = {
        "id": skill_id,
        "description": f"{skill_id} technique for supplied evidence.",
        "tools": [
            {"verb": "read", "purpose": "read supplied material"},
            {"verb": "reason", "purpose": "apply the technique"},
            {"verb": "write", "purpose": "emit the product"},
        ],
        "workflow_steps": [
            {
                "verbs": ["read", "reason"],
                "title": "Analyse",
                "text": "Analyse supplied evidence.",
            },
            {
                "verbs": ["write"],
                "title": "Report",
                "text": "Write bounded findings.",
            },
        ],
        "anti_criteria": ["Do not fabricate evidence."],
        "when_to_use": ["when testing related skills"],
        "what_it_produces": ["a bounded product"],
        "key_discipline": ["bind every finding to evidence"],
    }
    definition.update(overrides)
    return definition


def test_explicit_skill_id_reference_outranks_shared_signals():
    entries = _entries(
        ("sat.alpha", "Alpha Analysis"),
        ("sat.beta", "Beta Analysis"),
        ("sat.gamma", "Gamma Analysis"),
    )
    definitions = {
        "sat.alpha": {
            "id": "sat.alpha",
            "description": "Pairs with sat.gamma when evaluating options.",
            "tags": ["shared-tag"],
            "triggers": ["shared trigger"],
        },
        "sat.beta": {
            "id": "sat.beta",
            "tags": ["shared-tag"],
            "triggers": ["shared trigger"],
        },
        "sat.gamma": {
            "id": "sat.gamma",
            "tags": ["other-tag"],
            "triggers": ["unrelated words"],
        },
    }

    related = related_skill_map(definitions, entries)

    assert related["sat.alpha"][0] == ("sat.gamma", "Gamma Analysis")


def test_shared_tag_outranks_shared_trigger_tokens():
    entries = _entries(
        ("sat.alpha", "Alpha"),
        ("sat.beta", "Beta"),
        ("sat.zeta", "Zeta"),
    )
    definitions = {
        "sat.alpha": {
            "id": "sat.alpha",
            "tags": ["shared-tag"],
            "triggers": ["shared phrase"],
        },
        "sat.beta": {
            "id": "sat.beta",
            "tags": ["other-tag"],
            "triggers": ["shared phrase"],
        },
        "sat.zeta": {
            "id": "sat.zeta",
            "tags": ["shared-tag"],
            "triggers": ["unrelated words"],
        },
    }

    related = related_skill_map(definitions, entries)
    ids = [skill_id for skill_id, _ in related["sat.alpha"]]

    assert ids[:2] == ["sat.zeta", "sat.beta"]


def test_related_ordering_is_deterministic_by_score_then_id():
    entries = _entries(
        ("sat.alpha", "Alpha"),
        ("sat.zeta", "Zeta"),
        ("sat.beta", "Beta"),
        ("sat.delta", "Delta"),
    )
    definitions = {
        "sat.alpha": {"id": "sat.alpha", "tags": ["cluster"]},
        "sat.zeta": {"id": "sat.zeta", "tags": ["cluster"]},
        "sat.beta": {"id": "sat.beta", "tags": ["cluster"]},
        "sat.delta": {"id": "sat.delta", "tags": ["cluster"]},
    }

    related = related_skill_map(definitions, entries)
    ids = [skill_id for skill_id, _ in related["sat.alpha"]]

    assert ids == ["sat.beta", "sat.delta", "sat.zeta"]


def test_related_skills_are_capped_at_four():
    rows = [("sat.alpha", "Alpha")]
    rows.extend(
        [
            ("sat.foxtrot", "Foxtrot"),
            ("sat.bravo", "Bravo"),
            ("sat.echo", "Echo"),
            ("sat.charlie", "Charlie"),
            ("sat.golf", "Golf"),
            ("sat.delta", "Delta"),
        ]
    )
    entries = _entries(*rows)
    definitions = {
        skill_id: {"id": skill_id, "tags": ["shared-cluster"]} for skill_id, _ in rows
    }

    related = related_skill_map(definitions, entries)
    ids = [skill_id for skill_id, _ in related["sat.alpha"]]

    assert MAX_RELATED_SKILLS == 4
    assert len(ids) == 4
    assert ids == ["sat.bravo", "sat.charlie", "sat.delta", "sat.echo"]


def test_generic_tags_are_excluded_and_same_group_fallback_is_deterministic():
    entries = _entries(
        ("sat.alpha", "Alpha"),
        ("cognitive_security.beta", "Beta"),
        ("sat.gamma", "Gamma"),
    )
    definitions = {
        "sat.alpha": {
            "id": "sat.alpha",
            "description": "See sat.missing for details.",
            "tags": ["sat", "cognitive-security"],
            "triggers": ["alpha unique phrase"],
        },
        "cognitive_security.beta": {
            "id": "cognitive_security.beta",
            "tags": ["cognitive_security", "cognitive-security"],
            "triggers": ["beta separate words"],
        },
        "sat.gamma": {
            "id": "sat.gamma",
            "tags": ["other-tag"],
            "triggers": ["gamma other words"],
        },
    }

    related = related_skill_map(definitions, entries)

    assert related["sat.alpha"] == (("sat.gamma", "Gamma"),)


def test_single_skill_map_has_no_related_entries():
    entries = _entries(("sat.demo", "Demo"))

    related = related_skill_map({"sat.demo": {"id": "sat.demo"}}, entries)

    assert related == {"sat.demo": ()}


def test_scorer_falls_back_across_groups_when_same_group_is_empty():
    entries = _entries(
        ("sat.alpha", "Alpha"),
        ("osint_integrity.beta", "Beta"),
    )
    definitions = {
        "sat.alpha": {
            "id": "sat.alpha",
            "tags": ["sat"],
            "triggers": ["alpha unique phrase"],
        },
        "osint_integrity.beta": {
            "id": "osint_integrity.beta",
            "tags": ["osint_integrity"],
            "triggers": ["beta separate words"],
        },
    }

    related = related_skill_map(definitions, entries)

    assert related["sat.alpha"] == (("osint_integrity.beta", "Beta"),)


def test_scorer_accepts_mapping_of_display_names():
    entries = {"sat.alpha": "Alpha", "sat.beta": "Beta"}
    definitions = {
        "sat.alpha": {"id": "sat.alpha", "tags": ["shared-tag"]},
        "sat.beta": {"id": "sat.beta", "tags": ["shared-tag"]},
    }

    related = related_skill_map(definitions, entries)

    assert related["sat.alpha"] == (("sat.beta", "Beta"),)


def test_scorer_accepts_raw_registry_and_mapping_row_entries():
    definitions = {
        "sat.alpha": {"id": "sat.alpha", "tags": ["shared-tag"]},
        "sat.beta": {"id": "sat.beta", "tags": ["shared-tag"]},
    }
    raw_registry = {
        "skills": [
            {"id": "sat.alpha", "name": "Alpha Registry", "group": "sat"},
            {"id": "sat.beta", "name": "Beta Registry", "group": "sat"},
        ]
    }
    row_mapping = {
        "sat.alpha": {"name": "Alpha Row", "group": "sat"},
        "sat.beta": {"name": "Beta Row", "group": "sat"},
    }

    from_raw_registry = related_skill_map(definitions, raw_registry)
    from_rows = related_skill_map(definitions, row_mapping)

    assert from_raw_registry["sat.alpha"] == (("sat.beta", "Beta Registry"),)
    assert from_rows["sat.alpha"] == (("sat.beta", "Beta Row"),)


def test_scorer_accepts_id_lists_and_ignores_invalid_or_duplicate_entries():
    entries = [
        None,
        {"name": "Missing Identifier"},
        "   ",
        "sat.alpha",
        "sat.alpha",
        {"id": "sat.beta", "name": "Beta"},
    ]
    definitions = {
        "sat.alpha": {"id": "sat.alpha", "tags": ["shared-tag"]},
        "sat.beta": {"id": "sat.beta", "tags": ["shared-tag"]},
    }

    related = related_skill_map(definitions, entries)

    assert related["sat.alpha"] == (("sat.beta", "Beta"),)
    assert related["sat.beta"] == (("sat.alpha", "Alpha"),)


def test_scorer_rejects_scalar_entries_without_splitting_strings():
    definitions = {"sat.alpha": {"id": "sat.alpha", "tags": ["shared-tag"]}}

    assert related_skill_map(definitions, "sat.alpha") == {}


def test_scorer_accepts_skill_registry_object():
    registry = SkillRegistry(
        entries=(
            _entry("sat.alpha", "Alpha Registry"),
            _entry("sat.beta", "Beta Registry"),
        ),
        groups={"sat": "SAT"},
    )
    definitions = {
        "sat.alpha": {"id": "sat.alpha", "tags": ["shared-tag"]},
        "sat.beta": {"id": "sat.beta", "tags": ["shared-tag"]},
    }

    related = related_skill_map(definitions, registry)

    assert related["sat.alpha"] == (("sat.beta", "Beta Registry"),)


def test_scorer_accepts_string_tags_and_triggers():
    entries = _entries(("sat.alpha", "Alpha"), ("sat.beta", "Beta"))
    definitions = {
        "sat.alpha": {
            "id": "sat.alpha",
            "tags": "Shared Tag",
            "triggers": "shared trigger phrase",
        },
        "sat.beta": {
            "id": "sat.beta",
            "tags": ["shared-tag"],
            "triggers": ["shared trigger phrase"],
        },
    }

    related = related_skill_map(definitions, entries)

    assert related["sat.alpha"] == (("sat.beta", "Beta"),)


def test_io_contract_skips_non_mapping_channels():
    rendered = _io_contract(
        {
            "inputs": [
                {
                    "name": "ctx",
                    "type": "text",
                    "required": True,
                    "description": "d",
                },
                "not-a-mapping",
            ],
            "outputs": [
                {"name": "out", "type": "markdown", "description": "d"},
                42,
            ],
        }
    )

    assert "| `ctx` | text | yes | d |" in rendered
    assert "| `out` | markdown | d |" in rendered
    assert "not-a-mapping" not in rendered
    assert "42" not in rendered


def test_minimum_quality_gate_handles_empty_item_lists():
    quality = {
        "evidence_requirements": [],
        "confidence_rubric": [],
        "uncertainty_handling": [],
        "privacy_legal_constraints": [],
        "failure_modes": [],
    }

    assert _minimum_quality_gate(quality) == ""
    quality["evidence_requirements"] = ["Evidence item"]
    assert _minimum_quality_gate(quality) == "- **Evidence:** Evidence item"


def test_related_skills_section_skips_malformed_ids_and_empty_lists():
    section = _related_skills_section(
        [
            ("not-an-id", "Malformed"),
            ("sat.", "Missing Slug"),
            (".beta", "Missing Group"),
            ("sat.beta", "Beta"),
        ]
    )

    assert "- [Malformed]" not in section
    assert "- [Missing Slug]" not in section
    assert "- [Missing Group]" not in section
    assert "- [Beta](../../sat/beta/SKILL.md)" in section
    assert _related_skills_section([]) == ""


def test_skill_md_related_section_uses_relative_links(tmp_path):
    _seed_registry(
        tmp_path,
        [
            ("sat.alpha", "Alpha Technique"),
            ("sat.indicators_generation", "Indicators Generation"),
        ],
    )
    definition = _definition(
        "sat.alpha",
        description="Use sat.indicators_generation to derive observable signs.",
    )

    render_definition(definition, root=tmp_path)
    skill_md = (tmp_path / "skills" / "sat" / "alpha" / "SKILL.md").read_text(
        encoding="utf-8"
    )

    assert "## Related skills\n\n" in skill_md
    assert (
        "- [Indicators Generation](../../sat/indicators_generation/SKILL.md)"
        in skill_md
    )
    assert "## Key discipline" in skill_md


def test_playbooks_section_and_definitions_write(tmp_path):
    _seed_registry(tmp_path, [("sat.alpha", "Alpha Technique")])
    (tmp_path / "registry" / "playbooks.yaml").write_text(
        yaml.safe_dump(
            {
                "playbooks": [
                    {
                        "id": "alpha_loop",
                        "title": "Alpha Loop",
                        "group": "sat",
                        "summary": "Apply alpha technique.",
                        "triggers": ["alpha loop"],
                        "tags": ["alpha"],
                        "steps": [
                            {"skill": "sat.alpha", "action": "Apply alpha."},
                            {"skill": "sat.alpha", "action": "Check alpha."},
                            {"skill": "sat.alpha", "action": "Report alpha."},
                        ],
                    }
                ]
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    render_definition(_definition("sat.alpha"), root=tmp_path)
    write_definitions(tmp_path)
    assert check_definitions(tmp_path) == []
    skill_md = (tmp_path / "skills" / "sat" / "alpha" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    assert "## Playbooks\n\n- `alpha_loop` — Alpha Loop" in skill_md


def test_handoffs_section_and_definitions_write(tmp_path):
    _seed_registry(
        tmp_path,
        [("sat.alpha", "Alpha Technique"), ("sat.beta", "Beta Technique")],
    )
    (tmp_path / "registry" / "playbooks.yaml").write_text(
        yaml.safe_dump(
            {
                "playbooks": [
                    {
                        "id": "alpha_beta",
                        "title": "Alpha to Beta",
                        "group": "sat",
                        "summary": "Move from alpha to beta.",
                        "triggers": ["alpha beta"],
                        "tags": ["alpha"],
                        "steps": [
                            {"skill": "sat.alpha", "action": "Apply alpha."},
                            {"skill": "sat.beta", "action": "Apply beta."},
                            {"skill": "sat.alpha", "action": "Recheck alpha."},
                        ],
                    }
                ]
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    render_definition(_definition("sat.alpha"), root=tmp_path)
    render_definition(_definition("sat.beta"), root=tmp_path)
    write_definitions(tmp_path)
    assert check_definitions(tmp_path) == []

    alpha_md = (tmp_path / "skills" / "sat" / "alpha" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    assert "## Handoffs" in alpha_md
    assert (
        "- → [Beta Technique](../../sat/beta/SKILL.md) — next step in 1 playbook"
        in alpha_md
    )


def test_playbooks_section_skips_empty_ids():
    assert _playbooks_section([]) == ""
    assert _playbooks_section([("", "No Id")]) == ""
    assert (
        _playbooks_section([("alpha_loop", "Alpha Loop")])
        == "## Playbooks\n\n- `alpha_loop` — Alpha Loop\n"
    )


def test_skill_md_omits_related_section_for_single_skill_fixture(tmp_path):
    _seed_registry(tmp_path, [("sat.demo", "Demo Technique")])

    render_definition(_definition("sat.demo"), root=tmp_path)
    skill_md = (tmp_path / "skills" / "sat" / "demo" / "SKILL.md").read_text(
        encoding="utf-8"
    )

    assert "## Related skills" not in skill_md
    assert "## Key discipline" in skill_md


def test_definitions_write_and_check_agree_on_related_sections(tmp_path):
    _seed_registry(
        tmp_path,
        [
            ("sat.alpha", "Alpha Technique"),
            ("sat.beta", "Beta Technique"),
        ],
    )
    alpha = _definition(
        "sat.alpha",
        tags=["shared-tag"],
        triggers=["alpha signal"],
    )
    beta = _definition(
        "sat.beta",
        tags=["shared-tag"],
        triggers=["beta signal"],
    )
    render_definition(alpha, root=tmp_path)
    render_definition(beta, root=tmp_path)

    write_definitions(tmp_path)
    assert check_definitions(tmp_path) == []

    alpha_md = tmp_path / "skills" / "sat" / "alpha" / "SKILL.md"
    beta_md = tmp_path / "skills" / "sat" / "beta" / "SKILL.md"
    alpha_text = alpha_md.read_text(encoding="utf-8")
    beta_text = beta_md.read_text(encoding="utf-8")
    assert "- [Beta Technique](../../sat/beta/SKILL.md)" in alpha_text
    assert "- [Alpha Technique](../../sat/alpha/SKILL.md)" in beta_text

    definitions = load_definitions(tmp_path)
    direct = rendered_definition_files(definitions["sat.alpha"], root=tmp_path)
    assert direct[alpha_md] == alpha_text

    alpha_md.write_text(
        alpha_text.replace("## Related skills", "## Related skills (stale)"),
        encoding="utf-8",
    )
    findings = check_definitions(tmp_path)
    assert any(
        "sat.alpha: stale rendered file: skills/sat/alpha/SKILL.md" in finding
        for finding in findings
    )


def test_cli_related_text_and_json(tmp_path, capsys):
    from cogsecskills.cli import main

    _seed_registry(
        tmp_path,
        [
            ("sat.alpha", "Alpha Technique"),
            ("sat.beta", "Beta Technique"),
        ],
    )
    render_definition(_definition("sat.alpha", tags=["shared-tag"]), root=tmp_path)
    render_definition(_definition("sat.beta", tags=["shared-tag"]), root=tmp_path)
    write_definitions(tmp_path)

    assert main(["--root", str(tmp_path), "related", "sat.alpha"]) == 0
    out = capsys.readouterr().out
    assert "skills related to sat.alpha:" in out
    assert "sat.beta" in out
    assert "skills/sat/beta/SKILL.md" in out

    assert (
        main(["--root", str(tmp_path), "related", "sat.alpha", "--format", "json"]) == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["skill_id"] == "sat.alpha"
    assert payload["count"] == 1
    assert payload["related"][0]["skill_id"] == "sat.beta"
    assert payload["related"][0]["group"] == "sat"

    assert main(["--root", str(tmp_path), "related", "sat.missing"]) == 1
    assert "unknown skill id" in capsys.readouterr().err


def test_cli_related_handles_empty_related_list(tmp_path, capsys):
    from cogsecskills.cli import main

    _seed_registry(tmp_path, [("sat.alpha", "Alpha Technique")])
    render_definition(_definition("sat.alpha"), root=tmp_path)
    write_definitions(tmp_path)

    assert main(["--root", str(tmp_path), "related", "sat.alpha"]) == 0
    assert "no related skills for sat.alpha" in capsys.readouterr().out


def test_cli_related_limit(tmp_path, capsys):
    from cogsecskills.cli import main

    _seed_registry(
        tmp_path,
        [
            ("sat.alpha", "Alpha Technique"),
            ("sat.beta", "Beta Technique"),
        ],
    )
    render_definition(_definition("sat.alpha", tags=["shared-tag"]), root=tmp_path)
    render_definition(_definition("sat.beta", tags=["shared-tag"]), root=tmp_path)
    write_definitions(tmp_path)

    assert main(["--root", str(tmp_path), "related", "sat.alpha", "--limit", "0"]) == 0
    assert "no related skills for sat.alpha" in capsys.readouterr().out


def test_cli_plan_text_and_json(tmp_path, capsys):
    from cogsecskills.cli import main

    _seed_registry(
        tmp_path,
        [
            ("sat.alpha", "Alpha Technique"),
            ("sat.beta", "Beta Technique"),
        ],
    )
    render_definition(_definition("sat.alpha", tags=["shared-tag"]), root=tmp_path)
    render_definition(_definition("sat.beta", tags=["shared-tag"]), root=tmp_path)
    write_definitions(tmp_path)

    assert main(["--root", str(tmp_path), "plan", "sat.alpha"]) == 0
    out = capsys.readouterr().out
    assert "plan for 'sat.alpha':" in out
    assert "1. sat.alpha — Alpha Technique" in out
    assert "next:" in out
    assert "sat.beta" in out

    assert main(["--root", str(tmp_path), "plan", "sat.alpha", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["count"] >= 1
    assert payload["seeds"][0]["skill_id"] == "sat.alpha"
    assert payload["seeds"][0]["related"][0]["skill_id"] == "sat.beta"
    assert payload["seeds"][0]["related"][0]["path"] == "skills/sat/beta/SKILL.md"


def test_cli_plan_no_matches(tmp_path, capsys):
    from cogsecskills.cli import main

    _seed_registry(tmp_path, [("sat.alpha", "Alpha Technique")])
    render_definition(_definition("sat.alpha"), root=tmp_path)
    write_definitions(tmp_path)

    assert main(["--root", str(tmp_path), "plan", "zzz-no-match"]) == 1
    assert "no skill matches" in capsys.readouterr().out

    assert (
        main(
            [
                "--root",
                str(tmp_path),
                "plan",
                "zzz-no-match",
                "--format",
                "json",
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload == {
        "query": "zzz-no-match",
        "count": 0,
        "seeds": [],
    }
