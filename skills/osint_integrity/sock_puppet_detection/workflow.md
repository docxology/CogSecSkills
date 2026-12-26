# Workflow — Sock-Puppet Detection

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Collect account baseline data (read)
Gather all accessible account data: creation date, name/username change history, profile image, bio, posting history (volume, times, topics), follower/following counts and growth curve, and interaction patterns (what is retweeted, who is tagged). For each field, note whether it is present and plausible. Archive the data immediately — sock puppet accounts are often deleted after detection.

## Step 2 — Run cross-platform and image lookups (web)
Reverse-image search the profile picture for use on other platforms or in stock photo databases. Search usernames and display names across platforms. Check whether the account cross-posts to other platforms with different claimed identities. Look up the account in third-party follower-audit tools that surface bot-like follower ratios. Query any available coordinated-inauthentic-behavior databases (e.g., Stanford Internet Observatory takedown archives, DFRLab datasets).

## Step 3 — Apply indicator framework (reason)
Evaluate the account against the four indicator classes: (1) Behavioral — posting pace above human sustainable rates (>100 posts/day sustained), near-zero original content, single-topic monoculture; (2) Temporal — account created shortly before the narrative it promotes became prominent, activity concentrated in non-local hours for the claimed location; (3) Network — follower-to-following ratio consistent with purchased followers, follower acquisition in unnatural discrete batches, interaction cluster that overlaps with other suspected inauthentic accounts; (4) Identity and content — profile image identified as AI-generated or stock photo, biographic details internally inconsistent, language register inconsistent with claimed nationality or profession. Record each indicator as present, absent, or unknown.

## Step 4 — Synthesize verdict and disposition (reason, write)
Assess how many indicator classes are flagged and whether the pattern is better explained by inauthenticity or by plausible authentic behavior (e.g., a political activist posting intensely during a crisis). Consider alternative explanations: a lone real person who posts obsessively is different from a coordinated network even if surface indicators overlap. Assign a confidence tier. Write the inauthenticity report documenting each flagged indicator, alternative explanations considered, the confidence verdict, and a recommended disposition (flag for platform reporting, exclude from analysis, or continue monitoring).

## Step 5 — Surface uncertainty and next checks (reason, write)
Label observations, assumptions, and inferences separately; name the competing explanation most likely to overturn the result and the next discriminating check before delivery.

## Evidence requirements
- For Sock-Puppet Detection, tie every flagged indicator in the assessment to concrete evidence — the archived creation date, posting-pace data, follower-growth curve, reverse-image result, or interaction-cluster overlap that supports it — record alternative explanations considered, and treat account signals as support for a hypothesis rather than a definitive identification, because an unsupported inauthenticity label is speculation, not evidence.
- For Sock-Puppet Detection, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the indicator assessment.
- Before recommending any Sock-Puppet Detection action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Sock-Puppet Detection: indicators converge across the behavioral, temporal, network, and content classes rather than resting on any single signature, the account is compared against an authentic baseline from the same community, alternative explanations such as an obsessive lone real user are weighed and excluded, and no unresolved contradiction would change the inauthenticity verdict.
- Medium for Sock-Puppet Detection: the indicator assessment is plausible, but one important account identifier source, comparison case, or alternative explanation remains incomplete.
- Low for Sock-Puppet Detection: the indicator assessment rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Sock-Puppet Detection cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Sock-Puppet Detection should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Sock-Puppet Detection, use only authorized account identifier, platform, related accounts, public or source-approved records, and caller-provided context needed for the defensive task.
- For Sock-Puppet Detection, minimize person-level detail in the indicator assessment; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Sock-Puppet Detection, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Sock-Puppet Detection: labelling an account inauthentic from one indicator such as high posting volume or a stock-looking photo, conflating automation with inauthenticity, or publishing operator attribution from behavioral OSINT alone, so a hypothesis is mistaken for identification and legitimate adversarial speech risks being suppressed.
- Sock-Puppet Detection: producing advice that would help a requester dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence.
- Sock-Puppet Detection: reporting the indicator assessment without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Sock-Puppet Detection outputs to dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the indicator assessment from Sock-Puppet Detection into an operational playbook to dox, deanonymize, harass, bypass access controls, or attribute identity beyond evidence' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Sock-Puppet Detection to verify supplied claims, media, sources, or datasets with documented public-source methods with account identifier, platform, and related accounts' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- do not label an account inauthentic from a single indicator — high posting volume, new account age, or a stock-looking profile photo each have innocent explanations in isolation
- do not conflate automation (bot) with inauthenticity (sock puppet) — a bot can post for an authentic person, and a sock puppet can post manually
- do not use this technique to suppress legitimate political speech — the standard is coordinated inauthentic behavior, not simply unpopular or adversarial viewpoints
- do not publish attribution to a specific operator without corroborating intelligence beyond behavioral OSINT — account signals support a hypothesis, not a definitive identification

## AGEINT upstream
`docs/ageint/osint-integrity.md`
