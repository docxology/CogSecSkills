# CogSecSkills v1.9.0 — local source candidate acceptance

Measured on 2026-12-25 (America/Los_Angeles) before any GitHub pull request or
publication decision. This receipt records local source, test, and rendered
artifact evidence for the **v1.9.0 local source candidate**. It does not
establish hosted CI, external publication, archive deposition, live model
behavior, or defensive field effectiveness. The published **v1.8.0** receipts
remain the latest release evidence: [local acceptance](release-1.8.0-acceptance.md)
and [publication receipt](release-1.8.0-publication.md).

## Source And Verification

| Check | Result |
|---|---|
| Full suite | `pytest -n 4 --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99 -q`: **1713 passed**, **99.29% total coverage** with branch measurement enabled (5486 statements, 29 misses; 1946 branches, 24 partial) |
| Composite gates | `cogsecskills check`: **11/11 gates passed** (`validate`, `doctor`, `definitions`, `playbooks`, `scenarios`, `examples`, `evals`, `dashboard`, `release-metadata`, `catalogue`, `manuscript-assets`) |
| Lint / format / types | `ruff check src/cogsecskills tests`: clean; `ruff format --check src/cogsecskills tests`: clean; `mypy`: no issues in 58 source files |
| Library state | 156 implemented skills; 157 curated scenarios across 7 groups with 157 expected answers; 64 operational playbooks with 319 steps covering all 156 implemented skills at least twice; all 11 generated/validation gates current |
| New contracts covered | Deterministic related-skill relation map, `related --limit` and `plan` CLI, and `SKILL.md` links; operational playbooks (`playbooks`, `--check`, `--coverage`, `--skill`, composite gate) covering every implemented skill at least twice; bidirectional `## Playbooks` sections in every rendered `SKILL.md`; playbook membership-depth and cross-group metrics in coverage and dashboard payloads; composite `check`; native `install` for Claude Code, Codex, and Hermes with dry-run and collision preflight; `route --group`; 232-edge playbook handoff adjacency with `## Handoffs` sections, `playbooks --skill`, `brief` command, and dashboard handoff metrics; manuscript ergonomics, playbook, and handoff/brief sections and evidence ledger |
| Skill depth audit | No definition has fewer than 3 declared references or 3 workflow steps; the targeted weak-definition pass raised 23 definitions to at least 3 references and, where needed, at least 5 workflow steps |

## Rendered Manuscript Acceptance

The v1.9.0 candidate was rendered with the pinned sibling `docxology/template`
renderer staged as `projects/working/CogSecSkills`, using the public
`stage_03_render.py` and `stage_04_validate.py` pipeline stages.

| Artifact | Value |
|---|---|
| Manuscript sources | 18 files: 12 main sections, 4 supplemental sections, glossary, references |
| Figures | 7 body figures plus the title-page cover, all present under `output/figures/` |
| PDF | `CogSecSkills.pdf` and `output/pdf/CogSecSkills_combined.pdf` identical; **95 pages**, **3,637,446 bytes**, SHA256 `a917271b335c6635015e7fdf3877c448f14abb11b1e927d912d0b03e955a5775` |
| HTML | `output/web/index.html`: **598,973 bytes**, SHA256 `52014004149fbe9eed3bbd7aa0780b21758772d0a89066d29d5aee1bfe2bd002`; 18 manuscript fragment pages including `08`, `09`, `10_operational_playbooks`, and `11_handoffs_and_briefs` |
| Template validation | All 9 checks passed: PDF, transmission bookends, enabled render outputs, Markdown, output structure, figure registry, evidence registry, project design overlays, artifact manifest |
| Render provenance | Rendered provenance receipt: 881 source, 335 config, 38 output files |
| PDF content smoke | Raw `pdftotext` output normalized for whitespace and apostrophes contains **156/156** exact skill names; full dotted ids are verified in the S10 HTML catalogue and JSON catalogue |
| Web content smoke | `S10_skill_catalogue.html` contains **156/156** exact skill identifiers across 7 group sections; `output/data/skill_catalogue.json` contains 156 rows |

Render logs reported no unresolved citations, missing figures, or failed
validation checks. This acceptance did not include a fresh browser visual
inspection, and it does not turn the local render into a published or archived
release.

## Release Identity Boundary

The current software concept remains
[10.5281/zenodo.21513316](https://doi.org/10.5281/zenodo.21513316); v1.8.0's
version DOI [10.5281/zenodo.23090954](https://doi.org/10.5281/zenodo.23090954)
is historical and must not be treated as a v1.9.0 deposit. The v1.9.0 candidate
has no version DOI, GitHub release, or archive receipt until a separate release
and publication step explicitly creates one.
