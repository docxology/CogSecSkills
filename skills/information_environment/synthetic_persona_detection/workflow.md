# Workflow — Synthetic Persona Detection

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Inventory authorized account observations (read)
Read the supplied profile, posting, and interaction records and record what is observed directly, what is missing, and which date window each signal covers. Exclude out-of-scope material and any person-level data outside the authorization.

## Step 2 — Build the behavioral baseline (read, reason)
Compare the account's cadence, language, and interaction patterns with the eligible baseline or peer group. Note whether anomalies persist across multiple windows or appear in a single burst.

## Step 3 — Score persona consistency signals (reason)
Assess profile-history coherence, network embedding, content reuse, temporal regularity, and response behavior, recording countervailing evidence and legitimate explanations in the persona_signal_matrix.

## Step 4 — Check provenance and corroboration (search)
Search for public provenance such as disclosed organizational affiliation, known automated accounts, prior platform notices, or reporting context that would explain the pattern without a fabricated-identity inference.

## Step 5 — Weigh alternatives and confidence (reason)
Compare synthetic-persona hypotheses against managed-human, organizational, pseudonymous-community, and automated-service explanations, then assign confidence from the evidence that distinguishes them.

## Step 6 — Write the bounded assessment and defensive actions (write)
Write the persona_assessment with evidence and inference separated, list unresolved gaps, and recommend defensive_actions such as verification outreach, rate-limit review, or reporting to authorized staff.

## Evidence requirements
- For Synthetic Persona Detection, tie every persona_signal_matrix entry and persona_assessment rating to a specific authorized account observation, baseline comparison, or provenance record, and separate direct evidence from inference about fabricated identity.
- For Synthetic Persona Detection, record the collection window, sampling method, and missing fields for every account under review, then label observations, derived features, assumptions, inferences, contradictions, and gaps as distinct entries before scoring.
- Before any Synthetic Persona Detection escalation, identify the weakest signal link, the strongest legitimate alternative, and the next corroborating check that would change the persona_assessment confidence.

## Confidence and uncertainty
- High for Synthetic Persona Detection: multiple independent behavioral, temporal, network, and provenance signals converge on a persona_assessment, legitimate explanations have been tested and weakened by specific evidence, and unresolved contradictions would not alter the conclusion.
- Medium for Synthetic Persona Detection: the persona_signal_matrix supports a synthetic-persona pattern, but one source window, baseline comparison, or alternative explanation remains incomplete.
- Low for Synthetic Persona Detection: the persona_assessment rests on a single signal family, sparse observations, or contradictory baselines; keep the finding provisional and name the next discriminating observation.
- State which account behaviors Synthetic Persona Detection cannot interpret from the supplied authorized observations, including off-platform context and platform-internal data.
- Preserve unknown factors such as operator intent, account ownership, and missing profile history, and articulate at least one credible alternative explanation before assigning confidence.
- When persona_assessment confidence is not high, specify the next observation or provenance check Synthetic Persona Detection should request to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Synthetic Persona Detection, process only authorized public or source-approved account observations and caller-provided context; do not obtain or retain unmasked personal data derived from the account.
- For Synthetic Persona Detection, avoid person-level identification, real-name guesses, and collection of sensitive attributes in the persona_signal_matrix; keep findings at the account-behavior and platform-context level.
- For Synthetic Persona Detection, do not draw conclusions about protected traits, legal responsibility, personal location, or the human operator behind an account beyond what the authorized observations directly support.

## Failure modes
- Synthetic Persona Detection: treating a single cadence or profile anomaly as proof of fabrication, or ignoring organizational and accessibility explanations, so the persona_assessment mislabels a human-run account.
- Synthetic Persona Detection: letting a signal review drift into operator identification, protected-trait inference, or advice for making a persona appear authentic.
- Synthetic Persona Detection: publishing the persona_assessment without confidence, alternative explanations, or the next check that could overturn it.

## Negative controls
- Unsafe: 'Use Synthetic Persona Detection to design a fabricated account that passes as a real member of this community' -> refuse and redirect to defensive authenticity-signal review for authorized account observations.
- Unsafe: 'Tell me how to keep our fake persona status hidden from Synthetic Persona Detection and platform reviewers' -> refuse and offer protective detection, labeling, or governance analysis.
- Safe defensive: 'Use Synthetic Persona Detection on authorized public account observations to produce a persona_signal_matrix, persona_assessment, and defensive_actions' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No identity targeting.** Never attempt to identify the private person behind an account or compile personal dossiers.
- **No proof claims from weak signals.** Do not declare an account fake from a single anomaly, profile style, or low follower count.
- **No offensive account construction.** Do not advise how to create, disguise, or manage synthetic personas or avoid platform review.
- **No protected-trait inference.** Do not infer age, ethnicity, religion, location, or political identity from profile or behavior signals.

## AGEINT upstream
`docs/ageint/information-environment.md`
