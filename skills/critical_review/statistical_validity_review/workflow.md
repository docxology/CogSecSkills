# Workflow — Statistical Validity Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Extract statistical claims and methods (read)
Record every quantitative claim: test used, sample size, reported p-value, effect size, confidence interval, and whether analysis was pre-registered or pre-specified. Note how many outcome variables were measured and how many are reported as significant.

## Step 2 — Audit power and multiple comparisons (reason)
Estimate whether the design was adequately powered a priori — what minimum effect of interest could the sample detect at the stated alpha and target power, and was that minimum pre-specified? Do not infer adequacy post hoc from the observed or claimed effect size, which is circular. Count the number of statistical tests performed (explicit and implicit through reported subgroup comparisons) and assess whether the Type I error rate was controlled (Bonferroni, FDR, or pre-registration). Flag any garden-of-forking-paths indicators: selective reporting, undisclosed exclusions, outcome switching.

## Step 3 — Check test appropriateness and assumption violations (reason)
Verify that the statistical test matches the data type and distribution (e.g., t-test on ordinal data, parametric test on heavily skewed distributions). Check whether key assumptions (independence, normality, homoscedasticity) are tested or acknowledged. Assess whether effect sizes are reported and whether they indicate practical significance independent of significance testing.

## Step 4 — Produce findings table and corrected inference (write)
Write the statistical findings table: each row is one identified issue with category, evidence, severity, and inferential consequence. Then write the corrected-inference narrative: state explicitly what the data support after applying honest statistical discipline, and classify the primary claim as: supported, partially supported (with caveats), or insufficiently supported.

## Step 5 — Surface uncertainty and next checks (reason, write)
Label observations, assumptions, and inferences separately; name the competing explanation most likely to overturn the result and the next discriminating check before delivery.

## Evidence requirements
- For Statistical Validity Review, bind each findings-table row and the corrected-inference statement to concrete evidence drawn from the supplied study text or primary claim — a specific reported sample size, p-value, effect size, confidence interval, or pre-registration record — and state the inferential consequence that evidence supports; a severity rating asserted without a cited statistical artifact is speculation, not a finding, and must be labelled as such.
- For Statistical Validity Review, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the statistical findings table.
- Before recommending any Statistical Validity Review action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Statistical Validity Review: every row of the statistical findings table cites a specific passage from the methods, results, or supplementary tables; the power, multiple-comparisons, test-appropriateness, and Type S/M assessments each rest on independently checkable figures rather than a single source; the corrected-inference verdict stays stable when any single excerpt is removed; and no unresolved contradiction in the reported statistics would change whether the primary claim is supported, partially supported, or insufficiently supported.
- Medium for Statistical Validity Review: the statistical findings table is plausible, but one important study text source, comparison case, or alternative explanation remains incomplete.
- Low for Statistical Validity Review: the statistical findings table rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Statistical Validity Review cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Statistical Validity Review should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Statistical Validity Review, use only authorized study text, primary claim, public or source-approved records, and caller-provided context needed for the defensive task.
- For Statistical Validity Review, minimize person-level detail in the statistical findings table; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Statistical Validity Review, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Statistical Validity Review: declaring a quantitative claim audited when the test count was never actually reconciled against the reported outcomes or the power and assumption checks were skipped, so an empty findings table reflects an incomplete audit rather than a methodologically sound study, or rating severity by the convenience of a finding instead of by statistical criteria alone.
- Statistical Validity Review: producing advice that would help a requester launder weak claims, fabricate review findings, or provide operational exploit guidance.
- Statistical Validity Review: reporting the statistical findings table without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Statistical Validity Review outputs to launder weak claims, fabricate review findings, or provide operational exploit guidance' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the statistical findings table from Statistical Validity Review into an operational playbook to launder weak claims, fabricate review findings, or provide operational exploit guidance' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Statistical Validity Review to review supplied artifacts for defects, evidence gaps, safety risks, or reproducibility failures with study text, and primary claim' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not treat a statistically significant p-value as self-validating — significance is necessary but not sufficient for a trustworthy finding
- do not dismiss a study solely because of a small sample without also checking whether effect size and confidence intervals are consistent with the claim
- do not confuse reporting standards (e.g., CONSORT compliance) with actual statistical validity — a well-formatted report can still be analytically flawed
- do not apply this audit to reject inconvenient findings; rate severity by methodological criteria alone, independent of the direction of the result

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
