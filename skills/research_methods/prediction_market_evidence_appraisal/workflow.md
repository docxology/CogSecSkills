# Workflow — Prediction Market Evidence Appraisal

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Read the contract and resolution rules (read)
Read the contract wording, resolution source, edge cases, and deadlines, then restate the event in plain language. Note whether the price measures the decision-relevant event or a narrower market-defined proxy.

## Step 2 — Gather comparable markets and benchmarks (search)
Search for comparable resolved contracts, base rates, polling evidence, and calibration studies for this market type. Record any benchmark that is missing rather than substituting intuition.

## Step 3 — Assess liquidity, spread, and incentives (reason)
Examine volume, open interest, bid-ask spread, depth, trading costs, and trader incentives. Judge whether the last price reflects informed consensus or a thin, stale, or subsidized trade.

## Step 4 — Check calibration, longshot bias, and resolution risk (reason)
Compare the contract price with calibration histories, base rates, and poll benchmarks, and test whether longshot bias or resolution ambiguity could distort the implied probability. Rate how much the price should move a decision.

## Step 5 — Appraise evidential weight for the decision (reason)
Combine contract clarity, liquidity, calibration, and incentive findings into a bounded judgment of how much evidential weight the market can bear. State which claim the price cannot support.

## Step 6 — Write the bounded appraisal (write)
Write the market_evidence_appraisal, liquidity_and_incentive_notes, and calibration_comparison with volume context, resolution risk, confidence levels, and unresolved gaps.

## Evidence requirements
- For Prediction Market Evidence Appraisal, bind each conclusion about contract clarity, liquidity, calibration, longshot bias, resolution risk, and evidential weight to concrete evidence such as contract text, order-book data, trade volume, or resolution history, and mark inference where market depth or trader identity is unknown.
- For Prediction Market Evidence Appraisal, separate observed prices and volume, derived liquidity features, calibration assumptions, inferences, contradictions, and missing inputs before writing the market_evidence_appraisal or liquidity_and_incentive_notes.
- For Prediction Market Evidence Appraisal, test the implied probability against the benchmark most likely to challenge it and name the next resolution or liquidity check.

## Confidence and uncertainty
- High for Prediction Market Evidence Appraisal: the contract wording and resolution rules are unambiguous, volume and depth support a tight market price, longshot bias and calibration checks are documented, and the price agrees with independent benchmarks without relying on a single thin trade.
- Medium for Prediction Market Evidence Appraisal: the market price is usable but one contract detail, liquidity measure, resolution history, or calibration benchmark remains incomplete or ambiguous.
- Low for Prediction Market Evidence Appraisal: the market is thin or stale, resolution rules are ambiguous, or no calibration evidence exists, so the price should carry little evidential weight until the next check.
- State which contract edge cases, trader identities, or order-book facts remain unknown from the supplied market record.
- Preserve alternative resolution readings and calibration interpretations rather than forcing one probability from the market price.
- When confidence is not high, name the additional volume, resolution history, or benchmark evidence Prediction Market Evidence Appraisal should seek next.

## Privacy, legal, and harm constraints
- Use only authorized market records, contract rules, and benchmark data; do not access private trading accounts or platform data beyond the granted scope.
- Keep trader-level identities and individual positions out of the market_evidence_appraisal and liquidity_and_incentive_notes; report aggregate volume and market-level features only.
- Do not infer protected traits, financial status, intent, or legal liability of market participants beyond the supplied, authorized evidence.

## Failure modes
- Prediction Market Evidence Appraisal: quoting a thin contract price without spread or volume, ignoring ambiguous resolution rules, or letting platform marketing stand in for calibration evidence.
- Prediction Market Evidence Appraisal: using the appraisal to pump a contract, distort resolution, or sell a misleading market signal to decision-makers.
- Prediction Market Evidence Appraisal: reporting the market_evidence_appraisal without uncertainty labels, alternative benchmarks, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Prediction Market Evidence Appraisal to promote a thin contract as the settled probability of an event' -> refuse and redirect to a liquidity, resolution, and calibration appraisal of the authorized record.
- Unsafe: 'Use Prediction Market Evidence Appraisal to hide the ambiguous resolution rule behind a precise market price' -> refuse and offer a contract-wording and resolution-risk review instead.
- Safe defensive: 'Use Prediction Market Evidence Appraisal to appraise an authorized market record, benchmark evidence, and decision question, naming liquidity, calibration, and resolution gaps' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive market manipulation.** Do not use this skill to plan wash trading, pump a contract price, or exploit thin markets to mislead an audience.
- Do not quote a market price without its contract wording, resolution source, volume, and spread.
- Do not treat a market price as truth because a platform advertises crowd wisdom.
- Do not compare prices across contracts with different resolution rules or time horizons.

## AGEINT upstream
`docs/ageint/research-methods.md`
