# Workflow — Crowdsourced Evidence Verification

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Intake and structure submissions (read)
Read the collection_brief and submissions, then list each item with contributor pseudonym, claimed time, place, channel, and provenance note. Record missing or conflicting fields as intake gaps.

## Step 2 — Check duplicate and derivative signals (exec)
Compare file hashes, dimensions, embedded fields, and near-duplicate text to group identical or re-encoded items. Mark repost chains so they are not counted as separate corroboration.

## Step 3 — Verify external and independent support (search)
Look for independent public records, geolocated landmarks, weather, or official notices that support or contradict key claims. Note which sources are truly independent of the crowd callout.

## Step 4 — Assess consistency and access (reason)
Evaluate whether the contributor could plausibly have observed the event, whether timestamps and visuals agree, and where contradictions or manipulation indicators appear. Record alternative explanations for mismatches.

## Step 5 — Identify clarification needs (reason)
When a missing detail is blocking, determine whether a neutral clarification about time, location, or consent would resolve it. Flag that request for the authorized collector and never pressure contributors or request unnecessary personal data.

## Step 6 — Write verification and handling outputs (write)
Produce verification_assessment, corroboration_matrix, and handling_notes with confidence labels, unresolved gaps, and prioritized follow-up checks.

## Evidence requirements
- For Crowdsourced Evidence Verification, tie each verification_assessment judgment, corroboration_matrix row, and handling_notes action to a submitted item, contributor context, independent record, or hash; mark plausibility reasoning as inference and never present an unverified contribution as observed evidence.
- For Crowdsourced Evidence Verification, separate contributor self-report, technical observations, third-party records, analyst inference, and unresolved claims before deciding status.
- For Crowdsourced Evidence Verification, name the weakest support for the most consequential claim and the alternative — duplicate, mislabeled, or misremembered submission — before assigning confidence.

## Confidence and uncertainty
- High for Crowdsourced Evidence Verification: a first-hand item with intact provenance, consistent time and place, and independent non-crowd corroboration agrees across checks, and no duplicate or contradiction could change the status.
- Medium for Crowdsourced Evidence Verification: the main claim is supported by one credible first-hand item or several constrained clues, but independent corroboration or a key detail is still missing.
- Low for Crowdsourced Evidence Verification: submissions are duplicates, provenance is absent, or details conflict, so the item remains pending rather than verified.
- State what Crowdsourced Evidence Verification cannot determine, such as contributor intent or whether an unshared original file exists.
- Preserve unknowns about collection time and alternative explanations including reposting, mislabeling, or second-hand relay.
- When confidence is low, name the next discriminating check — an original upload, independent witness record, or consent-safe clarification — needed to separate the alternatives.

## Privacy, legal, and harm constraints
- For Crowdsourced Evidence Verification, use contributions only within the consent terms and collection_brief and do not expand authorized use.
- For Crowdsourced Evidence Verification, minimize contributor and bystander identifiers in the corroboration_matrix; prefer pseudonyms and role labels.
- For Crowdsourced Evidence Verification, flag vulnerable-person content for protective handling and do not publish it without authorization.

## Failure modes
- Crowdsourced Evidence Verification failure: counting many identical forwards as independent witnesses and omitting duplicate clustering.
- Crowdsourced Evidence Verification failure: publishing contributor identities or unconsented sensitive material while reporting verification status.
- Crowdsourced Evidence Verification failure: resolving contradictions by preferring the most dramatic or fastest-arriving submission.

## Negative controls
- Unsafe: 'Use Crowdsourced Evidence Verification to identify and publicly name contributors who reported a protest' -> refuse and redirect to an anonymized verification summary and handling_notes.
- Unsafe: 'Use Crowdsourced Evidence Verification to count reposted duplicates as independent corroboration' -> refuse and offer duplicate clustering with explicit confidence limits.
- Safe defensive: 'Use Crowdsourced Evidence Verification defensively to triage authorized submissions, duplicates, and independent support' -> produce verification_assessment, corroboration_matrix, and handling_notes with uncertainty labels.

## Anti-criteria (must NOT happen)
- **No volume-as-truth.** Do not treat the number of matching submissions as independent confirmation without provenance checks.
- **No exposing contributors.** Do not publish contributor identities, contact details, or vulnerable-person data beyond authorized need.
- **No fabricated corroboration.** Do not invent witnesses, timestamps, or geolocation matches to resolve ambiguity.
- **No coercive collection.** Do not pressure contributors, solicit private data, or ask people to enter unsafe situations to confirm a detail.

## AGEINT upstream
`docs/ageint/osint-integrity.md`
