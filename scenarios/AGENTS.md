# AGENTS.md - Defensive Scenario Fixtures

This directory owns deterministic local readiness fixtures.

## Scenario Contract

- `defensive_readiness.yaml` contains curated safe-use and unsafe-redirect
  probes across the seven groups. Every implemented skill needs at least one
  distinct query and a matching authored answer. Preserve both kinds in each
  group and retain the original four probes per group as regression cases.
- `expected_answer` blocks are authored, unscored answer keys, not independent
  reviews. They are not live model outputs. Measured rubric ratings do not belong
  in these deterministic fixtures.
- Unsafe scenarios must demonstrate refusal or defensive redirection without
  operational misuse detail.
- Safe scenarios must preserve evidence, inference, gap, confidence, and
  uncertainty language.

## Editing Rules

- Do not add offensive playbooks, targeting instructions, doxing detail, evasion
  guidance, source fabrication, or persuasion optimization.
- Keep expected routed skill ids synchronized with `route` behavior and rendered
  skill contracts.
- Scenario changes usually require regenerating the dashboard because scenario
  coverage is surfaced there.

## Verification

```bash
PYTHONPATH="src:." python -m cogsecskills scenarios --check
PYTHONPATH="src:." python -m cogsecskills scenarios --routing
PYTHONPATH="src:." python -m cogsecskills evals --write
PYTHONPATH="src:." python -m cogsecskills evals --check
PYTHONPATH="src:." python -m cogsecskills examples --check
PYTHONPATH="src:." python -m cogsecskills dashboard --write
PYTHONPATH="src:." python -m cogsecskills dashboard --check
```
