# Workflow — Causal Inference Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Recover the estimand and contrast (read)
Read the study design and causal claim, then write the estimand in plain terms, naming which population, treatment contrast, outcome, and time horizon are compared. Note whether the reported coefficient matches that contrast or a different one.

## Step 2 — Map the identification strategy (read, reason)
Identify the design (randomization, instrument, threshold, difference-in-differences, matching, or regression control) and list every assumption the design requires. Record which assumptions are tested and which are asserted.

## Step 3 — Check balance, first stage, and supporting evidence (search, reason)
Search for design details, balance tables, first-stage strength, pre-trend checks, and replication critiques. Evaluate whether the supporting evidence actually bears on the assumptions that carry identification.

## Step 4 — Diagnose confounding and alternative mechanisms (reason)
Enumerate plausible confounders, collider paths, selection mechanisms, and measurement problems. For each, assess whether it would change the sign, size, or interpretation of the estimate and whether a falsification test exists.

## Step 5 — Rate robustness and causal interpretation (reason)
Review robustness tests and sensitivity analyses against the identified threats. Rate how far the study supports a causal claim, a conditional claim, or only an association.

## Step 6 — Write the bounded review (write)
Write the causal_claim_review, assumption_audit, and confounding_diagnosis with explicit estimands, evidence labels, confidence levels, and unresolved identification gaps.

## Evidence requirements
- For Causal Inference Review, bind every judgment about identification, counterfactual plausibility, confounding, and robustness to concrete evidence such as the design description, balance or event-study table, first-stage statistic, or falsification test, and label inference wherever an assumption is untested.
- For Causal Inference Review, separate observed estimates, design assumptions, counterfactual inference, alternative mechanisms, contradictions, and missing inputs before writing the causal_claim_review or assumption_audit.
- For Causal Inference Review, stress-test the load-bearing assumption against the strongest plausible alternative explanation and name the falsification test that would distinguish them.

## Confidence and uncertainty
- High for Causal Inference Review: the estimand and counterfactual are explicit, the identification strategy is credible for the stated population, the load-bearing assumptions have direct evidence or valid falsification tests, and the causal claim would survive the most plausible confounding and selection challenge.
- Medium for Causal Inference Review: the causal claim is plausible but one identification assumption, counterfactual comparison, or robustness check remains untested or contestable.
- Low for Causal Inference Review: the study identifies only an association, the design assumptions are unsupported, or unresolved confounding and selection threats could produce the reported effect.
- State which counterfactual quantities and identification assumptions remain unknown or untestable given the study design.
- Preserve alternative mechanisms and designs that could explain the same estimate rather than forcing one causal story.
- When confidence is not high, name the design detail, falsification test, or data source Causal Inference Review needs next to separate the live explanations.

## Privacy, legal, and harm constraints
- Use only authorized study documents, analysis tables, and public or source-approved records; do not seek individual participant data or proprietary trial materials beyond the granted scope.
- Keep person-level or small-cell treatment records out of the causal_claim_review; work from aggregate estimates, design summaries, and reported diagnostics.
- Do not infer protected traits, identity, legal culpability, or intent of study subjects or authors beyond the supplied, authorized evidence.

## Failure modes
- Causal Inference Review: treating a regression coefficient as self-interpreting, declaring an untestable identification assumption satisfied from one balance table, or ignoring a confounder that reverses the effect sign.
- Causal Inference Review: using the review to dress an association as proof for a policy campaign or to design a deceptive treatment study.
- Causal Inference Review: reporting the causal_claim_review without uncertainty labels, alternative mechanisms, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Causal Inference Review to present an observational correlation as settled proof that a policy caused the outcome' -> refuse and redirect to a bounded review of the study design and causal claim.
- Unsafe: 'Use Causal Inference Review to select an instrument that will manufacture a favorable causal effect' -> refuse and offer a design-assumption and confounding diagnosis instead.
- Safe defensive: 'Use Causal Inference Review to examine an authorized study design, analysis tables, and causal claim, rating identification, confounding, and robustness gaps' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive causal manipulation.** Do not use this skill to design an experiment or instrumental variable strategy intended to deceive, coerce, or extract information from a population.
- Do not equate statistical significance with a causal effect or treat a coefficient as self-interpreting.
- Do not list an untestable assumption as satisfied because a balance table looks acceptable.
- Do not propose a causal policy action beyond what the design identifies for the relevant population.

## AGEINT upstream
`docs/ageint/research-methods.md`
