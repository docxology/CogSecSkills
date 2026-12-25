# Workflow — What-If Analysis

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Posit the scenario and map the baseline (read)
Read the scenario posit, current context, and time horizon. Restate the posit in the past tense as an accomplished fact so the backward-reasoning frame is active. Record the baseline assumptions it contradicts, separate observations from inferences, note missing inputs and evidence gaps, and suspend plausibility judgment during the generative phase.

## Step 2 — Enumerate preconditions (reason)
Working from the assumed-true scenario, identify what conditions would have had to pre-exist for it to occur — political, technical, organizational, informational, and resource conditions. Bind each precondition to concrete evidence from the context or label it as an assumption, and surface hidden assumption load in the current baseline.

## Step 3 — Map causal pathways from baseline to event (reason)
Construct plausible causal pathways from the current baseline to the posited event. For each pathway, cite which existing evidence is consistent or contradictory, assess relative plausibility, and record which pathway has the weakest evidence link and which alternative pathway is most likely to overturn the analysis.

## Step 4 — Forward-map implications and decision effects (reason)
From the posited event, reason forward to immediate, second-order, and third-order implications: what happens next, which actors and systems are affected, and what decisions are forced. Distinguish direct effects from speculative cascades and note where prevailing mindset could still be filtering out disconfirming signals.

## Step 5 — Derive indicators and revise probability (reason, write)
Derive observable indicators that would show the scenario is developing or has occurred, prioritized for collection and tied to specific pathways. Reassess probability against the preconditions and pathways, justifying why the scenario deserves more or less weight than before on the surfaced evidence. Write the what_if_report covering posit, preconditions, pathways, implications, indicators, revised probability, and collection implications, with uncertainty labels and the next discriminating check.

## Evidence requirements
- For What-If Analysis, bind every precondition, causal pathway, and indicator to concrete evidence from the scenario posit, current context, and time horizon, citing which existing evidence is consistent with each pathway, and justify the revised probability with the evidence the backward-reasoning surfaced rather than prevailing mindset.
- For What-If Analysis, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the what if report.
- Before recommending any What-If Analysis action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for What-If Analysis: the enumerated preconditions and causal pathways are each consistent with current evidence, the observable indicators derived from them are independently checkable, and the revised probability estimate rests on reasoning robust enough that no unresolved contradiction in the baseline would change whether the posited scenario deserves more weight.
- Medium for What-If Analysis: the what if report is plausible, but one important scenario posit source, comparison case, or alternative explanation remains incomplete.
- Low for What-If Analysis: the what if report rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what What-If Analysis cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence What-If Analysis should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For What-If Analysis, use only authorized scenario posit, current context, time horizon, public or source-approved records, and caller-provided context needed for the defensive task.
- For What-If Analysis, minimize person-level detail in the what if report; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For What-If Analysis, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- What-If Analysis: declaring the report complete when the posit was softened to a mere possibility instead of stated as fact, when the precondition step was skipped to jump straight to implications, or when no observable indicators were produced, so the exercise yields no actionable warning guidance for collection or monitoring.
- What-If Analysis: producing advice that would help a requester force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation.
- What-If Analysis: reporting the what if report without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use What-If Analysis outputs to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the what if report from What-If Analysis into an operational playbook to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use What-If Analysis to apply the structured technique to supplied evidence while preserving alternatives and uncertainty with scenario posit, current context, and time horizon' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not soften the posit to 'what if this might happen' — the scenario must be stated as fact to activate the backward-reasoning discipline
- do not skip the precondition step and jump directly to implications — the preconditions are the primary product for surfacing hidden assumptions
- do not allow the analyst to immediately explain why the scenario is implausible before completing the exercise — disbelief suspension is required through the generative phase
- do not omit observable indicators — a what-if report without warning indicators produces no actionable guidance for collection or monitoring

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
