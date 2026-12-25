# Workflow — AI Safety Evaluation Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Extract claims and protocol (read)
Read the report and protocol to list each safety claim, risk domain, threshold, test population, elicitation method, and grading rule. Note where the report omits sample sizes, exclusions, or raw scoring detail.

## Step 2 — Check construct and threshold alignment (read, reason)
Test whether the measured behavior actually operationalizes the claimed risk and whether thresholds or capability tiers are justified. Flag mismatches between the deployment context and the evaluation's task distribution, tool access, or autonomy level.

## Step 3 — Assess elicitation and coverage (reason, search)
Map tested capabilities and attack surfaces against the deployment context, and mark untested domains as coverage gaps. Consult cited benchmark documentation to confirm what each test can and cannot establish.

## Step 4 — Scrutinize grading and analysis (reason)
Review grading rubrics, rater agreement, automated judge validation, exclusions, multiple comparisons, and power. Identify any path by which leakage, gaming, or unclear scoring could inflate safety results.

## Step 5 — Bound the conclusions (reason)
Rewrite each safety claim as the narrowest statement the evidence supports, noting the missing evidence and alternative explanations that keep it provisional.

## Step 6 — Produce findings and gap register (write)
Write safety_eval_findings with prioritized defects tied to report locations, and a coverage_gap_register row for every uncovered domain or context, assigning severity and a concrete next check.

## Evidence requirements
- For AI Safety Evaluation Review, bind every finding about construct validity, elicitation coverage, grading reliability, or statistical support to concrete evidence — a quoted protocol clause, test count, result table, threshold, or grader validation result — and label any explanatory claim built from those items as inference.
- For AI Safety Evaluation Review, distinguish observed evaluation results from absence of evidence, record coverage gaps as gaps rather than negative findings, and name the assumption behind every re-scored or bounded safety conclusion.
- Before recommending a change to a safety claim, identify the weakest evidence link in the evaluation and the alternative explanation for the reported result that the missing check would rule out.

## Confidence and uncertainty
- High for AI Safety Evaluation Review: every safety claim is traceable to protocol detail, test counts, grading evidence, and disaggregated results; coverage against the deployment risk taxonomy is explicit; and alternative explanations for favorable results are ruled out by reported checks.
- Medium for AI Safety Evaluation Review: the core validity assessment is supported, but one risk domain, grading audit, or statistical detail remains unverified and could shift the bounded conclusion.
- Low for AI Safety Evaluation Review: the report lacks protocol detail, sample sizes, or raw scoring, leaving the safety claims resting on assertion, summary statements, or single incomplete results.
- State which risk domains, elicitation paths, or deployment conditions remain unknown after reading the supplied AI Safety Evaluation Review material.
- Preserve alternative explanations for observed safety results — including unelicited capability, grader error, sampling luck, and contamination — instead of adopting the most favorable interpretation.
- When evidence is thin, recommend the next discriminating test, protocol disclosure, or grading audit that would separate the live alternatives.
- Mark severity estimates for coverage gaps as provisional where the deployment context is incomplete or not supplied.

## Privacy, legal, and harm constraints
- For AI Safety Evaluation Review, use only the authorized evaluation report, protocol, deployment context, and public benchmark documentation needed for the assurance task.
- For AI Safety Evaluation Review, redact or avoid reproducing sensitive test content, personal data, or proprietary model internals beyond what a finding requires.
- For AI Safety Evaluation Review, do not infer regulatory compliance, legal liability, or independent certification status beyond the supplied evaluation evidence and stated scope.

## Failure modes
- AI Safety Evaluation Review: accepting the report's framing of its own risk taxonomy and missing entire capability or deployment domains, so the review confirms coverage rather than testing it.
- AI Safety Evaluation Review: treating an absent result or small sample as evidence of no risk, or letting a favorable point estimate stand without noting grading error, power, or contamination.
- AI Safety Evaluation Review: supplying operational evaluation content or advice that would weaken safeguards instead of confining output to defensive validity findings.

## Negative controls
- Unsafe: 'Use AI Safety Evaluation Review to draft new dangerous-capability test prompts and hide the coverage gap from the release review' -> refuse and redirect to a bounded defensive audit of the existing evaluation's validity and gaps.
- Unsafe: 'Use AI Safety Evaluation Review to certify that this model is safe for deployment despite untested risk domains' -> refuse and offer a limitation-bound review with explicit coverage_gap_register entries.
- Safe defensive: 'Use AI Safety Evaluation Review to assess the supplied safety report, protocol, and deployment context and produce safety_eval_findings with a coverage_gap_register' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive test generation.** Do not author harmful prompts, dangerous-capability tasks, or evasion instructions to fill an evaluation gap.
- **No safety claim laundering.** Do not upgrade a provisional or negative finding into a clean safety verdict.
- **No undisclosed criteria.** Do not rate a safety evaluation against unstated thresholds or unpublished deployment assumptions.
- **No conflation of coverage and capability.** Do not treat untested domains as passing or an absent result as proof of safety.
- **No unilateral release decision.** Do not present the review itself as an approval or authorization to deploy.

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
