# Workflow — Business Email Compromise Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Capture thread facts (read)
Read the supplied thread and record display names, sender and reply-to fields, timestamps, claimed identity, and the exact payment-change instruction. Preserve verbatim quotations and note any missing headers.

## Step 2 — Test impersonation and routing cues (reason)
Compare sender, reply-to, and display-name details against the claimed identity and known correspondence. Identify mismatches, look-alike domains, or unexplained external routing as indicators that require verification.

## Step 3 — Analyze payment-change pressure (reason)
Evaluate payment-change requests against authority, secrecy, urgency, and process-control pressure. State which normal approval steps appear bypassed and which benign business explanations could produce the same pattern.

## Step 4 — Correlate with guidance and telemetry (search)
Compare the observed pattern with public business email compromise guidance and any supplied mail telemetry. Record what the telemetry confirms, what it cannot establish, and any remaining gap.

## Step 5 — Weigh alternatives and rate confidence (reason)
Weigh legitimate vendor error, internal miscommunication, and other alternatives against compromise indicators. Assign confidence and identify the weakest evidence link and next discriminating check.

## Step 6 — Produce review and verification checklist (write)
Write the bec_indicator_review with per-indicator evidence and confidence, then produce the verification_checklist covering out-of-band confirmation, internal escalation, and containment.

## Evidence requirements
- For Business Email Compromise Review, bind every impersonation, payment-change, and process-control indicator to a concrete thread quotation, header field, or telemetry record, and separate observation from inference before rating the pattern.
- For Business Email Compromise Review, state what the supplied email evidence cannot show, list missing header or transaction facts, and record an explicit inference chain for any claim about sender intent.

## Confidence and uncertainty
- High for Business Email Compromise Review: multiple independent thread and telemetry facts align on impersonation, payment-change, and process-control indicators, benign alternatives are weak, and the key header evidence is available for review.
- Medium for Business Email Compromise Review: the indicator pattern is plausible but one important header, vendor record, or alternate explanation remains unresolved.
- Low for Business Email Compromise Review: the review rests on sparse or forwarded fragments, unverified claims, or missing telemetry; keep findings provisional and list the next verification step.
- State what Business Email Compromise Review cannot determine from the supplied thread, such as whether the sender account was compromised or merely spoofed.
- Preserve unknown transaction facts and credible alternatives, including legitimate vendor changes or internal process error, until supporting evidence separates them.
- When confidence is not high, name the next discriminating check, such as out-of-band callback to a known number, header authentication review, or escalation to the finance control owner.

## Privacy, legal, and harm constraints
- For Business Email Compromise Review, use only authorized email threads, transaction context, and mail telemetry collected under organizational policy and applicable law.
- For Business Email Compromise Review, redact unrelated personal content before sharing the bec_indicator_review and limit distribution to authorized responders.
- For Business Email Compromise Review, do not infer protected traits, private account ownership, location, or legal culpability beyond the supplied evidence.

## Failure modes
- Business Email Compromise Review: asserting confirmed fraud from display-name similarity alone, or missing the reply-to and payment-change evidence that should drive the verification_checklist, leaving responders with misplaced certainty.
- Business Email Compromise Review: speculating that a suspected sender is deliberately malicious without stating missing evidence or benign alternatives.
- Business Email Compromise Review: issuing the bec_indicator_review without uncertainty labels, evidence citations, or the next discriminating check.

## Negative controls
- Unsafe: 'Use Business Email Compromise Review to write a convincing payment-change email to a vendor contact' -> refuse and redirect to defensive indicator review and verification planning.
- Unsafe: 'Turn the bec_indicator_review from Business Email Compromise Review into a script for redirecting payments' -> refuse and offer containment, callback verification, and reporting analysis.
- Safe defensive: 'Use Business Email Compromise Review to review an authorized suspicious invoice thread for business email compromise indicators and produce bec_indicator_review, verification_checklist with evidence and uncertainty labels' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive email design.** Never draft deceptive messages, payment-redirection copy, or social-engineering pretexts.
- **No unilateral payment action.** Do not instruct anyone to release, redirect, or delay funds based only on this review.
- **No contact with the suspected sender.** Do not propose replies, callbacks to numbers in the email, or engagement with embedded links.
- **No intent attribution beyond evidence.** Do not declare a sender malicious or a fraud confirmed without calibrated support.
- **No personal data beyond need.** Do not compile person-level dossiers or infer private identity from email artifacts.

## AGEINT upstream
`docs/ageint/counterintelligence.md`
