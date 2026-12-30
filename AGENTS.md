# AGENTS.md — CogSecSkills

Guidance for AI agents working in this project. See [`README.md`](README.md) for
the overview and [`ISA.md`](ISA.md) for the ideal-state articulation.

## Start here

Use this guide and the closest applicable folder guide. Start from the
repository root with Python 3.11 or later and `uv`. Full gateway tests use
the checkout's own `.venv` interpreter, even when the test runner uses another
environment. Use a separate development checkout for these tests if your
workspace requires an external environment.

Use the locked CI setup below to stage the build backend, development tools
and figure dependencies before installing the runner offline.

```bash
uv sync --locked --group build --extra dev --extra figures --no-install-project
uv sync --locked --group build --extra dev --extra figures --offline --no-build-isolation
uv run --no-sync cogsecskills doctor
uv run --no-sync cogsecskills scenarios --check
```

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a PR. These checks use
the local library and fixtures. Keep external harnesses and user installations
out of the verification loop.

## What this project is

CogSecSkills is a **library of multiharness agentic skills** for Cognitive
Security and analytic tradecraft. The deliverable is the skills system:
registry, canonical definitions, on-disk skills, AGEINT docs, runner package,
scenario fixtures, tests, generated catalogue, generated manuscript supplements,
and figures that document those source surfaces.

## The source surfaces you must keep coherent

1. **`registry/skills.yaml`** — the catalogue of all 156 skill areas (the plan).
2. **`definitions/<group>/<slug>.yaml`** — the canonical skill substance.
3. **`skills/<group>/<slug>/`** — the rendered on-disk skill implementations.
4. **`docs/ageint/`** — the AGEINT educational upstream (the teach).
5. **`scenarios/defensive_readiness.yaml`** — curated defensive safe-use and
   unsafe-redirect probes (the scenario check).
6. **`examples/skill-worked-examples.yaml`** — one deterministic worked example
   source row per implemented skill.
7. **`evals/local_output_review.yaml`** — authored expected-answer fixtures
   linked to deterministic scenarios.
8. **`docs/quality-dashboard.md`**, **`docs/quality-dashboard.html`**,
   **`docs/evaluation-readiness.md`**,
   **`docs/release-claim-matrix.md`**, and **`docs/manuscript/S10*`/`S11*`** —
   generated documentation mirrors, not hand-authored sources.

The manuscript under `docs/manuscript/` is a documentation surface for the skills
system. Keep it evidence-bound: it may describe the registry, skills, runner,
tests, generated supplements, figures, and validation results, but it must not
invent publication claims, citations, or benchmarks.

## Check generated files before writing

Run the read-only checks first. If a check fails, identify the source change
and inspect the current diff before regenerating anything. Edit the canonical
input or renderer, regenerate only the affected outputs, then rerun the checks.
Never patch a generated file by hand. Use the output header to find its owner.

| Generated output | Regeneration command after `uv run --no-sync cogsecskills` |
| --- | --- |
| Skill specs, entry points, workflows and bindings | `definitions --write` |
| [Catalogue](docs/catalogue.md) | `catalogue --markdown --output docs/catalogue.md` |
| [Worked examples](docs/skill-worked-examples.md) | `examples --write` |
| [Evaluation readiness](docs/evaluation-readiness.md) | `evals --write` |
| Quality dashboard in Markdown and HTML | `dashboard --write` |
| Skill readiness scorecard in Markdown and JSON | `scorecard --write` |
| Skill handoff graph in Markdown and JSON | `graph --write` |
| Release claim matrix and metadata | `release-metadata --write` |
| Manuscript supplements S10 and S11, data and figures | `manuscript-assets --write` |

```bash
uv run --no-sync cogsecskills validate
uv run --no-sync cogsecskills doctor
for item in definitions playbooks scenarios examples evals dashboard scorecard graph release-metadata catalogue manuscript-assets
do
  uv run --no-sync cogsecskills "$item" --check || exit 1
done
```

`uv run --no-sync cogsecskills check` runs the same validation, quality, and
generated-file gates together with per-gate status output.

Inspect the resulting diff for unrelated edits, stale paths and generated
files that no longer belong to a skill. Keep changing metrics in generated
reports. Use a dated receipt when citing a measured result.

Opt-in and never a gate: `eval-live` runs scenario fixtures through a live
harness (exploratory screening; see [`docs/live-eval.md`](docs/live-eval.md)).

Use [`DESIGN.md`](docs/DESIGN.md) as the visual contract for generated figures, the
cover image, the HTML dashboard, and manuscript table density.

## Local AGENTS hierarchy

Use the nearest `AGENTS.md` when it exists:

- `src/cogsecskills/AGENTS.md` — Python runner, generators, validators, and CLI.
- `definitions/AGENTS.md` — canonical skill-substance authoring rules.
- `skills/AGENTS.md` — rendered skill tree rules; do not hand-edit definition-owned skills.
- `registry/AGENTS.md` — registry, group vocabulary, and optional harness profile metadata.
- `scenarios/AGENTS.md` — deterministic defensive scenario fixtures and expected answers.
- `docs/AGENTS.md` — public docs, generated dashboard, and claim-boundary wording.
- `docs/ageint/AGENTS.md` — educational upstream material.
- `docs/api/AGENTS.md` — API reference.
- `docs/audit/AGENTS.md` — original findings and follow-up evidence.
- `docs/manuscript/AGENTS.md` — manuscript source, generated supplements, figures, citations, and render gates.
- `tests/AGENTS.md` — test style, no-mock rule, and contract-test ownership.

## How to add a skill

1. Add a row to `registry/skills.yaml` (status `planned`), group must exist in
   `registry/groups.yaml`. If the catalogue size changes, update the README
   group-count table and `test_registry_enumerates_one_hundred_areas` in
   `tests/conformance/test_skill_library_conformance.py`.
2. Author it deterministically: create or update
   `definitions/<group>/<slug>.yaml`, then run
   `python -m cogsecskills definitions --write`. The renderer writes all
   conforming skill files and adapters bind every declared verb by construction.
   `python -m cogsecskills author <def>.json|yaml` remains available for one-off
   rendering; `author-batch` remains as a compatibility path for `_def.json`.
   Alternatively, `scaffold <group>.<slug>` for a hand-edited skeleton.
3. Run `python -m cogsecskills definitions --check`, `validate`, `doctor`,
   `scenarios --check`, `examples --check`, and the conformance tests.

All 156 catalogued areas are currently `implemented` and owned by canonical YAML
definitions rendered into the skill tree.

## Skill contract (enforced by `src/cogsecskills/quality/validate.py`)

- Every skill directory contains a spec, entry point, workflow and one
  binding per configured harness. Read the `harness` map in each skill's
  spec to find the adapter. The defaults are `claude`, `codex`, and `hermes`.
  Generated bindings must never have the same filename as an agent guide,
  including on case-insensitive filesystems. See the
  [skill contract](docs/skill-contract.md) for path rules.
- Installed skill copies are separate from the source tree. See the
  [installation guide](docs/harness-installation.md) for optional setup.
- Every harness adapter must include a Markdown binding table whose first column
  lists every neutral tool verb declared in `skill.yaml`.
- Tool verbs are a **closed set**: `read, search, write, exec, reason, web,
  delegate, ask`. Inventing a verb fails parsing.
- A skill marked `implemented` (registry or spec) must exist on disk and declare
  >=1 tool. A `planned` area with no folder is normal — not an error.
- Directory layout is `skills/<group>/<slug>/`; the parent dir name must equal the
  spec's `group`, and the leaf folder must equal the slug in `id: <group>.<slug>`.

## Operational rules

- All logic lives in `src/cogsecskills/`; definitions and skills are declarative
  data; the CLI remains a thin orchestrator over module functions.
- No mocks in tests — real `tmp_path` dirs and real YAML.
- Coverage floors: `pyproject.toml` sets `fail_under = 99`; the CI definition sets the same
  `--cov-fail-under=99`. Verify the current value with the test command
  below rather than copying stale numbers into prose.
- Optional harness profiles are documentation metadata until their ids are added
  to `cogsecskills.yaml`, adapters are regenerated, and validation passes.
- **Defensive only.** Skills recognize, assess, and defend against cognitive
  attack. Never author manipulation, influence-op playbooks, or offensive how-tos —
  this is inherited from AGEINT and enforced by review, not by code.

## Tests

Use the [static evidence check](docs/static-evidence-verification.md) for
documentation about the source parser. Keep those claims scoped to the finite
fixture and its duplicate-key behavior.

Tests live in per-concern packages under `tests/` (`core/`, `authoring/`,
`artifacts/`, `quality/`, `contract/`, `conformance/`). Run the whole suite —
the coverage gate defined in CI — rather than a hand-written top-level glob:

```bash
uv run --no-sync ruff check src/cogsecskills tests
uv run --no-sync ruff format --check src/cogsecskills tests
uv run --no-sync mypy
uv run --no-sync pytest --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99
```

While iterating, name a single package (e.g. `uv run --no-sync pytest tests/contract`).

## Maintenance

- Never put secrets in tracked files.
- Do not force-push or move existing tags.
- Do not bypass failing validation checks. Fix the failure and rerun the checks.
- Never edit generated artifacts by hand. Regenerate them from their sources.
