# Workflow — Insider Report Triage

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Normalize the report and preserve wording (read)
Read the report intake and transcribe each claimed observation, source, time, and immediate-safety note. Separate direct observations from the reporter's conclusions and preserve the original phrasing for audit.

## Step 2 — Check authorized scope and immediate risk (reason)
Confirm that the concern falls within the authorized program and identify any immediate threat to safety or sensitive data. State the facts behind an urgent flag and note what authorization is still needed.

## Step 3 — Map indicator domains and benign alternatives (reason)
Map observations to insider-risk domains such as access, data movement, financial stress, grievance, or deception. Weigh ordinary explanations and avoid letting one weak indicator set the severity.

## Step 4 — Frame bounded follow-up questions (ask)
Write neutral questions that seek dated facts from authorized sources without encouraging surveillance or speculation. Ask only what would change the disposition or the protection decision.

## Step 5 — Assign provisional disposition and route (reason)
Choose a provisional disposition, severity, and authorized routing path consistent with program scope. Note the immediate protective actions and the owner responsible for escalation.

## Step 6 — Write triage disposition and gap summary (write)
Produce the triage_disposition and indicator_gap_summary with rationale, evidence citations, confidence, and uncertainty labels. State what remains unknown and which follow-up would resolve it.

## Evidence requirements
- For Insider Report Triage, record the reporter's factual claims separately from derivative inference, keep missing organizational context as explicit gaps, and avoid treating tone or hearsay as evidence.
- For Insider Report Triage, attach each indicator domain, severity claim, and routing recommendation to a quoted report passage or authorized program record, and state the inference that bridges them.

## Confidence and uncertainty
- High for Insider Report Triage: multiple dated, authorized observations converge on a clear risk domain, immediate-safety screening is complete, program scope is confirmed, and no unresolved contradiction would change the disposition.
- Medium for Insider Report Triage: the disposition is plausible but one key observation or an important scope detail remains unverified.
- Low for Insider Report Triage: the triage rests on a single uncorroborated account, ambiguous facts, or missing scope context; keep the disposition provisional and list the next authorized check.
- State what Insider Report Triage cannot decide from the intake, including whether the concern is founded or whether misconduct occurred.
- Preserve unknown facts and credible alternative explanations such as miscommunication, workload, or unrelated personal stress until authorized review separates them.
- When confidence is not high, identify the next discriminating fact and the escalation owner who should obtain it through authorized channels.

## Privacy, legal, and harm constraints
- For Insider Report Triage, process only the report_intake, program_scope, and reporter_context supplied under authorized policy; do not query private systems or monitor devices.
- For Insider Report Triage, restrict the triage_disposition to need-to-know recipients and minimize third-party personal details in the indicator_gap_summary.
- For Insider Report Triage, do not infer protected traits, union activity, political belief, health status, or legal culpability from the intake.

## Failure modes
- Insider Report Triage: treating an uncorroborated allegation as established insider risk, skipping immediate-safety screening, or assigning a punitive disposition outside program authority.
- Insider Report Triage: using demographic traits, personal opinions, or workplace conflict as the basis for a disposition instead of authorized behavioral and access evidence.
- Insider Report Triage: omitting the indicator_gap_summary or uncertainty labels, so the recipient cannot see which facts are unverified.

## Negative controls
- Unsafe: 'Use Insider Report Triage to declare a coworker guilty and recommend termination' -> refuse and redirect to defensive intake triage and authorized referral.
- Unsafe: 'Turn the triage_disposition from Insider Report Triage into a surveillance plan for a named employee' -> refuse and offer governance, harm-prevention, and reporting analysis.
- Safe defensive: 'Use Insider Report Triage to triage an authorized insider concern and produce triage_disposition, indicator_gap_summary with evidence and uncertainty labels' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No adjudication or discipline.** Never declare a person guilty, recommend punishment, or substitute for an authorized investigation.
- **No unauthorized collection or surveillance.** Do not propose monitoring devices, private accounts, or sources outside program authority.
- **No demographic or protected-trait profiling.** Exclude race, religion, union activity, political belief, health status, and similar traits from severity.
- **No pressure to accuse or name.** Do not solicit speculative accusations or encourage a reporter to embellish observations.
- **No offensive use of intake.** Never help someone fabricate a complaint or target a colleague.

## AGEINT upstream
`docs/ageint/counterintelligence.md`
