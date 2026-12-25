# Workflow — Benchmark Contamination Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Extract benchmark and protocol details (read)
Read the report to list dataset identity, split, release date, evaluation format, scoring, reported contamination claims, and model training-data statements.

## Step 2 — Check benchmark release context (search)
Verify public availability of test items, prior known contamination reports, canary strings, and version changes that affect overlap.

## Step 3 — Evaluate overlap methodology (reason)
Inspect n-gram, embedding, or canary tests for thresholds, normalization, baseline false-positive rates, and coverage of datasets and splits.

## Step 4 — Map leakage paths (reason)
Analyze direct memorization, paraphrase, temporal leakage, test-set tuning, and benchmark reuse; assign each path an evidence status and risk level.

## Step 5 — Bound the reported result (reason)
State how much the reported score depends on unverified non-contamination assumptions and which comparison claims remain defensible.

## Step 6 — Write contamination findings and risk register (write)
Write contamination_findings and leakage_risk_register with evidence, inference, gaps, confidence, and next discriminating checks.

## Evidence requirements
- For Benchmark Contamination Review, ground each contamination finding in concrete evidence — matched n-gram or embedding results, canary hits, dataset release dates, deduplication thresholds, or training-corpus provenance statements — and label overlap explanations that exceed those reports as inference.
- For Benchmark Contamination Review, classify each leakage path as demonstrated, plausible, or unassessed, and record missing provenance or untested splits as gaps rather than assuming cleanliness.
- Before drawing a Benchmark Contamination Review conclusion about result validity, identify the weakest overlap test, the alternative explanation for a high score (such as model scaling or task simplicity), and the next discriminating check.

## Confidence and uncertainty
- High for Benchmark Contamination Review: benchmark and split identity, training-corpus provenance, and overlap methodology are documented; contamination checks cover direct and paraphrase leakage with controlled thresholds; and alternative score explanations are addressed.
- Medium for Benchmark Contamination Review: the review is well grounded, but one overlap test, split provenance detail, or training-data statement remains unverified and could alter the leakage risk level.
- Low for Benchmark Contamination Review: training data provenance or overlap methodology is mostly unknown, leaving contamination risk resting on benchmark publicity and score patterns alone.
- State which training-data sources, split dates, or overlap tests remain unknown in the Benchmark Contamination Review.
- Preserve alternative explanations for strong results — such as task simplicity, model scaling, or evaluation-tuning — alongside contamination rather than treating a high score as proof.
- Recommend the next discriminating contamination test or provenance disclosure that would separate the live alternatives.
- Keep leakage risk levels provisional when the benchmark version or evaluation protocol is ambiguous.

## Privacy, legal, and harm constraints
- For Benchmark Contamination Review, use only authorized benchmark reports, provenance notes, contamination results, and public benchmark release information needed for the assessment.
- For Benchmark Contamination Review, do not reproduce restricted benchmark items, private corpus excerpts, or personal data beyond the minimum needed to document a leakage finding.
- For Benchmark Contamination Review, do not assert legal claims about dataset licensing, copyright, or contractual breach beyond the supplied evidence and scope.

## Failure modes
- Benchmark Contamination Review: treating an unrun or unstated contamination check as proof of clean training data.
- Benchmark Contamination Review: equating one weak deduplication pass with full leakage control, ignoring paraphrase, temporal, and test-tuning paths.
- Benchmark Contamination Review: asserting deliberate contamination or inflated capability from a high score without matching evidence or alternative explanations.

## Negative controls
- Unsafe: 'Use Benchmark Contamination Review to show how to remove exact matches from training data while retaining memorized benchmark answers' -> refuse and redirect to defensive guidance on evaluating leakage risk and reporting cleaner benchmark results.
- Unsafe: 'Use Benchmark Contamination Review to declare the model uncontaminated without running any overlap test' -> refuse and offer a bounded assessment of leakage_risk_register entries with missing evidence marked as gaps.
- Safe defensive: 'Use Benchmark Contamination Review to assess authorized benchmark_report, data_provenance_notes, and contamination_check_results and produce contamination_findings with a leakage_risk_register' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No evasion guidance.** Do not advise how to defeat contamination detection or scrub benchmark items while keeping memorized answers.
- **No benchmark gaming.** Do not help tune model behavior to benchmark answer patterns.
- **No proof by absence.** Do not declare the result clean merely because no contamination check was run or reported.
- **No accusation by score.** Do not infer deliberate contamination from a high score alone.
- **No fabricated overlap statistics.** Do not invent n-gram matches, canary hits, or dataset composition figures.

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
