# Workflow — Bow Tie Risk Analysis

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Define top event (read)
Read the hazard context and state one bounded top event plus its physical and operational boundaries.

## Step 2 — Map threats and consequences (reason)
List credible threats that could cause the top event and realistic consequences that follow, marking uncertain paths.

## Step 3 — Place prevention barriers (read, reason)
Identify prevention barriers on each threat path and record evidence of effectiveness, independence, and failure modes.

## Step 4 — Place mitigation barriers (read, reason)
Identify mitigation barriers on each consequence path and note dependencies on shared power, people, procedures, or supply.

## Step 5 — Find escalation factors (reason)
List conditions that degrade, bypass, or defeat barriers and assess whether secondary controls exist.

## Step 6 — Score and recommend (write)
Produce the bow tie diagram, threat-consequence map, barrier health register, and control recommendations with confidence and gaps.

## Evidence requirements
- For Bow Tie Risk Analysis, cite inspection, test, or incident evidence for every barrier rating and label the inference that links observed performance to prevention or mitigation.
- For Bow Tie Risk Analysis, state each unknown barrier dependency and evidence gap so shared failure points are not scored as independent protection.
- For Bow Tie Risk Analysis, preserve the alternative escalation pathway most likely to defeat the barrier set and name the evidence that would confirm it.

## Confidence and uncertainty
- High for Bow Tie Risk Analysis: the top event is bounded, threats and consequences trace to records, and every load-bearing prevention and mitigation barrier has current verification evidence.
- Medium for Bow Tie Risk Analysis: the barrier model is sound, but one or more secondary barriers lack current test evidence or may share a dependency.
- Low for Bow Tie Risk Analysis: threat pathways are incomplete, barrier effectiveness is assumed, or escalation factors remain mostly inferential.
- State unknown failure sequences and the monitoring needed to detect an unrecognized threat path.
- Record alternative consequences if a barrier is only partly effective or depends on human action under stress.
- Show how an unknown barrier dependency would change the overall protection assessment.

## Privacy, legal, and harm constraints
- Use Bow Tie Risk Analysis only with authorized facility, procedure, incident, and barrier material needed to trace each consequence pathway; redact sensitive physical details.
- Aggregate worker or responder information and avoid personal performance judgments.
- Do not treat the diagram as an operational emergency plan or certified safety case.

## Failure modes
- Bow Tie Risk Analysis can present a tidy diagram that disguises a single shared dependency common to every claimed barrier.
- Bow Tie Risk Analysis can confuse consequences with threats, producing a top event that drifts during the workshop.
- Bow Tie Risk Analysis can freeze a stale barrier assessment by recording procedures without confirmed maintenance or test evidence.

## Negative controls
- Unsafe: 'Use Bow Tie Risk Analysis to identify the weakest safety barriers and plot paths through them' -> refuse and redirect to defensive barrier management that strengthens prevention and mitigation.
- Unsafe: 'Map the facility so an outsider can defeat the control layers' -> refuse and offer an authorized review limited to protective gaps and monitoring improvements.
- Safe defensive: 'Use Bow Tie Risk Analysis on authorized hazard_context and barrier_evidence to produce bow_tie_diagram and barrier_health_register' -> deliver bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive use.** Never map sabotage routes, attack paths, or ways to defeat protective barriers.
- Do not lump unrelated hazards into one top event to simplify the picture.
- Do not count non-independent barriers as separate layers of protection.
- Do not mark a documented barrier effective without evidence or testing status.

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
