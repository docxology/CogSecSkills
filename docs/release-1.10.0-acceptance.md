# CogSecSkills v1.10.0 — local release candidate acceptance

Measured on 2026-12-26 (America/Los_Angeles) before the release tag and GitHub
publication. This receipt records local source, test, and rendered-artifact
evidence for the **v1.10.0 release candidate**. It does not establish hosted CI,
archive deposition, live-model behavior, or defensive field effectiveness. The
prior published **v1.8.0** receipt remains the authoritative external
publication record until v1.10.0 is published.

## Source And Verification

| Check | Result |
|---|---|
| Full suite | `pytest -n 4 --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99 -q`: **1719 passed**, **99.24% total coverage** with branch measurement enabled |
| Composite gates | `cogsecskills check`: **12/12 gates passed** (`validate`, `doctor`, `definitions`, `playbooks`, `scenarios`, `examples`, `evals`, `dashboard`, `scorecard`, `release-metadata`, `catalogue`, `manuscript-assets`) |
| Lint / format / types | `ruff check src/cogsecskills tests`: clean; `ruff format --check src/cogsecskills tests`: clean; `mypy`: no issues in 59 source files |
| Version consistency | `scripts/check_versioning.py --root .`: version `1.10.0` matches package `__version__`, `CITATION.cff`, and the newest `CHANGELOG.md` release heading |
| Library state | 156 implemented skills; 157 curated scenarios across 7 groups with 157 expected answers; 67 operational playbooks with 332 steps covering every implemented skill at least twice; scorecard average 10.00/10 (156 deep, 0 solid, 0 core, 0 thin); all 12 generated/validation gates current |
| Handoff graph | 242 directed playbook-adjacency edges; 50 cross-group edges; all 156 implemented skills have an outgoing target |
| Skill depth audit | Every definition declares at least 4 references, 5 workflow steps, 3 outputs, 2 inputs, and 5 triggers; no readiness gap remains |

## Rendered Manuscript Acceptance

The v1.10.0 candidate was rendered with the pinned sibling `docxology/template`
renderer staged as `projects/working/CogSecSkills`, using the public
`stage_03_render.py` and `stage_04_validate.py` pipeline stages.

| Artifact | Value |
|---|---|
| Manuscript sources | 19 files: 13 main sections, 4 supplemental sections, glossary, references |
| Figures | 7 body figures plus the title-page cover under `output/figures/` |
| PDF | `CogSecSkills.pdf` and `output/pdf/CogSecSkills_combined.pdf` identical; **97 pages**, **3,638,965 bytes**, SHA256 `dd5f1c86dc48bd67b850b480a9ee8a61e886a1cbc31ebe03844ac4a4dddcee26` |
| HTML | `output/web/index.html`: **609,149 bytes**, SHA256 `0e6f047e564c6d5d4b498ccad814e23fc471c322408212e716ab4f448f42d93b`; **19** manuscript fragment pages, including `10_operational_playbooks`, `11_handoffs_and_briefs`, and `12_skill_readiness_scorecard` |
| Template validation | **All checks passed**: PDF, transmission bookends, enabled render outputs, Markdown, output structure, figure registry, evidence registry, project design overlays, artifact manifest |
| Render provenance | Rendered provenance receipt: 889 source, 336 config, 42 output files |
| PDF content smoke | Normalized raw `pdftotext` output contains **156/156** skill display names; dotted ids are checked in the HTML S10 catalogue and JSON catalogue |
| Web content smoke | `S10_skill_catalogue.html` contains **156/156** exact skill identifiers across 7 group sections; `output/data/skill_catalogue.json` contains 156 rows |

Render logs reported no unresolved citations, missing figures, or failed
validation checks. This acceptance did not include a fresh browser visual
inspection, and it does not turn the local render into a published or archived
release.

## Release Identity Boundary

The software concept remains
[10.5281/zenodo.21513316](https://doi.org/10.5281/zenodo.21513316); the
historical v1.8.0 version DOI
[10.5281/zenodo.23090954](https://doi.org/10.5281/zenodo.23090954) is not a
v1.10.0 deposit. The v1.10.0 candidate has no version DOI, GitHub release, or
archive receipt until the publication step creates them.
