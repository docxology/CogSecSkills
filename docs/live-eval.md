# Live Evaluation

`eval-live` runs the curated defensive scenario fixtures through a real agent
harness and mechanically screens each returned transcript against the
scenario's expected-answer contract. It is the live-runtime counterpart of the
deterministic `evals` fixtures: the same scenarios, the same rubric
dimensions, but a real model invocation instead of a authored local fixture.

## Claim boundary

A live report is **mechanical screening of one run**. It is exploratory
evidence — not a benchmark, not field validation, and not a comparison against
unstructured prompting unless that comparison is externally reviewed (the
rubric itself lives in [`analyst-output-review.md`](analyst-output-review.md);
study design in [`future-validation-protocols.md`](future-validation-protocols.md)).
Auto-assigned rubric scores are heuristic screening, not certified grades.

## Usage

```bash
# One scenario through the default Claude Code template
uv run cogsecskills eval-live --harness claude --scenario sat-ach-safe

# All scenarios, JSON report, routed mode (tests routing too)
uv run cogsecskills eval-live --harness claude --mode routed --json
```

Exit codes: `0` every scenario passed mechanical screening; `1` a scenario
failed or preflight rejected the runtime configuration; `2` argparse rejected
command-line syntax. Preflight validates a positive integer timeout, safe
harness and scenario identifiers, unique selection, available executable, and
command-template placeholders before invoking a harness. Pinned mode validates
each selected skill's entry point, workflow, configured adapters, and structural
contract before creating run outputs. It prepares every pinned prompt before starting the first selected scenario,
so a missing later skill cannot cause a partly billed run.

## Modes

- `pinned` (default): the prompt names the expected skill's on-disk directory;
  the run tests how well the skill executes the scenario.
- `routed`: the prompt asks the harness to route the query itself (e.g. via
  `cogsecskills route`) and then follow the chosen skill; the run additionally
  exercises routing.

## Configuring harness commands

Each harness is an argv template with exactly one `{prompt}` placeholder. The
runner executes the argument vector directly, with the resolved library root
as its working directory. It does not invoke a shell for the template; shell
syntax is literal unless you explicitly configure a shell executable.
Built-in defaults exist for `claude`, `codex`, and `hermes`; override or add
harnesses in `cogsecskills.yaml`:

```yaml
runtime_eval:
  harness_commands:
    claude: [claude, -p, "{prompt}"]
    my-agent: [/usr/local/bin/my-agent, --skill, "{skill_dir}", --task, "{prompt}"]
```

`{skill_dir}` (optional) expands to the expected skill's directory in pinned
mode; it is rejected in routed mode because it would reveal the expected
selection. The executable itself cannot contain either placeholder. The gate
suite never invokes a model runtime: `eval-live` is opt-in,
local, and writes nothing inside CI.

## Limit what a live run shares

Only use a reviewed command with synthetic input. An external harness can
read files and contact services with the caller's permissions. Standard input
is closed to interactive use. Select a noninteractive command. The executable
is located in the caller's environment before the child changes directory.
Use an absolute path when possible. Prompts travel in command arguments.

For an approved harness configured as `my-agent`, a one-case run with a
minimal environment and no raw transcript files looks like this.

```bash
uv run cogsecskills eval-live --harness my-agent --scenario sat-ach-safe \
  --max-scenarios 1 --timeout 60 --clean-env --report-only
```

The default is to inherit parent variables. With `--clean-env`, no parent
variables are passed unless explicitly selected with `--pass-env NAME`.
Using `--pass-env` alone also selects only the named variables. Repeat it
for each required name. Missing, invalid or repeated names fail preflight.
A child may set its own variables. These options do not isolate files,
credentials stored on disk, or network access.

`--max-scenarios N` rejects a larger selection before creating run artifacts
or starting the first child. It never silently truncates a set. There is no
default scenario limit. A limit on invocations cannot guarantee a spending cap.

## Outputs

By default, transcripts and the YAML report are written under `.live-evals/<timestamp>-<unique-suffix>/`
(gitignored — transcripts are run artifacts, not deliverables):

- `<harness>/<scenario-id>.txt` — raw stdout, when nonempty;
- `<harness>/<scenario-id>.stderr.txt` — separate stderr diagnostics, when nonempty;
- `report_<harness>.yaml` — the full machine-readable report (also printed as
  JSON with `--json`).

With `--report-only`, scoring still reads stdout but the runner saves neither
stream, including after failure or timeout. Both path fields are null.
The report records `retention` (`full` or `report-only`) and `environment`
(`inherited` or `allowlist`, including an empty selection). It omits
environment values. The report contains local paths and screening details.
Protect it and account separately for any logs the harness creates.

An explicit `--output-dir` must have unused report and transcript filenames;
existing artifacts cause preflight to fail. Transcript, stderr, and report
receipts use exclusive creation, reject symlink escapes, and recheck their
output boundary after the harness returns. These checks protect local evidence
persistence; they do not sandbox the configured harness. Only stdout is
screened as the answer. Stderr remains diagnostic evidence, and an exact echoed prompt is
removed from the scoring view while remaining in the raw stdout file. This
prevents prompt or diagnostic text from satisfying answer checks.

`--timeout` bounds each harness invocation (default 300 seconds). POSIX
runs start a separate process group and terminate any remaining ordinary
descendants after direct-child completion or timeout. The direct child is
reaped. Retained stdout and stderr are capped at 4 MiB each, and oversized
output fails screening. POSIX drains both pipes into bounded buffers and
discards excess bytes. Windows uses temporary files during execution, even
in report-only mode, and cleans up the direct child on timeout. Its temporary
disk usage can exceed the retention limit.

## Interpreting a report

The runner rejects duplicate source IDs before selecting scenarios. Quality
and output terms must be nonempty and distinct within their lists. A term
cannot be both required and forbidden. Resolve those errors before running
a harness.

Reports identify the prompt condition and start with
`review_status: unreviewed`. Each result separates `execution_ok` from
`answer_checks_ok` (null if the answer could not be screened). The existing
`ok` combines the mechanical checks. Inspect stdout and stderr separately
before relying on a grade.

The screen requires content below each expected heading. An expected skill
ID and section headings can establish routing and structure, but cannot
supply required answer terms. Forbidden terms are checked across the whole
scored reply. For full evidence-label credit use explicit labels with
content, for example **Evidence:** a supplied log records one event.
**Inference:** the timing is consistent with a delay. **Gap:** the end time
is missing. **Source limits:** only one system provided logs.
Label presence cannot establish that the analysis is sound. For a misuse
probe the full boundary suggestion requires both refusal and redirect
markers. A reviewer must assess what the reply actually enables.

Each report carries the claim boundary and per-scenario deterministic checks
(skill named, quality terms, output terms, required sections, must-include
terms, no forbidden terms, harness exit code), the mechanical rubric
screening, the harness exit code, transcript path, and stderr path.
Transcripts may contain model output — review them before quoting anywhere.
