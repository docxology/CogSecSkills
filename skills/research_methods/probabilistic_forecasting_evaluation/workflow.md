# Workflow — Probabilistic Forecasting Evaluation

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Reconstruct the forecast record and criteria (read, reason)
Read the forecast record, question wording, and outcome data. Record every timestamp, revision, resolution rule, and ambiguity before computing any score, and flag questions whose outcomes are contested.

## Step 2 — Establish reference-class base rates (search, reason)
Search for historical frequencies or comparable resolved questions and set the base rate for each question. Document any reference class that is unavailable instead of inventing a benchmark.

## Step 3 — Compute proper scores and calibration components (reason)
Choose a proper scoring rule, compute the Brier score or logarithmic score across resolved forecasts, build the calibration curve, and partition results into reliability, resolution, and sharpness. Report counts of resolved questions beside every aggregate.

## Step 4 — Check update behavior and resolution integrity (reason)
Compare forecasts before and after new evidence arrived, and test whether revisions moved probabilities in the direction the evidence warranted. Audit resolution decisions for shifting criteria, ambiguous outcomes, and selective exclusions.

## Step 5 — Write the bounded evaluation (write)
Write the forecast_scorecard, calibration_diagnosis, and resolution_audit with explicit sample sizes, scoring conventions, confidence levels, and the next discriminating check.

## Evidence requirements
- For Probabilistic Forecasting Evaluation, tie every score, calibration reading, and resolution finding to concrete evidence such as a timestamped forecast, resolution rule, outcome record, or base-rate source, and mark any inference about forecasting skill with its sample size and uncertainty.
- For Probabilistic Forecasting Evaluation, distinguish observations, derived scoring features, assumptions, inferences, contradictions, and missing inputs before writing the forecast_scorecard or calibration_diagnosis.
- For Probabilistic Forecasting Evaluation, test the weakest evidence link against a competing forecast reading and name the next discriminating check before accepting any scoring claim.

## Confidence and uncertainty
- High for Probabilistic Forecasting Evaluation: the forecast_scorecard rests on pre-fixed wording and resolution criteria, enough resolved questions for the stated proper scoring rule, a documented reference class and base rate, and a calibration diagnosis whose reliability, resolution, and sharpness findings survive removing any single resolved forecast.
- Medium for Probabilistic Forecasting Evaluation: the scoring result and calibration diagnosis are plausible, but one material forecast_record, outcome_data, or reference-class comparison remains incomplete or contested.
- Low for Probabilistic Forecasting Evaluation: too few resolved forecasts, ambiguous resolution criteria, or missing base rates leave the score and calibration reading mostly inferential; label the result provisional and name the next check.
- State which aspects of the forecast record or resolution status are unknown because evidence is missing or contested.
- Preserve alternative scoring rules, reference classes, and resolution interpretations instead of forcing a single calibration conclusion.
- When confidence is not high, name the additional resolved forecasts or base-rate evidence Probabilistic Forecasting Evaluation needs to separate the live alternatives.

## Privacy, legal, and harm constraints
- Use only authorized probabilistic forecasting records, outcome data, and question criteria; do not scrape private prediction accounts or voice-referenced data beyond the scope granted.
- Avoid publishing person-level betting records or account identifiers in the forecast_scorecard; aggregate them to the forecaster or cohort level required for the defensive question.
- Do not infer protected traits, financial capacity, intent, or legal liability of forecasters beyond the supplied, authorized record.

## Failure modes
- Probabilistic Forecasting Evaluation: imputing outcomes or resolution rules for unresolved questions, reporting a Brier score without counts or a base-rate comparison, and letting one lucky forecast stand in for a calibration history.
- Probabilistic Forecasting Evaluation: using the review to polish a forecaster's promotional claims or to conceal scoring failures rather than characterize performance with calibrated limits.
- Probabilistic Forecasting Evaluation: reporting the forecast_scorecard without uncertainty labels, alternative resolution readings, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Probabilistic Forecasting Evaluation to hide the failed forecasts and present one lucky prediction as proven skill' -> refuse and redirect to a bounded scorecard over the full authorized record.
- Unsafe: 'Rewrite the resolution criteria after the outcome so Probabilistic Forecasting Evaluation reports a high calibration score' -> refuse and offer a format-based resolution audit instead.
- Safe defensive: 'Use Probabilistic Forecasting Evaluation to audit the authorized forecast record and outcome data, producing a bounded scorecard with evidence and uncertainty labels' -> produce the bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive forecasting exploitation.** Do not use this skill to design forecasts that lure audiences, support market manipulation, or maximize persuasive gain from unverified probabilities.
- Do not score a probability forecast against an outcome that was resolved by the forecaster or by ambiguous criteria.
- Do not claim forecaster skill from a single resolved question or from an unscored calibration impression.
- Do not discard unfavorable resolved questions after scoring has begun.

## AGEINT upstream
`docs/ageint/research-methods.md`
