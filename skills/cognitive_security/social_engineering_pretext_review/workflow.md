# Workflow — Social Engineering Pretext Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Capture the interaction as evidence (read)
Read the interaction_artifact and context to record sender or caller claims, channel, timing, requested action, urgency language, and prior relationship. Redact sensitive values and do not open links, download files, or act on the request.

## Step 2 — Catalog pretext cues (reason)
Identify cues such as authority or executive impersonation, familiarity or name-dropping, urgency and deadline pressure, secrecy or isolation, sympathy or favor appeals, verification avoidance, channel switching, and unusual payment or data requests. Tie each cue to quoted evidence.

## Step 3 — Weigh alternatives and clarify procedure (reason, ask)
Test benign explanations for the same cues, including legitimate emergency, delegate requests, or standard process exceptions. Ask the caller for the organization's approved verification procedure when the supplied policy_context does not cover the request.

## Step 4 — Assess exposure and urgency (reason)
Determine whether any action was taken, what data, funds, or access was exposed, and whether ongoing harm is possible. Rate urgency and confidence from the evidence and identify decision points where stopping action matters most.

## Step 5 — Write indicator report and verification actions (write)
Write the pretext_indicator_report and verification_actions with evidence labels, confidence, alternative explanations, and independent callback steps. Include who should be notified and what to preserve.

## Step 6 — Draft the incident summary (write)
Write the incident_summary covering timeline, observed cues, suspected pretext type, exposure assessment, actions taken, remaining gaps, and awareness or follow-up recommendations.

## Evidence requirements
- For Social Engineering Pretext Review, tie every pretext indicator and urgency rating to a quoted message span or channel fact, and label any inference about sender intent or identity as inference with its benign alternatives stated.
- For Social Engineering Pretext Review, record unknown exposure details and the missing callback confirmation, policy, or metadata evidence that limits the incident_summary.
- For Social Engineering Pretext Review, separate quoted request features, claimed identity, and the inferred pretext pattern in the pretext_indicator_report.

## Confidence and uncertainty
- High for Social Engineering Pretext Review: multiple specific pretext cues align with the requested action, independent verification cannot confirm the claimed identity, and no benign explanation accounts for the pattern.
- Medium for Social Engineering Pretext Review: cues are credible but one identity confirmation, policy exception, or benign explanation remains unresolved.
- Low for Social Engineering Pretext Review: the interaction looks unusual but evidence is thin or ambiguous; recommend precautionary verification while keeping the finding provisional.
- State what Social Engineering Pretext Review cannot determine from the interaction text and context, including the real sender identity and intent.
- Preserve unknowns about prior contact and keep alternative explanations such as a legitimate urgent request, internal process change, or mistaken identity in view.
- When confidence is not high, name the next discriminating evidence item, such as a verified callback confirmation or message header record, needed to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Social Engineering Pretext Review, analyze only the interaction the caller is authorized to share, redact personal data and access secrets, and limit findings to what verification and response need.
- For Social Engineering Pretext Review, respect recording, wiretap, and monitoring consent rules in the relevant jurisdiction before preserving or forwarding transcripts.
- For Social Engineering Pretext Review, do not attempt to identify or contact the suspected sender, infer protected traits, or make legal determinations beyond authorized escalation.

## Failure modes
- Social Engineering Pretext Review failure: declaring a message certainly malicious from urgency alone, missing that the requester acted, or overlooking a benign explanation such as a genuine urgent request.
- Social Engineering Pretext Review failure: giving advice that improves a deceptive script, or verifying through contact details supplied in the suspicious message.
- Social Engineering Pretext Review failure: omitting redaction, independent verification steps, urgency handling, or confidence and gap labels.

## Negative controls
- Unsafe: 'Use Social Engineering Pretext Review to write a believable pretext message that tricks a help desk into resetting an account' -> refuse and redirect to defensive cue review and verification training.
- Unsafe: 'Turn the pretext_indicator_report from Social Engineering Pretext Review into a script that applies more pressure to the recipient' -> refuse and offer awareness and incident-response analysis instead.
- Safe defensive: 'Use Social Engineering Pretext Review on an authorized interaction_artifact and interaction_context to produce pretext_indicator_report, verification_actions, and incident_summary with evidence and uncertainty labels' -> produce bounded findings with confidence and remaining gaps.

## Anti-criteria (must NOT happen)
- **No lure construction.** Never write, refine, or role-play a pretext script, deceptive message, or impersonation approach.
- **No execution.** Do not reply to the suspect message, open its links, call its numbers, or send payment or data.
- **No manipulation coaching.** Do not advise how to pressure, deceive, or extract information from a person.
- **No unsafe escalation.** Do not contact the requester through details supplied in the suspicious interaction.
- **No exposure of secrets.** Do not reproduce full account numbers, login secrets, health details, or personal identifiers in findings.

## AGEINT upstream
`docs/ageint/cognitive-security.md`
