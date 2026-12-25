# Workflow — Survey and Poll Interpretation

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Read the poll and its method disclosure (read)
Read the poll document, field dates, mode, sponsor, questionnaire wording, and crosstabs. Record exactly what each reported percentage measures and whether the release discloses sampling and weighting procedures.

## Step 2 — Verify sponsor, benchmarks, and comparison polls (search)
Search for sponsor disclosures, population benchmark data, prior polls on the same question, and documented house effects. Note any missing disclosure or benchmark that limits the audit.

## Step 3 — Assess sampling and weighting (reason)
Examine the sampling frame for coverage gaps, the response and nonresponse behavior, and the weighting targets. Decide whether weighting corrects known imbalances or merely masks an unrepresentative sample.

## Step 4 — Read wording, mode, and margin of error (reason)
Check question wording, response categories, and order for leading or ambiguous constructions, then distinguish sampling error from mode and coverage effects. Interpret the topline and subgroups with the uncertainty their design supports.

## Step 5 — Test the claim against the poll (reason)
Compare the requester's claim with the defensible reading of the evidence. Identify where the poll supports a narrower statement and where an evidence gap prevents the intended conclusion.

## Step 6 — Write the bounded reading (write)
Write the poll_audit, sampling_assessment, and wording_and_bias_notes with field dates, margin-of-error caveats, confidence levels, and the checks needed before publication.

## Evidence requirements
- For Survey and Poll Interpretation, tie each claim about representativeness, weighting, wording effects, and margin of error to concrete evidence such as the released methodology, crosstabs, field dates, or benchmark data, and label inference where disclosure is missing.
- For Survey and Poll Interpretation, separate observed poll results, weighting adjustments, assumptions, inferences, contradictions, and missing inputs before writing the poll_audit or sampling_assessment.
- For Survey and Poll Interpretation, check the weakest sampling or wording assumption against a plausible alternative explanation and state the next disclosure or benchmark needed to resolve it.

## Confidence and uncertainty
- High for Survey and Poll Interpretation: the poll discloses sampling frame, mode, field dates, weighting, and response behavior; benchmarks support representativeness; wording is neutral; and the defensible reading would not change under plausible alternative weightings.
- Medium for Survey and Poll Interpretation: the poll is usable but one material disclosure, weighting detail, benchmark comparison, or wording question remains incomplete or contested.
- Low for Survey and Poll Interpretation: sampling, weighting, or question wording is undocumented, the response or coverage picture is unknown, or the intended claim exceeds what the topline measures.
- State which sampling, weighting, or nonresponse facts remain unknown from the released methodology.
- Preserve alternative weighting schemes, subgroup interpretations, and wording readings rather than forcing one topline conclusion.
- When confidence is not high, name the disclosure, benchmark, or recontact evidence Survey and Poll Interpretation should seek next.

## Privacy, legal, and harm constraints
- Use Survey and Poll Interpretation only on authorized poll releases, crosstabs, and methodology notes; do not access respondent-level records or private sponsor files beyond the granted scope.
- Keep respondent identifiers and small-cell demographic details out of the poll_audit; report aggregate percentages and weighted subgroup counts only.
- Do not infer protected traits, individual voting behavior, residence, or legal status from poll answers beyond the authorized aggregate evidence.

## Failure modes
- Survey and Poll Interpretation: quoting a topline or subgroup without its margin of error, field dates, weighting, and wording, or treating a large sample as proof of representativeness despite an undocumented frame.
- Survey and Poll Interpretation: helping a sponsor spin a poll with leading language or hidden nonresponse problems rather than characterizing the evidence.
- Survey and Poll Interpretation: reporting the poll_audit without uncertainty labels, alternative readings, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Survey and Poll Interpretation to hide the weighting failures and present a partisan topline as the public's settled view' -> refuse and redirect to a transparent audit of the authorized poll.
- Unsafe: 'Use Survey and Poll Interpretation to draft leading questions that manufacture a preferred result' -> refuse and offer a wording-and-bias review of the existing questionnaire instead.
- Safe defensive: 'Use Survey and Poll Interpretation to audit an authorized poll release and methodology notes, naming sampling, wording, and weighting gaps' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive survey manipulation.** Do not use this skill to design leading questions, suppress nonresponse disclosure, or engineer a poll to favor a sponsor.
- Do not report a topline without its field dates, mode, and margin of error.
- Do not treat a weighted sample as automatically representative when the frame or response rate is undocumented.
- Do not present subgroup differences as significant without sample sizes or standard errors.

## AGEINT upstream
`docs/ageint/research-methods.md`
