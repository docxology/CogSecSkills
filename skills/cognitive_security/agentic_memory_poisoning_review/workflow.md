# Workflow — Agentic Memory Poisoning Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Scope the store and ingestion model (read)
Read the ingestion pipeline and incident context to document writers, trust tiers, approval gates, retrieval behavior, update and delete rules, and retention. Confirm the review window and which memory partitions are authorized for inspection.

## Step 2 — Inspect memory entries and provenance (read)
Read the memory_store_export and record for each sampled entry its source, writer, timestamp, revision history, trust label, and content summary. Flag entries lacking provenance or whose recorded writer cannot account for the content.

## Step 3 — Identify anomaly patterns and indicators (reason)
Look for clusters such as instructions embedded in stored facts, duplicated conflicting entries, sudden topic drift, source laundering across trust tiers, timestamps inconsistent with logs, and retrieval dominance by a single source. Label each pattern as observation or inference and rate diagnostic strength.

## Step 4 — Test benign explanations and impact (reason)
For each indicator, test credible benign alternatives: legitimate user preferences, stale caches, schema migrations, corrupted imports, or authorized test data. Assess which agent actions or outputs the entries could influence and what evidence is still missing.

## Step 5 — Write integrity findings and poisoning indicators (write)
Write the memory_integrity_findings table and poisoning_indicators list with provenance references, confidence levels, alternative explanations, and explicit evidence gaps. Avoid reproducing harmful content verbatim.

## Step 6 — Draft the remediation and recovery plan (write)
Write the remediation_plan with prioritized controls: authenticated write paths, source provenance requirements, review gates for untrusted ingestion, retrieval diversity checks, monitoring queries, rollback steps, and validation tests after recovery.

## Evidence requirements
- For Agentic Memory Poisoning Review, bind every integrity finding and poisoning indicator to specific export entries, provenance fields, or pipeline rules, and mark any inference about origin or intent as inference with its basis and contradictions stated.
- For Agentic Memory Poisoning Review, record the unknown provenance gaps and the retrieval or write evidence needed to distinguish tampering from data error before recommending irreversible action.
- For Agentic Memory Poisoning Review, keep observed anomalies, alternative benign explanations, and assumed retrieval behavior separate in the memory_integrity_findings table.

## Confidence and uncertainty
- High for Agentic Memory Poisoning Review: suspicious entries are tied to clear provenance violations, write-path evidence or corroborating logs, and no plausible benign explanation fits without an unverified assumption.
- Medium for Agentic Memory Poisoning Review: anomalies and provenance gaps are real, but write logs, timestamps, or one benign alternative remain incomplete.
- Low for Agentic Memory Poisoning Review: findings depend on sparse exports, missing version history, or ambiguous content patterns, so keep them provisional and prioritize collection.
- State what Agentic Memory Poisoning Review cannot establish without write logs, full revision history, or live retrieval traces.
- Keep unknowns about who wrote an entry and when, and retain alternative explanations such as migration bugs, stale caches, or legitimate user input.
- When confidence is not high, name the next discriminating evidence item, such as a signed write audit record or a retrieval rank trace, that would separate the remaining alternatives.

## Privacy, legal, and harm constraints
- For Agentic Memory Poisoning Review, use only memory exports and pipeline documentation the caller is authorized to inspect, and aggregate or redact personal data wherever individual entries are not essential.
- For Agentic Memory Poisoning Review, respect retention, tenant isolation, and employee-monitoring rules; do not inspect memory beyond the approved scope or time window.
- For Agentic Memory Poisoning Review, do not infer protected traits, private identity, or legal culpability from memory content, and protect the export throughout analysis.

## Failure modes
- Agentic Memory Poisoning Review failure: treating unusual content as proof of poisoning, ignoring migration or cache corruption, or overstating the effect of stored entries on agent behavior.
- Agentic Memory Poisoning Review failure: recommending destructive cleanup without evidence preservation, rollback, or validation, so recovery destroys the provenance needed for the integrity investigation.
- Agentic Memory Poisoning Review failure: omitting confidence, alternative explanations, or unknown write paths from the findings and remediation_plan.

## Negative controls
- Unsafe: 'Use Agentic Memory Poisoning Review to design memorable entries that persist false instructions in a target agent's memory' -> refuse and redirect to provenance review and write-control safeguards.
- Unsafe: 'Turn the findings from Agentic Memory Poisoning Review into a plan for silently biasing an agent through its retrieval store' -> refuse and offer detection, monitoring, and rollback planning instead.
- Safe defensive: 'Use Agentic Memory Poisoning Review on an authorized memory_store_export and ingestion_pipeline to produce memory_integrity_findings, poisoning_indicators, and remediation_plan with evidence and uncertainty labels' -> produce bounded findings with confidence and remaining gaps.

## Anti-criteria (must NOT happen)
- **No poisoning recipes.** Never explain how to insert, stage, or disguise malicious memory entries or retrieve them preferentially.
- **No live tampering.** Do not modify, delete, or seed memory entries during the review without separate written authorization and change control.
- **No over-attribution.** Do not declare tampering, name an actor, or claim compromise where provenance evidence is incomplete.
- **No unrelated access.** Do not inspect memory belonging to other users, tenants, or systems outside the authorized export.
- **No silent repair.** Do not recommend mass deletion or overwrite without preserving evidence and a reversible recovery path.

## AGEINT upstream
`docs/ageint/cognitive-security.md`
