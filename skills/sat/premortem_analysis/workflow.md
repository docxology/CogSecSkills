# Workflow — Premortem Analysis

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Frame the failure as fact (read)
Read the plan or assessment. State it clearly. Then declare: 'It is now N months later and this has failed badly.' Treat this as established fact for the remainder of the exercise. Do not hedge.

## Step 2 — Generate failure causes (reason)
From the assumed-failure standpoint, brainstorm every plausible reason the failure occurred. Include assumption breaks, external shocks, execution failures, adversary adaptation, and cognitive biases that distorted the original assessment. Quantity matters at this stage — do not filter.

## Step 3 — Score, rank, and mitigate (reason, write)
Score each cause on plausibility and impact (1–5 each; multiply for a priority score). Rank the list. For the top causes, write a leading indicator — an observable signal that would appear early if this cause were active — and a mitigation or contingency. Discard causes that score below threshold.

## Step 4 — Document and integrate (write)
Produce the final failure-modes document. Flag any causes that require a plan revision versus a monitoring posture. Note which assumptions, if broken, would most change the assessment. Archive as a dissent record.

## Step 5 — Build the leading-indicator register (reason, write)
For each retained failure cause, define an early observable signal, the threshold that triggers action, an owner, and a review cadence. Separate plan revisions from monitoring posture so the record can be acted on later.

## Evidence requirements
- For Premortem Analysis, bind each failure cause, plausibility-by-impact score, and proposed mitigation to concrete evidence from the plan or assessment under review and to the assumption it would break, and pair every retained cause with an observable leading indicator, treating any cause that lacks a detectable signal as un-actionable rather than confirmed.
- For Premortem Analysis, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the failure modes.
- Before recommending any Premortem Analysis action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Premortem Analysis: each top-ranked failure cause carries a plausibility-by-impact score grounded in the plan's actual dependencies, every retained cause has a defined leading indicator and mitigation, the most dangerous assumption breaks are separately surfaced, and no unresolved contradiction in the failure logic would change which causes warrant a plan revision.
- Medium for Premortem Analysis: the failure modes is plausible, but one important plan or assessment source, comparison case, or alternative explanation remains incomplete.
- Low for Premortem Analysis: the failure modes rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Premortem Analysis cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Premortem Analysis should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Premortem Analysis, use only authorized plan or assessment, time horizon, public or source-approved records, and caller-provided context needed for the defensive task.
- For Premortem Analysis, minimize person-level detail in the failure modes; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Premortem Analysis, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Premortem Analysis: declaring the plan stress-tested while softening the assumed-failure frame into a tentative "it might fail," ranking causes by the seniority of whoever raised them, or accepting failure modes with no leading indicator, so the exercise produces comfortable consensus instead of the actionable, monitorable dissent record it is designed to generate.
- Premortem Analysis: producing advice that would help a requester force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation.
- Premortem Analysis: reporting the failure modes without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Premortem Analysis outputs to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the failure modes from Premortem Analysis into an operational playbook to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Premortem Analysis to apply the structured technique to supplied evidence while preserving alternatives and uncertainty with plan or assessment, and time horizon' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not soften 'it has failed badly' into 'it might fail' or 'if it were to fail' — the subjunctive frame suppresses the dissent the technique is designed to surface
- do not rank causes by the seniority or popularity of whoever raised them
- do not accept a failure cause without an associated leading indicator — an unmonitorable cause is not actionable

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
