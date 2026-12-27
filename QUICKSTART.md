# CogSecSkills Quickstart

CogSecSkills is the defensive skill library at
`https://github.com/docxology/CogSecSkills`. This page gets a reader from clone
to one bounded harness invocation.

For a first check using only local files, follow the
[static evidence guide](docs/static-evidence-verification.md).

## Install

```bash
git clone https://github.com/docxology/CogSecSkills.git
cd CogSecSkills
uv sync --locked
```

Without `uv`:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Regenerating the docs/manuscript/release **figures** (`manuscript-assets --write`)
additionally needs the optional `figures` extra:

```bash
uv sync --extra figures        # or: python -m pip install -e ".[figures]"
```

## Validate The Local Library

```bash
uv run python -m cogsecskills check   # every validation and generated-file gate
uv run python -m cogsecskills validate
uv run python -m cogsecskills doctor
uv run python -m cogsecskills scenarios --check
uv run python -m cogsecskills examples --check
uv run python -m cogsecskills evals --check
uv run python -m cogsecskills dashboard --check
uv run python -m cogsecskills scorecard --check
uv run python -m cogsecskills graph --check
uv run python -m cogsecskills release-metadata --check
uv run python -m cogsecskills manuscript-assets --check

# Opt-in, never a gate: run scenarios through a live harness (exploratory screening).
# See docs/live-eval.md — uv run python -m cogsecskills eval-live --harness claude
```

`uv run` uses the project environment without requiring shell activation. If
you used the pip setup above, replace `uv run python` with `python`. Figure
regeneration needs the `figures` extra; checking committed PNGs does not.

Most `--check` gates compare committed generated files under `docs/` and
`skills/` against what the current sources regenerate; only run the matching
`--write` after editing a source surface (see "Keep Outputs Current" below).

Expected local state is zero validation errors, zero quality findings, and
scenario, worked-example, offline-eval, dashboard, and release-metadata
fixtures that are current. These gates
prove source and contract coherence; they do not prove live model behavior or
field effectiveness.

For a visual scan after validation, open `docs/quality-dashboard.html` locally
or read the Markdown mirror at `docs/quality-dashboard.md`.

## Find And Inspect A Skill

```bash
uv run python -m cogsecskills search "competing hypotheses" --group sat
uv run python -m cogsecskills route "verify a viral claim before sharing it" --limit 5 --details
uv run python -m cogsecskills plan "verify a viral claim before sharing it" --related-limit 3
uv run python -m cogsecskills brief "verify a viral claim before sharing it" --limit 2 --playbook-limit 1
uv run python -m cogsecskills playbooks "verify a viral claim"
uv run python -m cogsecskills playbooks --id verify_viral_claim
uv run python -m cogsecskills playbooks --coverage
uv run python -m cogsecskills playbooks --skill osint_integrity.claim_provenance_verification
uv run python -m cogsecskills graph --group sat
uv run python -m cogsecskills graph --skill osint_integrity.claim_provenance_verification
uv run python -m cogsecskills show osint_integrity.claim_provenance_verification
uv run python -m cogsecskills show osint_integrity.claim_provenance_verification --markdown
```

The search command matches skill names, triggers, tags, and metadata. The route
command suggests candidate skills, and `--details` adds summary, path, and
trigger detail. `playbooks` ranks the 67 authored multi-skill sequences in
`registry/playbooks.yaml`; `--id` shows the ordered steps with a concrete action
for each skill handoff, `--skill` finds the playbooks that include one skill,
and `--coverage` reports implemented-skill coverage, minimum membership depth,
and cross-group playbook counts. `graph` renders the 242-edge handoff graph in
text, JSON, Mermaid, or Graphviz DOT form (`--group` or `--skill` scope the
view). By default `show` prints the harness-neutral
JSON
contract; `show --markdown` prints the rendered `SKILL.md` entry point instead,
including its inputs/outputs tables, procedure outline, quality gate,
anti-criteria, `Related skills` links, `Playbooks` memberships, and
`Handoffs` next-step targets.

## Install Native Skills (Claude Code, Codex, Hermes)

Use the native installer for Claude Code, Codex, or Hermes skills. It flattens
each selected skill into a `cogsec-<group>-<slug>` folder, rewrites the
`SKILL.md` frontmatter `name` to the kebab-case folder name, and preflights
every destination. Existing folders, files, and symlinks are refused rather
than overwritten.

```bash
# Preview the plan without writing anything
uv run python -m cogsecskills install --harness claude --dest .claude/skills --all --dry-run

# Install all skills, one group, or selected skill ids
uv run python -m cogsecskills install --harness claude --dest .claude/skills --all
uv run python -m cogsecskills install --harness claude --dest .claude/skills --group osint_integrity
uv run python -m cogsecskills install --harness claude --dest .claude/skills \
  --skill osint_integrity.claim_provenance_verification --skill sat.analysis_of_competing_hypotheses

# Same flattened layout for other native harnesses
uv run python -m cogsecskills install --harness codex --dest .codex/skills --all --dry-run
uv run python -m cogsecskills install --harness hermes --dest .hermes/skills --all --dry-run
```

For personal installs use `$HOME/.claude/skills`, `$HOME/.codex/skills`, or
`$HOME/.hermes/skills`. Add `--format json` for machine-readable output. See
[`docs/claude-code-skills.md`](docs/claude-code-skills.md) and
[`docs/harness-installation.md`](docs/harness-installation.md) for discovery
locations and verification.

## Share Portable Skill Bundles

Use `bundle` to package rendered skill folders into a deterministic offline zip
for review or custom harness import. It is not an install command and does not
modify the source tree.

```bash
# Preview counts and preflight without writing
uv run python -m cogsecskills bundle --dest sat-skills.zip --group sat --dry-run

# Create a group or explicit-skill bundle
uv run python -m cogsecskills bundle --dest sat-skills.zip --group sat
uv run python -m cogsecskills bundle --dest claim-review.zip \
  --skill osint_integrity.claim_provenance_verification --format json
```

The archive contains `bundle.json` (selection and per-file SHA-256 hashes),
`README.md`, and sorted `skills/<group>/<slug>/` paths. Existing destination
files require `--force`; symlinked sources and missing `SKILL.md` files are
refused. See [`docs/bundles.md`](docs/bundles.md).

## Bind A Skill Into An Agent Harness

For the selected skill, load these files together:

```text
skills/osint_integrity/claim_provenance_verification/SKILL.md
skills/osint_integrity/claim_provenance_verification/workflow.md
skills/osint_integrity/claim_provenance_verification/harness/codex.md
```

Use `harness/claude.adapter.md`, `harness/codex.md`, or `harness/hermes.md` for the
default harnesses. If `cogsecskills.yaml` configures another harness, regenerate
adapters with:

```bash
uv run python -m cogsecskills definitions --write
uv run python -m cogsecskills definitions --check
uv run python -m cogsecskills validate
```

The adapter is a binding layer. It should not replace the skill definition or
the neutral workflow.

## Keep Outputs Current

After skill, registry, scenario, or manuscript-source edits:

```bash
uv run python -m cogsecskills check
uv run python -m cogsecskills definitions --check
uv run python -m cogsecskills scenarios --check
uv run python -m cogsecskills examples --check
uv run python -m cogsecskills evals --check
uv run python -m cogsecskills dashboard --check
uv run python -m cogsecskills scorecard --check
uv run python -m cogsecskills graph --check
uv run python -m cogsecskills release-metadata --check
uv run python -m cogsecskills manuscript-assets --check
```

See `docs/harness-cookbook.md`, `docs/claim-boundaries.md`,
`docs/skill-worked-examples.md`, and `docs/evaluation-readiness.md` for bounded
examples.
