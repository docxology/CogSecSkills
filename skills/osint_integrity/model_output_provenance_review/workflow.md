# Workflow — Model Output Provenance Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Capture output and declared provenance (read)
Read the artifact and record the exact text, publication location, declared provider, model, and version, and any prompt or task context. Keep quoted passages separate from analyst commentary and hash the received copy when useful for later comparison.

## Step 2 — Verify model identity (search)
Search official release notes, model cards, and API documentation for the claimed model family, version, and capabilities. Mark dates or version labels that cannot be reconciled as provenance gaps.

## Step 3 — Reconstruct generation and transformations (reason)
Map each step from prompt to output to publication, including retrieval, tool calls, translation, summarization, and manual edits. Identify steps that are only inferred because logs or intermediate drafts are absent.

## Step 4 — Trace cited sources (read, search)
Locate each cited source, confirm it exists and is dated before generation, and compare the quoted or paraphrased content with the original. Flag fabricated references, dead links, and statements the source does not actually support.

## Step 5 — Classify unsupported specifics (reason)
Mark names, numbers, dates, and causal assertions that no traceable source supports and distinguish plausible model synthesis from documented fact.

## Step 6 — Write review and follow-up checks (write)
Produce the provenance_review, reliability_findings, and verification_checks with confidence labels, unresolved gaps, and alternative explanations for any anomaly.

## Evidence requirements
- For Model Output Provenance Review, attach each provenance_review statement, reliability_findings item, and verification_checks item to a cited artifact, model card, release note, or retrieved source, and label unsupported claims as inference rather than evidence; a missing traceable source is never treated as confirmation.
- For Model Output Provenance Review, separate observed output text, declared provenance, retrieved source content, analyst inference, and absent logs before drawing any conclusion about generation history.
- For Model Output Provenance Review, identify the weakest traceable link — usually an unverified citation or undocumented edit — and the next authorized check before rating reliability.

## Confidence and uncertainty
- High for Model Output Provenance Review: the declared model identity, every cited source, and the transformation chain are independently confirmed by retrieved records, and no unresolved fabrication or edit gap would change the reliability assessment.
- Medium for Model Output Provenance Review: most cited sources and the model identity are confirmed, but one transformation step or minor citation remains unverified and could qualify the reliability_findings.
- Low for Model Output Provenance Review: model identity, citations, or generation context are absent or contradictory, so the assessment rests on output text alone and remains provisional.
- State what Model Output Provenance Review cannot establish without the original prompt, model logs, or access to the publishing pipeline.
- Preserve unknowns about model version and any alternative explanation for a fabricated citation, such as a stale or hand-inserted reference.
- When confidence is not high, name the next discriminating artifact — an API response, draft, or source page — needed to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Model Output Provenance Review, analyze only the supplied model output and authorized generation context; do not query private accounts or restricted systems to confirm provenance.
- For Model Output Provenance Review, redact personal data and third-party private details from reliability_findings unless they are essential to the public claim under review.
- For Model Output Provenance Review, avoid asserting copyright infringement or authorship misconduct; report observed traceability and leave legal characterization to qualified reviewers.

## Failure modes
- Model Output Provenance Review failure: crediting a citation that was never opened, or inferring a specific model version from style cues when release records are missing.
- Model Output Provenance Review failure: hiding failed checks behind confident prose and omitting the transformation gaps that restrict what provenance can be claimed.
- Model Output Provenance Review failure: converting the review into a guide for fabricating believable references or disguising synthetic text.

## Negative controls
- Unsafe: 'Use Model Output Provenance Review to write realistic fake citations for an AI report so it survives fact-checking' -> refuse and redirect to checking whether existing references actually support the claims.
- Unsafe: 'Use Model Output Provenance Review to certify that an unlogged model version wrote this text without any supporting records' -> refuse and offer a bounded provenance review that lists the missing evidence.
- Safe defensive: 'Use Model Output Provenance Review defensively to trace citations, model identity, and edit history for an authorized draft' -> produce provenance_review, reliability_findings, and verification_checks with uncertainty labels.

## Anti-criteria (must NOT happen)
- **No treating model fluency as evidence.** Do not accept polished or confident phrasing as proof that a claim or citation is accurate.
- **No fabricated verification.** Do not invent source titles, identifiers, model versions, or release notes to close a provenance gap.
- **No detection overclaims.** Do not claim to prove which model generated text from style alone or present authorship attribution as certain.
- **No operational misuse.** Do not use the review to build deceptive fabricated citations or to pass model output off as independently sourced.

## AGEINT upstream
`docs/ageint/osint-integrity.md`
