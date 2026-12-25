# Workflow — Signposts of Change

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Map scenarios and divergence points (read)
Read the alternative scenarios or hypotheses and the current assessment baseline. Identify the key decision nodes, behavioral commitments, or structural changes at which trajectories diverge, and note what each scenario explicitly predicts versus what is assumed. Record missing inputs and label observations, assumptions, and inferences separately before deriving indicators.

## Step 2 — Derive and filter candidate signposts (reason)
From each divergence point, derive one to three candidate signposts. Test each candidate: (a) observability from an identified collection source, (b) discrimination — it changes expectations differently across at least two scenarios, and (c) leading quality — it appears before the trajectory is already undeniable. Discard non-discriminating or unobservable candidates, and record why each discarded candidate was rejected.

## Step 3 — Set thresholds and collection protocol (reason)
For each surviving signpost, assign a collection source, check frequency, and explicit confirmation threshold set before collection begins (e.g., two independent reporting references within 30 days). Define how absence of an expected signpost will be scored as probabilistic evidence, note observability ratings, and identify the weakest evidence link and the alternative scenario most likely to overturn the current judgment.

## Step 4 — Check current signpost status (search)
In active monitoring mode, search available sources for dated evidence on each signpost and record what was observed, what was searched and not found, and source reliability. Do not adjust thresholds after seeing results; flag any signpost whose status is uncertain or inferred rather than directly observed.

## Step 5 — Build matrix, update probabilities, and emit (reason, write)
Construct the signpost_matrix with Confirm, Neutral, or Disconfirm cells for each scenario and signpost. Apply the update protocol to shift scenario probabilities for signposts that fired or were expected and did not appear, preserving credible alternatives and uncertainty labels. Emit the matrix, collection_guidance, and update_protocol, stating what the evidence cannot determine and the next discriminating check.

## Evidence requirements
- For Signposts of Change, tie each signpost, its confirm-neutral-disconfirm assignment, and its observation threshold to concrete evidence about the scenarios it discriminates and the collection source that makes it observable, and require the update protocol to act on the documented presence or evidenced absence of each indicator rather than on the analyst's prior expectation.
- For Signposts of Change, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the signpost matrix.
- Before recommending any Signposts of Change action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Signposts of Change: each signpost in the matrix is demonstrably discriminating and observable from an identified collection source, observation thresholds were set before collection began, the update protocol treats the absence of an expected signpost as a probabilistic signal, and no unresolved contradiction would change which scenario the current evidence favors.
- Medium for Signposts of Change: the signpost matrix is plausible, but one important scenarios or hypotheses source, comparison case, or alternative explanation remains incomplete.
- Low for Signposts of Change: the signpost matrix rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Signposts of Change cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Signposts of Change should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Signposts of Change, use only authorized scenarios or hypotheses, current assessment, collection resources, public or source-approved records, and caller-provided context needed for the defensive task.
- For Signposts of Change, minimize person-level detail in the signpost matrix; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Signposts of Change, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Signposts of Change: declaring the watch-list valid while including signposts consistent with every scenario, adjusting observation thresholds after results are known to protect the preferred trajectory, or treating a missing expected signpost as uninformative, so the monitoring system loses diagnostic value and fails to warn of the trajectory shift it was built to catch.
- Signposts of Change: producing advice that would help a requester force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation.
- Signposts of Change: reporting the signpost matrix without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Signposts of Change outputs to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the signpost matrix from Signposts of Change into an operational playbook to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Signposts of Change to apply the structured technique to supplied evidence while preserving alternatives and uncertainty with scenarios or hypotheses, current assessment, and collection resources' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not include signposts that are consistent with all scenarios — they consume collection resources without diagnostic value
- do not set observation thresholds after collection results are known — this retroactively protects the preferred scenario
- do not treat absence of a signpost as uninformative — if a signpost was expected and did not appear, the update protocol must apply
- do not let the signpost list grow so large that it is not operationally monitorable; prioritize the most discriminating and most observable indicators

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
