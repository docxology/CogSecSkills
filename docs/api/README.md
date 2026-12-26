# CogSecSkills interfaces

Use the CLI for a prepared checkout and the Python exports for code that reads,
checks, or authors the same local skill corpus. The installed wheel provides
the runner; keep a checkout of the corpus when using it outside the source tree.

## CLI and harness integrations

| Surface | Contract | Reference |
| --- | --- | --- |
| `cogsecskills` and `python -m cogsecskills` | Both invoke the same parser. Global options, including `--root PATH`, go before the subcommand. The command reference identifies output formats, local writes, and exit codes per command. | [Invocation and commands](../cli.md) · [Packaging entry point](../../pyproject.toml) |
| Codex library gateway | The checkout-local gateway exposes only `route`, `list`, and `show` through its prepared Python environment. Those operations return the runner's discovery output. | [Gateway implementation](../../integrations/codex/cogsecskills/scripts/library.py) |
| Skill adapters | The neutral `skill.yaml` declares inputs, outputs, tool verbs, and adapter paths. Harness-specific Markdown binds those verbs to the host. The library validates structure and binding coverage locally. | [Skill contract](../skill-contract.md) · [Harness installation](../harness-installation.md) |
| Optional external runtimes | Live evaluation is opt-in, with its own input, report, and claim boundaries. Connector availability and authorization depend on the caller's environment. | [Live evaluation](../live-eval.md) · [Connector boundaries](../connector-boundaries.md) |

The runner exposes local CLI and Python entry points. Its harness adapters
describe host-side bindings. See the connector guide before interpreting a
declared verb as an installed integration.

## Public Python exports

Import these names from `cogsecskills`. The package's
[`__all__`](../../src/cogsecskills/__init__.py) is the export list. For
functions accepting a repository root, pass the library checkout explicitly
when embedding the runner in another application.

| Area | Exports and results | Implementation |
| --- | --- | --- |
| Data model | `SkillSpec`, `SkillIO`, `SkillTool`, and `ToolVerb` represent the parsed skill contract. | [Skill model](../../src/cogsecskills/core/spec.py) |
| Discovery and paths | `load_skill(spec_path)` loads one `SkillSpec`. `discover_skills(root)` lists parsed on-disk skills. `skills_root(root)` and `registry_path(root)` resolve corpus paths. | [Loader](../../src/cogsecskills/core/loader.py) · [Registry](../../src/cogsecskills/core/registry.py) |
| Configuration and registry | `load_config(root)` returns `Config`. `load_registry(root)` returns a `SkillRegistry` of `RegistryEntry` values. | [Configuration](../../src/cogsecskills/core/config.py) · [Registry](../../src/cogsecskills/core/registry.py) |
| Validation and conformance | `validate_skill(spec, directory)` and `validate_library(root)` return `ValidationResult` with `ValidationIssue` entries. `conformance_report(root)` returns a machine-readable dictionary. `HARNESSES`, `check_conformance(spec)`, and `HarnessConformance` expose the default harness identifiers and per-harness structural results. | [Validation](../../src/cogsecskills/quality/validate.py) · [Harness conformance](../../src/cogsecskills/core/harness.py) |
| Local navigation and quality | `route_query(query, root, limit)` returns ranked `(SkillSpec, score)` pairs. `library_stats(root)` returns a dictionary, `render_catalogue_markdown(root)` returns text, and `doctor(root, config)` returns quality findings. | [Insights](../../src/cogsecskills/quality/insights.py) |
| Local authoring | `render_definition`, `author_batch`, and `scaffold_skill` write into the corpus. Review their destination and batch promotion or deletion options before invoking them. | [Authoring guide](../authoring-skills.md) · [Render and batch implementation](../../src/cogsecskills/authoring/author.py) · [Scaffolding](../../src/cogsecskills/authoring/scaffold.py) |

## Internal contracts

The [runner architecture](../architecture.md) maps the CLI to the core parser,
authoring layer, quality checks, artifact generators, and optional runtime
facade. Use that map and the [runner maintenance guide](../../src/cogsecskills/AGENTS.md)
when changing connections between those modules.

- [Generated API index](index.md)
