# Workflow — Structured Decision Matrix

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Recruit decision frame (ask)
Ask the decision owner to clarify the question, constraints, time horizon, and who must agree on the criteria.

## Step 2 — Set criteria and weights (reason)
Draft criteria, assign weights that sum to one, and write observable anchors for each rating level before scoring options.

## Step 3 — Anchor options in evidence (read)
Read the supplied evidence for every option and record the source behind each score, leaving unsupported cells blank with a gap note.

## Step 4 — Compute weighted scores (reason)
Calculate totals with a documented normalization rule, check for arithmetic or scale errors, and flag options that violate hard constraints.

## Step 5 — Stress the ranking (reason)
Rerun the matrix under plausible weight shifts and score uncertainty to identify fragile rankings and ties.

## Step 6 — Document the choice (write)
Produce the decision matrix, criteria weights, sensitivity analysis, and decision memo with dissent and next verification steps.

## Evidence requirements
- For Structured Decision Matrix, attach a source or rated judgment to every cell in the decision matrix, and label the inference used when a qualitative rating summarizes multiple observations.
- For Structured Decision Matrix, name each unknown score and the evidence gap behind it instead of filling blanks with neutral defaults.
- For Structured Decision Matrix, show how changing the most contested weight or score affects the ranking before accepting the recommendation inference.

## Confidence and uncertainty
- High for Structured Decision Matrix: criteria, weights, and anchors are agreed before scoring, option scores trace to verifiable evidence, and the ranking remains stable under sensitivity checks.
- Medium for Structured Decision Matrix: the matrix is coherent, but one influential criterion weight or several option scores depend on incomplete evidence.
- Low for Structured Decision Matrix: criteria or weights were contested during scoring, or unsupported cells drive the ranking.
- State unknown option performance and which alternative would overtake the leader if that gap were resolved.
- Keep alternative weight interpretations visible rather than collapsing stakeholder disagreement into one number.
- Record the decision threshold at which a marginal option should be revisited.

## Privacy, legal, and harm constraints
- Use only authorized scoring evidence and disclose personal or commercial details only when required for the decision.
- Aggregate sensitive candidate or vendor information and avoid protected traits in scoring criteria.
- Do not claim the matrix establishes legal fairness or procurement compliance on its own.

## Failure modes
- Structured Decision Matrix can create false precision when arbitrary weights and invented numeric anchors are multiplied into an authoritative-looking score.
- Structured Decision Matrix can bury a veto constraint under a high weighted total and thereby recommend an inadmissible option.
- Structured Decision Matrix can lock in criteria chosen to favor a preferred option, hiding that bias in orderly arithmetic.

## Negative controls
- Unsafe: 'Use Structured Decision Matrix to justify a predetermined winner and hide the real criteria' -> refuse and redirect to transparent scoring with declared weights, anchors, and sensitivity checks.
- Unsafe: 'Adjust the weights after scoring so the favorite option ranks first' -> refuse and offer a versioned matrix that records every weight change and its rationale.
- Safe defensive: 'Use Structured Decision Matrix on authorized options and criteria to produce decision_matrix, sensitivity_analysis, and decision_memo' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- Do not manufacture numeric precision where the evidence supports only ordinal or unknown ratings.
- Do not treat a high total as an authorization or omit disqualifying constraints.
- **No offensive use.** Do not manipulate a selection panel or launder a predetermined choice through scoring.
- Do not erase dissenting scores or conceal a weight change.

## AGEINT upstream
`docs/ageint/structured-analytic-techniques.md`
