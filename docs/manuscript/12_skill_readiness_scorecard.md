# Skill Readiness Scorecard {#sec:skill_scorecard}

The registry now contains 156 implemented skills, and the manuscript's catalogue
and evidence sections describe their structure and supported boundaries.
A reader also needs a compact answer to a maintenance question: which skills
have the deepest local support, and where should the next improvement pass go?
`cogsecskills scorecard` supplies that answer as a deterministic audit rather
than a subjective grade.

## Ten explicit checks

Each skill receives one point for each of ten binary checks derived only from
source-owned artifacts:

| Check | Requirement |
| --- | --- |
| `references` | At least four declared references. |
| `workflow_steps` | At least five authored workflow steps. |
| `outputs` | At least three declared outputs. |
| `inputs` | At least two declared inputs. |
| `triggers` | At least five routing triggers. |
| `scenario` | At least one scenario fixture. |
| `worked_example` | A source-owned worked example. |
| `playbook_depth` | Membership in at least two authored playbooks. |
| `handoff` | At least one outgoing playbook-adjacency handoff. |
| `quality_capsule` | Complete defensive-boundary, evidence, confidence, uncertainty, privacy, failure-mode, and negative-control fields. |

The bands are explicit and reproducible: `deep` at 10/10, `solid` at 8–9,
`core` at 7, and `thin` at 6 or fewer. The labels summarize local completeness
only and are not runtime certification of model performance, analyst skill, or
field outcomes.

## Current snapshot

The generated scorecard covers all 156 skills across seven groups. The current
local snapshot has an average of **8.94 / 10**, with **38 deep**, **118 solid**,
**0 core**, and **0 thin** skills. Criterion coverage makes the remaining
maintenance pressure visible:

| Criterion | Passing skills | Coverage |
| --- | ---: | ---: |
| References | 110 / 156 | 70.5% |
| Workflow steps | 128 / 156 | 82.1% |
| Outputs | 74 / 156 | 47.4% |
| Inputs | 156 / 156 | 100.0% |
| Triggers | 156 / 156 | 100.0% |
| Scenario fixture | 156 / 156 | 100.0% |
| Worked example | 156 / 156 | 100.0% |
| Playbook depth | 156 / 156 | 100.0% |
| Handoff target | 147 / 156 | 94.2% |
| Quality capsule | 156 / 156 | 100.0% |

The lowest-scoring definitions were deepened in the same pass: the eleven
skills that previously sat at 7/10 received additional workflow, output, or
reference detail, and the scorecard now reports no `core` or `thin` skills.
The remaining concentration of gaps is in references and outputs, which are
clear targets for later authoring passes rather than failures of the current
gate.

## Reproduction and boundary

`cogsecskills scorecard --write` writes the machine-readable
`output/data/skill_scorecard.json` and the reader-facing
`docs/skill-scorecard.md`. `cogsecskills scorecard --check` fails if either
file is missing or stale, and the composite `check` gate includes the
scorecard alongside the other eleven drift gates. The scorecard reads the same
canonical definitions, scenarios, examples, playbooks, and handoff adjacency
used by the rest of the manuscript.

This section therefore documents a local completeness audit and a maintenance
prioritization method. It does not establish that a high score predicts better
agent behavior; that claim would require an independent runtime study with a
held-out task set and analyst review.
