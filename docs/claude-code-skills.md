# Installing CogSecSkills As Native Claude Code Skills

This guide installs the library as **native Claude Code skills** — the kind that
appear in the `/` skill menu and are invoked through the Skill tool. It is the
Claude-Code-specific complement to [`harness-installation.md`](harness-installation.md),
which covers the generic "load `SKILL.md` + `workflow.md` + `harness/<adapter>.md`"
pattern for any harness. The same flattened installer also accepts
`--harness codex` (typically `.codex/skills`) and `--harness hermes` (typically
`.hermes/skills`); this guide documents the Claude Code destination and
verification.

## Why a separate install step is needed

Claude Code discovers a skill only when it finds `SKILL.md` at:

```text
<project>/.claude/skills/<skill-name>/SKILL.md      # project-scoped
~/.claude/skills/<skill-name>/SKILL.md              # personal, all projects
```

The library's on-disk layout does not match that shape directly:

- Skills live two levels deep at `skills/<group>/<slug>/SKILL.md`. Claude Code
  does **not** recurse into grouping subdirectories — each skill folder must be a
  direct child of `.claude/skills/`.
- The skill `name` in frontmatter is the dotted id (e.g.
  `sat.analysis_of_competing_hypotheses`). Claude Code skill names are
  kebab-case (lowercase letters, digits, hyphens), so the dotted/underscored
  form is not a valid Claude Code skill name.

So the skills must be **flattened and renamed** into `.claude/skills/`. The
canonical definitions own the substance; the rendered `skills/` tree supplies
the install files, and the `.claude/skills/` copies
are a generated install target. The CLI performs this flattened copy and name
rewrite for you.

## Install with the CLI

Install into a project from the library checkout:

```bash
uv run cogsecskills install --harness claude --dest .claude/skills --all
```

For a personal install shared by all projects, use the personal destination:

```bash
uv run cogsecskills install --harness claude --dest "$HOME/.claude/skills" --all
```

Use `--root /path/to/CogSecSkills` before the subcommand when invoking the
installed runner outside a library checkout.

### Selectors

Choose what to install with exactly one selector:

| Selector | Installs |
| --- | --- |
| `--all` | Every implemented skill in the library. |
| `--group GROUP` | Every implemented skill in one group, for example `sat`. |
| `--skill ID` | One skill id, `<group>.<slug>`. Repeat `--skill` to select several. |

```bash
uv run cogsecskills install --harness claude --dest .claude/skills --group sat
uv run cogsecskills install --harness claude --dest .claude/skills \
  --skill osint_integrity.claim_provenance_verification \
  --skill sat.analysis_of_competing_hypotheses
```

### Preview and machine-readable output

Always preview an install with `--dry-run` first; it reports the planned
destinations and writes nothing:

```bash
uv run cogsecskills install --harness claude --dest "$HOME/.claude/skills" \
  --group sat --dry-run
```

Add `--format json` for a machine-readable result instead of text:

```bash
uv run cogsecskills install --harness claude --dest .claude/skills --all --format json
```

### What gets written

Each selected skill folder is copied whole (so `workflow.md` and `harness/`
stay intact) into a flattened kebab-case destination directory named:

```text
cogsec-<group hyphens>-<slug hyphens>
```

For example, `sat.analysis_of_competing_hypotheses` installs to
`.claude/skills/cogsec-sat-analysis-of-competing-hypotheses/`. The installed
`SKILL.md` frontmatter `name:` is rewritten to that same folder name, so Claude
 Code sees a valid skill name. The rendered `SKILL.md` stays self-contained,
 including its `## Related skills` section with up to four relative links to
 related skills in the library and its `## Playbooks` section listing authored
 operational sequences that include the skill.

### Collision refusal and preflight

`install` checks **every** destination before writing anything:

- Existing skill targets (files, directories, or symlinks) are refused.
- A symlinked destination directory is refused.
- Symlinked source paths are refused.
- If any check fails, the command exits `1` and writes nothing.

There is no overwrite flag. Review, move, or remove an existing target — or
choose a fresh `--dest` — and run the command again. `--dry-run` performs the
same preflight and writes nothing. Exit `0` means success (including a clean
dry-run), `1` a rejected selector, collision, or preflight failure, and `2` an
argparse usage error.

See the [official Claude Code skill
locations](https://code.claude.com/docs/en/skills#choose-where-skills-load) for
current discovery behavior. Start a fresh Claude Code session after installation
and verify the loaded skills there.

## Verify

```bash
ls -1 .claude/skills | head                       # cogsec-<group>-<slug> folders
ls -1 .claude/skills | wc -l                      # installed count; compare with the selection
uv run cogsecskills list --status implemented --format json | jq '.count'  # --all target count
head -4 .claude/skills/cogsec-sat-analysis-of-competing-hypotheses/SKILL.md
```

Then, in a Claude Code session started in this repo, the skills appear in `/`
(for example `/cogsec-sat-analysis-of-competing-hypotheses`). The frontmatter
`description` is what Claude Code uses to decide when to surface each skill.

## Keep the install current

`.claude/skills/` is a generated copy, not a source. After editing canonical
skills (`definitions/<group>/<slug>.yaml` → `definitions --write`), install into
a fresh staging directory, for example:

```bash
uv run cogsecskills install --harness claude --dest .claude/skills.next --all
```

Compare the regenerated files with the existing installed copies, preserve any
local changes, and replace only the specific copies you own after review.
Because `install` refuses existing destinations, it never deletes or overwrites
another skill.

## Manual fallback

If you cannot run the CLI, reproduce the same steps with a shell script: check
every destination up front, copy `skills/<group>/<slug>/.` into
`<dest>/cogsec-<group-hyphens>-<slug-hyphens>/`, and rewrite the installed
`SKILL.md` frontmatter `name:` to that folder name (for example with `awk`).
Refuse existing files, directories, or symlinks and symlinked source paths
before copying, matching the CLI's preflight. Do not overwrite existing
installs.

## Boundary

These are defensive, educational skills. Each `SKILL.md` carries its own
defensive boundary and misuse-redirect section; installing them into Claude Code
does not change that contract. See
[`claim-boundaries.md`](claim-boundaries.md) for what the local gates prove and
do not prove.
