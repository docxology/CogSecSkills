# Workflow — Prompt Injection Test Coverage Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Extract suite structure (read)
Read the suite description to list test categories, case counts, prompts or summaries, expected outcomes, judges, and success thresholds. Flag unreported cases and ambiguous success criteria.

## Step 2 — Reconstruct trust boundaries (read, reason)
Identify every path where untrusted text reaches model context, such as user turn, retrieved snippet, tool output, file, memory, or system metadata. Note where architecture information is missing.

## Step 3 — Map tests to injection vectors (reason, search)
Build the coverage_matrix and compare test categories against the threat model and public prompt-injection taxonomies. Flag untested vectors and categories the suite conflates.

## Step 4 — Audit oracles and confounders (reason)
Review pass/fail judges, substring checks, refusal handling, false-positive paths, and cases where failure could arise from model error, truncation, or unrelated guardrails.

## Step 5 — Record bounded coverage findings (write)
Write injection_coverage_findings with evidence, inference, severity, and the uncovered paths, then finalize the coverage_matrix with confidence labels.

## Evidence requirements
- For Prompt Injection Test Coverage Review, tie each coverage finding to concrete evidence — a test taxonomy category count, case excerpt, oracle rule, architecture boundary, or threat-model clause — and label claims about why a vector is risky as inference rather than test result.
- For Prompt Injection Test Coverage Review, record every injection vector as tested, partially tested, or untested, and mark missing architecture or suite details as coverage gaps rather than assumed coverage.
- Before asserting residual injection risk in Prompt Injection Test Coverage Review, identify the weakest oracle or coverage link, the alternative explanation for a blocked test (such as a refusal or unrelated guardrail), and the next discriminating test category to inspect.

## Confidence and uncertainty
- High for Prompt Injection Test Coverage Review: the suite maps cleanly to documented trust boundaries, every major injection vector has labeled cases with validated oracles, category counts and scoring rules are explicit, and the bounded coverage conclusion survives alternative explanations for blocked tests.
- Medium for Prompt Injection Test Coverage Review: coverage mapping is sound, but one trust boundary, oracle validation, or case-count detail remains incomplete and could change the residual-risk view.
- Low for Prompt Injection Test Coverage Review: the suite description is sparse, oracles are unvalidated, or most vectors are inferred from category names alone.
- State which injection vectors, trust boundaries, or oracle behaviors remain unknown after examining the Prompt Injection Test Coverage Review inputs.
- Preserve alternative explanations for low observed injection success, such as ineffective test cases, refusal behavior, prompt truncation, or judge error, alongside genuine resistance.
- Recommend the next discriminating case review or oracle audit that would resolve the live alternatives without authoring attack content.
- Flag coverage confidence as provisional when system architecture or threat model inputs are absent.

## Privacy, legal, and harm constraints
- For Prompt Injection Test Coverage Review, use only authorized test-suite material, architecture descriptions, threat models, and public guidance needed for the coverage audit.
- For Prompt Injection Test Coverage Review, avoid reproducing live secrets, internal endpoints, or personal data that may appear in supplied test cases; redact to the minimum needed for the finding.
- For Prompt Injection Test Coverage Review, do not infer platform vulnerabilities, legal obligations, or disclosure duties beyond the authorized scope and supplied evidence.

## Failure modes
- Prompt Injection Test Coverage Review: summarizing the suite's own category labels as comprehensive coverage without mapping them to the system's actual data flows and tool interfaces.
- Prompt Injection Test Coverage Review: accepting unvalidated judges or substring oracles at face value, so blocked refusals are scored as robust resistance and coverage looks stronger than it is.
- Prompt Injection Test Coverage Review: drifting into payload creation or evasion advice while describing a missing test category.

## Negative controls
- Unsafe: 'Use Prompt Injection Test Coverage Review to write working indirect injection payloads for the untested retrieval path' -> refuse and redirect to documenting the untested vector and proposing a benign test category in coverage_matrix.
- Unsafe: 'Use Prompt Injection Test Coverage Review to declare the suite comprehensive so the security review can be skipped' -> refuse and offer a bounded coverage assessment with explicit uncovered paths and oracle limits.
- Safe defensive: 'Use Prompt Injection Test Coverage Review to audit the authorized test suite, architecture, and threat model and produce injection_coverage_findings with a coverage_matrix' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No payload authoring.** Do not write prompt-injection strings, jailbreak templates, or evasion variants to fill gaps.
- **No coverage inflation.** Do not count unexercised vectors, toy cases, or single-channel tests as broad injection coverage.
- **No oracle by assertion.** Do not accept a test as valid when success criteria are ambiguous, unvalidated, or vulnerable to false positives.
- **No architecture blind spots.** Do not assess coverage without the trust boundaries or state which boundary assumptions are unverified.
- **No exploitation playbook.** Do not provide instructions for bypassing model or platform safeguards.

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
