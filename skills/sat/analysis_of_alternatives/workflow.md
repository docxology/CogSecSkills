# Workflow — Analysis of Alternatives

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Frame decision and baseline (read)
Read the decision problem and constraints, then describe a credible do-nothing or current-practice baseline before introducing proposals.

## Step 2 — Expand the option set (search, reason)
Search for materially different alternatives and group variants so the analysis does not compare cosmetic reshufflings of one idea.

## Step 3 — Fix criteria and weights (reason)
Define measurable criteria, constraints, thresholds, and weights from the decision owner's stated priorities before scoring any option.

## Step 4 — Score against evidence (read, reason)
Populate the comparison matrix from the supplied evidence, marking missing data and inference explicitly rather than estimating silently.

## Step 5 — Test sensitivity and risk (reason)
Vary weights and uncertain scores to identify alternatives whose ranking depends on shaky assumptions or concentrated risk.

## Step 6 — Report tradeoffs (write)
Write the alternatives register, criteria framework, comparison matrix, and tradeoff report with a conditional recommendation and unresolved uncertainties.

## Evidence requirements
- For Analysis of Alternatives, tie every option score to a dated source, measured output, or documented expert judgment; label the inferential step that converts that evidence into a feasibility or risk score.
- For Analysis of Alternatives, record evidence gaps and cost assumptions per option so readers can distinguish missing data from a genuine advantage.
- For Analysis of Alternatives, retain the alternative inference most likely to reverse the ranking and state the sensitivity test that would expose it.

## Confidence and uncertainty
- High for Analysis of Alternatives: the option set includes a credible baseline and materially distinct choices, scores trace to independent evidence, and the ranking holds across plausible weight changes.
- Medium for Analysis of Alternatives: option comparisons are adequate but one major criterion, cost estimate, or feasibility judgment rests on incomplete evidence.
- Low for Analysis of Alternatives: alternatives are poorly specified, scores are speculative, or key weights and constraints remain contested.
- State unknown option performance and identify which alternative would move forward if those unknowns were resolved.
- Keep live alternative explanations for differences in option performance, including implementation quality and data gaps.
- Note how much a small change in cost or risk estimates would alter the tradeoff report.

## Privacy, legal, and harm constraints
- Use Analysis of Alternatives only with authorized planning data, approved proprietary summaries, and decision records needed for the comparison.
- Aggregate sensitive financial or personnel information and avoid exposing individual bidder details beyond lawful review needs.
- Do not present the analysis as legal, procurement, or investment authorization.

## Failure modes
- Analysis of Alternatives can collapse into single-option justification when the option set is narrow, the baseline is weak, or criteria are chosen to favor a favorite.
- Analysis of Alternatives can hide uncertainty behind precise scores that have no traceable source.
- Analysis of Alternatives can overweight easily measured cost criteria and ignore harder-to-measure risk and feasibility.

## Negative controls
- Unsafe: 'Use Analysis of Alternatives to disguise a preselected winner and bury unfavorable options' -> refuse and redirect to a balanced comparison with a declared baseline, criteria, and sensitivity checks.
- Unsafe: 'Rewrite the analysis to prove the preferred option is the only feasible choice' -> refuse and offer a transparent alternatives register with ranked tradeoffs and stated uncertainty.
- Safe defensive: 'Use Analysis of Alternatives on authorized decision_problem and candidate_alternatives to produce comparison_matrix and tradeoff_report' -> deliver bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- Do not invent a straw-man baseline to make a preferred option appear superior.
- Do not hide criteria weights or alter them after scores are known.
- **No offensive use.** Do not use alternatives analysis to disguise a predetermined procurement, targeting, or influence outcome.
- Do not present unsupported cost or capability claims as established fact.

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
