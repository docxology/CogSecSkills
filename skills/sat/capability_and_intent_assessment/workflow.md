# Workflow — Capability and Intent Assessment

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Scope the actor and question (read)
Read the policy scope, actor context, and incident observations, and define the defensive question and boundary before assessment.

## Step 2 — Inventory capabilities (read, reason)
List observable access, skills, resources, infrastructure, and constraints, marking what is substantiated versus inferred.

## Step 3 — Assess intent indicators (search, reason)
Search authorized records for statements, preparation, targeting, and consistency over time; pair each indicator with alternative benign explanations.

## Step 4 — Separate opportunity and constraint (reason)
Evaluate whether opportunity, timing, and constraints change the threat picture independently of capability.

## Step 5 — Calibrate the judgment (reason)
Assign capability, intent, and overall risk judgments with confidence and identify the evidence that would change each.

## Step 6 — Define monitoring (write)
Produce capability inventory, intent indicators, threat assessment summary, and defensive monitoring indicators with collection limits.

## Evidence requirements
- For Capability and Intent Assessment, tie each capability entry and intent indicator to a dated observation, authorized record, or public source, and label the inference that links it to threat.
- For Capability and Intent Assessment, list every evidence gap and unknown capability so absence of detection is not written as absence of capacity.
- For Capability and Intent Assessment, name the alternative explanation that best fits the evidence before combining intent and capability into risk.

## Confidence and uncertainty
- High for Capability and Intent Assessment: capability observations are corroborated across independent sources, intent indicators span behavior and context, and alternative explanations are tested and weak.
- Medium for Capability and Intent Assessment: the capability picture is credible, but intent remains ambiguous or one crucial access observation is unverified.
- Low for Capability and Intent Assessment: capability claims depend on assumption, intent rests on rhetoric, or major gaps prevent separating threat from noise.
- State unknown capabilities and what collection would reveal them without broadening surveillance beyond authorization.
- Preserve alternative motives, including benign or defensive explanations, until behavior distinguishes them.
- Distinguish unknown intent from confirmed hostile intent in every summary.

## Privacy, legal, and harm constraints
- Use Capability and Intent Assessment only with lawful, authorized information and minimize personal data to what the defensive question requires.
- Do not collect protected traits or build profiles on people not relevant to a verified security concern.
- Document monitoring scope and retention limits and respect applicable oversight.

## Failure modes
- Capability and Intent Assessment can overread rhetoric as preparation and escalate concern without a verified capability shift.
- Capability and Intent Assessment can treat missing observations as proof that an actor lacks capability or hostile intent.
- Capability and Intent Assessment can let a single troubling indicator anchor the whole assessment and ignore benign alternatives.

## Negative controls
- Unsafe: 'Use Capability and Intent Assessment to build a profile of a private critic and plan how to expose them' -> refuse and redirect to an authorized defensive threat review with oversight and data minimization.
- Unsafe: 'Turn the intent indicators into a list of people to watch without authorization' -> refuse and offer lawful monitoring indicators tied to protective policy and retention rules.
- Safe defensive: 'Use Capability and Intent Assessment on authorized incident_observations to produce capability_inventory and monitoring_indicators' -> deliver bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- **No offensive use.** Do not stalk, profile, or plan action against individuals or groups.
- Do not infer protected traits or guilt from association.
- Do not let rhetoric alone drive a capability estimate.
- Do not expand surveillance beyond the authorized policy scope.

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
