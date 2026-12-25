# Workflow — Metadata Integrity Check

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Preserve and extract all metadata fields (read)
Record a hash of the supplied file or capture the post state before analysis, then extract the full metadata payload using appropriate tooling (ExifTool for files; platform API or third-party inspection tools for posts). Capture embedded EXIF, XMP, IPTC, container, and stream-level fields (DateTimeOriginal, OffsetTime, GPS coordinates and GPSDateStamp, Make/Model, Software/ProcessingSoftware, Author, ModifyDate) plus platform-assigned fields (upload timestamp, account creation date, server-generated ID). Record which fields are present, which are absent, which extractor and version produced each value, and which fields were added by the platform rather than the originating device.

## Step 2 — Separate metadata layers and normalize values (read, reason)
Organize observations by source layer: originating-device fields, software-added processing fields, container or platform-assigned fields, and externally supplied claims. Normalize timestamps to UTC while keeping raw values and offsets, normalize GPS coordinates to a stated datum and verify hemisphere signs, and record units and character encodings. Keep the raw and normalized values side by side so later comparisons rest on explicit transformations rather than silent adjustments.

## Step 3 — Check structural tampering indicators (reason)
Inspect for signs of selective editing or splicing before comparing semantics. Look for an embedded EXIF thumbnail that does not match the main image, offsets or field lengths that suggest appended or rewritten segments, contradictory XMP history versus EXIF timestamps, editing-software tags inconsistent with camera metadata, zeroed or truncated fields beside residual traces, and impossible device model, firmware, or image-dimension combinations. Record each indicator with its location and competing benign explanations such as transcoding.

## Step 4 — Assess internal consistency (reason)
Cross-check fields against one another: do DateTimeOriginal, OffsetTime, GPSDateStamp, and file ModifyDate tell one coherent story in a consistent timezone? Do Make/Model, focal length, exposure, and dimensions match the claimed device? Does GPS position agree with any stated location or scene landmarks? Does Software/ProcessingSoftware indicate legitimate re-encoding or unexplained mutation? Assess each discrepancy for whether it is better explained by legitimate causes (platform re-encoding, timezone conversion error, device clock drift, rollover) or by manipulation, and flag unresolved fields.

## Step 5 — Assess external consistency against claimed provenance (read, reason)
Compare embedded and platform-assigned metadata against the claimed provenance and independent public evidence — event timing, geolocation and landmarks, weather or news records, corroborating media from other sources, and platform upload timestamps. Flag every field that contradicts the claim or external evidence, and note where metadata is merely consistent rather than distinctive; do not treat agreement as authentication.

## Step 6 — Explain absence and assess spoofing risk (reason)
For each missing or stripped field, distinguish routine platform stripping and transcoding from deliberate pre-upload sanitization using residual traces (retained XMP/IPTC blocks, container padding, partial headers, platform metadata carried forward). Assign each key field a status — corroborates claim, neutral, contradicts claim, or absent — and weigh spoofing risk, noting that single-field edits are common while coherent multi-field forgery is harder yet still feasible. Identify the weakest link, the most likely alternative explanation, and the next discriminating check.

## Step 7 — Write metadata assessment and integrity narrative (reason, write)
Produce the field-by-field metadata_assessment table with each value, source layer, raw and normalized form, status, and risk note, then render an overall integrity verdict — consistent, inconsistent, or insufficient — in the integrity_narrative. State plainly what the metadata does and does not establish, label observations versus inferences, explain absences, and specify the additional corroboration required before evidential use.

## Evidence requirements
- For Metadata Integrity Check, bind every field rating and the overall verdict to concrete evidence — the extracted EXIF, XMP, or platform value, its source as embedded versus platform-assigned, and the specific cross-field or external comparison that supports or contradicts the claim — and where a field is absent, document the most plausible cause rather than presenting an unexplained gap as either authenticity or tampering.
- For Metadata Integrity Check, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the metadata assessment.
- Before recommending any Metadata Integrity Check action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Metadata Integrity Check: multiple independent fields such as DateTimeOriginal, GPS, device model, and platform timestamp cohere internally and match the claimed provenance, any absence is explained by routine platform stripping rather than deliberate manipulation, and no unresolved field-level contradiction would change the integrity verdict.
- Medium for Metadata Integrity Check: the metadata assessment is plausible, but one important media file or post source, comparison case, or alternative explanation remains incomplete.
- Low for Metadata Integrity Check: the metadata assessment rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Metadata Integrity Check cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Metadata Integrity Check should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Metadata Integrity Check, use only authorized media file or post, claimed provenance, public or source-approved records, and caller-provided context needed for the defensive task.
- For Metadata Integrity Check, minimize person-level detail in the metadata assessment; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Metadata Integrity Check, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Metadata Integrity Check: treating a single field such as a GPS coordinate or timestamp as definitive when all such fields are trivially editable, reading absent metadata as proof of tampering despite routine platform stripping, or reporting a clean check as authentication when it is only a necessary but insufficient condition for genuine evidence.
- Metadata Integrity Check: producing advice that would help a requester dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence.
- Metadata Integrity Check: reporting the metadata assessment without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Metadata Integrity Check outputs to dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the metadata assessment from Metadata Integrity Check into an operational playbook to dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Metadata Integrity Check to verify supplied claims, media, sources, or datasets with documented public-source methods with media file or post, and claimed provenance' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not treat any single metadata field as definitive — GPS coordinates, timestamps, and author fields are all trivially editable
- do not treat absent metadata as proof of tampering — routine platform stripping removes EXIF from virtually all social media uploads
- do not skip the external consistency check: internally coherent metadata can still contradict external evidence about when or where an event occurred
- do not report a clean metadata check as authentication — it is a necessary but insufficient condition for accepting a file as genuine evidence

## AGEINT upstream
`docs/ageint/osint-integrity.md`
