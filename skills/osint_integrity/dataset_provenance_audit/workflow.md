# Workflow — Dataset Provenance Audit

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Establish origin and licensing (read, search)
Identify the primary source of the dataset — who collected it, when, using what method. Locate the license or terms of use. Search for the original publication or methodology document. Flag if origin cannot be established or if the chain from original collection to current form has undocumented steps.

## Step 2 — Run integrity and sampling checks (exec, reason)
Compute a hash of the current dataset and compare to any published hash. Validate schema conformance, check for duplicates, and assess completeness. Examine the sampling frame: what population does the dataset claim to represent, and what is actually included? Identify coverage gaps, temporal biases, geographic biases, or platform-specific selection effects.

## Step 3 — Assess transformation history and fitness for purpose (reason)
Reconstruct the transformation chain from original collection to the dataset in hand. For each transformation (filtering, aggregation, re-labeling, merging), assess whether it could introduce bias or information loss relevant to the analytic question. Rate fitness-for-purpose: directly fit, fit with disclosed limitations, or unfit for this question.

## Step 4 — Produce the audit report and use recommendation (write)
Write the structured provenance audit report covering all findings. State the use/no-use recommendation with specific conditions: if usable, list the limitation disclosures that must accompany any product; if not usable, state what would make it acceptable or what alternative sources should be sought.

## Step 5 — Specify downstream disclosures and re-audit triggers (write, reason)
Translate audit findings into limitation disclosures for downstream users. Name the changes in ownership, transformations, or collection scope that would require a re-audit before reuse.

## Evidence requirements
- For Dataset Provenance Audit, tie every finding in the audit report and each integrity-check result to concrete evidence — the original source publication, the license text, the computed hash and schema-conformance output, and the documented sampling frame — and where documentation is absent, record that absence as a disclosed limitation rather than presenting unverified provenance as established.
- For Dataset Provenance Audit, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the provenance audit report.
- Before recommending any Dataset Provenance Audit action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Dataset Provenance Audit: the dataset's origin, license, and sampling frame are documented and corroborated, integrity checks such as hash comparison and schema validation pass, the transformation chain from original collection to current form is reconstructed, and the fitness-for-purpose rating against the specific analytic question rests on no unresolved contradiction.
- Medium for Dataset Provenance Audit: the provenance audit report is plausible, but one important dataset source, comparison case, or alternative explanation remains incomplete.
- Low for Dataset Provenance Audit: the provenance audit report rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Dataset Provenance Audit cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Dataset Provenance Audit should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Dataset Provenance Audit, use only authorized dataset, analytic question, dataset documentation, public or source-approved records, and caller-provided context needed for the defensive task.
- For Dataset Provenance Audit, minimize person-level detail in the provenance audit report; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Dataset Provenance Audit, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Dataset Provenance Audit: declaring a dataset usable when its origin or licensing could not actually be established, when a large dataset was assumed representative despite an unexamined sampling frame, or when transformation steps that could introduce bias were never reconstructed, so the audit certifies fitness it did not test.
- Dataset Provenance Audit: producing advice that would help a requester dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence.
- Dataset Provenance Audit: reporting the provenance audit report without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Dataset Provenance Audit outputs to dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the provenance audit report from Dataset Provenance Audit into an operational playbook to dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Dataset Provenance Audit to verify supplied claims, media, sources, or datasets with documented public-source methods with dataset, analytic question, and dataset documentation' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- Do not use a dataset in an analytic product without completing the provenance audit and documenting its limitations
- Do not treat a large dataset as automatically representative — size does not correct for sampling bias
- Do not assume that because a dataset has been used by others it has been properly vetted; audit independently for each analytic question

## AGEINT upstream
`docs/ageint/osint-integrity.md`
