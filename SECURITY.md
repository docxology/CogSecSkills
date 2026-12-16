# Security and privacy

## Reporting a concern

Contact the maintainer privately using the contact in [project metadata](pyproject.toml)
or GitHub private vulnerability reporting when available. Include the affected
version or commit, platform, expected behavior, and a minimal synthetic example.
Keep sensitive reports, transcripts, credentials, and personal data out of
public issues, patches, and test fixtures.

## Running the library

Start with a reviewed revision in a clean checkout. Inspect local configuration
and any changed executable, build step, or harness adapter before use.
Use fictional inputs for the [offline checks](docs/static-evidence-verification.md).
Treat routing, checker output, and model responses as evidence for human review.
The static evidence check covers a small synthetic fixture and duplicate-key
handling. It cannot establish whether a real-world claim is true.

The optional [live runner](docs/live-eval.md) starts an external command with
your account's permissions. By default the child inherits the environment and
the runner saves raw output. Use a dedicated low-privilege account, restrict
network and filesystem access separately, and choose a fresh private output
directory. For an approved noninteractive harness, consider these controls.

- Use `--report-only` to skip transcript and diagnostic files. Protect the
  resulting report too. It contains local paths, identifiers and check results.
- Use `--clean-env` or repeat `--pass-env NAME` for the variables you intend to
  share. Avoid secrets in arguments. Prompts are visible to the child and may
  appear in process listings. A harness may keep its own logs or send data off-device.
- Use `--scenario`, `--max-scenarios`, and `--timeout` to bound the requested work.
  Apply provider spending limits separately.

## Authoring and packaging

Keep one writer per checkout and commit or back up inputs before regeneration.
The shared readers limit source files to 8 MiB and allow up to 32 MiB for an
aggregate live report. The YAML reader limits nesting to 96 levels and accepts
up to 256 nonrecursive aliases. JSON and YAML readers reject duplicate keys.
Use the standard checks before publishing. Generated text files are preflighted
and replaced individually. A write failure can still leave a partially updated
set. Review the diff and rerun the checks after recovery.

The [CI workflow](.github/workflows/ci.yml) stages the project build backend
from the lockfile and builds the project wheel offline. Initial dependency
preparation can require network access and third-party source builds.
Review lockfile hashes, new dependencies, action revisions and workflow
permissions together. The clean wheel check compares metadata with the project
and installs the runtime dependencies from a hash-checked export.
