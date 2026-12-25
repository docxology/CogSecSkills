# CogSecSkills v1.9.0 — local source candidate acceptance

Measured on 2026-12-24 (America/Los_Angeles) before any GitHub pull request or
publication decision. This receipt records local source, test, and rendered
artifact evidence for the **v1.9.0 local source candidate**. It does not
establish hosted CI, external publication, archive deposition, live model
behavior, or defensive field effectiveness. The published **v1.8.0** receipts
remain the latest release evidence: [local acceptance](release-1.8.0-acceptance.md)
and [publication receipt](release-1.8.0-publication.md).

## Source And Verification

| Check | Result |
|---|---|
| Full suite | `pytest -n 4 --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99 -q`: **1679 passed**, **99.41% total coverage** with branch measurement enabled (4871 statements, 21 misses; 1684 branches, 18 partial) |
| Composite gates | `cogsecskills check`: **10/10 gates passed** (`validate`, `doctor`, `definitions`, `scenarios`, `examples`, `evals`, `dashboard`, `release-metadata`, `catalogue`, `manuscript-assets`) |
| Lint / format / types | `ruff check src/cogsecskills tests`: clean; `ruff format --check src/cogsecskills tests`: clean; `mypy`: no issues in 56 source files |
| Library state | 156 implemented skills; 157 curated scenarios across 7 groups with 157 expected answers; all 10 generated/validation gates current |
| Skill depth audit | No definition has fewer than 3 declared references or 3 workflow steps; the targeted weak-definition pass raised 23 definitions to at least 3 references and, where needed, at least 5 workflow steps |
| New contracts covered | Deterministic related-skill relation map and SKILL.md links; composite `check`; native Claude Code `install` with dry-run and collision preflight; manuscript ergonomics section and evidence ledger |

## Rendered Manuscript Acceptance

The v1.9.0 candidate was rendered with the pinned sibling `docxology/template`
renderer staged as `projects/working/CogSecSkills`, using the public
`stage_03_render.py` and `stage_04_validate.py` pipeline stages.

| Artifact | Value |
|---|---|
| Manuscript sources | 16 files: 10 main sections, 4 supplemental sections, glossary, references |
| Figures | 7 body figures plus the title-page cover, all present under `output/figures/` |
| PDF | `CogSecSkills.pdf` and `output/pdf/CogSecSkills_combined.pdf` identical; **92 pages**, **3,616,560 bytes**, SHA256 `34f82185f6f1960e8a620943bf7529d36e4e2acac0decf93ff2d03368297b49b` |
| HTML | `output/web/index.html`: **583,602 bytes**, SHA256 `a636e9222de9c35b5a157ace7a707d5fcc31ebf6990ed1d226bef242fe39d3b4`; 16 manuscript fragment pages including the new `08` and `09` sections |
| Template validation | All 9 checks passed: PDF, transmission bookends, enabled render outputs, Markdown, output structure, figure registry, evidence registry, project design overlays, artifact manifest |
| Render provenance | Rendered provenance receipt: 874 source, 333 config, 37 output files |
| PDF content smoke | Raw `pdftotext` output normalized for whitespace contains **156/156** exact skill identifiers |
| Web content smoke | `S10_skill_catalogue.html` contains **156/156** skill identifiers across 7 group sections; `output/data/skill_catalogue.json` contains 156 rows |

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
