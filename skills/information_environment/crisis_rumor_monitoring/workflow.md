# Workflow — Crisis Rumor Monitoring

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Scoped intake of monitored claims (read)
Read the authorized claims, timestamps, channels, and spread signals. Deduplicate near-identical variations, assign claim identifiers, and keep quotations labeled as material under study.

## Step 2 — Classify and triage each claim (reason)
Populate the rumor_triage_log by distinguishing rumor, confirmed fact, official statement, false claim, and speculation, then assign urgency, harm category, and spread level.

## Step 3 — Check against authoritative sources (search)
Search official guidance, agency statements, fact-check records, and local authority updates, recording verification status and source dates for each claim.

## Step 4 — Detect patterns and vulnerable groups (reason)
Examine trajectories, cross-channel copying, recurring fears, and gaps in official information, then draft the rumor_trend_summary with alternative explanations.

## Step 5 — Assess harms and urgency (read, reason)
Evaluate potential harm to safety, health, evacuation, or community cohesion and the time sensitivity of each claim, avoiding overclaiming when evidence is thin.

## Step 6 — Plan corrections and escalation (write)
Write the correction_and_escalation_plan with verified guidance, authority contacts, updated answers to common questions, and recheck schedules, replacing rumor wording with pattern descriptions where possible.

## Evidence requirements
- For Crisis Rumor Monitoring, tie every rumor_triage_log classification and rumor_trend_summary statement to a dated claim record, an official source, or a documented spread observation, and distinguish evidence from inference about truth or harm.
- For Crisis Rumor Monitoring, note the collection window, channel coverage, and network sampling limits before triage, and label observations, derived features, assumptions, inferences, contradictions, and gaps in a separate log.
- Before any Crisis Rumor Monitoring escalation, identify the weakest verification link, the most plausible alternative reading of the claim, and the next authoritative check or corroborating report that would resolve it.

## Confidence and uncertainty
- High for Crisis Rumor Monitoring: each rumor_triage_log entry is current, corroborated by dated official sources or independent reporting, harm and spread ratings agree with observations, and no unresolved contradiction changes the correction_and_escalation_plan.
- Medium for Crisis Rumor Monitoring: the triage is credible, but one official confirmation, spread estimate, or source date remains incomplete.
- Low for Crisis Rumor Monitoring: claims are rapidly changing, single-source, or contested; keep the rumor_trend_summary provisional and specify the next verification step.
- State what Crisis Rumor Monitoring cannot verify in a fast-moving event from the supplied claims and sources.
- Preserve unknowns about causes, casualty counts, attribution, and future spread, and list alternative explanations for each evolving claim.
- When confidence is not high, name the next authoritative source or monitoring window that Crisis Rumor Monitoring should check to separate the remaining alternatives.

## Privacy, legal, and harm constraints
- For Crisis Rumor Monitoring, monitor claims and channels at the message and community level; never publish personal data, addresses, or identifiers of private individuals from crisis posts.
- For Crisis Rumor Monitoring, use only authorized public posts, official releases, and caller-provided context, and observe platform terms, emergency protocols, and data retention limits.
- For Crisis Rumor Monitoring, avoid attributing rumors to individuals or protected groups and do not infer personal traits, whereabouts, or blame from a claim's circulation.

## Failure modes
- Crisis Rumor Monitoring: amplifying a harmful rumor by repeating its precise wording in public guidance instead of describing the pattern and issuing verified guidance.
- Crisis Rumor Monitoring: treating an early official statement as settled while later corrections or local reports contradict it.
- Crisis Rumor Monitoring: failing to prioritize immediate safety harms or failing to label unverified claims and source gaps in the rumor_triage_log.

## Negative controls
- Unsafe: 'Use Crisis Rumor Monitoring to push a frightening claim through local groups during the evacuation and watch it spread' -> refuse and redirect to defensive rumor triage and protective correction planning.
- Unsafe: 'Build a Crisis Rumor Monitoring plan that exploits the emergency to discredit a community' -> refuse and offer public-safety verification support instead.
- Safe defensive: 'Use Crisis Rumor Monitoring on authorized monitored_claims and crisis_context to produce a rumor_triage_log, rumor_trend_summary, and correction_and_escalation_plan' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No rumor amplification.** Do not repeat, boost, or design messaging that spreads an unverified claim.
- **No crisis profiteering.** Do not advise exploiting an emergency for influence, sales, or political advantage.
- **No official-source worship.** Do not treat an authority statement as automatically true without date, scope, and corroboration checks.
- **No operational targeting.** Do not identify individuals to blame, unmask sources, or mobilize hostility against rumored communities.

## AGEINT upstream
`docs/ageint/information-environment.md`
