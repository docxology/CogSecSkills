# CogSecSkills CLI Reference

The `cogsecskills` command-line interface is a thin orchestrator over the
library API. It catalogues, validates, routes, scaffolds, authors, installs,
bundles, reports on, and generates manuscript assets from the skill library.
Business logic lives in the `core/`, `authoring/`, `quality/`, `artifacts/`,
and `runtime/` packages, with `runtime_eval.py` as the runtime facade. Artifact
owners include definitions, scenarios, examples, evals, dashboard, scorecard,
handoff graph, release metadata, and the `artifacts/manuscript_assets/` package.
The CLI parses arguments, calls those owners, and prints results.

## Invocation

The CLI is exposed as a Python module and as a console script. From a checkout:

```bash
uv sync
uv run python -m cogsecskills <command> [options]
uv run cogsecskills <command> [options]
```

`uv run` selects the project virtual environment. With an activated environment
and `python -m pip install -e .`, use `cogsecskills` or `python -m cogsecskills`
directly. A source-only invocation needs the runtime dependencies installed and
`PYTHONPATH="src:." python -m cogsecskills` from the project root.

This reference uses `cogsecskills <command>` throughout; prefix it with `uv run`
when using the uv setup. The wheel installs the runner, not the skill corpus;
keep a library checkout and use `--root /path/to/CogSecSkills` when invoking the
installed runner from an unrelated directory.

Global options precede the subcommand, for example:
`cogsecskills --root /path/to/CogSecSkills show sat.analysis_of_competing_hypotheses`.

### Global options

| Option | Applies to | Meaning |
| --- | --- | --- |
| `--root PATH` | every subcommand | Project-root override. Points the CLI at a different CogSecSkills tree (registry, `skills/`, and `cogsecskills.yaml`) than the installed package's own root. Defaults to the nearest library checkout above the current directory, then the package's source checkout. |

`--root` is parsed on the top-level parser, so it must appear **before** the
subcommand:

```bash
cogsecskills --root /path/to/library list
```

A subcommand is required; running `cogsecskills` with no command is an error.

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Success (or, for `validate`, zero errors). |
| `1` | Invalid source/configuration or command-specific failure: `validate`/`doctor` found errors (and `doctor` also fails on quality findings), text-mode `route`/`search`/`plan`/`playbooks`/`brief` found no match, `related` or `playbooks --id` got an unknown id, `show` got an unknown id or missing implemented spec, `check` had any failed gate, `definitions --check`, `playbooks --check`, `scenarios --check`, `examples --check`, `dashboard --check`, `scorecard --check`, `graph --check`, or `manuscript-assets --check` found drift, `bundle` rejected a selector or destination or found a symlinked source, `author-batch` had at least one failed definition, or `install` rejected a selector, destination collision, or symlinked path. |
| `2` | Command-line usage error reported by argparse (including a negative `--limit`). |

### Config awareness

`validate`, `doctor`, `check`, `scaffold`, `author`, `author-batch`, and
`definitions` load `cogsecskills.yaml` (via
`cogsecskills.core.config.load_config`) and honour its
`harnesses` list and `quality` thresholds. Harness names must be unique safe path components;
quality counts must be nonnegative integers and reference policy a YAML boolean. With no config file the defaults are
used: harnesses `claude, codex, hermes`, `min_workflow_steps: 3`,
`min_anti_criteria: 2`, `require_references: false`. See
[configuration.md](configuration.md).

---

## Commands

### `list` — catalogued skill areas and status counts

List the skill areas in the registry, optionally filtered by group or status,
with a trailing summary line of status counts.

```
cogsecskills list [--group G] [--status S] [--limit N] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `--group G` | Show only skills whose group is `G` (e.g. `sat`, `cognitive_security`). |
| `--status S` | Show only skills whose status is `S` (`implemented`, `stub`, or `planned`). |
| `--limit N` | Cap the number of results after filtering. |
| `--format text` | (default) Human-readable rows. |
| `--format json` | Machine-readable JSON payload with `count`, `total`, `status_counts`, and a `skills` array. |

Each row is `status  id  name`. The summary shows how many rows passed the
filter out of the registry total, plus the status counts across the **whole**
registry.

```bash
cogsecskills list --group sat
```

```
implemented  sat.getting_started_checklist                     Getting Started Checklist
implemented  sat.customer_aims_checklist                       Customer (AIMS) Checklist
implemented  sat.issue_redefinition                            Issue Redefinition
...
42 of 156 skill areas (implemented=156, stub=0, planned=0)
```

---

### `show` — show one skill

Print a single skill as JSON. If the skill is built on disk, the on-disk spec is
shown. A planned entry without a rendered spec includes a `note` in the same JSON object.

```
cogsecskills show <skill-id>
```

| Argument | Meaning |
| --- | --- |
| `skill-id` | The fully-qualified skill id, `<group>.<slug>` (e.g. `sat.sorting`). |

The on-disk view includes `id`, `name`, `group`, `status`, `version`,
`summary`, `tags`, `triggers`, `verbs`, `inputs`, `outputs`, and the `harness`
adapter map. An unknown id or a missing implemented spec returns a JSON
object with an `error` and exits `1`.

```bash
cogsecskills show sat.sorting
```

```json
{
  "id": "sat.sorting",
  "name": "Sorting",
  "group": "sat",
  "status": "implemented",
  "version": "0.1.0",
  "summary": "Group large evidence sets by attributes to surface patterns and outliers.",
  "tags": ["cognitive-security", "sat", "pattern-recognition"],
  "triggers": ["sort this evidence", "organize these indicators", "..."],
  "verbs": ["read", "reason", "write"],
  "inputs": ["evidence_set", "sort_dimensions"],
  "outputs": ["..."],
  "harness": {"claude": "harness/claude.adapter.md", "codex": "harness/codex.md", "hermes": "harness/hermes.md"}
}
```

 A registry-only planned entry has `"note": "not yet built on disk"` and exits `0`.

Pass `--markdown` to print the rendered `SKILL.md` for an on-disk skill instead
of its JSON contract. Every rendered `SKILL.md` is a self-contained entry point
whose sections include source authority, when to use, what it produces,
inputs/outputs tables, the defensive boundary, misuse redirect, a numbered
procedure outline, the minimum quality gate, anti-criteria, key discipline, and
harness links.

 Every rendered `SKILL.md` also includes a deterministic `## Related skills`
 section. It lists up to four relative links to other skills, derived from
 explicit valid skill-id mentions, shared non-generic tags, and shared trigger or
 name tokens, with a same-group fallback when no textual signal exists. It also
 carries a `## Playbooks` section listing the authored operational sequences that
 include the skill.

```bash
cogsecskills show sat.analysis_of_competing_hypotheses --markdown
```

---

### `validate` — validate the whole library

Run every validation gate over the on-disk skills and the registry. Zero errors
means the library is conforming. The command is config-aware: it uses the
harness set from `cogsecskills.yaml`, so a custom harness list adds adapter
requirements automatically.

```
cogsecskills validate
```

Validation covers: per-skill structural completeness (every spec-declared
companion file present, adapters binding every declared verb), multiharness
conformance, and library/registry coherence (every on-disk skill catalogued;
every `implemented` registry row backed by an implemented spec). See
[skill-contract.md](skill-contract.md) for the full contract.

Each issue is printed as `SEVERITY  skill_id  message`, followed by an error /
warning tally. **Exit `1` if there are any errors**, `0` otherwise (warnings do
not fail the gate).

```bash
cogsecskills validate
```

```
0 error(s), 0 warning(s)
```

For machine-readable CI diagnostics, add `--format json`:

```bash
cogsecskills validate --format json
```

```json
{
  "ok": true,
  "errors": 0,
  "warnings": 0,
  "issues": []
}
```

The payload carries the boolean `ok` gate, the error/warning tallies, and one
entry per issue (`severity`, `skill_id`, `message`). The exit code is unchanged:
`1` when there are errors.

---

### `report` — JSON conformance report

Print a machine-readable conformance summary. Unlike `validate`, this command
exits `0` for findings in an established library; consume the JSON `ok` /
`errors` fields programmatically. A missing or malformed registry/root is a
command error: it exits `1` with a source-path diagnostic on stderr.

```
cogsecskills report
```

The report fields are `registry_total`, `registry_status_counts`,
`on_disk_skills`, `errors`, `warnings`, and `ok`.

```bash
cogsecskills report
```

```json
{
  "registry_total": 156,
  "registry_status_counts": {
    "implemented": 156,
    "stub": 0,
    "planned": 0
  },
  "on_disk_skills": 156,
  "errors": 0,
  "warnings": 0,
  "ok": true
}
```

---

### `scaffold` — generate a conforming stub skill

Generate a conforming on-disk skill folder for a registry id. It reads the
registry entry and writes the multiharness file set (`skill.yaml`, `SKILL.md`,
`workflow.md`, and one `harness/<adapter>.md` adapter per configured harness),
pre-populated from the catalogue row with status `stub`. The structure conforms
immediately; the author then deepens the content.

```
cogsecskills scaffold <skill-id> [--overwrite]
```

| Argument / flag | Meaning |
| --- | --- |
| `skill-id` | A registry id, `<group>.<slug>`. Must already exist in the registry. |
| `--overwrite` | Replace an existing scaffold for the same id (removes the folder, then re-creates it — a clean replace, never a merge). Without this flag, an existing directory is an error. |

Prints the count and the list of files written.

```bash
cogsecskills scaffold sat.example_technique
```

```
scaffolded 6 files for sat.example_technique:
  .../skills/sat/example_technique/skill.yaml
  .../skills/sat/example_technique/SKILL.md
  .../skills/sat/example_technique/workflow.md
  .../skills/sat/example_technique/harness/claude.adapter.md
  .../skills/sat/example_technique/harness/codex.md
  .../skills/sat/example_technique/harness/hermes.md
```

---

### `author` — render a full skill from a JSON or YAML definition

Render a complete, deep skill from a structured JSON or YAML definition. Where
`scaffold` produces a stub from the catalogue row, `author` consumes a
definition that supplies the real substance (tool plan, inputs/outputs,
step-by-step procedure, anti-criteria, and quality fields) and renders all
conforming files with status `implemented`. Adapters bind exactly the declared
verbs, so an authored skill passes the validator by construction.

```
cogsecskills author <definition.json|definition.yaml>
```

| Argument | Meaning |
| --- | --- |
| `definition.json|definition.yaml` | Path to the JSON or YAML definition file. Its `id` must exist in the registry. |

The definition schema (required keys, optional sections, harness binding
overrides) is documented in [authoring-skills.md](authoring-skills.md). Prints a
one-line summary of how many files were written for which id.

```bash
cogsecskills author skills/sat/example_technique/_def.json
```

```
authored 6 files for sat.example_technique
```

---

### `author-batch` — render every definition and promote the registry

Find every `skills/**/_def.json` definition, render each into its conforming
skill folder, and promote those registry rows to `implemented`. The skill id for
each definition is inferred from its on-disk path (`<group>.<slug>`) when the
definition omits `id`. Rendered `_def.json` files are deleted by default.

```
cogsecskills author-batch [--keep-defs]
```

| Flag | Meaning |
| --- | --- |
| `--keep-defs` | Do not delete the `_def.json` files after rendering them. |

Prints a count of rendered and failed skills, with a `FAIL <id>: <error>` line
for each failure. **Exit `1` if any definition failed**, `0` otherwise.

```bash
cogsecskills author-batch
```

```
rendered 3 skills; 0 failed
```

---

### `definitions` — write or check the canonical all-skill definition layer

Render every canonical YAML definition under `definitions/<group>/<slug>.yaml`
into the harness-facing `skills/` tree, or fail if definitions or rendered
files have drifted. This is the preferred repo-wide source-of-truth command for
all 156 implemented skills.

```
cogsecskills definitions (--write | --check)
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write canonical YAML definitions when missing and render every definition-owned skill file. |
| `--check` | Fail if any registry entry lacks a definition, a definition has schema drift, or a rendered skill file differs from the definition output. |

```bash
cogsecskills definitions --write
cogsecskills definitions --check
```

```
wrote canonical definitions: 156 definitions, 156 rendered skills
canonical definitions are current
```

---

### `scenarios` — check deterministic defensive-readiness fixtures

Check the curated repository-local scenario fixtures under
`scenarios/defensive_readiness.yaml`. The gate validates that each fixture routes
to the expected implemented skill within the default five results, names a safe defensive or unsafe redirect
case, references declared output terms, declares an expected defensive response
shape, carries an authored local expected-answer fixture, and points at skills
with the required quality, evidence, uncertainty, and refusal/redirect metadata.

```
cogsecskills scenarios --check
```

| Flag | Meaning |
| --- | --- |
| `--routing` | Run the scenario checks and print the routing report as JSON. Exit 1 if any check fails. |
| `--check` | Fail if scenario fixtures are missing, stale, unsafe in wording, missing a target skill or a group/kind combination, duplicating a query, missing expected-response or expected-answer terms, or no longer match the referenced skill contract. |

```bash
cogsecskills scenarios --check
```

```
scenario readiness fixtures are current: 157 scenarios across 7 groups; 157 expected answers checked
```

#### Routing evidence

```bash
cogsecskills scenarios --routing > routing.json
# Which cases need a human to choose beyond the first suggestion?
jq '.scenarios[] | select(.rank != 1) | {id, expected_skill, rank, shortlist}' routing.json
# Which skills lack any scenario?
jq '.scenarios_by_skill | to_entries[] | select(.value == []) | .key' routing.json
```

`overall` gives counts within ranks 1, 3, 5 and 10. Mean reciprocal rank
averages 1/rank over the entire set, counting each unranked target as zero.
The rank is one-based and can extend beyond the visible shortlist.
An unranked case has `rank: null`. An empty stratum has a null mean.

`with_display_name` and `without_display_name` use a case-insensitive
substring match with whitespace collapsed. The second group can still
contain abbreviations or strong lexical cues. All queries and expected
routes are authored fixtures. A skill with an empty list in
`scenarios_by_skill` has no scenario as an expected target. It can still
have a worked example and appear on another skill's shortlist. The gate
fails when any implemented skill lacks its own scenario. Queries that differ
only in case or whitespace count as duplicates. Both defensive requests and
refusal cases must appear in each group.

The current suite has 157 distinct queries across 156 skills: the original
101 cases plus 56 authored for the 2026-12-24 expansion. Every implemented
skill is the expected target of at least one case.

This is a deterministic repository gate. It does not call Claude, Codex,
Hermes, custom harness runtimes, browsers, OSINT connectors, or live APIs; it
only checks that the local source surfaces can support bounded defensive
scenario use and describe the expected answer shape.

---

### `examples` — generate or check deterministic worked examples

Generate Markdown and JSON worked-example views from the source-owned
`examples/skill-worked-examples.yaml` file. The source file contains one
authored local fixture per skill. Every declared output must appear as a
distinct name in a section body. A heading or request alone cannot supply it.
The generated outputs are deterministic
examples, not live model transcripts or runtime certification.

```
cogsecskills examples (--write | --check)
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write `docs/skill-worked-examples.md` and `output/data/skill_worked_examples.json`. |
| `--check` | Fail if source examples are missing, unsafe, incomplete, mismatched to the registry, or generated outputs are missing or stale. |

```bash
cogsecskills examples --write
cogsecskills examples --check
```

```
wrote worked examples: 156 examples, docs/skill-worked-examples.md, output/data/skill_worked_examples.json
worked examples are current
```

---

### `evals` — generate or check offline output-review fixtures

Generate authored, unscored expected-answer fixtures and Markdown/JSON mirrors
from the deterministic scenario source. The legacy command and filename do not
establish an independent review event. Authored fixtures cannot carry rubric
scores; the analyst-output rubric is reserved for separately recorded reviews.
These are not live model outputs or benchmark results.

```
cogsecskills evals (--write | --check)
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write `evals/local_output_review.yaml`, `docs/evaluation-readiness.md`, and `output/data/evaluation_readiness.json`. |
| `--check` | Fail if offline review fixtures are missing, stale, carrying fabricated rubric ratings, unsafe, mismatched to scenarios, or generated outputs are missing or stale. |

```bash
cogsecskills evals --write
cogsecskills evals --check
```

```
wrote offline eval fixtures: 157 evaluations, evals/local_output_review.yaml, docs/evaluation-readiness.md, output/data/evaluation_readiness.json
offline evaluation fixtures are current
```

---

### `eval-live` — run scenarios through a live harness (opt-in)

Invoke a real agent harness against the curated defensive scenarios and
mechanically screen each transcript against the scenario's expected-answer
contract. This is the live counterpart of `evals`; it is **never** run by the
gate suite, never contacts a model API itself (it spawns the harness CLI you
configure), and its reports are claim-bounded as exploratory mechanical
screening — see [live-eval.md](live-eval.md) for the full boundary statement
and harness command templates.

```
cogsecskills eval-live --harness HARNESS [--scenario ID] [--mode {pinned,routed}]
                       [--timeout N] [--max-scenarios N] [--report-only]
                       [--clean-env] [--pass-env NAME]... [--output-dir PATH] [--json]
```

| Flag | Meaning |
| --- | --- |
| `--harness HARNESS` | Required. Harness id resolved from `runtime_eval.harness_commands` in `cogsecskills.yaml` or the built-in defaults. |
| `--scenario ID` | Run one scenario (repeatable). Default: every scenario. Select an ID for a bounded run. |
| `--mode` | `pinned` names the expected skill's directory; `routed` asks the harness to route first. |
| `--timeout N` | Per-scenario harness timeout in seconds (default 300). |
| `--max-scenarios N` | Reject a selection larger than this positive integer before launching a child. |
| `--report-only` | Save only the report, even on timeout or failure. By default raw streams are saved too. |
| `--clean-env` | Start with no inherited variables. The default is to inherit the parent environment. |
| `--pass-env NAME` | Pass only these parent variables. Repeat once per name. Implies `--clean-env`. |
| `--output-dir PATH` | Transcript/report directory (default `.live-evals/<timestamp>-<unique-suffix>`, gitignored). |
| `--json` | Print the full JSON report. |

Exit `0` when every scenario passes mechanical screening, `1` when a scenario
fails or preflight rejects the runtime configuration (unknown scenario, no
command template, harness executable missing), and `2` when argparse rejects
command-line syntax. Each result reports deterministic checks (skill named,
quality terms, output terms, required sections, must-include terms, no
forbidden terms, harness exit code) plus mechanical rubric screening over the
five `analyst-output-review.md` dimensions — heuristic scores, not certified
grades.

```bash
uv run cogsecskills eval-live --harness claude --scenario sat-ach-safe
```

---

### `dashboard` — generate or check the quality dashboard

Generate a Markdown and JSON dashboard from the live registry, rendered skill
specs, canonical quality capsules, scenario fixtures, offline review fixtures,
worked examples, and current TODO verified state. The dashboard is a navigation
and drift surface, not evidence of field effectiveness.

```
cogsecskills dashboard (--write | --check)
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write `docs/quality-dashboard.md`, `docs/quality-dashboard.html`, and `output/data/quality_dashboard.json`. |
| `--check` | Fail if the generated dashboard files are missing, stale, missing 156-skill coverage, missing scenario coverage, missing worked-example coverage, missing quality capsules, or missing verified-state rows. |

```bash
cogsecskills dashboard --write
cogsecskills dashboard --check
```

```
wrote quality dashboard: 156 skills, 157 scenarios, 156 worked examples, docs/quality-dashboard.md, docs/quality-dashboard.html, output/data/quality_dashboard.json
quality dashboard is current
```

The dashboard rows include skill id, group, neutral verbs, configured harnesses,
reference count, quality-capsule presence, scenario coverage, offline-eval
coverage, worked-example coverage, local claim-boundary status, and source paths.

---

### `scorecard` — compute, write, or check the skill readiness scorecard

Compute a deterministic ten-check completeness profile for every skill from
canonical definitions, scenarios, worked examples, playbook memberships, and
handoffs. The scorecard is a local maintenance and discovery aid, not runtime
certification or field-effectiveness evidence.

```
cogsecskills scorecard [--write | --check] [--format text|json]
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write `docs/skill-scorecard.md` and `output/data/skill_scorecard.json`. |
| `--check` | Fail if either generated scorecard file is missing or stale. |
| `--format text` | Print the one-line summary when neither write nor check is set (default). |
| `--format json` | Print the full scorecard payload when neither write nor check is set. |

```bash
cogsecskills scorecard --write
cogsecskills scorecard --check
cogsecskills scorecard
cogsecskills scorecard --format json
```

```
wrote skill readiness scorecard: 156 skills, average 10.00/10, docs/skill-scorecard.md, output/data/skill_scorecard.json
skill readiness scorecard is current
skill readiness scorecard: 156 skills, average 10.00/10; deep 156, solid 0, core 0, thin 0
```

Scores use ten explicit checks: `>= 4 references`, `>= 5 workflow steps`,
`>= 3 outputs`, `>= 2 inputs`, `>= 5 triggers`, a scenario fixture, a worked
example, `>= 2` playbook memberships, an outgoing handoff target, and a
complete quality capsule. Bands are `deep` (10/10), `solid` (8–9), `core` (7),
and `thin` (6 or fewer).

---

### `graph` — inspect, render, or check the skill handoff graph

Read the deterministic handoff graph derived from adjacent, different-skill
steps in `registry/playbooks.yaml`, or generate its committed Markdown and JSON
views. Graph output is navigation only; it is not a dependency proof, causal
claim, or field-effectiveness evidence.

```
cogsecskills graph [--group G | --skill ID] [--format text|json|mermaid|dot]
cogsecskills graph --write | --check
```

| Flag | Meaning |
| --- | --- |
| `--group G` | Show group-level and skill-level edges involving group `G`. |
| `--skill ID` | Show one skill's outgoing and incoming edges. |
| `--format text` | Human-readable summary or filtered view (default). |
| `--format json` | Machine-readable graph payload for the selected view. |
| `--format mermaid` | Mermaid `flowchart LR` rendering of the selected view. |
| `--format dot` | Graphviz DOT rendering of the selected view. |
| `--write` | Write `docs/skill-graph.md` and `output/data/skill_graph.json`. |
| `--check` | Fail if either generated graph file is missing or stale. |

`--group` and `--skill` are mutually exclusive. Unknown ids/groups exit `1` with
a `cogsecskills graph: ...` message. Overview output summarizes 156 skills, 242
directed handoff edges, 50 cross-group edges, 32 group-level edges, and 265
total handoff weight; the generated document contains the full group edge table
and the first 40 skill handoffs, while the JSON file carries every node and
edge.

```bash
cogsecskills graph
cogsecskills graph --group sat --format mermaid
cogsecskills graph --skill sat.analysis_of_competing_hypotheses --format dot
cogsecskills graph --write
cogsecskills graph --check
```

```
wrote skill handoff graph: 156 skills, 242 edges, 50 cross-group, docs/skill-graph.md, output/data/skill_graph.json
skill handoff graph is current
```

`graph --write` is a generated-file owner; do not hand-edit
`docs/skill-graph.md` or `output/data/skill_graph.json`. The composite `check`
gate runs `graph --check` alongside the other generated-file checks.

---

### `release-metadata` — generate or check release claim metadata

Generate a local release claim matrix and JSON metadata snapshot. Default
`local` mode reports dirty git state truthfully without failing.
`release-candidate` requires available git metadata and a clean worktree.
`public-archive` adds a syntactically valid DOI declaration in citation/CodeMeta
metadata. These modes do not contact an archive or verify that a DOI resolves
to this revision, version, or manuscript.
Exact git revision, branch, and dirty-state values are runtime observations,
not drift-checked committed values.

```
cogsecskills release-metadata (--write | --check | --check-policy) [--mode local|release-candidate|public-archive] [--expected-version VERSION]
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write `docs/release-claim-matrix.md` and `output/data/release_metadata.json`. |
| `--check` | Fail if metadata is inconsistent or generated release metadata outputs are missing or stale. |
| `--mode` | Select local, release-candidate, or public-archive strictness. |
| `--expected-version` | Fail unless the package version matches the supplied release tag version; a leading `v` is accepted. |

```bash
cogsecskills release-metadata --write
cogsecskills release-metadata --check
```

```
wrote release metadata: mode=local, docs/release-claim-matrix.md, output/data/release_metadata.json; runtime git=<revision>, dirty=<true|false>
release metadata is current (local mode)
```

---

### `route` — rank skills matching a free-text need

The lexical router. Given a free-text description of an analytic need, rank
the on-disk skills that best fit it. Scoring is weighted token overlap across
each skill's name, triggers, tags, summary, and group (name and triggers count
most), ignoring grammatical stop words and multiplying each matched token by
its integer corpus rarity (`number of skills - token document frequency + 1`).
The phrase `what if` (also `what-if`) contributes a single lexical cue.
Either word alone remains a stop word.
Only skills with a positive score are returned. An exact skill id
(case-insensitive, with surrounding whitespace ignored) ranks first, followed by
other matches in descending score order. Scores measure lexical overlap, not
analytic confidence.

 ```
 cogsecskills route <query> [--limit N] [--format text|json] [--details]
 ```

| Argument / flag | Meaning |
| --- | --- |
| `query` | The free-text need (quote it if it contains spaces). |
| `--limit N` | Maximum number of matches to return. Default `5`. |
| `--group G` | Restrict candidates to one taxonomy group (for example `sat`). |
 | `--format text` | (default) Human-readable `[score] id  name` rows. |
 | `--format json` | Machine-readable JSON payload with `query`, `count`, and `matches` array. In JSON mode, no matches returns `{"matches": [], "count": 0}` and exit `0` (not `1`). |
 | `--details` | Add `path`, `summary`, and `triggers` to each JSON match, and a group/path/summary line under each text row. |

Each match is printed as `[score] id  name`, with an exact id match first and
remaining matches in descending score order. With no matches, text mode
prints `no skill matches: <query>` and exits `1`. In JSON mode use
`jq -e '.count > 0'` to require a nonempty shortlist.

```bash
cogsecskills route "detect manipulation in a message"
```

```
skills matching 'detect manipulation in a message':
  [1104] cognitive_security.manipulation_technique_identification  Manipulation Technique Identification
  [906] cognitive_security.emotional_manipulation_analysis  Emotional Manipulation Analysis
  [630] information_environment.platform_affordance_risk_assessment  Platform Affordance Risk Assessment
  [540] cognitive_security.propaganda_technique_classification  Propaganda Technique Classification
  [540] information_environment.coordinated_inauthentic_behavior_detection  Coordinated Inauthentic Behavior Detection
```

 ---

### `plan` — combine routing with related handoffs

Produce a small starting plan for a free-text need. It routes the query to the
best-matching skills, then attaches each match's deterministic related skills
so an agent can see both an entry point and immediate handoff options.

```
cogsecskills plan <query> [--limit N] [--related-limit N] [--group G] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `query` | The free-text need (quote multi-word queries). |
| `--limit N` | Maximum seed skills to include in the plan. Default `3`. |
| `--related-limit N` | Maximum related handoffs to attach to each seed. Default `3`. |
| `--group G` | Restrict seed candidates to one taxonomy group. |
| `--format text` | (default) Human-readable plan with scores, paths, summaries, and next-step links. |
| `--format json` | JSON payload with `query`, `count`, and `seeds`; each seed includes `skill_id`, `name`, `group`, `score`, `path`, `summary`, and `related` entries. |

Text mode exits `1` when no skill matches. JSON mode returns `count: 0` and
exits `0` for automation. Plan output is deterministic lexical navigation, not
an empirical workflow recommendation or authorization to use a related skill.

```bash
cogsecskills plan "trace a claim to its earliest source" --limit 1 --related-limit 2
```

```
plan for 'trace a claim to its earliest source':
  1. osint_integrity.claim_provenance_verification — Claim Provenance Verification (score 3464)
     path: skills/osint_integrity/claim_provenance_verification/SKILL.md
     Verify a public claim by tracing it to a primary source and corroborating independently.
     next:
       - cognitive_security.information_provenance_tracing — Information Provenance Tracing  (skills/cognitive_security/information_provenance_tracing/SKILL.md)
       - osint_integrity.cross_source_corroboration — Cross-Source Corroboration  (skills/osint_integrity/cross_source_corroboration/SKILL.md)
```

 ---

### `brief` — compose route candidates, playbooks, and handoffs

Build one deterministic operational brief for a free-text need. A brief combines
the best route candidates, the best-matching operational playbooks with their
ordered steps, and the next-step handoff edges derived from playbook adjacency.

```
cogsecskills brief <query> [--limit N] [--playbook-limit N] [--group G] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `query` | The free-text need (quote multi-word queries). |
| `--limit N` | Maximum route candidates to include. Default `3`. |
| `--playbook-limit N` | Maximum matching playbooks to include. Default `2`. |
| `--group G` | Restrict route and playbook candidates to one taxonomy group. |
| `--format text` | (default) Human-readable route, playbook, and handoff sections. |
| `--format json` | JSON payload with `query`, `group`, `seeds`, `playbooks`, `handoffs`, and `counts`. |

Text mode exits `1` when neither a skill nor a playbook matches. JSON mode
returns empty lists and exits `0` for automation. A brief is deterministic local
navigation only; it is not an empirical workflow recommendation.

```bash
cogsecskills brief "rule out competing explanations" --limit 2 --playbook-limit 1
```

```
Operational brief: 'rule out competing explanations'

Route candidates:
  1. sat.analysis_of_competing_hypotheses — Analysis of Competing Hypotheses (score 2240)
     path: skills/sat/analysis_of_competing_hypotheses/SKILL.md
     Score rival explanations and hypotheses against every observation by diagnosticity.
...
```

---

### `search` — full-text discovery over skill metadata

Search across skill ids, names, triggers, tags, summary/description,
references, and group with field-weighted token scoring. The id and name carry
the strongest weights, followed by triggers, tags, summary, references, and
group. A verbatim phrase match adds a bonus so an exact phrase outranks
incidental token overlap. Use `search` when you want to browse by keyword;
use `route` when you have a task description and want the top candidates.

```
cogsecskills search <query> [--group G] [--limit N] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `query` | Free-text search terms (quote multi-word queries). |
| `--group G` | Restrict hits to a taxonomy group (for example `sat`). |
| `--limit N` | Maximum hits; default `20`; `0` returns no results. |
| `--format text` | (default) Score, id, name, matched fields, and skill path. |
| `--format json` | JSON payload with `query`, `count`, and `matches` (`skill_id`, `name`, `group`, `score`, `matched_fields`, `summary`, `path`). |

Text mode exits `1` when nothing matches; JSON mode returns `count: 0` and exits
`0`. No-match queries containing only stop words also return no hits.

```bash
cogsecskills search "analysis of competing hypotheses" --group sat --limit 1 --format json
```

```json
{
  "query": "analysis of competing hypotheses",
  "count": 1,
  "matches": [
    {
      "skill_id": "sat.analysis_of_competing_hypotheses",
      "name": "Analysis of Competing Hypotheses (ACH)",
      "group": "sat",
      "score": 93,
      "matched_fields": ["id", "name", "triggers", "summary", "references"],
      "summary": "Score rival explanations and hypotheses against every observation by diagnosticity to disconfirm each alternative and find the least-disconfirmed explanation.",
      "path": "skills/sat/analysis_of_competing_hypotheses/SKILL.md"
    }
  ]
}
```

 ---

### `related` — inspect deterministic related-skill links

Print the related skills declared for one skill in the rendered `SKILL.md`
`## Related skills` section. Links are derived from explicit valid skill-id
mentions, shared non-generic tags, shared trigger/name tokens, and a
same-group fallback; the list is capped and deterministically ordered.

```
cogsecskills related <skill-id> [--limit N] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `skill_id` | One skill id, `<group>.<slug>`. Unknown ids exit `1` with a message on stderr. |
| `--limit N` | Maximum related skills to return; omit for the full deterministic list (capped at four). |
| `--format text` | (default) Human-readable id, name, and entry-point path for each related skill. |
| `--format json` | JSON payload with `skill_id`, `count`, and `related` entries (`skill_id`, `name`, `group`, `summary`, `path`). |

Text mode exits `0` even when one skill has no related entries, printing `no
related skills for <skill_id>`.

```bash
cogsecskills related sat.analysis_of_competing_hypotheses --format json
```

```json
{
  "skill_id": "sat.analysis_of_competing_hypotheses",
  "count": 4,
  "related": [
    {
      "skill_id": "cognitive_security.source_credibility_evaluation",
      "name": "Source Credibility Evaluation",
      "group": "cognitive_security",
      "summary": "Grade a source on reliability and a claim on credibility using the Admiralty/NATO scale.",
      "path": "skills/cognitive_security/source_credibility_evaluation/SKILL.md"
    }
  ]
}
```

---

### `playbooks` — list, search, or inspect operational skill sequences

Operational playbooks live in `registry/playbooks.yaml`. Each playbook names a
short sequence of existing skills and the intended action at each handoff. Use
`playbooks` when a task calls for a known multi-step defensive workflow rather
than one isolated skill.

```
cogsecskills playbooks [query] [--group G] [--id ID] [--skill SKILL_ID] [--limit N] [--check|--coverage] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `query` | Optional free-text need used to rank playbooks. With no query, list playbooks. |
| `--group G` | Restrict results to one taxonomy group. |
| `--id ID` | Show the full ordered step sequence for one playbook. Unknown ids exit `1` on stderr. |
| `--skill SKILL_ID` | Show every playbook that includes one implemented skill, with 1-based step numbers. Unknown skill ids exit `1` on stderr. |
| `--check` | Validate the playbook registry against registered groups and implemented skills, including full implemented-skill coverage and at least two playbook memberships per skill; `--format json` emits `ok` and `findings`. |
| `--coverage` | Report implemented-skill coverage, minimum membership depth, below-minimum skills, cross-group playbook count, per-group totals, and missing ids. `--format json` emits the structured coverage payload. |
| `--limit N` | Maximum results to list. Default `10`; `0` returns no results. |
| `--format text` | (default) Summary rows, or a numbered step sequence with `--id`. |
| `--format json` | With `--id`, the full playbook and ordered `steps`; with `--skill`, `skill_id`, `count`, and playbook memberships with `step_numbers`; otherwise `query`, `count`, and summary playbooks with scores. |

Playbook matching is lexical scoring over id, title, triggers, summary, tags,
and step text. Text mode exits `1` when a query has no match; JSON mode returns
`count: 0`. Playbooks are navigation aids over canonical skills; they do not add
new skill substance or authorize actions beyond each skill's defensive boundary.
The validation gate requires every implemented skill to be referenced by at
least two playbooks and reports any uncovered or below-minimum skill ids.
`--coverage` exposes membership depth and cross-group playbook counts directly.
Each rendered skill's `SKILL.md` also includes a `## Playbooks` section listing
the playbooks that contain that skill.

```bash
cogsecskills playbooks "verify a viral claim"
cogsecskills playbooks --id verify_viral_claim
```

```text
[ 80] verify_viral_claim               information_environment  4 steps  Verify a Viral Claim
```

---

### `stats` — library statistics (JSON)

Print library statistics as JSON: totals, counts by status, by group, by tool
verb, and AGEINT topic coverage.

```
cogsecskills stats
```

Fields: `registry_total`, `on_disk`, `by_status`, `by_group`, `verb_usage`
(sorted by frequency), `ageint_topics`, and `groups_defined`.

```bash
cogsecskills stats
```

```json
{
  "registry_total": 156,
  "on_disk": 156,
  "by_status": {"implemented": 156, "stub": 0, "planned": 0},
  "by_group": {"cognitive_security": 36, "...": 0, "sat": 42},
  "verb_usage": {"read": 156, "reason": 156, "write": 156, "search": 74, "ask": 22, "web": 12, "exec": 10},
  "ageint_topics": {"cognitive-security": 36, "...": 0, "structured-analytic-techniques": 42},
  "groups_defined": 7
}
```

---

### `groups` — list groups with counts and titles

List every group with its skill count and human-readable title. Each row is
`group_id  count  title`.

```
cogsecskills groups [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `--format text` | (default) Human-readable rows. |
| `--format json` | Machine-readable JSON array of `{id, title, count}` objects. |

```bash
cogsecskills groups
```

```
cognitive_security         36  Cognitive Security
counterintelligence        14  Counterintelligence & Deception Detection
critical_review            22  Critical Review & Assurance
information_environment    13  Information Environment & Influence Analysis
osint_integrity            18  OSINT & Source Integrity
research_methods           11  Research & Synthesis Methods
sat                        42  Structured Analytic Techniques
```

---

### `catalogue` — print the full catalogue as Markdown

Render the entire catalogue as a grouped, navigable Markdown index, generated
from the registry. This is how [catalogue.md](catalogue.md) is produced. By
default the Markdown is printed to stdout; `--output` writes it to a file
instead (with a trailing newline) and prints `wrote <path>`. `--check` fails
when the generated doc is missing or drifted from the live registry.

```
cogsecskills catalogue [--markdown] [--output PATH] [--check]
```

| Flag | Meaning |
| --- | --- |
| `--markdown` | Emit Markdown (the only currently supported catalogue format). |
| `--output PATH` | Write the generated catalogue to `PATH` instead of stdout. |
| `--check` | Compare the generated catalogue against `docs/catalogue.md` (or the `--output` path) without writing; exit `1` when the file is missing or stale. |

```bash
# Regenerate the catalogue doc
cogsecskills catalogue --markdown --output docs/catalogue.md
```

```
wrote docs/catalogue.md
```

```bash
# Drift gate (CI runs this)
cogsecskills catalogue --check
```

```
catalogue doc is current: docs/catalogue.md
```

The generated document is grouped by area, with a status-count header and one
table per group linking each skill to its `SKILL.md`. It carries a "do not edit
by hand — regenerate after changing the registry" banner.

---

### `manuscript-assets` — generate or check manuscript supplements and figures

Generate source-owned manuscript supplements and visualizations from the live
registry plus on-disk skill specs. This command owns the generated supplemental
sections and figure files used by the manuscript.

```
cogsecskills manuscript-assets (--write | --check)
```

| Flag | Meaning |
| --- | --- |
| `--write` | Write generated supplements, data exports, and PNG figures. |
| `--check` | Fail if generated Markdown/data files are missing or stale, or if expected PNG figures are missing/invalid. |

`--write` updates:

- `docs/manuscript/S10_skill_catalogue.md`
- `docs/manuscript/S11_skill_metadata_matrix.md`
- `output/data/skill_catalogue.json`
- `output/data/skill_catalogue.csv`
- `output/figures/cogsecskills_taxonomy_counts.png`
- `output/figures/cogsecskills_skill_grid.png`
- `output/figures/cogsecskills_verb_heatmap.png`
- `output/figures/cogsecskills_ageint_network.png`
- `output/figures/cogsecskills_plan_build_teach_flow.png`
- `output/figures/cogsecskills_reference_density.png`
- `output/figures/cogsecskills_harness_contract.png`
- `output/figures/cogsecskills_cover_installation.png`
- `figures/cogsecskills_cover_installation.png` (title-page cover mirror)

```bash
cogsecskills manuscript-assets --write
cogsecskills manuscript-assets --check
```

```
wrote manuscript assets: 2 markdown, 2 data, 8 figures for 156 skills
manuscript assets are current
```

The `output/` files are rebuild artifacts; the generated supplemental Markdown
under `docs/manuscript/` is committed source input for the renderer and carries a
"do not edit by hand" header.

---

### `doctor` — validate plus quality lint

Run full validation **and** a quality lint, in one pass. Validation covers
structural conformance (same gates as `validate`); the quality lint flags
*thin* or *under-referenced* implemented skills against the thresholds in
`cogsecskills.yaml` (`min_workflow_steps`, `min_anti_criteria`,
`require_references`). Use it as the health check before publishing.

```
cogsecskills doctor
```

Validation issues are printed as `SEVERITY  skill_id  message`; quality findings
as `LEVEL  skill_id  message`. The trailing line tallies validation errors and
quality findings. **Exit `1` if there are validation errors OR any quality
findings**, `0` only when both are clean.

```bash
cogsecskills doctor
```

```
validation: 0 error(s); quality: 0 finding(s)
```

`doctor` also accepts `--format json` for machine-readable CI diagnostics:

```bash
cogsecskills doctor --format json
```

```json
{
  "ok": true,
  "validation": { "errors": 0, "warnings": 0, "issues": [] },
  "quality": { "findings": 0, "issues": [] }
}
```

 The payload separates the validation and quality halves, each with its tally and
 issue list; the top-level `ok` mirrors the exit code (`1` on validation errors
 or quality findings).

---

### `check` — run every repository gate in one command

Run the full local gate set in a fixed order: `validate`, `doctor`,
`definitions`, `playbooks`, `scenarios`, `examples`, `evals`, `dashboard`,
`release-metadata`, `catalogue`, and `manuscript-assets`. Each gate is reported
independently so a failure in one does not hide the others. Use this before
opening a PR or handing a candidate to another harness.

```
cogsecskills check [--format text|json]
```

Text output prints `PASS`/`FAIL`, the gate name, and a one-line detail, followed
by up to 20 findings for each failed gate and a final `passed/total gates passed`
line. JSON output returns:

```json
{
  "ok": true,
  "passed": 11,
  "failed": 0,
  "gates": [
    {"name": "validate", "ok": true, "detail": "0 error(s), 0 warning(s)", "findings": []}
  ]
}
```

Exit `0` only when every gate passes and `1` otherwise. `--format json` makes
the command usable in CI wrappers without scraping human text.

---

### `export` — dump all on-disk skills as JSON

Dump every on-disk skill as a single JSON object — the same per-skill shape as
`show`, wrapped in `{"skills": [...], "count": N}`. Useful for feeding the whole
library into other tooling.

```
cogsecskills export
```

```bash
cogsecskills export > skills.json
```

```json
{
  "skills": [
    {"id": "cognitive_security....", "name": "...", "verbs": ["read", "reason", "write"], "...": "..."}
  ],
  "count": 156
}
```

---

### `install` — install skills into a native harness layout

Copy selected rendered skills into a flattened, name-rewritten layout for a
native harness. `--harness claude`, `--harness codex`, and `--harness hermes`
all install the shared flat skill layout into the destination you choose. Each
selected skill folder is copied whole (keeping `workflow.md` and `harness/`
intact) into `<dest>/cogsec-<group-hyphens>-<slug-hyphens>/`, and the installed
`SKILL.md` frontmatter `name:` is rewritten to that folder name. For example,
`sat.analysis_of_competing_hypotheses` installs as
`cogsec-sat-analysis-of-competing-hypotheses`.

```
cogsecskills install --harness {claude,codex,hermes} --dest DIR
                     (--all | --group GROUP | --skill ID [--skill ID ...])
                     [--dry-run] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `--harness HARNESS` | Required. One of `claude`, `codex`, or `hermes`. Selects the harness label recorded in the output and the documented destination convention. |
| `--dest DIR` | Required destination directory, such as `.claude/skills`, `.codex/skills`, `.hermes/skills`, or the corresponding home-directory path. Created on a real install after preflight; not created by `--dry-run`. |
| `--all` | Select every implemented skill. |
| `--group GROUP` | Select every implemented skill in one group (for example `sat`). |
| `--skill ID` | Select one skill id, `<group>.<slug>`. Repeat `--skill` to select several skills. |
| `--dry-run` | Preflight and report planned destinations without writing anything. |
| `--format text` | (default) Human-readable summary. |
| `--format json` | Machine-readable JSON payload. |

Exactly one selector form is required: `--all`, `--group GROUP`, or one or more
`--skill ID` values. Use the global `--root PATH` before the subcommand to point
`install` at a different library checkout.

**Preflight and collisions.** Before writing any skill, `install` resolves the
selections and preflights every destination. It refuses an existing skill target
file, directory, or symlink, a symlinked destination directory, and symlinked
source paths. Any refusal exits `1`, reports `cogsecskills install: <message>`
on stderr, and writes nothing. There is no overwrite flag; review, move, or
remove the conflicting target, or choose a fresh `--dest`, before installing.
A `--dry-run` performs the same preflight and writes nothing.

Text mode prints `planned N skill(s) for <harness> in <dest>:` followed by one
line per skill with the skill id padded to 48 characters and the destination
path, `  <skill_id padded>  <path>` (or `installed N skill(s) for <harness> in
<dest>:` after a real install). Use `--format json` for a machine-readable
payload:

```bash
cogsecskills install --harness claude --dest .claude/skills \
  --skill sat.analysis_of_competing_hypotheses --format json
```

```json
{
  "harness": "claude",
  "dest": ".claude/skills",
  "dry_run": false,
  "count": 1,
  "installed": [
    {
      "skill_id": "sat.analysis_of_competing_hypotheses",
      "name": "cogsec-sat-analysis-of-competing-hypotheses",
      "path": ".claude/skills/cogsec-sat-analysis-of-competing-hypotheses"
    }
  ]
}
```

The payload carries the harness, destination, `dry_run` flag, `count`, and an
`installed` array of destinations (`skill_id`, rewritten folder `name`, and
`path`). On a dry run the array lists the planned destinations and `count`
matches its length. Exit `0` on success (including a clean dry run), `1` for a
rejected selector or group, unknown skill id, collision, or symlinked path, and
`2` for an argparse usage error.

```bash
 # Preview a personal install of the SAT group
 cogsecskills install --harness claude --dest "$HOME/.claude/skills" --group sat --dry-run
 
 # Install two specific skills into a project
 cogsecskills install --harness claude --dest .claude/skills \
   --skill osint_integrity.claim_provenance_verification \
   --skill sat.analysis_of_competing_hypotheses
 
 # Install the whole library for Codex or Hermes
 cogsecskills install --harness codex --dest .codex/skills --all
 cogsecskills install --harness hermes --dest .hermes/skills --all
 
 # Install the whole library into Claude Code
 cogsecskills install --harness claude --dest .claude/skills --all
 ```

---

### `bundle` — package rendered skills into a deterministic portable zip

Package selected rendered skill folders into an offline zip with a
`bundle.json` manifest and a short `README.md`. A bundle does not install into a
harness and does not modify the source tree. See
[bundles.md](bundles.md) for the archive schema and verification details.

```
cogsecskills bundle --dest FILE.zip
                      (--all | --group GROUP | --skill ID [--skill ID ...])
                      [--dry-run] [--force] [--format text|json]
```

| Argument / flag | Meaning |
| --- | --- |
| `--dest FILE.zip` | Required destination path. Parent directories are created after preflight. |
| `--all` | Bundle every implemented skill. |
| `--group GROUP` | Bundle every implemented skill in one group. |
| `--skill ID` | Bundle one skill id, repeatable and deduplicated. |
| `--dry-run` | Preflight and report counts without creating directories or a zip. |
| `--force` | Replace an existing regular destination file. |
| `--format text` | Human-readable summary (default). |
| `--format json` | Machine-readable payload with archive bytes and SHA-256. |

Exactly one selector form is required. Bundle preflights source folders and
destination safety: it refuses symlinked sources or destination paths, an
existing destination file without `--force`, a directory or non-regular
destination, missing rendered `SKILL.md` files, and unsupported filesystem
entries. Failures exit `1` with `cogsecskills bundle: ...` on stderr and write
nothing.

```bash
cogsecskills bundle --dest sat-skills.zip --group sat --dry-run
cogsecskills bundle --dest sat-skills.zip --group sat
cogsecskills bundle --dest claim.zip \
  --skill osint_integrity.claim_provenance_verification --format json
```

Text mode reports `planned` or `bundled` skill/file/archive-entry counts,
destination, bytes, and SHA-256. JSON mode reports `dest`, `dry_run`, `count`,
`skill_files`, `files`, `bytes`, `sha256`, and per-skill metadata.

---

## Common workflows

**Add a new skill (from registry to deep, conforming files).**

```bash
# Option A — bootstrap a new planned area
cogsecskills scaffold <group>.<slug>
# ...author definitions/<group>/<slug>.yaml from the skeleton...
cogsecskills definitions --write
cogsecskills definitions --check
cogsecskills validate

# Option B — author from a JSON/YAML definition (see authoring-skills.md)
cogsecskills author definitions/<group>/<slug>.yaml
cogsecskills validate

# Option C — update canonical definitions and render the whole library
cogsecskills definitions --write
cogsecskills definitions --check
```

**Find the right skill for a need.**

```bash
cogsecskills route "verify a viral claim before sharing it" --limit 10
cogsecskills show <id>   # inspect the top match
```

**Check health before publishing.**

```bash
cogsecskills doctor        # validation + quality lint; exit 1 on any problem
cogsecskills scenarios --check
cogsecskills examples --check
cogsecskills dashboard --check
cogsecskills scorecard --check
cogsecskills report        # machine-readable conformance snapshot
cogsecskills manuscript-assets --check
```

**Regenerate the catalogue doc after editing the registry.**

```bash
cogsecskills catalogue --markdown --output docs/catalogue.md
```

**Regenerate manuscript supplements and figures after editing registry/skills.**

```bash
cogsecskills manuscript-assets --write
cogsecskills manuscript-assets --check
```

**Install skills into Claude Code, Codex, or Hermes.**

```bash
cogsecskills install --harness claude --dest .claude/skills --all --dry-run
cogsecskills install --harness claude --dest .claude/skills --all
cogsecskills install --harness codex --dest .codex/skills --all
cogsecskills install --harness hermes --dest .hermes/skills --all
```

**Survey the library.**

```bash
cogsecskills groups        # groups, counts, titles
cogsecskills stats         # counts by status / group / verb, AGEINT topics
cogsecskills list --status implemented
```

---

## See also

- [architecture.md](architecture.md) — how the registry, specs, harness
  adapters, and CLI fit together.
- [authoring-skills.md](authoring-skills.md) — the canonical YAML definition
  format consumed by `definitions --write` and `author`.
- [configuration.md](configuration.md) — `cogsecskills.yaml` harness set and
  `doctor` quality thresholds.
- [claude-code-skills.md](claude-code-skills.md) — installing the library as
  native Claude Code skills, including `install`, preflight, and verification.
- [harness-installation.md](harness-installation.md) — native installs for
  Claude Code, Codex, and Hermes plus generic harness loading.
- [skill-contract.md](skill-contract.md) — the validation contract enforced by
  `validate` and `doctor`.
- [catalogue.md](catalogue.md) — the generated catalogue (`catalogue --markdown`).

The `--check-policy` action checks actual runtime Git and archive policy without
rewriting the committed local projection. Release tags (`v*`) run both local
coherence and `--check-policy --mode release-candidate --expected-version
"$GITHUB_REF_NAME"` before builds. A dirty checkout or a tag that disagrees with
the package version fails that candidate policy. The library root must be the
Git worktree root. An unpacked copy nested in an unrelated checkout cannot
supply release provenance from its parent. This does not create a release or assert
DOI archival; `public-archive` additionally requires a valid DOI declaration.
