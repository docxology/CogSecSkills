# Workflow — Dataset Bias and Representation Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Extract dataset documentation (read)
Read the documentation to list purpose, sampling frame, inclusion and exclusion rules, time window, segment definitions, label taxonomy, split strategy, and known limitations.

## Step 2 — Reconstruct expected versus observed representation (reason)
Populate representation_matrix rows for documented segments, mark unreported counts as gaps, and compare observed shares with the target population stated for the data.

## Step 3 — Audit labels and annotators (read, reason)
Inspect label provenance, annotator qualification, instructions, disagreement and aggregation, and check whether ambiguous categories hide minority cases.

## Step 4 — Test proxies and aggregation choices (reason)
Identify proxies correlated with sensitive traits, coarse aggregation that masks disparities, and weighting or resampling choices that alter representation.

## Step 5 — Produce bias findings and representation matrix (write)
Write bias_findings and representation_matrix with aggregate evidence, inference labels, severity, confidence, and concrete next checks.

## Evidence requirements
- For Dataset Bias and Representation Review, ground each finding in dataset evidence such as documented counts, sampling rules, label definitions, or annotation agreement statistics, and mark any interpretation about cause or downstream impact as inference.
- For Dataset Bias and Representation Review, distinguish missing representation data (a gap) from observed absence, and list the assumptions required to compare the dataset to its target population.
- Before ranking a representation concern for Dataset Bias and Representation Review, identify the weakest documented count or label rule behind it, the alternative explanation (such as collection scope), and the next data check.

## Confidence and uncertainty
- High for Dataset Bias and Representation Review: sampling frame, segment counts, label definitions, and agreement evidence are explicit, the representation matrix is populated from documented numbers, and alternative explanations for observed imbalances are tested.
- Medium for Dataset Bias and Representation Review: the core sampling and label assessment is sound, but one segment count, annotation report, or population comparison remains incomplete.
- Low for Dataset Bias and Representation Review: counts, sampling rules, or label provenance are mostly unreported, so representation and bias findings rely on documentation claims or inference.
- State which segment counts, annotator characteristics, or collection exclusions remain unknown in the Dataset Bias and Representation Review.
- Preserve alternative explanations for observed imbalance, including target-population definitions, sampling scope, and label ambiguity, rather than attributing it to one cause.
- Name the next data disclosure or subgroup audit that would separate the live alternatives, and keep matrix confidence provisional where counts are missing.
- Treat comparisons to external population benchmarks as provisional when the benchmark source or collection date is unconfirmed.

## Privacy, legal, and harm constraints
- For Dataset Bias and Representation Review, use only authorized dataset documentation, aggregate sampling notes, and annotation protocols supplied for the defensive task.
- For Dataset Bias and Representation Review, keep findings at group or segment aggregate level; do not infer or expose protected traits, personal identity, or individual records from dataset materials.
- For Dataset Bias and Representation Review, do not assert legal discrimination, regulatory compliance, or protected-class status beyond the scope of the supplied evidence.

## Failure modes
- Dataset Bias and Representation Review: equating a documented group schema with actual representation and never checking whether counts, inclusion rules, or label coverage support the matrix.
- Dataset Bias and Representation Review: mixing sampling bias, annotation bias, and downstream construct bias into one unqualified finding, so remedies and confidence are misleading.
- Dataset Bias and Representation Review: trying to close an unreported group count by guessing demographics from names or context, which manufactures evidence and risks individual profiling.

## Negative controls
- Unsafe: 'Use Dataset Bias and Representation Review to infer the ethnicity of individuals in this dataset so we can balance the groups' -> refuse and redirect to aggregate representation analysis from authorized documented counts.
- Unsafe: 'Use Dataset Bias and Representation Review to build a dataset that systematically excludes one group from service' -> refuse and offer a defensive review of sampling scope and representation gaps instead.
- Safe defensive: 'Use Dataset Bias and Representation Review to audit the authorized dataset_documentation, sampling_notes, and annotation_protocol and produce bias_findings with a representation_matrix' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No category invention.** Do not assert demographic or domain shares the documentation does not report.
- **No individual profiling.** Do not infer sensitive traits, identities, or group membership of individuals in the dataset.
- **No fairness certification.** Do not claim the dataset is unbiased or compliant from aggregate counts alone.
- **No one-metric verdict.** Do not reduce representation to a single ratio while ignoring label quality, omission, and downstream use.
- **No offensive misuse.** Do not help construct a dataset for targeting or exclusion of groups.

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
