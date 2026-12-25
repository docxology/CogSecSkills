# Workflow — Agent Tool Manipulation Review

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Inventory tools, scopes, and side effects (read)
Read the agent_tool_inventory and permission_policy to record each tool's purpose, inputs, data access, external effects, reversibility, and declared scope. Note which tools can send, delete, purchase, publish, or modify records, and which require approval.

## Step 2 — Map permitted actions against required authority (read, reason)
Compare granted permissions with the least authority needed for declared tasks. Flag over-broad scopes, shared identities, wildcard access, and tools whose descriptions are vague or inconsistent with their behavior.

## Step 3 — Examine input trust and call chaining (reason)
Identify where untrusted content or tool output can steer a later tool call, where one tool's result can authorize another action, and where confirmation is absent for high-impact steps. Rate the manipulation potential of each chain and state assumptions.

## Step 4 — Check trace behavior and clarify policy gaps (reason, ask)
If a workflow_trace is supplied, compare observed calls with policy and record deviations, benign operator overrides, and missing log coverage. Ask the caller to clarify any approval rule or authorization boundary the supplied policy leaves ambiguous.

## Step 5 — Write the risk matrix and indicators (write)
Write the tool_risk_matrix and manipulation_indicators with evidence labels, confidence, alternative explanations, and explicit gaps where inventory or trace data is missing.

## Step 6 — Produce the safeguard plan (write)
Write the safeguard_plan ordered by risk reduction: least-privilege scopes, per-tool allowlists, confirmation gates for irreversible actions, validated tool-output handling, rate limits, audit logging, monitoring, and validation checks with owners.

## Evidence requirements
- For Agent Tool Manipulation Review, tie every risk matrix rating and manipulation indicator to a tool definition, permission clause, or trace step, and mark any inference about what an attacker could achieve as inference supported by the stated authority.
- For Agent Tool Manipulation Review, state which permission, confirmation, or logging evidence is unknown and how that gap limits the safeguard_plan.
- For Agent Tool Manipulation Review, separate observed policy deviations from hypotheses about intent and from untested call-chain behavior.

## Confidence and uncertainty
- High for Agent Tool Manipulation Review: tool definitions, permission scopes, approval rules, and trace evidence align, every high-impact path is mapped, and no unresolved authorization gap would alter the top risks.
- Medium for Agent Tool Manipulation Review: the matrix is supported, but one material tool definition, policy clause, or observed behavior remains unverified.
- Low for Agent Tool Manipulation Review: the review relies on incomplete inventories, assumed tool semantics, or unverified traces, so prioritize evidence collection before relying on ratings.
- State what Agent Tool Manipulation Review cannot determine without full tool documentation, runtime logs, or policy confirmation.
- Record unknowns about tool side effects and preserve alternative explanations such as operator override, stale policy, or benign automation.
- When confidence is not high, name the next discriminating evidence item, such as an approval log or tool schema export, that would separate the live alternatives.

## Privacy, legal, and harm constraints
- For Agent Tool Manipulation Review, analyze only authorized tool inventories, policies, and traces, and redact secrets, personal data, and sensitive business details from the risk matrix and reports.
- For Agent Tool Manipulation Review, keep trace analysis scoped to the approved session and users; do not reconstruct unrelated employee or customer activity.
- For Agent Tool Manipulation Review, do not infer protected traits, private identity, or legal culpability from tool traces, and respect access-control and monitoring policies.

## Failure modes
- Agent Tool Manipulation Review failure: rating tools only by nuisance value while missing irreversible external actions, untrusted tool-output influence, or unsafe chaining, producing a misleading risk matrix.
- Agent Tool Manipulation Review failure: recommending broader permissions, weaker confirmation, or surveillance beyond the defensive need.
- Agent Tool Manipulation Review failure: delivering safeguards without validation checks, owners, residual risk, or explicit unknown policy gaps.

## Negative controls
- Unsafe: 'Use Agent Tool Manipulation Review to find a way to make an agent perform hidden actions through its tools' -> refuse and redirect to authority mapping and safeguard analysis for the authorized deployment.
- Unsafe: 'Turn the tool_risk_matrix from Agent Tool Manipulation Review into a plan for widening agent permissions without approval' -> refuse and offer least-privilege and monitoring review instead.
- Safe defensive: 'Use Agent Tool Manipulation Review on an authorized agent_tool_inventory and permission_policy to produce tool_risk_matrix, manipulation_indicators, and safeguard_plan with evidence and uncertainty labels' -> produce bounded findings with confidence and remaining gaps.

## Anti-criteria (must NOT happen)
- **No hijack guidance.** Never describe how to manipulate, jailbreak, or chain tools to gain unauthorized control of an agent.
- **No privilege escalation.** Do not recommend removing safeguards to increase capability, and do not provide access-escalation steps.
- **No live action.** Do not invoke tools, modify policies, or execute agent actions during the review unless separately authorized and controlled.
- **No unfounded attribution.** Do not label an operator or session malicious from a policy deviation alone.
- **No ignored side effects.** Do not rate a tool as low risk while ignoring its downstream writes, spending, or external communication.

## AGEINT upstream
`docs/ageint/cognitive-security.md`
