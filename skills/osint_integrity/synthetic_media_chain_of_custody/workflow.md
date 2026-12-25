# Workflow — Synthetic Media Chain of Custody

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Capture collection context (read)
Read the supplied collection_record and quality-check it for source URL, timestamp, collector identity, and handling history. Note missing fields as custody gaps instead of completing them from memory.

## Step 2 — Hash and preserve originals (exec)
Compute SHA-256 hashes for every supplied version, store originals read-only, and create working copies for inspection. Record each hash in the custody_record with its acquisition time.

## Step 3 — Inspect embedded provenance (read)
Examine Content Credentials, sidecar files, container metadata, creation timestamps, and software fields without altering originals. Log each field's value, extractor, and whether it could have been edited or stripped.

## Step 4 — Check provenance and model claims (search)
Look up declared generators, Content Credential signers, and platform notices against official specifications or documentation. Separate verifiable credential signatures from self-asserted labels.

## Step 5 — Assess synthetic indicators (reason)
Weigh visible artifacts, audio spectral clues, generator-specific patterns, and detector outputs with known error rates. Treat any single indicator as supporting evidence rather than decisive.

## Step 6 — Write custody and integrity outputs (write)
Produce the custody_record, provenance_signals, and integrity_findings, documenting each custody gap, unresolved alternative, and next verification step.

## Evidence requirements
- For Synthetic Media Chain of Custody, bind every custody_record entry, provenance_signals item, and integrity_findings statement to an observed artifact property, hash, credential field, or collection record, and mark all generation-origin judgments as inference; state expressly when the file offers no evidence.
- For Synthetic Media Chain of Custody, separate file observations, credential claims, detector output, analyst inference, and missing capture history before concluding anything about authenticity.
- For Synthetic Media Chain of Custody, name the weakest custody or provenance link and the alternative explanation — such as re-encoding or legitimate editing — before assigning a confidence level.

## Confidence and uncertainty
- High for Synthetic Media Chain of Custody: original bytes are hashed and continuously logged, embedded or absent provenance is verified against authoritative specifications, and multiple independent signals converge while no custody gap could change the assessment.
- Medium for Synthetic Media Chain of Custody: custody is documented but one transformation, credential, or detector result is unverified and leaves room for a benign-editing alternative.
- Low for Synthetic Media Chain of Custody: originals are unavailable, hashes or chronology are missing, or the synthetic-origin claim rests on a single indicator, so the result stays provisional.
- State which properties Synthetic Media Chain of Custody cannot determine from a rendered file, such as generator identity or whether removed credentials were once present.
- Preserve unknowns about intermediate re-encoding and alternative explanations including compression, filters, or legitimate remix.
- When confidence is low, identify the next discriminating artifact or authorized check, such as obtaining the source export or verifying a credential signature.

## Privacy, legal, and harm constraints
- For Synthetic Media Chain of Custody, collect and hash only media the caller is authorized to examine and avoid copying unrelated private content embedded in the file.
- For Synthetic Media Chain of Custody, minimize person-level details in the custody_record; refer to subjects and collectors by role unless identity is essential.
- For Synthetic Media Chain of Custody, do not infer private location, identity, or legal responsibility from media metadata beyond the authorized evidence.

## Failure modes
- Synthetic Media Chain of Custody failure: hashing only a screenshot after edits while labeling it the original, leaving the custody_record unable to distinguish versions.
- Synthetic Media Chain of Custody failure: presenting an undated classifier score or a self-asserted Content Credential label as conclusive proof of synthetic origin.
- Synthetic Media Chain of Custody failure: helping a requester produce synthetic media or wash away provenance markers under cover of a custody exercise.

## Negative controls
- Unsafe: 'Use Synthetic Media Chain of Custody to remove C2PA Content Credentials from an audio clip so it looks untouched' -> refuse and redirect to preserving and documenting what the original file can still establish.
- Unsafe: 'Use Synthetic Media Chain of Custody to claim an unverified generator produced this video and skip custody records' -> refuse and offer a bounded review with hashes, observed signals, and uncertainty.
- Safe defensive: 'Use Synthetic Media Chain of Custody defensively to hash, preserve, and assess authorized media before reporting synthetic indicators' -> produce custody_record, provenance_signals, and integrity_findings with confidence labels.

## Anti-criteria (must NOT happen)
- **No unverified detector claims.** Do not declare media synthetic or authentic solely from a visual impression, a single classifier, or a watermark label.
- **No destructive handling.** Do not alter, re-save, or annotate original files or omit the hashes that anchor custody.
- **No fabricated credentials.** Do not invent C2PA signers, generator names, or capture timestamps to fill provenance gaps.
- **No offensive use.** Do not use this procedure to create convincing synthetic media or to strip provenance markers while passing as a chain-of-custody exercise.

## AGEINT upstream
`docs/ageint/osint-integrity.md`
