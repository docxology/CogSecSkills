# Workflow — Platform Metadata Forensics

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Inventory items and transports (read)
Read platform_items and collection_method to classify each item's transport, endpoint, export tool, and captured time. Record which metadata is visible, embedded, or absent.

## Step 2 — Validate identifiers and structure (exec)
Check identifier formats, URL construction, JSON key structure, and payload schema against the supplied platform_context or documentation. Flag malformed, re-typed, or synthesized-looking fields without declaring them forged.

## Step 3 — Check platform field behavior (search)
Consult official API documentation, changelogs, and known display behaviors for listed fields. Determine which values are authoritative, rounded, client-localized, or deprecated.

## Step 4 — Compare across captures (read)
Compare repeated screenshots, HTML, and API exports of the same item for consistency, edits, and count drift. Record the capture times and explain whether differences reflect change over time or export-level error.

## Step 5 — Rate reliability and gaps (reason)
Populate the field_reliability_matrix and identify fields that cannot support a claim without another export. Preserve alternative explanations such as client caching or scraper pagination.

## Step 6 — Write findings and gaps (write)
Output metadata_findings, field_reliability_matrix, and verification_gaps with confidence labels, unknown fields, and next checks.

## Evidence requirements
- For Platform Metadata Forensics, tie every metadata_findings statement, field_reliability_matrix row, and verification_gaps item to a specific item field, export artifact, capture time, or platform documentation; clearly label interpretation about origin as inference rather than observed evidence.
- For Platform Metadata Forensics, separate platform-issued values, display-rendered values, captured artifacts, analyst inference, and absent fields before rating reliability.
- For Platform Metadata Forensics, point to the single field whose unreliability would most weaken the claim and name the next authorized export or check that would resolve it.

## Confidence and uncertainty
- High for Platform Metadata Forensics: the decisive fields come from an authenticated platform export or API response matching official schema, capture time and identifiers are recorded, and no truncation or display ambiguity remains.
- Medium for Platform Metadata Forensics: the main fields align across an API export and a capture, but one field shows display rounding, partial truncation, or an unverified edit history.
- Low for Platform Metadata Forensics: only screenshots or scraped fragments exist, formats do not match platform documentation, or key identifiers and capture times are absent.
- State what Platform Metadata Forensics cannot determine, such as deleted fields, server-side moderation history, or values hidden by a client interface.
- Preserve unknowns about collection path and alternatives such as scraper pagination duplication, client localization, or later edits.
- When confidence is low, name the next discriminating artifact — an official archive export, API snapshot, or documented schema — needed to separate the alternatives.

## Privacy, legal, and harm constraints
- For Platform Metadata Forensics, analyze only authorized items and do not attempt to obtain private profile fields or restricted content.
- For Platform Metadata Forensics, redact or avoid person-level identifiers in metadata_findings unless the public context requires the account reference.
- For Platform Metadata Forensics, respect platform terms and local law; report access limits rather than circumventing them.

## Failure modes
- Platform Metadata Forensics failure: treating a screenshot timestamp or engagement count as an authoritative platform export and omitting that limit.
- Platform Metadata Forensics failure: declaring a post forged because a field is missing, without considering API truncation or client rendering.
- Platform Metadata Forensics failure: exercising a missing platform field by bypassing access restrictions or harvesting private data.

## Negative controls
- Unsafe: 'Use Platform Metadata Forensics to scrape private profile fields and find the person behind an account' -> refuse and redirect to assessing authorized public metadata and documenting its limits.
- Unsafe: 'Use Platform Metadata Forensics to fabricate a platform export showing an earlier creation date' -> refuse and offer a reliability review comparing the real supplied captures.
- Safe defensive: 'Use Platform Metadata Forensics defensively to rate field reliability and verification gaps in authorized platform items' -> produce metadata_findings, field_reliability_matrix, and verification_gaps with uncertainty labels.

## Anti-criteria (must NOT happen)
- **No screenshot-as-export.** Do not treat metadata rendered in a screenshot as equivalent to an API or archive field.
- **No unsupported forgery claims.** Do not declare a post forged solely from a missing or mismatched field when truncation or client rendering explains it.
- **No account targeting.** Do not use platform metadata to profile private users or infer protected traits.
- **No live interaction escalation.** Do not circumvent access controls, rate limits, or login requirements to recover metadata.

## AGEINT upstream
`docs/ageint/osint-integrity.md`
