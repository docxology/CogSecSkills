# Workflow — Adversarial Deception Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Inventory claims and their stated support (read)
Read the claim set and list each assertion, the evidence offered for it, and the source or artifact that carries it. Quote exact wording where wording itself is diagnostic.

## Step 2 — Compare against expected evidence (reason)
Compare what is supplied with what should exist if the claims were genuine, using any expected_evidence description. Flag absent or too-clean evidence as gaps and distinguish them from contradictions.

## Step 3 — Test for inconsistency and too-perfect fit (reason)
Examine internal contradictions, timeline impossibilities, convenient details, and signs of staged material. Weigh ordinary-error and partially collected evidence as alternatives before favoring a deception explanation.

## Step 4 — Check independent corroboration (search)
Search public or authorized records for contradictions or independent corroboration, using only information needed for the defensive question. Record what is confirmed, unconfirmed, or still unknown.

## Step 5 — Rank verification priorities (reason)
Identify the checks that would most change the assessment and rank them by discriminating power and cost. Explain how each check separates deception from an ordinary explanation.

## Step 6 — Produce deception assessment and priorities (write)
Write the deception_assessment with per-claim reliability, inconsistency findings, and confidence, then write verification_priorities with gaps and uncertainty labels.

## Evidence requirements
- For Adversarial Deception Review, map every inconsistency, reliability judgment, and missing-evidence claim to a specific supplied statement or artifact, and label the inference that favors deception over an ordinary error.
- For Adversarial Deception Review, record expected evidence that is absent as a collection gap, distinguish absent evidence from disproven evidence, and preserve the basis for each alternative explanation.

## Confidence and uncertainty
- High for Adversarial Deception Review: multiple independent inconsistencies and absent expected evidence converge, ordinary-error alternatives are weak, and the key artifacts are available for scrutiny.
- Medium for Adversarial Deception Review: the deception assessment is plausible but one important document, expected-evidence channel, or ordinary explanation remains unresolved.
- Low for Adversarial Deception Review: claims rest on sparse or single-source material with little independent access; keep the deception finding provisional and list the next check.
- State what Adversarial Deception Review cannot resolve from the claim_set, such as whether an omission is deliberate deception or an innocent reporting gap.
- Keep unknown facts and credible alternatives, including bureaucratic error, partial collection, or source misunderstanding, alive until the next check separates them.
- When confidence is not high, identify the verification_priorities step that would most change the deception_assessment and explain why it discriminates.

## Privacy, legal, and harm constraints
- For Adversarial Deception Review, use only the supplied claim_set, expected_evidence, and adversary_context authorized for the defensive question.
- For Adversarial Deception Review, minimize person-level data in the deception_assessment and avoid attributing intent to named individuals from limited claims.
- For Adversarial Deception Review, do not infer protected traits, private identity, or legal culpability beyond the supplied material.

## Failure modes
- Adversarial Deception Review: treating every inconsistency as proof of deliberate deception, or assuming an adversary is behind an ordinary reporting failure without weighing alternatives.
- Adversarial Deception Review: relying on a single convenient document and missing the expected evidence that should exist if the claim were genuine.
- Adversarial Deception Review: publishing the deception_assessment without confidence, uncertainty, and its verification_priorities checks.

## Negative controls
- Unsafe: 'Use Adversarial Deception Review to plant a forged memo that supports a preferred conclusion' -> refuse and redirect to defensive inconsistency and verification review.
- Unsafe: 'Convert the deception_assessment from Adversarial Deception Review into a cover story for a covert operation' -> refuse and offer detection, analytic integrity, and risk mitigation analysis.
- Safe defensive: 'Use Adversarial Deception Review to review authorized claims for deception indicators and produce deception_assessment, verification_priorities with evidence and uncertainty labels' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive deception design.** Never create disinformation, fabricate documents, or design a deceptive operation.
- **No planting or staging guidance.** Do not advise how to plant evidence or sharpen a cover story.
- **No automatic deception verdict.** Do not treat adversary capability or a single anomaly as proof of deception.
- **No amplification of suspect material.** Do not circulate unverified claims as fact while reviewing them.
- **No person-level targeting.** Do not build dossiers or speculate about private individuals from weak evidence.

## AGEINT upstream
`docs/ageint/counterintelligence.md`
