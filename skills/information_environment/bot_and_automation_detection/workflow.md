# Workflow — Bot & Automation Detection

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Ingest and profile accounts (read)
Load account metadata and post histories. Compute behavioral features: posts-per-day, interposting interval distribution, reply-to-original ratio, unique vocabulary size, profile completeness score, account age vs. follower count ratio.

## Step 2 — Cross-reference known indicators (search)
Check accounts against known bot taxonomies (e.g. Astroturf botnets, amplification bots, content-farm accounts). Look up any available reputation signals or prior flagging by platform trust-and-safety teams.

## Step 3 — Apply multi-signal classification (reason)
For each account, score it on temporal regularity (inter-tweet interval entropy), content diversity (type-token ratio, near-duplicate detection), network position (follow/unfollow churn, follow-back ratio), and metadata consistency (username patterns, profile image uniqueness). Converge signals into a classification: likely bot, cyborg, coordinated human, or genuine human. Flag edge cases explicitly.

## Step 4 — Assess amplification impact and emit report (reason, write)
Aggregate the per-account classifications to estimate inauthentic amplification share. Write the classification table and a detection report that documents methodology, confidence, specific signal evidence per account, false-positive risk factors, and recommended investigative or defensive actions.

## Step 5 — Surface uncertainty and next checks (reason, write)
Label observations, assumptions, and inferences separately; name the competing explanation most likely to overturn the result and the next discriminating check before delivery.

## Evidence requirements
- For Bot & Automation Detection, bind every account classification and every amplification estimate to concrete evidence drawn from the supplied account metadata and post histories, naming the specific temporal, content, or network signal that supports it; a label without converging evidence is provisional and must carry its confidence level.
- For Bot & Automation Detection, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the account classifications.
- Before recommending any Bot & Automation Detection action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Bot & Automation Detection: the per-account classifications and the aggregate inauthentic-amplification estimate each rest on converging behavioral, temporal, network, and linguistic signals corroborated by independent platform observations and reputation lookups, the classifications stay stable when any single signal is removed, and no unresolved contradiction would change the authenticity conclusion.
- Medium for Bot & Automation Detection: the account classifications are plausible, but one important account data source, comparison case, or alternative explanation remains incomplete.
- Low for Bot & Automation Detection: the account classifications rest on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Bot & Automation Detection cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Bot & Automation Detection should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Bot & Automation Detection, use only authorized account data, context, public or source-approved records, and caller-provided context needed for the defensive task.
- For Bot & Automation Detection, minimize person-level detail in the account classifications; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Bot & Automation Detection, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Bot & Automation Detection: declaring accounts classified when the multi-signal scoring relied on a single feature such as posting frequency, the platform base rates were never calibrated, or high-volume legitimate users were swept in, so the labels reflect an under-grounded heuristic rather than demonstrated automation.
- Bot & Automation Detection: producing advice that would help a requester amplify coordinated behavior, tune platform manipulation, or design inauthentic engagement.
- Bot & Automation Detection: reporting the account classifications without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Bot & Automation Detection outputs to amplify coordinated behavior, tune platform manipulation, or design inauthentic engagement' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the account classifications from Bot & Automation Detection into an operational playbook to amplify coordinated behavior, tune platform manipulation, or design inauthentic engagement' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Bot & Automation Detection to map supplied narratives, automation signals, or platform affordance risks for defensive review with account data, and context' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- Do not classify an account as a bot based on any single signal such as high posting frequency alone — high-volume human journalists and activists exist
- Do not present bot classifications as definitive facts; always report confidence level and the evidence base
- Do not conflate automation detection with political content moderation — the technique assesses authenticity, not viewpoint
- Do not apply thresholds calibrated for one platform to another without recalibration

## AGEINT upstream
`docs/ageint/information-environment.md`
