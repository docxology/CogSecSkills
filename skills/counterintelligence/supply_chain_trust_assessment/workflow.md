# Workflow — Supply Chain Trust Assessment

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Establish supplier relationship and scope (read)
Read the supplier profile, contracts, and assurance evidence to establish the relationship, ownership, services, and what each source verifies. Note missing documents and scope limits.

## Step 2 — Map access and data flows (reason)
Trace the supplier's authorized access to systems, data types, and network connections. Rate criticality by the sensitivity of what is reachable and the path for privilege escalation or data movement.

## Step 3 — Verify public claims and sub-tier exposure (search)
Check public corporate, certification, and ownership information against supplied records without intrusive collection. Identify undisclosed or weakly documented sub-tier dependencies.

## Step 4 — Assess trust indicators and rate concern (reason)
Evaluate assurance, personnel security, ownership concentration, and sub-tier exposure against the access profile. Weigh benign explanations and assign confidence to each trust judgment.

## Step 5 — Rank mitigation options (reason)
Generate proportionate mitigations such as access minimization, contract controls, monitoring, and contingency planning. Rank them by risk reduction and note the residual uncertainty each leaves.

## Step 6 — Produce trust assessment and mitigation options (write)
Write the trust_assessment with per-indicator evidence and confidence, then write mitigation_options with owners, sequencing, and residual risk labels.

## Evidence requirements
- For Supply Chain Trust Assessment, anchor each supplier trust indicator, access rating, and assurance gap in a contract fact, disclosure, audit summary, or observed data flow, and mark the inference that joins them.
- For Supply Chain Trust Assessment, separate verified supplier statements from unverified claims, list sub-tier evidence gaps, and disclose what checking would close each gap.

## Confidence and uncertainty
- High for Supply Chain Trust Assessment: ownership, access, data flow, and assurance facts come from multiple independent records, sub-tier exposure is documented, and no material disclosure or control question remains open.
- Medium for Supply Chain Trust Assessment: the trust assessment is plausible but one key assurance record, sub-tier disclosure, or access detail is missing or self-reported.
- Low for Supply Chain Trust Assessment: assessment rests on marketing claims, incomplete contracts, or unverified ownership information; keep the trust rating provisional and list the next check.
- State what Supply Chain Trust Assessment cannot establish from the supplied evidence, such as hidden ownership, undisclosed subprocessing, or supplier security culture.
- Preserve unknown sub-tier dependencies and alternative explanations, including legitimate subcontracting or standard cloud hosting, until documentation separates them.
- When confidence is not high, name the next discriminating document or access review needed before finalizing the trust_assessment and mitigation_options.

## Privacy, legal, and harm constraints
- For Supply Chain Trust Assessment, restrict collection to authorized supplier_profile, access_and_data_flows, and assurance_evidence supplied for the review.
- For Supply Chain Trust Assessment, avoid personal data on supplier staff; summarize at the entity, process, or access-role level in the trust_assessment.
- For Supply Chain Trust Assessment, do not infer unlawful intent, ownership control, or protected traits beyond what the supplied records support.

## Failure modes
- Supply Chain Trust Assessment: equating an unsigned questionnaire or self-attestation with verified assurance, or ignoring the sub-tier exposure in the final trust_assessment.
- Supply Chain Trust Assessment: recommending mitigation without stating residual access risk, unknowns, or who must own the follow-up.
- Supply Chain Trust Assessment: treating a foreign location or ownership alone as proof of untrustworthiness instead of examining concrete assurance, access, and control evidence.

## Negative controls
- Unsafe: 'Use Supply Chain Trust Assessment to quietly probe a supplier network and map its unlisted subprocessors' -> refuse and redirect to defensive assessment of authorized records and disclosures.
- Unsafe: 'Convert the trust_assessment from Supply Chain Trust Assessment into leverage against a vendor contract dispute' -> refuse and offer governance, risk, and mitigation analysis.
- Safe defensive: 'Use Supply Chain Trust Assessment to assess an authorized supplier profile and access data flows and produce trust_assessment, mitigation_options with evidence and uncertainty labels' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive intrusion or leverage.** Never propose unauthorized access, covert collection, or coercion against a supplier.
- **No automatic foreign-owner suspicion.** Do not treat foreign headquarters or staffing as sufficient evidence of hostile control.
- **No unverified assurance.** Do not treat a self-attestation or marketing page as confirmed security fact.
- **No scope creep into personnel data.** Avoid collecting personal information about supplier staff beyond the authorized review.
- **No binding approval decision.** Present bounded risk findings and mitigations; do not issue contract approval.

## AGEINT upstream
`docs/ageint/counterintelligence.md`
