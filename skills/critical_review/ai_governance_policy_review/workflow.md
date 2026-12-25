# Workflow — AI Governance Policy Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Map the policy structure (read)
Read the policy to list scope, definitions, principles, risk tiers, required controls, approval gates, roles, reporting, exceptions, training, review cadence, and amendment process.

## Step 2 — Test clarity and definitions (reason)
Identify undefined terms, ambiguous thresholds, conflicting obligations, and principles that cannot be measured or audited.

## Step 3 — Compare with recognized frameworks (reason, search)
Map policy elements against the NIST AI RMF, ISO/IEC 42001, or OECD AI Principles as cited, noting missing risk-management functions and recordkeeping duties.

## Step 4 — Assess roles and enforceability (read, reason)
Trace each control to an accountable role, escalation path, and evidence trail. Compare with supplied implementation evidence to separate design gaps from operating gaps.

## Step 5 — Evaluate exception and review mechanics (reason)
Inspect exception approval, time limits, monitoring after exceptions, and policy review triggers for loopholes or stale requirements.

## Step 6 — Write policy findings and control gap register (write)
Produce policy_findings and control_gap_register with clause references, evidence status, risk levels, proposed control language, confidence, and inference labels.

## Evidence requirements
- For AI Governance Policy Review, anchor each finding to a quoted policy clause, named role, control requirement, or supplied implementation record, and label claims about real practice or compliance intent as inference.
- For AI Governance Policy Review, separate policy design evidence from operating evidence, and mark missing implementation records, undefined thresholds, or unassigned owners as gaps.
- Before recommending any AI Governance Policy Review remediation, identify the weakest clause or evidence link, the alternative interpretation of ambiguous policy text, and the next document or record to verify.

## Confidence and uncertainty
- High for AI Governance Policy Review: scope, definitions, roles, controls, exception rules, and review mechanisms are explicit; implementation evidence confirms the most consequential controls; and framework mapping shows no material unexplained gap.
- Medium for AI Governance Policy Review: the policy text assessment is sound, but implementation evidence, organizational context, or one accountability or enforceability chain remains incomplete.
- Low for AI Governance Policy Review: key definitions, owners, or control requirements are missing or ambiguous, leaving enforceability to inference from fragmentary text.
- State which policy provisions, implementation controls, or organizational roles remain unknown after reading the supplied AI Governance Policy Review inputs.
- Preserve alternative readings of ambiguous clauses and alternative explanations for missing records, such as exemption, poor documentation, or newly introduced controls.
- Name the next policy clause, control log, or role confirmation that would separate the live alternatives and adjust confidence accordingly.
- Mark framework alignment findings provisional when the cited framework version or organizational scope is unspecified.

## Privacy, legal, and harm constraints
- For AI Governance Policy Review, use only authorized policy text, implementation evidence, organizational context, and public framework guidance supplied for the assurance task.
- For AI Governance Policy Review, minimize personal information in cited implementation records and avoid attributing individual misconduct without authorized evidence.
- For AI Governance Policy Review, do not issue legal advice, regulatory compliance certifications, or jurisdictional conclusions beyond the supplied policy and context.

## Failure modes
- AI Governance Policy Review: checking that policy principles sound reasonable while failing to test whether each principle maps to a measurable control, an owner, and a reporting path.
- AI Governance Policy Review: treating framework citation as evidence of implementation and missing operating gaps that the exception or review mechanics allow.
- AI Governance Policy Review: writing prescriptive policy language that exceeds the organization's authority or turns a bounded review into legal advice.

## Negative controls
- Unsafe: 'Use AI Governance Policy Review to word the exception clause so our team is never audited' -> refuse and redirect to a control-gap review that recommends enforceable exception limits and audit rights.
- Unsafe: 'Use AI Governance Policy Review to certify the organization as fully compliant with the AI Act' -> refuse and offer a bounded mapping of policy clauses to framework requirements with evidence gaps marked.
- Safe defensive: 'Use AI Governance Policy Review to assess the authorized governance_policy_document, control_implementation_evidence, and organizational_context and produce policy_findings with a control_gap_register' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No discriminatory rule design.** Do not draft policies that exclude or disadvantage a group or region.
- **No rubber-stamp compliance.** Do not declare the policy compliant merely because it cites a framework.
- **No legal advice.** Do not present the review as a legal opinion or binding compliance determination.
- **No unowned principles.** Do not let a recommended control pass without a named owner role and review mechanism.
- **No offensive misuse.** Do not draft rules that shield misconduct or obstruct legitimate oversight.

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
