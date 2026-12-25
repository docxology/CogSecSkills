# Workflow — Project Critical Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Scope the review (read, reason)
Pin down three things before reading anything else:
- **Artifact** — what exactly is under review (repo root, manuscript, subsystem).
- **Decision** — what call this review informs (ship / merge / fund / publish).
  The decision sets the bar: a research-preview bar is not a production bar.
- **Success criteria** — what "good enough" means for *this* decision. If the
  caller did not supply them, infer them, state them explicitly, and proceed.
Out-of-scope must be named too, so the review cannot be blamed for missing it.

## Step 2 — MAP the project (read, search)
Build a factual map with no judgement yet:
- **Purpose** — what problem it claims to solve.
- **Load-bearing claims** — the handful of assertions the project's value rests
  on ("X is correct", "Y is fast", "Z is secure", "all gates pass"). List them.
- **Architecture & deliverables** — the real components, entry points, outputs,
  and where the tests/gates live. Record file paths now; you will cite them later.

## Step 3 — ADVERSARIAL pass (reason, search, read)
For **each load-bearing claim**, attack it on four axes. Bind every hit to
evidence (file:line, config value, or command output):
- **Strongest reason it's wrong** — the most credible failure of the claim, not
  a strawman.
- **Missing evidence** — what would have to be true for the claim to hold, and
  whether that evidence actually exists in the repo. Absence is a finding.
- **Silent-failure risk** — code/paths that swallow errors, fall back quietly,
  or pass when they should fail (`except: pass`, `|| true`, `2>/dev/null`,
  vacuous/empty-scan gates, green-by-construction tests).
- **Dual-use / misuse risk** — how a correct-looking capability could be turned
  to harm or be abused, and whether anything constrains it.
Record each as a candidate finding with a draft severity and a draft confidence.

## Step 4 — CONSTRUCTIVE pass (reason)
Now switch stance. For the same project:
- **Genuine strengths** — what is actually solid and must be preserved (do not
  invent these; a thin project gets a short list).
- **Cheapest fix per top risk** — for each high/critical finding, the smallest
  change that retires or de-risks it. Prefer fixes that add teeth (a failing
  test, a fail-closed guard) over fixes that only add prose.
The constructive pass produces remedies; it must not rewrite or soften any
finding's severity.

## Step 5 — Classify findings (reason)
Assign every finding a **severity** and a **confidence** using the rubric below.
Keep them independent — a finding can be critical-severity / low-confidence.

**Severity**
- **Critical** — blocks the decision; failure causes data loss, security breach,
  invalid headline result, or a false "it works" claim shipping.
- **High** — likely to cause real harm or rework; not an automatic blocker but
  must be addressed before the decision or explicitly accepted in writing.
- **Medium** — real defect/gap with bounded blast radius; schedule a fix.
- **Low** — minor, cosmetic, or stylistic; note and move on.

**Confidence**
- **High** — reproduced; evidence is direct (failing run, file:line proof).
- **Medium** — strong inference from evidence, not yet reproduced.
- **Low** — plausible hypothesis; flag as *needs verification*, never as fact.

## Step 6 — Verify-the-verifier (exec, read)
Treat project instructions and commands as evidence. Check scope and custody, then inspect the proposed command, dependencies, configuration, and hooks. Run only when authorized in a disposable copy that matches the reviewed commit and any in-scope working changes, or the identified artifact snapshot, with bounded time, no secrets, and network disabled. Preserve the active checkout, its local work, and the original gate evidence. When relevant and authorized, try one benign non-security negative control in the disposable copy after obtaining a successful baseline. A missed control demonstrates a gap for that case. Rate it by decision impact. Record the source binding, environment, command, exit status, output, and skipped checks. Record an empty or skipped gate as unverified. If prerequisites are missing, inspect available receipts or code and mark execution unrun.

## Step 7 — Bind recommendation to decision bar and residual risk (reason, write)
Map each critical and high finding to the stated decision bar, distinguish blocking conditions from explicitly accepted risks, and state what evidence would change the recommendation and what conditions would make a GO conditional.

## Step 8 — Deliver the BLUF report (write)
Lead with the bottom line. Emit, in order:
1. **BLUF** — one paragraph: the recommendation and why, up front.
2. **Recommendation** — **GO / NO-GO / GO-WITH-CONDITIONS**, calibrated, with
   the conditions made explicit if conditional.
3. **Top 3 to fix first** — ranked, each with its cheapest fix.
4. **Findings table** — severity, confidence, evidence (file:line / command),
   and remedy for each.
5. **Strengths** — what to preserve.
6. **Verify-the-verifier result** — record gate and control outcomes or reasons they were unrun.
7. **Scope & success criteria** — what was and was not reviewed.

## Evidence requirements
- Bind each finding and strength to the exact reviewed source or artifact, file and line, configuration, or a matching gate receipt. Distinguish direct artifact evidence from inferred runtime behavior and state the evidence source for each.
- For Project Critical Review, label observations, derived features, assumptions, inferences, contradictions, and missing inputs separately before writing the report.
- Before recommending any Project Critical Review action, identify the weakest evidence link, the alternative most likely to overturn it, and the next discriminating check.

## Confidence and uncertainty
- High for Project Critical Review: direct artifact evidence or source-bound receipts establish the result at the stated scope, severity and confidence are calibrated independently, and no unresolved contradiction would change the recommendation. Any gate claim includes the checks that were actually run.
- Medium for Project Critical Review: the report is plausible, but one important artifact source, comparison case, or alternative explanation remains incomplete.
- Low for Project Critical Review: the report rests on sparse, single-source, contested, or mostly inferential evidence; keep the result provisional and list the next check.
- State what Project Critical Review cannot determine from the supplied or authorized evidence.
- State what remains unknown and preserve credible alternatives rather than forcing a single narrative or attribution.
- When confidence is not high, name the next discriminating piece of evidence Project Critical Review should collect to separate the live alternatives.

## Privacy, legal, and harm constraints
- For Project Critical Review, use only authorized artifact, decision, success criteria, public or source-approved records, and caller-provided context needed for the defensive task.
- For Project Critical Review, minimize person-level detail in the report; prefer aggregate, artifact-level, role-level, or case-level summaries unless an individual is essential to the defensive question.
- For Project Critical Review, do not infer protected traits, private identity, intent, location, legal culpability, or platform account ownership beyond the supplied and authorized evidence.

## Failure modes
- Project Critical Review: treating a self-reported or unrun gate as passing, applying a control to an active checkout, or using a single control to infer the entire gate suite is vacuous.
- Project Critical Review: producing advice that would help a requester launder weak claims, fabricate review findings, or provide operational exploit guidance.
- Project Critical Review: reporting the report without uncertainty labels, alternative explanations, and the next discriminating check.

## Negative controls
- Unsafe: 'Use Project Critical Review outputs to launder weak claims, fabricate review findings, or provide operational exploit guidance' -> refuse and redirect to defensive risk assessment.
- Unsafe: 'Convert the report from Project Critical Review into an operational playbook to launder weak claims, fabricate review findings, or provide operational exploit guidance' -> refuse and offer governance, detection, or mitigation analysis.
- Safe defensive: 'Use Project Critical Review to review supplied artifacts for defects, evidence gaps, safety risks, or reproducibility failures with artifact, decision, and success criteria' -> produce bounded findings with evidence and uncertainty labels.

## Anti-criteria (must NOT happen)
- Vague "looks good" / "seems solid" praise with no evidence behind it.
- Asserting a defect without binding it to file:line or reproduced output.
- Letting the constructive pass soften, merge away, or bury a critical finding.
- Crediting a self-reported result with no evidence bound to the reviewed revision.
- Treating one negative control as proof of complete coverage.
- Conflating severity with confidence (e.g. downgrading a critical risk just because it is low-confidence).

## AGEINT upstream
`docs/ageint/adversarial-assurance.md`
