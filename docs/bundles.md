# Portable Skill Bundles

`cogsecskills bundle` packages a selected set of rendered skills into a
deterministic zip archive for offline sharing, review, or custom harness import.
It is a portable copy of `skills/<group>/<slug>/` folders, not a release archive
and not an installation into a harness.

## Usage

```bash
# Preview a full-library bundle without writing a zip
cogsecskills bundle --dest cogsecskills-1.10.0.zip --all --dry-run

# Bundle selected skills or one group
cogsecskills bundle --dest sat-skills.zip --group sat
cogsecskills bundle --dest claim-review.zip \
  --skill osint_integrity.claim_provenance_verification \
  --skill sat.analysis_of_competing_hypotheses --format json
```

Exactly one selector is required: `--all`, `--group GROUP`, or one or more
`--skill ID` values. Existing destination files are refused unless `--force`
is supplied. A `--dry-run` performs the same preflight and selection checks
without creating parent directories or a zip file.

| Flag | Meaning |
| --- | --- |
| `--dest FILE.zip` | Required output path. |
| `--all` | Bundle every implemented on-disk skill. |
| `--group GROUP` | Bundle every implemented skill in one group. |
| `--skill ID` | Bundle one skill id, repeatable. |
| `--dry-run` | Preflight and report planned counts without writing. |
| `--force` | Replace an existing regular destination file. |
| `--format text` | Human-readable result summary (default). |
| `--format json` | Machine-readable result payload, including archive bytes and SHA-256. |

## Archive layout

A bundle contains:

- `bundle.json` — machine-readable manifest with selection, skill metadata,
  per-file byte counts, and per-file SHA-256 digests.
- `README.md` — short reader guide listing the packaged skills.
- `skills/<group>/<slug>/...` — the rendered skill folders, including
  `SKILL.md`, `workflow.md`, `skill.yaml`, and harness adapters.

The manifest schema version is `1`. The bundle is deterministic: members are
written in sorted skill and relative-path order with fixed zip metadata, and
no absolute host path or generation timestamp is embedded. Regenerating the
same selection from the same source tree produces identical bytes.

```json
{
  "schema_version": 1,
  "generator": "cogsecskills",
  "version": "1.10.0",
  "selection": {"kind": "group", "group": "sat"},
  "skill_count": 42,
  "skill_files": 252,
  "skills": [
    {
      "id": "sat.analysis_of_competing_hypotheses",
      "name": "Analysis of Competing Hypotheses (ACH)",
      "group": "sat",
      "path": "skills/sat/analysis_of_competing_hypotheses",
      "file_count": 6,
      "files": [
        {
          "path": "SKILL.md",
          "bytes": 6349,
          "sha256": "..."
        }
      ]
    }
  ]
}
```

## Preflight and safety

Before writing, `bundle` preflights every selected skill and the destination.
It refuses a symlinked destination, an existing non-regular destination, a
destination file without `--force`, symlinked source paths or entries, missing
rendered `SKILL.md` files, and unsupported filesystem entries. A failed
preflight writes no zip file and exits `1`; the CLI prints the cause as
`cogsecskills bundle: <message>` on stderr.

Bundles are local packaging artifacts. They do not install into Claude Code,
Codex, Hermes, or any other harness; use `cogsecskills install` for native
installation. They do not certify runtime behavior, model performance, or field
effectiveness.
