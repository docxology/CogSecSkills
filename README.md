# CogSecSkills

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21513316.svg)](https://doi.org/10.5281/zenodo.21513316)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)

**Agentic tool-use skills for Cognitive Security and analytic tradecraft** — a
library of **156 analytic skills** (Structured Analytic Techniques, cognitive-
security defenses, OSINT integrity, counterintelligence, and critical review),
each authored once as a **harness-neutral skill** with default adapters for
Claude Code, Codex, and Hermes, and the same structural contract for any
additional configured harness.

![CogSecSkills overview: 156 analytic skills in seven taxonomy groups, install-and-verify steps, agent-harness connection and the source-owned run flow](figures/cogsecskills_cover_installation.png)

## Verify a local source record

Use the [static evidence guide](docs/static-evidence-verification.md) to replay
two synthetic YAML records with the production parser. It checks that a single
source is preserved and ambiguous duplicate source keys are reported. The
fixture needs Python 3.11 or newer and the locked development environment.
It gives a parser result, separate from broader skill-library evidence.

## Install

```bash
git clone https://github.com/docxology/CogSecSkills.git
cd CogSecSkills
uv sync --locked
uv run python -m cogsecskills validate     # 0 errors over all 156 skills

# Find the right skill by keyword or task, then read its entry point
uv run python -m cogsecskills search "competing hypotheses" --group sat
uv run python -m cogsecskills route "verify a viral claim before sharing it" --details
uv run python -m cogsecskills plan "verify a viral claim before sharing it" --related-limit 3
uv run python -m cogsecskills brief "verify a viral claim before sharing it" --limit 2 --playbook-limit 1
uv run python -m cogsecskills playbooks "verify a viral claim"
uv run python -m cogsecskills show sat.analysis_of_competing_hypotheses --markdown
uv run python -m cogsecskills related sat.analysis_of_competing_hypotheses
uv run python -m cogsecskills graph --group sat
uv run python -m cogsecskills check   # all validation and drift gates

# Install native skills for Claude Code, Codex, or Hermes (preflight first)
uv run python -m cogsecskills install --harness claude --dest .claude/skills --all --dry-run
uv run python -m cogsecskills install --harness claude --dest .claude/skills --all

# Package rendered skills as a deterministic portable zip for offline sharing
uv run python -m cogsecskills bundle --dest cogsecskills-bundle.zip --all --dry-run
```

To connect an agent harness, point it at `skills/<group>/<slug>/SKILL.md`, run
`workflow.md`, and bind tools through the adapter path in the `skill.yaml` harness map.
Each rendered `SKILL.md` is self-contained: it carries inputs/outputs tables, a
numbered procedure outline, minimum quality gate, anti-criteria, a deterministic
`Related skills` section linking up to four related entries, a `Playbooks`
section listing the authored operational sequences that include the skill, and
a `Handoffs` section giving deterministic next-step handoff targets derived from
playbook adjacency.
For recurring multi-step tasks, `cogsecskills playbooks` lists and ranks 67
operational sequences over those skills, covering the full 156-skill library
with at least two playbook memberships per skill; see
[`docs/playbooks.md`](docs/playbooks.md). Use `playbooks --coverage` to see
per-group coverage, membership depth, cross-group sequencing, and the `Handoff`
graph; `cogsecskills brief` composes route candidates, matching playbooks, and
next-step handoffs for one request; `cogsecskills graph` renders the same
242-edge handoff graph in text, JSON, Mermaid, or Graphviz DOT form. See
[`docs/briefs.md`](docs/briefs.md) and [`docs/skill-graph.md`](docs/skill-graph.md).
The full command reference is in [Usage](#usage); harness details are in
[`docs/harness-installation.md`](docs/harness-installation.md) and
[`docs/harness-cookbook.md`](docs/harness-cookbook.md).

`cogsecskills install --harness claude`, `--harness codex`, or `--harness hermes`
flattens rendered skills into native kebab-case folders (`cogsec-<group>-<slug>`),
rewrites each `SKILL.md` frontmatter `name`, and preflights every destination
before writing. It refuses to overwrite an existing folder, file, or symlink.
Select all skills with `--all`, one group with `--group GROUP`, or individual
ids with repeated `--skill ID`; use `--dry-run` to preview the plan and
`--format json` for machine-readable output.

`cogsecskills bundle --dest FILE.zip` packages rendered skill folders into a
deterministic offline zip containing `bundle.json` (per-file SHA-256 hashes),
`README.md`, and sorted `skills/<group>/<slug>/` paths. It refuses symlinked
sources, missing `SKILL.md`, and existing destinations unless `--force` is
given; see [`docs/bundles.md`](docs/bundles.md).

For discoverable Codex access to all 156 techniques, install the optional
[Codex gateway](docs/harness-installation.md#discoverable-codex-gateway).

## Read it / cite it

- **Development source:** `2026.12.30` is unreleased. The
  [source manifest](docs/manuscript/S02_release_manifest.md) distinguishes the
  current draft from retained reader files and prior publications.
- **Retained manuscript:** [`CogSecSkills.pdf`](CogSecSkills.pdf) and
  [HTML](output/web/index.html). For **v1.10.0** (2026-12-26), use the
  [published citation](docs/releases/v1.10.0/CITATION.cff). Its local render and gate receipt is
  [`docs/release-1.10.0-acceptance.md`](docs/release-1.10.0-acceptance.md) and its
  [publication receipt](docs/release-1.10.0-publication.md) records the GitHub
  release, exact source, hosted CI, and archive record.
  The earlier **v1.9.0** local candidate remains historical in
  [`docs/release-1.9.0-acceptance.md`](docs/release-1.9.0-acceptance.md).
  The historical published **v1.8.0** manuscript (2026-10-01) is
  recorded by its [local acceptance](docs/release-1.8.0-acceptance.md) and
  [publication receipt](docs/release-1.8.0-publication.md), including rendered
  artifacts, exact release source, hosted CI, and archive verification.
  [The prior v1.7.0 review](docs/review-2026-10-01.md) preserves its own evidence
  and limits; use each release's receipt for later artifact identities.
- **Software archive:** concept DOI
  [10.5281/zenodo.21513316](https://doi.org/10.5281/zenodo.21513316).
  The current release **v1.10.0** has version DOI
  [10.5281/zenodo.25669339](https://doi.org/10.5281/zenodo.25669339) and a
  [GitHub release](https://github.com/docxology/CogSecSkills/releases/tag/v1.10.0)
  with the verified manuscript, web bundle, source archive, and distributions.
  Historically published **v1.8.0** has version DOI
  [10.5281/zenodo.23090954](https://doi.org/10.5281/zenodo.23090954) and its
  [GitHub release](https://github.com/docxology/CogSecSkills/releases/tag/v1.8.0).
  The separate historical v1.0.0 manuscript archive has concept
  [10.5281/zenodo.20804585](https://doi.org/10.5281/zenodo.20804585), version
  [10.5281/zenodo.20804586](https://doi.org/10.5281/zenodo.20804586).
  Development metadata is in [`CITATION.cff`](CITATION.cff). The tag and retained
  manuscript carry the software concept DOI; the version DOI was assigned
  after publication and is recorded by a separate citation follow-up on main.
  Local source gates and live archive verification remain separate evidence.
- **New here?** [`QUICKSTART.md`](QUICKSTART.md) · **Docs map:**
  [`docs/README.md`](docs/README.md) · [Static evidence verification](docs/static-evidence-verification.md)

The library is strictly **defensive, educational, and accountable**. Its
educational upstream is the [AGEINT](docs/ageint/README.md) curriculum. These
skills recognize, assess, and defend against cognitive attack — they do not
author manipulation.

## The three coherent artifacts

| Artifact | Role | Where |
|----------|------|-------|
| **Teach** | the concepts (the *why*) | [`docs/ageint/`](docs/ageint/README.md) |
| **Plan** | catalogue of all 156 skill areas (the *what*) | [`registry/skills.yaml`](registry/skills.yaml) |
| **Build** | canonical definitions and rendered multiharness skill implementations (the *how*) | [`definitions/`](definitions/) and [`skills/`](skills/) |

`python -m cogsecskills validate` keeps Plan and Build coherent: every on-disk
skill must be catalogued, and every `implemented` catalogue entry must exist.

## Skill groups (workflow subfolders)

| Group | Focus | Count |
|-------|-------|-------|
| `sat` | Structured Analytic Techniques (Heuer & Pherson) | 42 |
| `cognitive_security` | Defending perception, reasoning, decision-making | 36 |
| `critical_review` | Adversarial + constructive review (incl. **project critical review**) | 22 |
| `osint_integrity` | Open-source collection with provenance discipline | 18 |
| `counterintelligence` | Denial/deception detection, process hardening | 14 |
| `information_environment` | Narratives, influence ops, coordinated behavior | 13 |
| `research_methods` | Synthesis, evidence grading, calibrated estimation | 11 |

**All 156 areas are fully implemented** as conforming, multiharness skill folders —
each with a real, technique-accurate procedure, a fitting tool plan, and adapters
that bind every declared verb under the configured harness set. The default
configured set is Claude Code, Codex, and Hermes.
`python -m cogsecskills report` shows the live counts (implemented: 156).

All 156 skills now have persistent canonical definitions under `definitions/`.
`python -m cogsecskills definitions --write` renders the full `skills/` tree
deterministically from that source layer, and `definitions --check` proves the
definitions and rendered files have not drifted.
`python -m cogsecskills scenarios --check` adds a deterministic defensive
readiness gate. The [157 scenarios](scenarios/defensive_readiness.yaml) cover
all 156 implemented skills with 129 defensive requests and 28 refusal and
redirection cases. Every skill needs a distinct prompt, a match in the first
five suggestions and an authored answer that meets its local contract.
The check runs offline.
`python -m cogsecskills examples --write` generates one worked defensive
example per skill from `examples/skill-worked-examples.yaml`.
`python -m cogsecskills evals --write` generates authored expected-answer
fixtures and reports from scenario expected answers; it does not call live
models.
`python -m cogsecskills dashboard --write` generates a 156-skill quality
dashboard for navigation and drift review across scenarios, offline evals,
worked examples, quality capsules, harnesses, references, and source paths,
with Markdown, static HTML, and JSON views.
`python -m cogsecskills scorecard --write` generates a deterministic 156-skill
readiness scorecard over definition depth, scenario and worked-example
coverage, playbook participation, and handoff reach, with Markdown and JSON
views.
`python -m cogsecskills graph --write` generates a deterministic Markdown and
JSON handoff graph over playbook adjacency, including group-level and top
skill-level edge tables.
`python -m cogsecskills release-metadata --write` generates the local release
claim matrix and metadata snapshot without publishing, tagging, or archiving.
Exact git revision, branch, and dirty-state values are observed at command
runtime rather than embedded in committed generated files.

## Anatomy of a skill

```
skills/<group>/<slug>/
  skill.yaml          # generated harness-neutral spec
  SKILL.md            # harness-facing entry point (frontmatter + doc)
  workflow.md         # the agentic procedure, each step tagged with a tool verb
  harness/
    claude.adapter.md # default adapter: Claude Code tools
    codex.md          # default adapter: Codex tools
    hermes.md         # default adapter: Hermes function calls
    <name>.md         # optional configured harness adapter
```

A skill declares its capabilities as **closed-set tool verbs** (`read`, `search`,
`write`, `exec`, `reason`, `web`, `delegate`, `ask`). Each harness adapter binds
those verbs to concrete tools in a Markdown binding table. The validator checks
that each declared verb has one nonempty tool binding in every configured
adapter. This establishes structural conformance. Whether a given runtime can
use a tool depends on its installation and permissions.

The persistent source of truth for authored skill substance is
`definitions/<group>/<slug>.yaml`; `skill.yaml` and the companion Markdown files
are the generated, harness-facing build outputs.

## Usage

```bash
# Install from GitHub and validate the library
git clone https://github.com/docxology/CogSecSkills.git
cd CogSecSkills
uv sync --locked
uv run python -m cogsecskills validate

# List the catalogue (all 156 areas)
uv run python -m cogsecskills list
uv run python -m cogsecskills list --group sat --status implemented
uv run python -m cogsecskills list --limit 10 --format json

# Inspect one skill (JSON spec, or the rendered SKILL.md entry point)
uv run python -m cogsecskills show sat.analysis_of_competing_hypotheses
uv run python -m cogsecskills show sat.analysis_of_competing_hypotheses --markdown

# Search by names, triggers, tags, and metadata; or route a free-text need
uv run python -m cogsecskills search "competing hypotheses" --group sat
uv run python -m cogsecskills route "verify a viral claim before sharing it" --details
uv run python -m cogsecskills plan "verify a viral claim before sharing it" --related-limit 3
uv run python -m cogsecskills brief "verify a viral claim before sharing it" --limit 2 --playbook-limit 1
uv run python -m cogsecskills playbooks "verify a viral claim"
uv run python -m cogsecskills playbooks --coverage
uv run python -m cogsecskills playbooks --skill osint_integrity.claim_provenance_verification
uv run python -m cogsecskills related sat.analysis_of_competing_hypotheses
uv run python -m cogsecskills graph --group sat --format mermaid
uv run python -m cogsecskills graph --skill sat.analysis_of_competing_hypotheses --format dot

# Install native skills for Claude Code, Codex, or Hermes (dry-run first; refuses collisions)
uv run python -m cogsecskills install --harness claude --dest .claude/skills --all --dry-run
uv run python -m cogsecskills install --harness claude --dest .claude/skills --all

# Validate the whole library (plan <-> build coherence + multiharness conformance)
uv run python -m cogsecskills validate

# Run every validation and generated-file drift gate together
uv run python -m cogsecskills check

# JSON status report
uv run python -m cogsecskills report

# Inspect the catalogue and check the existing files
uv run python -m cogsecskills stats
uv run python -m cogsecskills doctor
uv run python -m cogsecskills definitions --check
uv run python -m cogsecskills scenarios --check
uv run python -m cogsecskills scenarios --routing
uv run python -m cogsecskills examples --check
uv run python -m cogsecskills evals --check
uv run python -m cogsecskills dashboard --check
uv run python -m cogsecskills scorecard --check
uv run python -m cogsecskills graph --check
uv run python -m cogsecskills release-metadata --check
uv run python -m cogsecskills catalogue --check
uv run python -m cogsecskills manuscript-assets --check
```

The [routing report](docs/cli.md#routing-evidence) separates queries that
include the skill name and maps every skill to its dedicated scenarios.
Use [the human review protocol](docs/analyst-output-review.md) to evaluate an
actual answer. The offline commands above run without invoking a model.

### Regenerate files as a maintainer

The following commands **write to the checkout**. Review the source edits
first. Figure rendering needs `uv sync --locked --extra dev --extra figures`.

```bash
uv run python -m cogsecskills definitions --write
uv run python -m cogsecskills catalogue --markdown --output docs/catalogue.md
uv run python -m cogsecskills examples --write
uv run python -m cogsecskills evals --write
uv run python -m cogsecskills dashboard --write
uv run python -m cogsecskills scorecard --write
uv run python -m cogsecskills graph --write
uv run python -m cogsecskills release-metadata --write

# Regenerate manuscript supplements and figures from the live library
uv run python -m cogsecskills manuscript-assets --write
uv run python -m cogsecskills manuscript-assets --check

# Author a full skill deterministically from a structured JSON/YAML definition
uv run python -m cogsecskills author path/to/definition.yaml     # render one
uv run python -m cogsecskills author-batch                      # compatibility path for skills/**/_def.json

# Scaffold a brand-new planned area from the registry (skeleton to deepen)
uv run python -m cogsecskills scaffold sat.some_new_area
```

### Optional live screening

[`eval-live`](docs/live-eval.md) starts the configured external harness and
saves transcripts locally by default. Review [security and privacy](SECURITY.md)
before use. Choose `--report-only` to skip raw output files and `--max-scenarios 1`
to limit a trial to one case. Running a harness may incur charges.

```bash
uv run python -m cogsecskills eval-live --harness claude --scenario sat-ach-safe
uv run python -m cogsecskills eval-live --harness claude --mode routed --json
```

(Run from the project root. `uv run` selects the environment created by
`uv sync`; it does not require shell activation.)

To connect a harness, point it at `skills/<group>/<slug>/SKILL.md`, use
`workflow.md` for the neutral procedure, and bind tools through the adapter
listed in `skill.yaml` for the selected harness. The default configured set is `claude`, `codex`,
and `hermes`; add more harnesses in `cogsecskills.yaml` and regenerate adapters
with `python -m cogsecskills definitions --write`.

For bounded examples, see
[`examples/harness-smoke-transcripts.md`](examples/harness-smoke-transcripts.md),
[`examples/group-worked-examples.md`](examples/group-worked-examples.md), and
[`docs/skill-worked-examples.md`](docs/skill-worked-examples.md).
For claim discipline, see [`docs/claim-boundaries.md`](docs/claim-boundaries.md).
For the generated quality dashboard, see
[`docs/quality-dashboard.md`](docs/quality-dashboard.md) and
[`docs/quality-dashboard.html`](docs/quality-dashboard.html). For the generated
skill readiness scorecard, see [`docs/skill-scorecard.md`](docs/skill-scorecard.md).
For the generated skill handoff graph, see [`docs/skill-graph.md`](docs/skill-graph.md).
For portable skill bundles, see [`docs/bundles.md`](docs/bundles.md).
Visual style rules
for generated figures, the cover image, dashboard pages, and manuscript tables
live in [`DESIGN.md`](docs/DESIGN.md).

## The 8 reference exemplars

(All 156 skills are implemented; these 8 are the hand-authored references.)


| Skill | Group |
|-------|-------|
| `sat.analysis_of_competing_hypotheses` | Structured Analytic Techniques |
| `sat.key_assumptions_check` | Structured Analytic Techniques |
| `sat.devils_advocacy` | Structured Analytic Techniques |
| `cognitive_security.narrative_threat_assessment` | Cognitive Security |
| `cognitive_security.source_credibility_evaluation` | Cognitive Security |
| `critical_review.project_critical_review` | Critical Review & Assurance |
| `osint_integrity.claim_provenance_verification` | OSINT & Source Integrity |
| `research_methods.structured_literature_synthesis` | Research & Synthesis Methods |

## Testing

Tests live in per-concern packages under `tests/` (`core/`, `authoring/`,
`artifacts/`, `quality/`, `contract/`, `conformance/`). Run the whole suite —
the coverage gate defined in the workflow:

```bash
uv run pytest --cov=cogsecskills --cov-report=term-missing --cov-fail-under=99
```

The live conformance test (`tests/conformance/test_skill_library_conformance.py`)
runs against the real `skills/` tree: adding a malformed skill, or an
`implemented` registry entry with no build, fails the suite.

## Provenance

- Canonical public repository: <https://github.com/docxology/CogSecSkills>.
  Local docs/manuscript/render validation may use the sibling docxology template, but
  the **deliverable is the skills system**: registry, skills, AGEINT docs,
  runner, tests, generated manuscript supplements, and figures that describe
  those source surfaces.
- Software release chain: concept DOI
  [10.5281/zenodo.21513316](https://doi.org/10.5281/zenodo.21513316).
  Historical [v1.8.0](https://zenodo.org/records/23090954) archives the immutable
  release source; all 941 file payloads match its Git commit. The earlier
  [software record](https://zenodo.org/records/21520558) contains a source ZIP
  linked to the GitHub v1.7.0 tree, although its metadata says `1.0.0`.
- Historical manuscript archive: **v1.0.0** on Zenodo — concept DOI
  [10.5281/zenodo.20804585](https://doi.org/10.5281/zenodo.20804585) (all
  manuscript versions), version DOI
  [10.5281/zenodo.20804586](https://doi.org/10.5281/zenodo.20804586).
  The historical [v1.0.0 GitHub release](https://github.com/docxology/CogSecSkills/releases/tag/v1.0.0)
  includes its manuscript PDF. Inspect each
  [GitHub release](https://github.com/docxology/CogSecSkills/releases) for its
  actual assets; a tag alone does not establish a manuscript deposit.
- Educational upstream: [AGEINT](https://github.com/docxology/AGEINT)
  (concept DOI [10.5281/zenodo.20732274](https://doi.org/10.5281/zenodo.20732274)).
- The skill catalogue draws on Heuer & Pherson, *Structured Analytic Techniques
  for Intelligence Analysis*, and the cognitive-security literature cited per-primer.

See [`ISA.md`](ISA.md) for the project's ideal-state articulation and acceptance
criteria.
