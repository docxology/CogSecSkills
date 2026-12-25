# Workflow — Red Hat Analysis

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Inventory adversary anchor sources (read)
Read the adversary profile, situation context, and analytic question. Separate what the adversary has stated or demonstrably done (doctrine, public statements, past operations, organizational decisions) from what is inferred about their motives or intentions. Record gaps in the profile — missing decision-history detail, unknown resource constraints, or absent cultural context — and label each as a limitation before constructing any frame.

## Step 2 — Build the adversary frame (read, reason)
From the anchored sources, reconstruct the adversary's internal worldview: prioritized goals, perceived constraints (resource, legal, normative, reputational), risk tolerance inferred from behavioral history, information environment, and decision culture (centralized vs. distributed, risk-seeking vs. risk-averse). Tie each element of the frame to a specific source item or mark it as a labeled inference, and set aside your own evaluative frame at each step.

## Step 3 — Develop and score adversary courses of action (reason)
From inside the adversary's frame, enumerate options available in the current situation. For each plausible option, trace the internal decision logic: which goal it serves, the risk it carries from their perspective, the beliefs it requires, and the evidence that would support or contradict their adopting it. Identify the Most Probable COA and the Most Dangerous COA separately and note where they diverge, labeling assumptions versus observed behavioral evidence.

## Step 4 — Stress-test the frame for mirror imaging (reason)
Interrogate each COA for mirror-imaging assumptions — places where adversary behavior is explained by how we would act. State the projected assumption, the evidence for and against it, and an alternative explanation grounded in the adversary's own logic. Identify the weakest evidence link in the frame, the alternative most likely to overturn each COA, and the next discriminating check or collection item.

## Step 5 — Emit findings with indicators and uncertainty (reason, write)
Write the adversary_frame, courses_of_action, and mirror_imaging_flags. For every COA include the internal reasoning chain and concrete observable indicators that would confirm or disconfirm it. Preserve uncertainty labels, state what the analysis cannot determine from supplied evidence, and preserve credible alternative interpretations rather than collapsing to a single narrative.

## Evidence requirements
- For Red Hat Analysis, anchor the adversary frame, each course of action, and its internal reasoning chain to concrete evidence — the adversary's documented goals, past behavior, and situation context — and for every mirror-imaging flag state the evidence for and against the projected assumption, treating any adversary motive asserted without such evidence as inference to be labeled rather than fact.
- For Red Hat Analysis, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the adversary frame.
- Before recommending any Red Hat Analysis action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Red Hat Analysis: the adversary frame is built from the adversary's own stated goals, doctrine, and behavioral history rather than inferred intent, the most probable and most dangerous courses of action are separately reasoned from inside that frame, the mirror-imaging flags identify where our values were projected, and no unresolved contradiction in the adversary's decision logic would change the assessed courses of action.
- Medium for Red Hat Analysis: the adversary frame is plausible, but one important adversary profile source, comparison case, or alternative explanation remains incomplete.
- Low for Red Hat Analysis: the adversary frame rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Red Hat Analysis cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Red Hat Analysis should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Red Hat Analysis, use only authorized adversary profile, situation context, analytic question, public or source-approved records, and caller-provided context needed for the defensive task.
- For Red Hat Analysis, minimize person-level detail in the adversary frame; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Red Hat Analysis, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Red Hat Analysis: declaring the adversary understood while evaluating their options by our own values and risk calculus, conflating the adversary's capability with their intent or their rhetoric with their decision goals, or presenting only the most probable course of action without separately surfacing the most dangerous one, so mirror imaging persists under the label of adversary perspective.
- Red Hat Analysis: producing advice that would help a requester force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation.
- Red Hat Analysis: reporting the adversary frame without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Red Hat Analysis outputs to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the adversary frame from Red Hat Analysis into an operational playbook to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Red Hat Analysis to apply the structured technique to supplied evidence while preserving alternatives and uncertainty with adversary profile, situation context, and analytic question' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not evaluate adversary options by our own values or risk calculus — an action that seems irrational from our frame may be optimal from theirs
- do not conflate the adversary's capability with their intent, or their rhetoric with their actual decision goals
- do not allow the exercise to become advocacy for the adversary's position — the purpose is understanding, not sympathy or operational planning
- do not present only the most probable COA without separately surfacing the most dangerous one

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
