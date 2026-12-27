# CogSecSkills Documentation

The complete documentation map. Start with whichever row matches what you need.

| I want to… | Read |
|------------|------|
| **Understand what this is** | [`../README.md`](../README.md) — overview, quick start, the 3 artifacts |
| **Start from clone to first harness use** | [`../QUICKSTART.md`](../QUICKSTART.md) — install, validate, route, inspect, and bind one skill |
| **Replay static source verification** | [Static evidence verification](static-evidence-verification.md) — isolated local attribution checks |
| **Read the maintained manuscript** | [Canonical manuscript](manuscript/README.md) — sections, bibliography, and render commands |
| **Understand the design** | [`architecture.md`](architecture.md) — three artifacts, runner modules, harness model, authoring pipeline |
| **Install into an agent harness** | [`harness-installation.md`](harness-installation.md) — clone, validate, route, and bind `SKILL.md`/`workflow.md`/`harness/<adapter>.md` |
| **Install as native skills for Claude Code, Codex, or Hermes** | [`claude-code-skills.md`](claude-code-skills.md), [`harness-installation.md`](harness-installation.md), and `cogsecskills install --harness {claude,codex,hermes} --dest DIR` — flatten rendered skills with preflight collision refusal and `SKILL.md` name rewriting; preview with `--dry-run` |
| **Discover, inspect, or check from the CLI** | [`cli.md`](cli.md) — `search`, `route --group --details`, `plan`, `playbooks`, `show --markdown`, `related --limit`, `graph`, `bundle`, `check`, and native `install` (`--all`, `--group`, `--skill`) |
| **Run a multi-step defensive workflow** | [`playbooks.md`](playbooks.md) — 67 authored sequences over existing skills covering all 156 implemented skills in two or more playbooks, with step handoffs, membership depth, cross-group coverage, `playbooks --coverage`, `playbooks --skill`, and embedded `## Playbooks` sections |
| **Compose one working brief** | [`briefs.md`](briefs.md) — `cogsecskills brief` combines route candidates, matching playbooks, and deterministic next-step handoffs; explains the 242-edge handoff graph and `## Handoffs` sections |
| **Inspect the handoff graph** | [`skill-graph.md`](skill-graph.md) — generated graph summary, Mermaid diagram, group edges, and top skill handoffs (regenerate: `cogsecskills graph --write`) |
| **Share a portable skill bundle** | [`bundles.md`](bundles.md) — deterministic zip packaging with `bundle.json` file hashes, preflight refusal, and `--dry-run` |
| **Use harness-specific snippets** | [`harness-cookbook.md`](harness-cookbook.md) — Codex, Claude, Hermes, and custom-harness handoff patterns |
| **See sample harness transcripts** | [`../examples/harness-smoke-transcripts.md`](../examples/harness-smoke-transcripts.md) — local non-secret transcript fixtures |
| **See one worked example per group** | [`../examples/group-worked-examples.md`](../examples/group-worked-examples.md) — defensive output shapes across all seven groups |
| **See one worked example per skill** | [`skill-worked-examples.md`](skill-worked-examples.md) — generated deterministic local examples for all 156 skills (regenerate: `cogsecskills examples --write`) |
| **Review offline output fixtures** | [`evaluation-readiness.md`](evaluation-readiness.md) — generated offline review matrix for every scenario (regenerate: `cogsecskills evals --write`) |
| **Scan the evidence ladder** | [`quality-dashboard.md`](quality-dashboard.md) or [`quality-dashboard.html`](quality-dashboard.html) — generated 156-skill dashboard with quality, scenarios, offline evals, worked examples, harnesses, references, and claim-boundary status |
| **Assess skill readiness depth** | [`skill-scorecard.md`](skill-scorecard.md) — generated 10-check readiness scorecard over definition depth, coverage, playbooks, and handoffs |
| **Check release claims** | [`release-claim-matrix.md`](release-claim-matrix.md) — generated local release metadata and claim-boundary matrix |
| **Review the visual contract** | [`DESIGN.md`](DESIGN.md) — print-first style rules for figures, cover, HTML dashboard, and manuscript tables |
| **Know the exact rules a skill must satisfy** | [`skill-contract.md`](skill-contract.md) — the conformance contract `validate` enforces |
| **Understand the rendered entry point** | [`skill-contract.md#rendered-skillmd-entry-point`](skill-contract.md#rendered-skillmd-entry-point) — required `SKILL.md` sections, inputs/outputs tables, quality gate, and deterministic `Related skills` links |
| **Add or deepen a skill** | [`authoring-skills.md`](authoring-skills.md) — canonical `definitions/`, `definitions --write|--check`, `author`, and `scaffold` |
| **Find the CLI, Python, or harness interface** | [API and integration index](api/README.md) — maintained entry points and module boundaries |
| **Use the command line** | [`cli.md`](cli.md) — every `cogsecskills` subcommand with examples |
| **Configure the library** | [`configuration.md`](configuration.md) — `cogsecskills.yaml`, configurable harnesses, quality thresholds |
| **Check curated defensive scenarios** | [`cli.md#scenarios--check-deterministic-defensive-readiness-fixtures`](cli.md#scenarios--check-deterministic-defensive-readiness-fixtures) — route and quality checks for safe-use and unsafe-redirect fixtures |
| **Keep claims bounded** | [`claim-boundaries.md`](claim-boundaries.md) — what local gates prove and do not prove |
| **Prepare future output reviews** | [`analyst-output-review.md`](analyst-output-review.md) — lightweight rubric for scenario-output review |
| **Understand connector limits** | [`connector-boundaries.md`](connector-boundaries.md) — optional OSINT/web connector boundaries |
| **Plan future validation carefully** | [`future-validation-protocols.md`](future-validation-protocols.md) — baseline, usability, connector, and DOI protocols marked as future work |
| **Run scenarios through a live harness** | [`live-eval.md`](live-eval.md) — opt-in `eval-live` runtime screening with claim boundaries and harness command templates |
| **Scope work that lives in sibling repos** | [`cross-repo-scoping.md`](cross-repo-scoping.md) — PDF render via the docxology template, connector prerequisites, Zenodo deposit checklist |
| **Prepare a release candidate** | [`release-checklist.md`](release-checklist.md) — source, style, type, manuscript, and human review gates |
| **Browse all 156 skills** | [`catalogue.md`](catalogue.md) — generated index, grouped (regenerate: `cogsecskills catalogue --markdown --output docs/catalogue.md`) |
| **Regenerate manuscript supplements and figures** | [`cli.md#manuscript-assets--generate-or-check-manuscript-supplements-and-figures`](cli.md#manuscript-assets--generate-or-check-manuscript-supplements-and-figures) — `manuscript-assets --write|--check` |
| **Read the historical findings** | [Audit archive](audit/README.md) — original reports and follow-up dispositions |
| **Learn the concepts** (the *why*) | [`ageint/`](ageint/README.md) — the AGEINT educational upstream + 7 topic primers |
| **Work in this repo as an agent** | [`../AGENTS.md`](../AGENTS.md) — contributor rules for AI agents |
| **See the ideal-state spec** | [`../ISA.md`](../ISA.md) — goals, criteria, decisions |

## The shape of the project (signpost)

```
CogSecSkills/
├── registry/            PLAN  — the catalogue of all skill areas
│   ├── skills.yaml          · 156 areas across 7 groups
│   └── groups.yaml          · the workflow-subfolder groups
├── definitions/<group>/<slug>.yaml
│                           BUILD source — canonical skill definitions
├── skills/<group>/<slug>/   BUILD — one multiharness skill per technique
│   ├── skill.yaml           · generated harness-neutral spec
│   ├── SKILL.md             · Claude Code native entry point
│   ├── workflow.md          · the agentic procedure (verb-tagged steps)
│   └── harness/{claude.adapter,codex,hermes}.md   · per-harness tool bindings
├── scenarios/           CHECK — curated safe-use and unsafe-redirect fixtures
├── examples/            EXAMPLES — source worked examples, harness transcripts, group examples
├── docs/                TEACH — this folder + ageint/ upstream
│   └── harness-installation.md · install and bind the library into an agent harness
├── docs/manuscript/             manuscript source, including generated S10/S11 supplements
├── output/                 rebuild outputs: data exports, figures, PDF/HTML/slides
├── src/cogsecskills/        the runner, organized into cohesive subpackages:
│   ├── core/                · spec, registry, loader, config, harness (the data model)
│   ├── authoring/           · author, scaffold, definitions (create & render skills), related-skill map, install
│   ├── quality/             · validate, insights, playbooks, briefs (conformance + quality lint)
│   ├── artifacts/           · manuscript_assets/, scenarios, examples, evals, dashboard, release_metadata (generated views)
│   └── cli.py               · the thin command-line interface over the above
└── cogsecskills.yaml        optional config (see configuration.md)
```

## The gate commands

```bash
python -m cogsecskills search "what should I use to rule out explanations?"  # find by keyword
python -m cogsecskills route "what should I use to rule out explanations?"  # find a skill
python -m cogsecskills playbooks "verify a viral claim"  # list or rank operational sequences
python -m cogsecskills brief "verify a viral claim"  # compose routes, playbooks, and handoffs
python -m cogsecskills check  # run every validation and generated-file gate together
python -m cogsecskills definitions --check  # prove definitions and rendered skills agree
python -m cogsecskills playbooks --check  # prove authored playbook sequences resolve to live skills
python -m cogsecskills validate    # prove the whole library conforms (0 errors)
python -m cogsecskills doctor       # validate + quality lint before publishing
python -m cogsecskills scenarios --check  # prove curated defensive scenarios still route and bind
python -m cogsecskills examples --check  # prove generated worked examples are current
python -m cogsecskills evals --check  # prove offline output-review fixtures are current
python -m cogsecskills dashboard --check  # prove the generated quality dashboard is current
python -m cogsecskills scorecard --check  # prove the generated skill readiness scorecard is current
python -m cogsecskills graph --check  # prove the generated skill handoff graph is current
python -m cogsecskills release-metadata --check  # prove local release metadata is current
python -m cogsecskills catalogue --check  # prove the generated catalogue is current
python -m cogsecskills manuscript-assets --check  # prove generated manuscript assets are current
```

Everything is defensive, educational, and accountable — these skills recognize,
assess, and defend against cognitive attack; they never operate one.

## Repository-standard documentation

- [Documentation index](documentation-index.md) — complete index of documents under `docs/`.
- [Repository standard](repository-standard.md) — the docxology public-repository standard followed here.
- [Verification](verification.md) — exact reproducible verification commands and what they prove.
- Guides: [getting started](guides/getting-started.md), [testing](guides/testing.md), [manuscript rendering](guides/manuscript-rendering.md), [versioning and releases](guides/versioning-and-releases.md).
- [Manuscript](manuscript/README.md) · [API reference](api/README.md) · [Release notes v1.10.0](releases/v1.10.0.md)
