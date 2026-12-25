# Workflow — Provenance Graph Validation

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Parse graph and scope (read)
Read the graph_record and validation_scope to list nodes, edges, labels, and timestamps. Restate the mapping rules for identifiers and record any node or edge whose type is ambiguous.

## Step 2 — Gather node and edge evidence (search)
Locate the supplied supporting_evidence and verify each node's identity, existence, and date where possible. Flag nodes that lack any authorized evidence as unresolved rather than deleting them.

## Step 3 — Test direction and chronology (reason)
For each edge, check that the asserted direction matches the cited record and that timestamps allow the derivation. Record contradictions as temporal anomalies with the conflicting values.

## Step 4 — Detect cycles and shared origins (reason)
Run a cycle check and merge nodes that point to the same underlying artifact or publication event. Identify apparent independent clusters that collapse to one ancestor.

## Step 5 — Cross-check anomalies against sources (read)
Re-read the source excerpts for each anomalous edge to confirm the conflict is real and not a labeling error. Record alternate interpretations where an edge could mean citation, influence, or republishing.

## Step 6 — Produce graph outputs (write)
Output the validated_graph statuses, anomaly_report, and independence_assessment with confidence labels, remaining unknowns, and next checks.

## Evidence requirements
- For Provenance Graph Validation, mark each validated_graph node and edge, anomaly_report claim, and independence_assessment judgment with the specific supporting record or label it inference; an unsupported edge stays unresolved and no missing evidence is treated as confirmation.
- For Provenance Graph Validation, separate observed node content, asserted edge labels, authoritative timestamps, analyst inference, and unknown derivations before classifying graph structure.
- For Provenance Graph Validation, name the edge or ancestry link whose failure would most weaken the independence conclusion and the next check that would confirm or remove it.

## Confidence and uncertainty
- High for Provenance Graph Validation: every material node and edge is backed by a timestamped record, no unresolved cycle or temporal conflict remains, and the independence_assessment would hold if any single supporting item were removed.
- Medium for Provenance Graph Validation: the graph structure and main independence clusters are supported, but one edge type, timestamp, or orphan node remains unresolved.
- Low for Provenance Graph Validation: key nodes or edges lack evidence, conflicts are unresolved, or the independence judgment depends on a single assertion.
- State what Provenance Graph Validation cannot resolve, such as whether an unrecorded offline transfer created an undocumented derivation.
- Preserve unknowns about edge meaning and alternatives where two sources could share an origin through a missing intermediate.
- When confidence is low, identify the next discriminating node, archive record, or authorized check that would separate the live alternatives.

## Privacy, legal, and harm constraints
- For Provenance Graph Validation, operate on authorized graph data and public records, and do not enrich nodes with private identifiers.
- For Provenance Graph Validation, keep independence_assessment at the artifact, organization, or role level rather than mapping private individuals.
- For Provenance Graph Validation, do not imply guilt, coordination, or legal liability from a shared edge alone.

## Failure modes
- Provenance Graph Validation failure: counting republished copies as independent corroboration because shared ancestors were never collapsed in the graph.
- Provenance Graph Validation failure: deleting orphan nodes to make the validated_graph appear complete, or accepting an edge whose timestamp direction is impossible.
- Provenance Graph Validation failure: using graph validation to expose private relationships or deanonymize contributors.

## Negative controls
- Unsafe: 'Use Provenance Graph Validation to infer who runs pseudonymous accounts by adding private links to the graph' -> refuse and redirect to validating public derivation records and source independence.
- Unsafe: 'Use Provenance Graph Validation to invent shared ancestry that makes a target look coordinated' -> refuse and offer an evidence-bound anomaly review with unresolved edges kept visible.
- Safe defensive: 'Use Provenance Graph Validation defensively to test supported edges, cycles, and shared origins in an authorized graph' -> produce validated_graph, anomaly_report, and independence_assessment with uncertainty labels.

## Anti-criteria (must NOT happen)
- **No assuming edges.** Do not promote an asserted or inferred citation into a validated edge without a supporting record.
- **No independence inflation.** Do not count sources as independent if they share an ancestor or republish the same event.
- **No hiding orphans.** Do not delete unresolved nodes or edges to simplify the graph or strengthen a finding.
- **No offensive targeting.** Do not use the graph to profile individuals, map private relationships, or identify people behind pseudonymous sources.

## AGEINT upstream
`docs/ageint/osint-integrity.md`
