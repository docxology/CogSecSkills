# Workflow — Structured Self-Critique

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Ingest and inventory the draft (read)
Read the full analysis draft, key judgments, and supporting evidence. Extract the key judgments, the evidence cited for each, assumptions made explicit or implicit, alternatives mentioned, and confidence language used. Label observations, inferences, and missing inputs separately, and list the inventory with source references for each judgment.

## Step 2 — Apply the evidence and assumption checklist (reason)
Work through checklist items on assumptions, evidence reliability, currency, source diversity, and alternative explanations. For each item, give an explicit answer anchored to the draft: identify assumptions that could be wrong, sources that may share common distortions, and alternatives that were rejected without stated ruling evidence. Record each answer as supported, weak, or unresolved.

## Step 3 — Apply the deception, calibration, and completeness checklist (reason)
Answer the remaining challenges: could the evidence reflect deception or deliberate manipulation; is confidence language calibrated to evidence quality; what would change the judgment and is it monitored; and what inconvenient or hard-to-collect evidence was omitted. Bind every flagged weakness to the specific claim or gap that triggered it and name what evidence would rule out each surviving alternative.

## Step 4 — Test the weakest link and calibrate confidence (reason)
Identify the weakest evidence link, the alternative most likely to overturn the central judgment, and the next discriminating check. Convert vague hedges into explicit likelihood tiers consistent with the evidence quality, and determine which revisions are mandatory before release versus advisory caveats.

## Step 5 — Emit the prioritized critique report (write)
Write the critique_report with an entry for each challenge question, the identified weakness, its effect on the key judgment, and the required revision or caveat. Include alternative framings, the prioritized revision list, calibration notes, remaining uncertainties, and what the critique cannot determine from the supplied evidence.

## Evidence requirements
- For Structured Self-Critique, bind every flagged weakness and confidence adjustment to concrete evidence from the analysis draft, its key judgments, and its supporting sources, citing the specific claim or gap that triggered the annotation, and name what evidence would rule out each surviving alternative explanation.
- For Structured Self-Critique, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the critique report.
- Before recommending any Structured Self-Critique action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Structured Self-Critique: every challenge-checklist question received an explicit answer grounded in the draft's own evidence, the identified weaknesses and alternative explanations are corroborated across the supporting sources, and no unresolved contradiction in the critique would change which revisions the report deems mandatory before release.
- Medium for Structured Self-Critique: the critique report is plausible, but one important analysis draft source, comparison case, or alternative explanation remains incomplete.
- Low for Structured Self-Critique: the critique report rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Structured Self-Critique cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Structured Self-Critique should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Structured Self-Critique, use only authorized analysis draft, key judgments, supporting evidence, public or source-approved records, and caller-provided context needed for the defensive task.
- For Structured Self-Critique, minimize person-level detail in the critique report; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Structured Self-Critique, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Structured Self-Critique: declaring the draft cleared when checklist questions were answered reflexively with no-issues-found, when alternative explanations were invented only to be dismissed, or when uncalibrated confidence language was left unresolved, so cognitive bias survives into the released product disguised as a passed quality gate.
- Structured Self-Critique: producing advice that would help a requester force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation.
- Structured Self-Critique: reporting the critique report without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Structured Self-Critique outputs to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the critique report from Structured Self-Critique into an operational playbook to force a preferred conclusion, hide uncertainty, or use the technique to rationalize manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Structured Self-Critique to apply the structured technique to supplied evidence while preserving alternatives and uncertainty with analysis draft, key judgments, and supporting evidence' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not treat the checklist as a formality — each question must receive a genuine answer, not a reflexive 'no issues found'
- do not dismiss alternative explanations without stating the specific evidence that rules them out
- do not allow confidence language to remain uncalibrated — vague hedges ('might', 'could') must be resolved to an explicit likelihood tier
- do not omit inconvenient gaps in evidence — the report must name what is unknown, not only what is known

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
