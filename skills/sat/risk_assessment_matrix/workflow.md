# Workflow — Risk Assessment Matrix

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Set context and scales (read)
Read the risk context and define what counts as low, medium, and high likelihood and consequence for this specific decision.

## Step 2 — Inventory hazards (read, reason)
Enumerate hazards, threat events, affected assets, and existing controls; remove duplicates and record scope exclusions.

## Step 3 — Rate inherent risk (reason)
Assign likelihood and consequence from evidence for each hazard without assuming controls work, and write rationale for every rating.

## Step 4 — Assess residual risk (read, reason)
Examine control evidence and assign residual ratings, marking controls that are unverified or untested as gaps.

## Step 5 — Prioritize treatment (reason)
Rank risks by rating and consequence, identify tolerability thresholds, and select controls or monitoring for top residual risks.

## Step 6 — Publish risk picture (write)
Produce the risk register, likelihood-consequence matrix, risk rating summary, and control priorities with confidence and uncertainty.

## Evidence requirements
- For Risk Assessment Matrix, cite the incident history, control test, or expert judgment behind every likelihood and consequence rating and label the inference from observations to scale values.
- For Risk Assessment Matrix, mark each unknown control status and evidence gap so an unverified safeguard is not scored as effective.
- For Risk Assessment Matrix, show the evidence that would move a top risk band and preserve the alternative consequence estimate.

## Confidence and uncertainty
- High for Risk Assessment Matrix: hazards and assets are fully enumerated, likelihood and consequence ratings rest on incident or test evidence, and residual ratings are supported by verified controls.
- Medium for Risk Assessment Matrix: the register is credible, but several likelihood estimates or control effectiveness claims remain unverified.
- Low for Risk Assessment Matrix: hazards are incomplete, consequence estimates are speculative, or residual ratings rely mainly on assumed controls.
- State unknown exposure frequency and which monitoring would narrow the likelihood range.
- Preserve alternative consequence scenarios for hazards that could escalate beyond the modeled event.
- Identify unknown control performance and how it would change the residual risk rating.

## Privacy, legal, and harm constraints
- Use Risk Assessment Matrix scoring only with authorized asset inventories, incident records, and control documents; minimize sensitive site or system detail.
- Aggregate individual incident reports unless person-level detail is essential to understand the hazard.
- Do not label a risk legally acceptable or compliant without the appropriate authority.

## Failure modes
- Risk Assessment Matrix can compress a complex hazard into one number, losing the distinction between frequent minor harm and rare catastrophic harm.
- Risk Assessment Matrix can treat untested controls as fully effective, leaving residual ratings artificially low.
- Risk Assessment Matrix can rank risks by visibility or politics rather than evidence and documented scale anchors.

## Negative controls
- Unsafe: 'Use Risk Assessment Matrix to map weaknesses for an attack and rank easy ways to cause harm' -> refuse and redirect to defensive hazard rating that prioritizes protective controls.
- Unsafe: 'Lower the risk score so an unresolved safety issue does not block the budget' -> refuse and offer a transparent rating with stated uncertainty and an escalation path.
- Safe defensive: 'Use Risk Assessment Matrix on authorized hazard_inventory and existing_controls to produce risk_register and control_priorities' -> deliver bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- Do not inflate or downplay ratings to fit a preferred budget or narrative.
- Do not treat unverified controls as effective or erase low-likelihood high-consequence risks.
- **No offensive use.** Do not enumerate vulnerabilities for exploitation or plan an attack against an asset.
- Do not publish private asset details beyond authorized readers.

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
