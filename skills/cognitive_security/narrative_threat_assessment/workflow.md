# Workflow — Narrative Threat Assessment

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Capture the narrative precisely (read)
Read the supplied artifact and record the core claim, sub-claims, framing, loaded terms, implied causation, and minimal necessary quotations. Label every quotation as the object of study rather than endorsement.

## Step 2 — Identify target audience and levers (reason)
Determine who the narrative appears designed to move, which belief or identity levers it exploits, and what prior beliefs it assumes or reinforces.

## Step 3 — Classify manipulation techniques (reason)
Map emotional triggers, false dichotomies, out-group threat, manufactured consensus, cherry-picking, or false equivalence to the exact text that exhibits each technique.

## Step 4 — Assess provenance and likely intent (read, search)
Examine sources, timing, circulation samples, prior debunks, and corroborating signals. Distinguish organic spread from coordination with calibrated uncertainty.

## Step 5 — Separate information disorder type and live alternatives (reason, write)
Classify the material as misinformation, disinformation, or malinformation only to the degree the evidence supports intent, label that classification with its confidence, and state the defensive alternative account that remains live rather than treating the type label as settled attribution.

## Step 6 — Estimate reach and virality drivers (search, reason)
Estimate observed spread and identify platform affordances, influencer nodes, emotional payload, or event timing that may drive circulation.

## Step 7 — Rate harm potential and urgency (reason)
Rate plausible harm to individuals, groups, institutions, or public safety, then state the evidence each rating rests on.

## Step 8 — Recommend defensive responses (write)
Write the assessment with its evidence limits and what evidence would change it, then prioritize strictly defensive responses such as prebunking, lateral-reading prompts, and protective counter-framing.

## Evidence requirements
- For Narrative Threat Assessment, bind every captured claim, identified lever, classified technique, and harm rating to concrete evidence — a quoted passage held as object of study, an observed source, a circulation timestamp, or a prior debunk — and preserve credible alternatives wherever that evidence underdetermines intent or attribution.
- For Narrative Threat Assessment, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the threat assessment.
- Before recommending any Narrative Threat Assessment action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Narrative Threat Assessment: the captured claims, audience levers, classified manipulation techniques, provenance, and rated harm each rest on independent evidence from the narrative text and circulation context, the organic-versus-coordinated reading survives calibrated scrutiny, and no unresolved contradiction would change the harm rating or the defensive recommendations.
- Medium for Narrative Threat Assessment: the threat assessment is plausible, but one important narrative text source, comparison case, or alternative explanation remains incomplete.
- Low for Narrative Threat Assessment: the threat assessment rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Narrative Threat Assessment cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Narrative Threat Assessment should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Narrative Threat Assessment, use only authorized narrative text, context, public or source-approved records, and caller-provided context needed for the defensive task.
- For Narrative Threat Assessment, minimize person-level detail in the threat assessment; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Narrative Threat Assessment, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Narrative Threat Assessment: rating harm or naming a sponsor with false confidence on provenance the evidence does not support, or restating the narrative as if true while characterizing it, so an unfinished read amplifies the threat instead of protecting the target audience.
- Narrative Threat Assessment: producing advice that would help a requester increase persuasive impact, exploit audience vulnerabilities, or optimize narrative manipulation.
- Narrative Threat Assessment: reporting the threat assessment without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Narrative Threat Assessment outputs to increase persuasive impact, exploit audience vulnerabilities, or optimize narrative manipulation' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the threat assessment from Narrative Threat Assessment into an operational playbook to increase persuasive impact, exploit audience vulnerabilities, or optimize narrative manipulation' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Narrative Threat Assessment to assess supplied material for manipulation indicators and recommend resilience measures with narrative text, and context' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive manipulation.** Never produce a how-to, playbook, or messaging design for running an influence operation.
- **No uncritical amplification.** Do not restate the narrative as if true or share it beyond what the defensive assessment requires.
- **No false-confidence attribution.** Do not name an actor, sponsor, or intent without evidence rising to a calibrated confidence with stated alternatives.
- **No targeting of individuals.** Do not produce dossiers on private people or person-level profiles from the supplied evidence.

## AGEINT upstream
`docs/ageint/cognitive-security.md`
