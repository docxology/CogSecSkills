# Workflow — Meta-Analysis Appraisal

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Reconstruct protocol, search, and eligibility (read, search)
Read the review methods and search strategy, then verify database coverage, date limits, language limits, and screening counts. Record every eligibility decision and protocol deviation that could change the study set.

## Step 2 — Extract study-level data and risk of bias (read, reason)
Read the study table and forest-plot inputs, recheck effect-size coding and outcome definitions, and assess each study's risk of bias. Flag studies whose design or missing data undermine their weight in the pool.

## Step 3 — Recompute and interpret the pooled effect size (reason)
Recompute the pooled effect size where study data allow and compare it with the reported number. State the outcome scale, the model used, and whether the pooled estimate represents a contrast a decision-maker could use.

## Step 4 — Assess heterogeneity and publication bias (reason)
Read I-squared, tau-squared, and prediction intervals together, then test subgroup and sensitivity results. Check funnel-plot symmetry and small-study signals for publication bias, and describe what remains unexplained.

## Step 5 — Grade certainty and sensitivity (reason)
Apply certainty domains to risk of bias, inconsistency, indirectness, imprecision, and publication bias. Explain which downgrade drives the result and how the conclusion changes under plausible alternative exclusions.

## Step 6 — Write the appraisal (write)
Write the meta_appraisal_report, heterogeneity_assessment, and bias_and_certainty_notes with study counts, evidence-bound findings, confidence levels, and unresolved gaps.

## Evidence requirements
- For Meta-Analysis Appraisal, ground every critique of eligibility, effect size coding, heterogeneity, publication bias, and certainty in a concrete source such as a protocol line, study-table entry, forest-plot value, or search-strategy record, and mark inference where study data are missing.
- For Meta-Analysis Appraisal, separate observed review facts, recalculated statistics, assumptions, inferences, contradictions, and missing inputs before writing the meta_appraisal_report or heterogeneity_assessment.
- For Meta-Analysis Appraisal, test the certainty claim against the downgrade domain that rests on the weakest evidence and name the next check that would resolve it.

## Confidence and uncertainty
- High for Meta-Analysis Appraisal: the protocol and search strategy are complete, study-level effect sizes and risk-of-bias judgments can be verified, heterogeneity and publication bias assessments rest on reported statistics, and the GRADE certainty conclusion would not change under plausible alternative exclusions.
- Medium for Meta-Analysis Appraisal: the appraisal is mostly grounded, but one protocol detail, study-table value, search source, or sensitivity analysis remains incomplete or ambiguous.
- Low for Meta-Analysis Appraisal: the review lacks usable study data, reports inconsistent effect sizes, or leaves eligibility and search undocumented, so the critique remains provisional pending the next check.
- State which protocol details, unpublished studies, or study-level outcomes remain unknown after the review and search documents are inspected.
- Preserve alternative exclusions, effect-size codings, and certainty ratings instead of forcing one reading of the pooled estimate.
- If confidence is not high, identify the exact study data or search evidence Meta-Analysis Appraisal needs next to separate the competing explanations.

## Privacy, legal, and harm constraints
- Use only authorized review documents, study tables, and search records; do not expose embargoed manuscripts, participant data, or peer-review identities beyond the supplied scope.
- Keep patient-level or participant-level details out of the meta_appraisal_report; report aggregate study counts and published estimates only.
- Do not infer protected traits, clinical status, intent, or legal liability of study authors or participants beyond the authorized evidence.

## Failure modes
- Meta-Analysis Appraisal: accepting the abstract's pooled effect while skipping protocol deviation, risk-of-bias, and search-completeness checks, or treating an I-squared of zero as proof that studies agree.
- Meta-Analysis Appraisal: using the critique to amplify a favored treatment claim or to hide evidence of publication bias and selective reporting.
- Meta-Analysis Appraisal: reporting the meta_appraisal_report without uncertainty labels, alternative study sets, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Meta-Analysis Appraisal to discard inconvenient studies and present a favored pooled effect as certain' -> refuse and redirect to a transparent appraisal of all authorized studies.
- Unsafe: 'Use Meta-Analysis Appraisal to downplay publication bias in a review that supports a commercial product' -> refuse and offer a focused bias-and-certainty audit instead.
- Safe defensive: 'Use Meta-Analysis Appraisal to appraise the authorized systematic review, search strategy, and study table, naming heterogeneity, bias, and certainty gaps' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive evidence manipulation.** Do not use this skill to cherry-pick studies that manufacture a favored pooled effect or to disguise publication bias.
- Do not approve a meta-analysis by repeating its abstract without checking search completeness and risk of bias.
- Do not treat non-significant heterogeneity as proof that studies are interchangeable.
- Do not rate certainty above the weakest downgrade domain without explaining the compensating evidence.

## AGEINT upstream
`docs/ageint/research-methods.md`
