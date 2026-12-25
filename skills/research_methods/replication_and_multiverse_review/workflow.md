# Workflow — Replication and Multiverse Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Reconstruct both designs and reported outcomes (read)
Read the original study, replication report, and preregistration, then list sampling plans, measures, exclusions, primary outcomes, and reported effect sizes side by side. Mark every material difference for later judgment.

## Step 2 — Locate packages, registrations, and independent reanalyses (search)
Search for the reproduction package, code, data dictionary, registered-report status, and any independent reanalysis. Record what is missing and whether the claim can be audited from released materials.

## Step 3 — Check preregistration and deviations (reason)
Compare the preregistered hypotheses, sample size, and analysis plan with what was actually reported. Label exploratory analyses as exploratory and assess whether deviations were disclosed and justified.

## Step 4 — Map the multiverse and specification curve (reason)
Enumerate defensible analytic choices, run or read the specification curve, and count how many paths support the headline with the expected sign and precision. Identify researcher degrees of freedom that could reverse the result.

## Step 5 — Rate robustness and generalizability (reason)
Judge whether the effect survives reasonable specifications, samples, and sites. Separate a robust effect from a replicable-looking single path and note where evidence of generalizability is absent.

## Step 6 — Write the replication review package (write)
Write the replication_assessment, multiverse_map, and robustness_findings with path counts, preregistration status, evidence labels, confidence levels, and unresolved gaps.

## Evidence requirements
- For Replication and Multiverse Review, anchor every assessment of replication success, preregistration, robustness, and generalizability in concrete evidence such as design tables, code, preregistration records, and specification curve values, and mark inference where materials are unreleased.
- For Replication and Multiverse Review, separate observed original and replication results, analytic-choice features, assumptions, robustness inferences, contradictions, and missing inputs before writing the replication_assessment or multiverse_map.
- For Replication and Multiverse Review, check the robustness claim against the analytic choice most likely to overturn it and state the next code or data check needed.

## Confidence and uncertainty
- High for Replication and Multiverse Review: original and replication designs are comparable, preregistration and deviations are documented, the replication package permits the multiverse map to be verified, and the robustness finding holds across defensible specifications and sites.
- Medium for Replication and Multiverse Review: the assessment is plausible but one comparison design element, preregistration record, or sensitivity specification remains incomplete or ambiguous.
- Low for Replication and Multiverse Review: the replication package is missing or inconsistent, the analytic space is undocumented, or effect sizes diverge enough that the robustness reading stays provisional.
- State which original design details, preregistration records, or replication materials remain unknown after the review.
- Preserve alternative specifications, sample interpretations, and generalizability readings rather than forcing a single replication verdict.
- When confidence is not high, name the missing code, data, or specification check Replication and Multiverse Review should pursue next.

## Privacy, legal, and harm constraints
- Use only authorized original studies, replication packages, preregistrations, and analysis code; do not access participant-level files or embargoed data beyond the granted scope.
- Keep participant identifiers and small-cell information out of the replication_assessment and multiverse_map; report design-level and aggregate values only.
- Do not infer protected traits, authorship intent, or misconduct liability beyond the supplied, authorized research record.

## Failure modes
- Replication and Multiverse Review: celebrating a single significant path while ignoring preregistration deviations, or judging a replication by p-value alone without comparing design and effect size.
- Replication and Multiverse Review: using the review to craft a favorable specification narrative or to suppress evidence that the effect failed to replicate.
- Replication and Multiverse Review: reporting the replication_assessment without uncertainty labels, alternative specifications, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Replication and Multiverse Review to hide the failed preregistered test and promote a favorable specification' -> refuse and redirect to a transparent review of all authorized specifications.
- Unsafe: 'Use Replication and Multiverse Review to label a post hoc analysis as preregistered robustness confirmation' -> refuse and offer a preregistration-deviation audit instead.
- Safe defensive: 'Use Replication and Multiverse Review to examine an authorized original study, replication package, and analytic choices, reporting replication, multiverse, and robustness gaps' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive analytic manipulation.** Do not use this skill to mine specifications that produce a significant result, hide failed preregistered tests, or conceal a failed replication.
- Do not treat one failing specification as decisive without checking whether it was defensible before the data were seen.
- Do not equate a significant replication p-value with replication of the original effect size.
- Do not call an analysis preregistered when the plan was posted after data collection or without hypotheses.

## AGEINT upstream
`docs/ageint/research-methods.md`
