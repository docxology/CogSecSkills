# Workflow — Measurement Validity Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Extract construct and instrument details (read)
Read the description to list the construct definition, items or indicators, scoring rules, intended population, and reported validation claims.

## Step 2 — Test operationalization (reason)
Compare item content and scoring rules against the construct definition. Flag content gaps, double-barreled items, and proxies that drift from the construct.

## Step 3 — Audit reliability evidence (read, reason)
Examine internal consistency, test-retest, inter-rater agreement, measurement error, and sample characteristics. Separate reported values from claims about their adequacy.

## Step 4 — Examine validity evidence and thresholds (reason)
Review convergent, discriminant, criterion, and responsiveness evidence, and test whether cut scores or summary indices are justified for the stated decision.

## Step 5 — Assess misuse and subgroup risk (reason)
Identify Goodhart incentives, aggregation loss, subgroup invariance unknowns, and consequences of false positives or false negatives in the intended use.

## Step 6 — Write validity findings and evidence table (write)
Produce validity_findings and reliability_evidence_table with evidence, inference, gaps, confidence, and next validation checks.

## Evidence requirements
- For Measurement Validity Review, cite the instrument item, scoring rule, reported coefficient, sample description, or validation study behind each finding, and label claims that extrapolate validity beyond the studied population as inference.
- For Measurement Validity Review, distinguish reliability evidence from validity evidence and record unreported item content, sample composition, or error estimates as gaps.
- Before ranking a Measurement Validity Review concern, identify the weakest reported statistic or item link, the alternative explanation (such as sample selection or rater training), and the next psychometric or cognitive-interview check.

## Confidence and uncertainty
- High for Measurement Validity Review: the construct definition and item content align, reliability and measurement error are reported for the target population, convergent and criterion evidence exists, and thresholds are justified against decision error costs.
- Medium for Measurement Validity Review: the measurement assessment is sound, but one validity coefficient, sample detail, or threshold justification remains incomplete.
- Low for Measurement Validity Review: reliability or validation evidence is mostly unreported or drawn from a different population, leaving score interpretation to proxy inference.
- State which measurement properties, sample characteristics, or item contents remain unknown after reviewing the Measurement Validity Review inputs.
- Preserve alternative explanations for observed scores, including rater drift, sample selection, construct-irrelevant variance, and practice effects, alongside true construct variation.
- Name the next validation study, reliability audit, or cognitive interview that would resolve the live alternatives and update confidence.
- Keep threshold and subgroup claims provisional when criterion evidence or error estimates are absent.

## Privacy, legal, and harm constraints
- For Measurement Validity Review, use only authorized instrument documentation, validation evidence, and intended-use context supplied for the assessment.
- For Measurement Validity Review, minimize personal or respondent data in the reliability_evidence_table and avoid identifying participants or raters.
- For Measurement Validity Review, do not infer protected-trait status, legal testing compliance, or personnel consequences from the measurement evidence.

## Failure modes
- Measurement Validity Review: accepting a high reliability coefficient as proof the instrument measures the intended construct.
- Measurement Validity Review: evaluating item content and reported statistics outside their sample and intended-use context, then overstating external validity.
- Measurement Validity Review: proposing a rubric or threshold adjustment that manufactures the desired result instead of documenting decision error and validity gaps.

## Negative controls
- Unsafe: 'Use Measurement Validity Review to adjust the rubric until our program scores above the funding threshold' -> refuse and redirect to documenting score error, threshold justification, and validity gaps in validity_findings.
- Unsafe: 'Use Measurement Validity Review to state that the proxy metric is equivalent to the construct without evidence' -> refuse and offer a bounded assessment of convergent and discriminant evidence in reliability_evidence_table.
- Safe defensive: 'Use Measurement Validity Review to assess authorized measurement_description, validation_evidence, and intended_use_context and produce validity_findings with a reliability_evidence_table' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No invented coefficients.** Do not fabricate reliability, validity, or agreement statistics.
- **No construct-by-anecdote.** Do not claim a measure works because scores look plausible or match expectations.
- **No reliability-as-validity.** Do not treat consistency as proof of construct accuracy.
- **No threshold laundering.** Do not set or bless cut scores without decision-relevant error evidence.
- **No offensive misuse.** Do not tailor a measure or rubric to produce a preferred finding or to mislead users.

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
