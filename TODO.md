# CogSecSkills TODO

Forward-only tracker for source-owned work. Keep history in completed changelog
or commit messages; keep this file focused on the current state and next useful
work.

## Verified State (v1.10.0 published; graph and bundles round, 2026-12-26)

The **v1.10.0** release is published. Local checks are recorded below; the
published source, assets, hosted CI, and Zenodo record are recorded in
[`docs/release-1.10.0-publication.md`](docs/release-1.10.0-publication.md), and
the local source/render acceptance is in
[`docs/release-1.10.0-acceptance.md`](docs/release-1.10.0-acceptance.md).
The earlier v1.9.0 local candidate and the v1.8.0 publication remain historical.

- Library gate: `validate` -> `0 error(s), 0 warning(s)`.
- Quality gate: `doctor` -> `validation: 0 error(s); quality: 0 finding(s)`.
- Definition gate: `definitions --check` -> `canonical definitions are current`.
- Playbook gate: `playbooks --check` -> `playbook registry is current: 67 playbooks across 7 groups; 332 steps; 156/156 skills covered; minimum 2 memberships; 28 cross-group playbooks`.
- Scenario gate: `scenarios --check` -> `157 scenarios across 7 groups; 157 expected answers checked`.
- Example gate: `examples --check` -> `worked examples are current`.
- Eval gate: `evals --check` -> `offline evaluation fixtures are current`.
- Dashboard gate: `dashboard --check` -> `quality dashboard is current`.
- Scorecard gate: `scorecard --check` -> `skill readiness scorecard is current`.
- Graph gate: `graph --check` -> `skill handoff graph is current`.
- Release gate: `release-metadata --check` -> `release metadata is current (local mode)`.
- Manuscript gate: `manuscript-assets --check` -> `manuscript assets are current`.
- Routing gate: `scenarios --routing` -> 156 distinct skills with authored scenarios. Each expected target appears among the first five suggestions.
- Composite gate: `check` -> `13/13 gates passed`.
- Operational playbooks: `registry/playbooks.yaml` defines 67 authored multi-skill sequences (332 steps) across all 7 groups and references all 156 implemented skills at least twice; `playbooks` lists, searches, or prints one sequence with `--id`, `--skill` finds playbook memberships, `--coverage` reports per-group coverage, membership depth, and cross-group counts, the `playbooks` gate enforces group, skill, and two-membership depth, and every rendered `SKILL.md` carries a generated `## Playbooks` section.
- Handoffs and briefs: playbook adjacency yields 242 directed handoff edges across all 156 skills (50 cross-group); `## Handoffs` sections render all targets; `playbooks --skill` reverse-lookup and `brief` compose routes, playbook steps, and handoffs; dashboard reports handoff totals and top edges.
- Handoff graph and bundles: `graph --write` generates `docs/skill-graph.md` and `output/data/skill_graph.json` with 156 skills, 242 directed edges, 50 cross-group edges, 32 group-level edges, and 265 total handoff weight; `graph --check` is the thirteenth composite gate. `bundle` packages selected rendered skills into deterministic zips with `bundle.json` per-file SHA-256 manifests, fixed zip metadata, `--dry-run`, `--force`, and preflight refusal for symlinks, existing destinations, missing `SKILL.md`, and unsupported entries.
- Skill readiness scorecard: `scorecard --write` generates Markdown and JSON summaries over 10 explicit checks; all 156 skills now score 10/10 (156 deep, 0 solid, 0 core, 0 thin): every definition has at least 4 references, 5 workflow steps, 3 outputs, 2 inputs, and 5 triggers, and all six non-definition readiness checks pass for every skill.
- Related skills and install contracts: all 156 `SKILL.md` files include deterministic related-skill links; `related` and `route --group` are exposed in the CLI and gateway; native install supports Claude Code, Codex, and Hermes with collision preflight and dry-run.
- Planning discovery: `plan` composes route ranking with bounded related handoffs; `related --limit` bounds the relation list; the Codex gateway exposes `plan`.
- Manuscript render: 98-page PDF and 19-fragment HTML rendered from 19 source files; template validation all 9 checks passed; HTML contains 156/156 exact skill identifiers and PDF text contains all 156 skill names (one typographic apostrophe variant).
- Test gate: `pytest -n 4 --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99` -> `1728 passed`, `99.27% total coverage` with branch measurement enabled.
- Lint and type gate: `ruff check src/cogsecskills tests` + `ruff format --check src/cogsecskills tests` clean; `mypy` -> `Success: no issues found in 61 source files`.

## Historical verification (2026-10-18 and earlier)

- Test gate: `uv run pytest --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99` -> `1291 passed in 103.27s`, `99.54% total coverage` with branch measurement enabled (Python 3.14.8, macOS).
- Lint gate: `uv run ruff check src/cogsecskills tests` + `uv run ruff format --check src/cogsecskills tests` -> clean; 124 files already formatted.
- Type gate: `uv run mypy` -> `Success: no issues found in 51 source files`; use `uv sync --locked --extra dev --extra figures` for the complete development environment.
- Installed wheel: v1.8.0 runtime-only isolated environments on Python 3.14.4 and 3.10.20 pass version, doctor, definitions, and scenarios from an unrelated working directory with `--root`; default doctor from the library checkout also passes.
- Python legs: all five Python 3.10–3.14 hosted CI jobs passed at release commit `38f4b8e17c97d18a69a906f4a895a7cbb730e786`, including clean-wheel smoke; [run 36925387817](https://github.com/docxology/CogSecSkills/actions/runs/36925387817).
- Manuscript: the v1.8.0 71-page local PDF and HTML retain all 100 catalogue rows; root/output PDFs have identical hashes. Receipt: [`docs/release-1.8.0-acceptance.md`](docs/release-1.8.0-acceptance.md).
- Independent review: artifact and runtime custody repros pass after repair; historical review details and limits remain in [`docs/review-2026-10-01.md`](docs/review-2026-10-01.md); current release acceptance is recorded separately.
- Publication: [GitHub v1.8.0](https://github.com/docxology/CogSecSkills/releases/tag/v1.8.0) has six verified assets; [Zenodo version DOI `10.5281/zenodo.23090954`](https://doi.org/10.5281/zenodo.23090954) is published under software concept `10.5281/zenodo.21513316`. Independent full-inventory comparison matched all 941 archived files to the immutable tag.

## Ongoing Guardrails

- Keep verification prose aligned with the exact latest gate run after any source edits.
- Rerun `manuscript-assets --write` and `--check` after registry or skill metadata changes.
- Rerun `definitions --write` and `--check` after canonical skill-definition changes.
- Rerun `scenarios --check` after scenario fixture or quality-field changes.
- Rerun `examples --write` and `--check` after worked-example source changes.
- Never hand-edit generated files; regenerate via the owning `--write` command (see `AGENTS.md`).
- Preserve the defensive-only boundary; do not add offensive influence-operation playbooks.

## Discovered 2026-09-07 (session audit)

- MINOR — cleared: stale top-level `manuscript/S10_skill_catalogue.md` and
  `manuscript/S11_skill_metadata_matrix.md` were dead duplicates of the
  `docs/manuscript/` generated files left behind by the manuscript migration
  (`f860c60` moved the writers; nothing referenced the old copies). Deleted.
- MINOR — cleared: tracked `output/.DS_Store` macOS junk removed and `.DS_Store`
  added to `.gitignore`.
- MINOR — cleared: `docs/manuscript/MANUSCRIPT_STATUS.md` described its own
  legacy location as `docs/manuscript/` (migration find-replace artifact); the
  intended legacy top-level `manuscript/` references are restored.
- MINOR — cleared: CHANGELOG had no entry for post-v1.7.0 work (2026-07-29 →
  2026-09-01, including the Python 3.10 CI-leg fix); added an `Unreleased`
  section.
- MINOR — cleared: coverage-floor drift — `pyproject.toml` enforced `fail_under
  = 90` while CI enforced `--cov-fail-under=97` (and docs quoted 90.94% / 97);
  both now enforce 99 and README / AGENTS / ISA / tests / architecture docs
  agree.
- CI matrix 3.10–3.13 was missing Python 3.14 (GA and supported by
  `setup-uv`/`uv`); the matrix now includes 3.14 with a local full-suite
  verification (see `Minor: CI Hardening`).
- MINOR — cleared: `CONTRIBUTING.md` still quoted the 90% coverage gate (two
  spots) and a stdout-redirect catalogue command; aligned to the 99% gate and
  the canonical `catalogue --markdown --output docs/catalogue.md`.
- MINOR — cleared: `docs/cli.md`'s `show` example carried a stale skill
  version (`1.1.0`); the real `sat.sorting` version is `0.1.0`.
- MINOR — cleared: the `cli.py` module usage example pointed at
  `docs/skill_catalogue.md`; the canonical generated path is
  `docs/catalogue.md` (per `docs/cli.md` and `AGENTS.md`).
- MINOR — cleared: `ISA.md` still described the project as living at the
  private template sidecar (`projects/working/CogSecSkills`); updated to the
  canonical public-repository reality (`docxology/CogSecSkills`, CI + Zenodo,
  template used only for render).
- MINOR — cleared: `CONTRIBUTING.md`'s setup block ran `pytest --cov` right
  after a plain `uv sync`, which does not install the `dev` extra
  (pytest/mypy/ruff); the block now uses `uv sync --extra dev`. The other
  `uv sync` install blocks (README, QUICKSTART, docs/harness-installation)
  only run core-CLI gates afterward and are correct as-is.
- MEDIUM — cleared: `catalogue` was the only generated output without a
  `--check` drift gate (the earlier contributor guide listed `docs/catalogue.md` as generated, CI
  gated the other eight surfaces); added `catalogue --check` (default target
  `docs/catalogue.md`, `--output` overrides) with contract tests and a CI
  coherence-gate step.
- MEDIUM — cleared: CI installed with `uv pip install -e ".[dev,figures]"`,
  resolving fresh from PyPI and ignoring `uv.lock` (a new ruff/pytest release
  could break CI with no repo change); CI now runs
  `uv sync --locked --extra dev --extra figures`, plus a workflow
  `concurrency` group so superseded runs cancel.
- MINOR — cleared: `validate_skill` had no way to drive its
  "cannot realise verbs" branch with real inputs (all default harnesses
  support the full verb set), so its test monkeypatched the internal
  `check_conformance` call against the no-mocks rule; `validate_skill` now
  exposes the same `support` seam as `check_conformance` and the test uses it.
- MINOR — cleared: three tests asserted only `len(findings) > 0` on
  deterministic error paths (unknown example skill id, definitions with no
  on-disk skill ×2); tightened to pin the exact finding strings.
- MINOR — cleared: stale gate numbers survived in the earlier contributor guide (">=90%"
  coverage comment), `tests/AGENTS.md` and `src/cogsecskills/AGENTS.md`
  (`--cov-fail-under=97`); all aligned to 99.
- MINOR — cleared: `ISA.md` frontmatter `progress:` and the timeless ISC-6/7/17
  evidence line still carried v1.7.0-release-era numbers (873 tests/98.84%);
  frontmatter and evidence updated to the measured 2026-09-07 state, dated
  verification entry appended.
- MINOR — cleared: `.zenodo.json` still said version `1.0.0` while
  CITATION.cff/codemeta.json/pyproject say 1.7.0; aligned.
- MINOR — cleared: `docs/manuscript/MANUSCRIPT_STATUS.md` cited
  `infrastructure.core.project_paths.resolve_manuscript_dir`, a symbol that
  exists nowhere (the template's real resolver is
  `infrastructure.publishing.export_bundle.resolve_source_manuscript_dir`);
  dropped the brittle cross-repo citation in favor of the semantic fallback
  note.

## Minor: Coverage

- Maintain the declared 99% total coverage floor with branch measurement enabled.
- Add meaningful real-file and real-process regressions for new contracts and failure cases; preserve platform limits explicitly.

## Minor: CI Hardening

- Maintain the `--cov-fail-under=99` CI gate and keep it in agreement with
  `pyproject.toml` `fail_under` across the supported Python 3.11–3.15 CI matrix.

## Minor: Build Metadata

- Preserve SPDX license metadata and the declared setuptools minimum; repeat
  wheel and sdist acceptance when build metadata changes, including the oldest
  supported Python and declared minimum backend.

## Medium: Skill Definition Depth

- Audit all 156 canonical definitions periodically for potential domain deepening in evidence requirements and uncertainty handling.
- Expand scholarly anchors and reference density across emerging intelligence literature.

## Medium: Manuscript Maintenance

- Verified v1.7.0 baseline on 2026-10-01: the root and output PDFs are identical
  local renders (71 pages, cover plus seven body figures, all 100 skill
  identifiers). HTML retains all 100 catalogue rows. Render/content/visual
  receipts and artifact hashes are in `docs/review-2026-10-01.md`.
- Verified v1.8.0 local render on 2026-10-01: both retained PDFs are identical;
  PDF and HTML retain all 100 skills. The new hashes and content/layout evidence
  are in `docs/release-1.8.0-acceptance.md`.
- Repeat source validation and rendering after future source changes. The
  explicit combined-render APIs in
  `docs/manuscript/05_reproducibility.md` use the installed sibling template and
  XeLaTeX against this checkout directly.
- Keep an updated archive deposit separate from local render acceptance.

## Medium: AGEINT Docs

- Verified 2026-08-30: each group primer in `docs/ageint/` names many concrete
  skills from its group inline (e.g. `cognitive-security.md` names 20+ of 24);
  cross-references are active. Periodically re-audit against the 156-skill
  taxonomy as definitions deepen.

## Major: Empirical Evaluation

- Implemented 2026-09-07 (not fully cleared): the live-runtime eval harness
  ships (`eval-live`, `runtime_eval.py`, `docs/live-eval.md`) — real harness
  subprocesses, deterministic transcript screening against scenario contracts,
  mechanical rubric screening, claim-bounded reports, and a config seam for
  any harness CLI. Run against a real Claude Code invocation
  (sat-ach-safe: 6/7 checks; missing section headers flagged) plus 12
  no-mock tests.
- Remaining: human-rubric review of live transcripts
  (`docs/analyst-output-review.md`) and any comparison against unstructured
  prompting stays exploratory until externally reviewed; per-run cost means
  no scheduled live runs in CI.

## Major: Live Connector Integrations

- Add connector-specific OSINT/web harness notes only when live connectors are intentionally wired.
- Require privacy/legal checks, source custody, rate-limit handling, and connector-specific tests before describing a connector as supported.
- Document the connector boundary in `docs/connector-boundaries.md` when a live connector is wired.
- Scoped 2026-09-07: see `docs/cross-repo-scoping.md` §2 — preferred seam is
  wrapping the platform `hum-search` process contract, declared via
  `runtime_eval.harness_commands`-style config rather than direct provider SDKs.

## Major: Publication Maintenance

- For future releases, repeat source/render/package gates, the hosted matrix,
  asset checksum checks, and full archive/source comparison; follow
  `docs/release-checklist.md` and `docs/cross-repo-scoping.md` §3.
- Preserve immutable published tags. Keep post-publication citation and ledger
  updates separate from the deposited source and released wheel metadata.
- Preserve the separate historical v1.0.0 manuscript archive and explicitly
  distinguish the existing software record's v1.7.0 source link from its stale
  `1.0.0` version metadata.
- Add verified external citations only when a manuscript claim needs external literature rather than project-local evidence.

## Workflowz review — 2026-11-10

Review coverage (bounded; no new actionable findings): read the root `AGENTS.md`, `README.md`, `TODO.md`, `pyproject.toml`, and `.python-version`; inspected supplied excerpts of the CLI, core loaders/registry/config/spec/YAML handling, authoring and validation modules, live-eval process/template handling, and representative test fixtures. The `pass` in `src/cogsecskills/runtime/process.py:34` is an intentional `ProcessLookupError` race handler; scaffold `status: "stub"` values in `src/cogsecskills/authoring/scaffold.py:86` are explicit authoring lifecycle states, not silent production substitutes; test `stub` rows and `/fake` paths are real-input fixtures. Python evidence is internally mixed: `.python-version:1` requests `3.15`, `pyproject.toml:21` declares `>=3.11` while README.md:6 advertises `3.10+`, and `pyproject.toml:62,90` target mypy/ruff at 3.10; the packet contains no dependency, fixture, CI, or deployment evidence sufficient to prescribe a runtime change. No mock/fallback/NotImplemented production defect or other concrete improvement survived the supplied evidence. Re-review when a concrete failure, dependency/runtime constraint, or relevant source change provides new evidence.
