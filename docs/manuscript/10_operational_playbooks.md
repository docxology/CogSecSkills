# Operational Playbooks {#sec:operational_playbooks}

Individual skills operate at the granularity of one analytic or defensive
method. Real work often proceeds as a chain: verify a claim before drafting a
response, test assumptions before comparing hypotheses, or review a model
release across documentation, data, evaluation, and governance. The library
therefore includes an authored layer of operational playbooks: deterministic,
inspectable sequences of existing skills for recurring defensive tasks. This
layer adds navigation and sequencing, not new skill substance.

The current registry contains 64 playbooks whose 319 ordered steps reference
all 156 implemented skills at least twice. Its adjacency yields 232 directed
handoff edges across 147 skills with outgoing targets, including 42 cross-group
edges. Coverage is distributed across every
taxonomy group, so each implemented skill is reachable both through direct
search and through at least two authored multi-step workflows.

## Playbook Records and Validation

Playbooks live in `registry/playbooks.yaml`, separate from the canonical skill
definitions under `definitions/`. Each record declares an id, title, taxonomy
group, summary, trigger phrases, tags, and an ordered list of steps. Every step
names an implemented skill id and a short action describing the handoff the
reader or agent should attempt in that skill. The record is intentionally
small: the substantive evidence requirements, confidence rubric, privacy
constraints, failure modes, and anti-criteria remain in the referenced skill
definition and rendered entry point.

The `cogsecskills playbooks --check` gate verifies that the playbook file is
well formed, ids are unique and syntactically bounded, every playbook group
matches the registry, every step resolves to a registered implemented skill,
and every implemented skill is covered by at least two playbooks.
The composite `cogsecskills check` command includes this gate alongside the
existing skill, scenario, example, evaluation, dashboard, and manuscript gates.
A playbook that points at a missing or planned skill is therefore a detectable
drift condition rather than a silent broken link.

## Discovery and Inspection

The CLI exposes the authored sequences through one deterministic surface:

- `cogsecskills playbooks` lists the registry, optionally filtered by `--group`.
- `cogsecskills playbooks "<need>"` ranks sequences by lexical overlap over id,
  title, triggers, summary, tags, and step text.
- `cogsecskills playbooks --id <playbook-id>` prints the full ordered steps and
  actions for one playbook; `--format json` returns the same structure for an
  agent workflow.
- `cogsecskills playbooks --coverage` reports implemented-skill coverage by
  group, minimum membership depth, below-minimum skills, and cross-group
  playbook counts; `--format json` emits the structured coverage payload.
- `cogsecskills playbooks --skill <skill-id>` returns the playbooks that include
  one implemented skill with their 1-based step positions; `--format json`
  returns the same memberships for agent workflows.

Each rendered skill entry point also carries a `## Playbooks` section listing
its playbook memberships and a `## Handoffs` section listing deterministic
next-step targets from adjacent playbook steps. This keeps the navigation
bidirectional: the playbook points into the skills, a skill loaded in
isolation still points back to the authored sequences that place it in
context, and the reader can see which skills typically follow it. Section 11
covers the handoff graph and the composed `brief` command in more detail.

Playbook matching is a lexical navigation heuristic, not a learned recommender
or an empirical workflow-performance claim. The ranking is reproducible
from the checked-in registry, and a no-match query is surfaced explicitly in
text mode. The discovery surface is complementary to `route`, `plan`, `search`,
and `related`: those commands find individual skills or graph neighbors, while
`playbooks` proposes a bounded sequence of skill handoffs for a named task.

## Handoff Semantics

A step action tells the reader what to attempt before moving to the next skill,
for example tracing a claim to an earliest observed source before grading a
source or corroborating the claim. It is not a license to skip a skill's own
defensive boundary. Every step inherits the same source-use, authorization,
uncertainty, privacy, and anti-criteria requirements described for the
referenced skill. If the evidence for a step is thin, the reader should stop and
report the gap rather than treating the playbook as an oracle.

Playbooks cover the full implemented library: claim verification, election
rumor response, prompt-injection auditing, synthetic-media triage, provenance
investigation, structured analysis, model and benchmark review, evidence
synthesis, incident postmortem, supply-chain and insider-risk review, platform
amplification, narrative ecosystem mapping, health claim review, election
observation, public AI trust review, and group-complete coverage of cognitive
security, counterintelligence, critical review, information environment, OSINT
integrity, research methods, and structured analytic techniques. The sequences
are curated to exercise handoffs across groups without changing the skills'
individual authority or content contracts.

## Provenance and Boundaries

The playbook registry is source-owned and regenerable in the same sense as the
rest of the skill system: the YAML file is the source, the CLI reads it, and the
repository gate checks it against the live skill registry. That supports the
reproducible and inspectable metadata workflow discussed in this manuscript
[@sandve2013reproducible], without claiming that a playbook sequence has been
validated as a field intervention or that an external model will follow it.

The boundaries are explicit. A playbook is a navigation aid over skills and
their declared steps. It does not create new skill methods, authorize external
actions, certify a harness's implementation, or demonstrate empirical
effectiveness. It preserves the library's claim discipline: the existence of an
authored sequence is a local, reproducible statement about the repository's
organization, not evidence that using that sequence improves a live analyst's
judgment or an agent's defensive behavior.
