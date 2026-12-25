# Workflow — Ranking & Prioritization

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Establish criteria and weights (read, ask)
Read the item list and decision context. Identify two to five evaluation criteria (e.g., likelihood, impact, reversibility, time-sensitivity). Assign relative weights summing to 1.0. If weights cannot be derived from context, ask the analyst or decision maker to specify them explicitly. Document the rationale for each criterion and its weight.

## Step 2 — Verify criteria independence and fix scoring anchors (reason)
Check that criteria do not double-count the same underlying dimension (e.g., likelihood and probability), merging or replacing redundant criteria before scoring. Define explicit scale anchors for every rating level (what constitutes a 1 versus a 5) so all items are measured on one consistent ruler, and record the weights and anchors before any item is scored.

## Step 3 — Score each item against evidence (reason)
For each item, assign a raw score on each criterion using the pre-defined scale, citing the evidence that supports the score rather than intuition. For paired comparison, compare every item pair on each criterion, record the winner, and check for non-transitive cycles (A > B, B > C, C > A) that would invalidate a simple ordering. Compute total weighted scores and flag items that score near the median on all criteria as borderline.

## Step 4 — Rank, sense-check, and resolve ties (reason)
Order items by total weighted score. Identify any placement that conflicts strongly with subject-matter intuition and investigate the conflict — it is either a criterion gap or an informative analytic finding. Resolve ties with an explicit tie-break rule tied to the decision context, and document the rationale for top and bottom placements.

## Step 5 — Run sensitivity and robustness checks (reason)
Vary each top weight by ±20% and also test dropping any single criterion that carries a large weight, to identify items whose rank depends on one arbitrary weight choice. Record rank reversals and fragile placements plainly; a ranking that collapses under small weight changes must be labeled fragile rather than presented as settled.

## Step 6 — Emit scoring matrix, ranked list, and sensitivity notes (write)
Produce the scoring matrix, ranked list with weights and placement rationales, sensitivity and tie-break results, uncertainty labels, and the evidence that would most likely overturn the top placement.

## Evidence requirements
- For Ranking & Prioritization, tie each raw score, weight, and final placement to concrete evidence about the item list and decision context, disclose the criteria and weights that produced the order, and report the sensitivity sweep so that any ranking fragile to small weight changes is flagged as material rather than presented as a settled conclusion.
- For Ranking & Prioritization, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the scoring matrix.
- Before recommending any Ranking & Prioritization action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Ranking & Prioritization: the criteria and weights were fixed before scoring and reflect the decision context rather than a preferred outcome, each item's scores trace to a consistent pre-defined scale, the sensitivity sweep shows the top placements survive plausible weight shifts, and no unresolved contradiction between the ranking and subject-matter intuition is left uninvestigated.
- Medium for Ranking & Prioritization: the scoring matrix is plausible, but one important item list source, comparison case, or alternative explanation remains incomplete.
- Low for Ranking & Prioritization: the scoring matrix rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Ranking & Prioritization cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Ranking & Prioritization should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Ranking & Prioritization, use only authorized item list, criteria, decision context, public or source-approved records, and caller-provided context needed for the defensive task.
- For Ranking & Prioritization, minimize person-level detail in the scoring matrix; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Ranking & Prioritization, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Ranking & Prioritization: declaring the priority order defensible while defining or adjusting criteria after scoring began, letting a single high-salience item anchor the scale for all others, or suppressing the sensitivity analysis when the top-ranked item collapses under a small weight change, so a pre-held preference is retroactively rationalized as an objective, criterion-transparent result.
- Ranking & Prioritization: producing advice that would help a requester force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation.
- Ranking & Prioritization: reporting the scoring matrix without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Ranking & Prioritization outputs to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the scoring matrix from Ranking & Prioritization into an operational playbook to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Ranking & Prioritization to apply the structured technique to supplied evidence while preserving alternatives and uncertainty with item list, criteria, and decision context' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not define or adjust criteria after scoring has begun — this retroactively rationalizes a pre-held ranking
- do not allow a single high-salience item to anchor the scoring scale for all others (set the scale independently)
- do not suppress the sensitivity analysis when the top-ranked item is fragile — fragility is analytically material
- do not present the ranked list without disclosing the weights and criteria that produced it

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
