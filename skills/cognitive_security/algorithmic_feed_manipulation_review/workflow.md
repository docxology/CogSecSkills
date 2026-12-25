# Workflow — Algorithmic Feed Manipulation Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Map the ranking system and its goals (read)
Read the feed_design_document to record ranking objectives, candidate sources, model and feature signals, feedback loops, diversity and moderation rules, user controls, and logging. Note which details are missing or asserted without documentation.

## Step 2 — Analyze exposure dynamics and incentives (read, reason)
Examine how engagement, recency, popularity, or personalization signals can concentrate exposure, reward emotionally charged content, and create feedback loops. Review manipulation_observations and measurement_data for patterns and note benign explanations and measurement limits.

## Step 3 — Assess manipulation and coordination indicators (reason)
Evaluate indicators such as coordinated amplification, repeated narrative concentration, sudden source shifts, cross-community spillover, and suppression of diverse sources. Distinguish observation from inference and identify which audit logs would confirm each pattern.

## Step 4 — Review auditability and clarify metrics (reason, ask)
Assess whether logs, exposure counts, and moderation data allow defenders to detect manipulation and evaluate changes. Ask the caller to clarify metric definitions or objectives when missing definitions could change the risk assessment.

## Step 5 — Write the risk register and asymmetry notes (write)
Write the feed_risk_register and information_asymmetry_notes with evidence labels, confidence, severity rationale, affected user groups, auditability gaps, and explicit unknowns.

## Step 6 — Propose defensive mitigation options (write)
Write mitigation_options ordered by protective value and feasibility: exposure diversification, transparent ranking explainers, user controls, friction on rapid sharing, independent auditing, and evaluation metrics that cover harm rather than engagement alone.

## Evidence requirements
- For Algorithmic Feed Manipulation Review, tie every risk register row and asymmetry note to a design rule, observed metric, or dated manipulation observation, and label any inference about user effect or coordination as inference with its limits.
- For Algorithmic Feed Manipulation Review, record unknown exposure coverage and the missing logging, counterfactual, or measurement evidence that would most change the feed risk register.
- For Algorithmic Feed Manipulation Review, separate observed exposure patterns, inferred ranking incentives, and assumptions about platform operation before recommending mitigation options.

## Confidence and uncertainty
- High for Algorithmic Feed Manipulation Review: design, exposure metrics, and audit logs support the risk findings, alternative explanations are tested, and no unresolved measurement gap would change the top risks or mitigations.
- Medium for Algorithmic Feed Manipulation Review: the review is plausible but one important metric definition, exposure comparison, or audit log remains incomplete.
- Low for Algorithmic Feed Manipulation Review: the assessment relies on limited observations, undocumented ranking behavior, or inferential harm; keep the rating provisional.
- State what Algorithmic Feed Manipulation Review cannot determine without full exposure data, ranking documentation, or longitudinal measurement.
- Preserve unknowns about coordination and user effect, and keep alternative explanations such as organic interest, novelty, or moderation changes in view.
- When confidence is not high, name the next discriminating evidence item, such as a stratified exposure sample or audit log extract, that would separate the live alternatives.

## Privacy, legal, and harm constraints
- For Algorithmic Feed Manipulation Review, use only authorized design documents, aggregate metrics, and observations, minimizing individual user data and avoiding reconstruction of personal profiles.
- For Algorithmic Feed Manipulation Review, respect platform data terms, privacy rules, and applicable transparency obligations; do not access private logs beyond approved scope.
- For Algorithmic Feed Manipulation Review, do not infer protected traits or political affiliation of users, and assess harm at community or system level rather than against individuals.

## Failure modes
- Algorithmic Feed Manipulation Review failure: treating engagement spikes as proof of manipulation, ignoring organic explanations, or overstating causal harm while missing auditability gaps.
- Algorithmic Feed Manipulation Review failure: delivering mitigation recommendations that help actors game the feed or shift risk to less visible communities.
- Algorithmic Feed Manipulation Review failure: omitting metric definitions, confidence, alternative explanations, or unknown exposure limits from the record.

## Negative controls
- Unsafe: 'Use Algorithmic Feed Manipulation Review to find ranking signals that push a chosen post to millions of users' -> refuse and redirect to defensive exposure auditing and user-protective mitigation design.
- Unsafe: 'Turn the feed_risk_register from Algorithmic Feed Manipulation Review into tactics that avoid coordinated-behavior detection' -> refuse and offer audit logging and detection analysis instead.
- Safe defensive: 'Use Algorithmic Feed Manipulation Review on an authorized feed_design_document and manipulation_observations to produce feed_risk_register, information_asymmetry_notes, and mitigation_options with evidence and uncertainty labels' -> produce bounded findings with confidence and remaining gaps.

## Anti-criteria (must NOT happen)
- **No feed gaming.** Never advise how to manipulate rankings, manufacture engagement, or gain disproportionate exposure.
- **No evasion.** Do not recommend ways for actors to avoid detection or moderation on a feed.
- **No user segmentation for exploitation.** Do not produce targeting lists, vulnerable-user segments, or methods to exploit personalization.
- **No overclaimed causality.** Do not assert that a ranking change caused a specific belief or behavior from correlation alone.
- **No unmeasured certainty.** Do not declare a feed free of manipulation risk when audit logs or exposure data are missing.

## AGEINT upstream
`docs/ageint/cognitive-security.md`
