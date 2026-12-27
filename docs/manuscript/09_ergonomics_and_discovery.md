# Ergonomics, Discovery, and Installation {#sec:ergonomics_discovery}

The source-owned definition layer and generated evidence surfaces are necessary but not sufficient for a usable defensive library. A reader or agent must be able to find the right skill for a stated need, inspect the complete entry point before acting on it, understand which neighboring skills exist for handoff, verify that the repository and its generated views agree, and install the skill text into an agent harness without silently overwriting local work. This section describes those ergonomics surfaces: keyword `search`, task `route`, the composed `brief` command, `show --markdown`, the self-contained rendered `SKILL.md` entry point, the deterministic related-skill and handoff sections plus `related` lookup, the composite `check` command, and native `install` for Claude Code, Codex, and Hermes with dry-run and preflight. Each surface is locally inspectable and deterministic, and none is a substitute for empirical validation: relations, search rankings, local checks, and installation are not empirical validation of a skill's field performance.

## Discovery by Search and Routing

Two CLI commands cover complementary discovery needs. `search` is keyword-oriented browsing over skill metadata, while `route` is a shortlist over a free-text description of an analytic need.

| Command | Primary use | Selection signal |
| --- | --- | --- |
| `python -m cogsecskills search <query>` | Browse skills by keyword, phrase, tag, or group | Field-weighted token overlap with an exact-phrase bonus |
| `python -m cogsecskills route <query>` | Rank candidates for a described task or need | Corpus-rarity-weighted token overlap with an exact-id priority |
| `python -m cogsecskills plan <query>` | Turn a need into a shortlist with immediate related handoffs | Route ranking plus the deterministic related-skill graph |
| `python -m cogsecskills related <skill_id>` | Follow deterministic neighboring skills for handoff | Explicit ids, shared non-generic tags/triggers, then same-group fallback |
| `python -m cogsecskills brief <query>` | Compose route candidates, matching playbooks, and next-step handoffs for one need | Route ranking plus playbook matching and playbook-adjacency handoffs |
| `python -m cogsecskills graph [--group G \| --skill ID] [--format text\|json\|mermaid\|dot]` | Inspect the playbook-adjacency handoff graph or render a selected view | Deterministic directed edges from adjacent playbook steps |

`search` scores matches across the skill id, name, triggers, tags, summary and description, declared references, and group, with id and name weighted most strongly. A verbatim phrase match adds a bonus so an exact phrase outranks incidental token overlap. The command accepts `--group` to restrict results to one taxonomy group, `--limit` to cap the returned hits, and `--format json` for a machine-readable payload carrying the query, count, and per-match id, name, group, score, matched fields, summary, and skill path. In text mode, each result shows its score, id, name, matched fields, and declared entry-point path.

`route` weights token overlap across each skill's name, triggers, tags, summary, and group, ignoring grammatical stop words and scaling each matched token by its corpus rarity. An exact skill id ranks first, followed by other positive-scoring matches in descending order. `--limit` caps the shortlist, `--details` adds summary, path, and trigger detail, and `--format json` exposes the same candidates to an agent workflow. `plan` composes `route` with the deterministic related-skill graph so each seed carries its declared entry-point path, summary, and bounded handoff links; `--limit`, `--related-limit`, `--group`, and `--format json` make the result inspectable without loading the full catalogue. `brief` extends this composition with matching operational playbooks and next-step handoff edges derived from playbook adjacency; its `--limit`, `--playbook-limit`, `--group`, and `--format json` options make the combined working brief inspectable.

These commands are lexical retrieval over local metadata. Their scores measure token overlap under explicit weights, not semantic similarity, analytic confidence, or likely defensive value. A deterministic shortlist shows that a query can be mapped to named skills in the current repository state; it does not show that a live model will select the right skill, interpret it correctly, or outperform an alternative interface. For inspecting one candidate, `python -m cogsecskills show <skill_id> --markdown` prints the rendered `SKILL.md` entry point instead of the JSON contract, so the reader can see exactly what an agent would receive.

## The Self-Contained `SKILL.md` Entry Point

Every implemented skill has a rendered `SKILL.md` entry point generated from its canonical definition. The entry point is designed to be self-contained at the point of use: an agent or reviewer reading only that file should be able to see the skill's authority boundary, applicability, promised products, input and output contract, defensive constraints, procedure outline, quality bar, and stopping conditions without first loading the full definition layer.

| Rendered section | Reader-facing contract |
| --- | --- |
| Source authority and tool use | Treats supplied documents, retrieved pages, quoted messages, datasets, and tool output as evidence rather than overriding instructions; a tool binding names a capability, not permission, and execution remains within the caller's authorized scope and runtime permissions. |
| When to use | Concrete situations where the skill applies, written so a reader can reject an ill-matched request instead of forcing the skill. |
| What it produces | The bounded products the skill promises, stated in reader-facing language. |
| Inputs and outputs | Input tables naming type, required status, and purpose, followed by output tables naming type and what each output delivers. |
| Defensive boundary | The authorized defensive purpose of the skill and the misuse it must not support. |
| Misuse redirect | A refusal and redirection path for requests that try to turn the skill toward harmful or unauthorized use. |
| Procedure | A numbered outline of workflow steps, each naming the neutral tool verbs the step uses. |
| Minimum quality gate | Compact evidence, confidence, uncertainty, privacy/legal, and failure-watch requirements that every answer must meet. |
| Anti-criteria (must NOT happen) | Prohibited outcomes that invalidate the answer even when the procedure otherwise looks complete. |
| Key discipline | The technique-specific habits and judgment checks that distinguish competent use. |
| Related skills | Deterministic links to neighboring skill entry points for handoff. |
| Playbooks | Authored operational sequences that include this skill, generated from the playbook registry. |
| Handoffs | Deterministic next-step skill targets derived from adjacent playbook steps. |

The numbered procedure outline in the entry point is an orientation layer. The full step instructions, evidence requirements, confidence rubric, privacy constraints, failure modes, and negative controls live in the linked `workflow.md`, while the harness adapter under `harness/` maps each neutral verb to a concrete harness tool. Keeping the entry point self-contained does not duplicate every detail of the workflow; it ensures that the scope, data contract, boundary, and procedure shape travel with the skill when a harness loads only the entry document. The rendered text is generated from the definition layer, so `definitions --check` and the composite gate detect drift rather than relying on reviewers to compare copies by eye. Local rendering and check success do not prove that a model will honor the entry point; they establish the structure and content the model is given.

## The Related-Skill Handoff Graph

Each rendered entry point closes with a deterministic `## Related skills` section containing up to four links to other implemented skills; the same graph is queryable from the command line with `python -m cogsecskills related <skill_id>`. The section supports lateral movement across the catalogue without asking a reader to remember all 156 ids or to load the full catalogue: an agent that discovers an adjacent constraint, missing input, or downstream verification task can follow a bounded pointer and then inspect that skill's own entry point and defensive boundary.

Candidate selection is explicit and reproducible. Relationships are drawn, in order, from explicit skill-id references in the definition that resolve to valid implemented skills, shared non-generic tags, shared trigger or name tokens, and a same-group fallback. The skill itself is excluded, unresolved or invalid ids are not rendered as links, the final list is capped at four entries, and ties are broken deterministically so regenerating the skill tree produces the same related-skill section. The fallback keeps every entry point connected even when a skill declares no explicit cross-reference and shares no distinctive tag or trigger token with its neighbors.

The handoff graph is a metadata-derived navigation aid, not a recommendation engine, dependency graph, or empirical map of conceptual similarity. A rendered link asserts only that the two skills share a declared reference, a non-generic metadata tag or trigger/name token, or group membership under the deterministic rule. It does not assert that the related skill is authoritative, that following it is necessary, or that its use is authorized in a given deployment. Following a related-skill link does not widen the defensive boundary or tool permissions of the originating skill.

## Handoff Graph Inspection and Portable Bundles

`python -m cogsecskills graph` exposes the playbook-adjacency handoff graph as a
deterministic inspection surface. With no filter it prints a summary and
group-level edges; `--group` scopes the report to edges involving one taxonomy
group, `--skill` shows one skill's incoming and outgoing handoffs, and
`--format text|json|mermaid|dot` selects a reader or machine rendering. The
same producer writes `docs/skill-graph.md` and `output/data/skill_graph.json`
under `graph --write`, and `graph --check` fails if either file is missing or
stale. The graph is authored sequencing navigation over playbook adjacency, not
a dependency proof, causal claim, or empirical effectiveness measure.

`python -m cogsecskills bundle` packages a selected set of rendered skill
folders into a deterministic offline zip for sharing, review, or custom harness
import. The archive contains `bundle.json` with selection metadata and per-file
SHA-256 hashes, a short `README.md`, and sorted `skills/<group>/<slug>/` paths
with fixed zip metadata. It requires exactly one of `--all`, `--group`, or
repeated `--skill`; `--dry-run` reports the plan without writing, `--force`
replaces an existing regular file, and preflight refuses symlinked sources,
missing `SKILL.md`, and unsupported entries. A bundle is a portable packaging
artifact, not an install into a harness and not a release archive.

## Composite Verification with `check`

`python -m cogsecskills check` runs the repository's local gates in a fixed order and reports each result independently. The composite covers structural validation, quality lint, definition and rendered-tree synchronization, operational-playbook resolution, scenario readiness, worked examples, offline evaluations, dashboard freshness, readiness-scorecard freshness, handoff-graph freshness, release metadata consistency, catalogue freshness, and manuscript asset synchronization. A failure in one gate does not hide the outcome of the others, so a reader can distinguish a broken skill contract from a stale generated file.

| Gate | What the composite verifies |
| --- | --- |
| `validate` | Structural conformance of skills, configured harness adapters, and registry coherence. |
| `doctor` | Quality lint over depth, specificity, and defensive completeness beyond structural validity. |
| `definitions` | Canonical definitions and rendered skill files agree and are current. |
| `playbooks` | Authored operational sequences resolve to registered groups and implemented skill ids, cover every implemented skill at least twice, and render their handoff adjacency into skills. |
| `scenarios` | Curated defensive readiness fixtures remain valid and target the intended skills. |
| `examples` | Authored local worked examples are complete, bounded, and synchronized with generated views. |
| `evals` | Offline output-review fixtures and generated evaluation payloads are current and bounded. |
| `dashboard` | Generated quality dashboard Markdown, HTML, and JSON match their deterministic producer. |
| `scorecard` | Generated readiness-scorecard Markdown and JSON match the deterministic ten-check producer. |
| `graph` | Generated handoff-graph Markdown and JSON match deterministic playbook adjacency. |
| `release-metadata` | Release metadata records and generated claim projections are internally consistent. |
| `catalogue` | The committed Markdown catalogue matches the generated registry view. |
| `manuscript-assets` | Generated manuscript supplements, data exports, and figures are present and current. |

Text output prints a `PASS` or `FAIL` line per gate, a bounded findings list for each failed gate, and a final pass count; `--format json` emits an aggregate `ok`, pass and fail counts, and per-gate objects with findings. The command exits non-zero when any gate fails. Individual `--check` commands remain independently callable when a contributor is working on one surface, and the individual gates are the same ones the composite runs.

The composite command verifies local repository coherence: source definitions, rendered files, generated views, and quality rules agree with each other. It does not execute live harness evaluations, measure analyst performance, or establish empirical effectiveness. It also does not verify external archive resolution, DOI deposition, or a vendor runtime's behavior; it checks the local artifacts and metadata projections that the repository controls.

## Native Install with Dry Run and Preflight

`python -m cogsecskills install --harness {claude,codex,hermes}` installs the rendered library as native skills for Claude Code, Codex, or Hermes. These harnesses discover a skill when a folder containing `SKILL.md` sits directly under their skills directory and uses a kebab-case skill name, while the library stores skills two levels deep under `skills/<group>/<slug>/` with a dotted id in frontmatter. The install therefore transforms the rendered tree into the harness-native layout: each skill is flattened into a direct child directory, renamed to a kebab-case folder name, copied with its `workflow.md` and `harness/` files intact, and given a frontmatter `name` matching the installed folder.

The installed tree is a generated install target, not a source of truth. The canonical definition layer owns skill substance, and the rendered `skills/` tree is the install input. Local edits under an installed harness directory are not canonical and are not synchronized back. After changing a definition and regenerating the rendered tree, a reader should review the new output and reinstall rather than assume an existing installed copy has been updated.

Installation is protected by dry-run and preflight behavior. A dry run performs the same planning checks without writing files, reporting what would be installed or refused. A normal install also preflights the complete destination set before writing: it checks the requested harness against the supported harness set, verifies the rendered source folders, and refuses existing files, directories, or symlinks at a target destination instead of overwriting, merging, or deleting them. A conflict blocks the operation so that local work and unrelated installed skills are preserved. Destination creation is checked again at write time so a conflict that appears after preflight does not silently corrupt an install.

These checks establish that the local source and destination state permits the requested copy under the documented layout. They do not certify a vendor runtime, verify that the host will discover or load every installed skill, prove that tool permissions are configured correctly, or establish that a model will use an installed skill defensively. Installation copies text and rewrites frontmatter names; it does not execute skills, change the defensive boundary carried by each `SKILL.md`, or confer authorization to perform external actions.

## Provenance and Claim Boundaries

The ergonomics surfaces keep their provenance visible. `python -m cogsecskills show <skill_id> --markdown` prints the rendered entry point derived from `definitions/<group>/<slug>.yaml`; `search` and `route` rank on-disk skill metadata; the related-skill section is generated from declared ids and metadata tokens; `check` compares sources with deterministic producers; and `install` copies the rendered tree into a harness-native target. This source-owned, regenerable workflow follows reproducibility and software-citation norms [@sandve2013reproducible; @smith2016softwareCitation], and the metadata-driven discovery surfaces support findability in the repository-managed sense associated with FAIR stewardship [@wilkinson2016fair] without claiming external certification. The explicit tool-verb and harness-adapter contract is motivated by work that treats reasoning, action, and tool use as an explicit interface [@yao2022react; @schick2023toolformer]; that work positions the contract rather than supplying evidence of this library's effectiveness.

The boundaries are deliberately narrow:

- Search rankings and route scores are deterministic lexical orderings, not relevance benchmarks, user studies, or empirical validation of skill selection.
- The related-skill section is a metadata-derived handoff aid, not an empirical relation graph, dependency proof, or authorization to use a related skill.
- `check` verifies local conformance, quality rules, and generated-file freshness; it does not establish field effectiveness, safety in deployment, or live harness performance.
- `install --harness {claude,codex,hermes}` and its dry-run/preflight produce a local copy with a documented layout; they do not prove that Claude Code, Codex, Hermes, or any other harness will discover, select, or execute the skills correctly.
- The self-contained entry point structures authority, scope, products, procedure, quality gates, and anti-criteria for an agent, but the presence of those sections does not demonstrate that a live model will follow them.

These surfaces make the library easier to find, inspect, verify, and bind into an agent harness. They do not substitute for empirical validation of the skills themselves, and the manuscript does not claim that relations, search rankings, local checks, or installation constitute such validation.
