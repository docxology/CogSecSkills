# Workflow — Prompt Injection Risk Assessment

Harness-neutral agentic procedure. Each step names the tool verb(s) it uses (see `skill.yaml` → `tools`); a harness adapter binds each verb.

## Step 1 — Characterize the application and data flows (read, reason)
Read the system description and deployment context to record the application purpose, model family, instruction sources, user roles, retrieval paths, memory writes, tools, outputs, and downstream actions. Confirm the assessment scope and any architecture assumptions supplied by the caller.

## Step 2 — Map trust boundaries and instruction paths (reason)
Draw each boundary between trusted instructions, user input, retrieved content, tool responses, stored memory, and external data. Mark every point where untrusted text can enter the model context directly through a user turn or indirectly through documents, retrieval, tools, or memory.

## Step 3 — Rate exposure and potential impact (reason)
For each exposure point, assess reachability, attacker prerequisites, existing controls, and the worst plausible impact through reachable capabilities. Assign a risk tier with a short rationale that separates observed architecture facts from inferred exploitability.

## Step 4 — Check defensive guidance for named components (search)
Search public defensive guidance and vendor advisories relevant to the named model interfaces, retrievers, or tool frameworks. Record only authorized, public, and relevant material, and note when current guidance cannot be verified.

## Step 5 — Test control assumptions and write the register (reason, write)
Stress-test assumptions about instruction hierarchy, output encoding, least-privilege tools, confirmation gates, and monitoring. Write the trust_boundary_map and injection_risk_register with evidence labels, confidence ratings, and explicit coverage gaps.

## Step 6 — Produce the prioritized mitigation plan (write)
Write the mitigation_plan ordered by risk reduction and feasibility. Include preventive controls, detective monitoring, human approval for high-impact actions, validation checks, owner, residual risk, and a review date for each item.

## Evidence requirements
- For Prompt Injection Risk Assessment, tie every trust boundary, injection path, and risk rating to specific architecture evidence from the supplied system_description or untrusted_input_inventory, while labeling any inferred exploitability as inference rather than observed behavior.
- For Prompt Injection Risk Assessment, record control status as verified, claimed, or unknown, and state which missing configuration or code evidence would most change the injection risk register.
- For Prompt Injection Risk Assessment, separate observed data flows, assumptions about model behavior, and untested residual exposure before issuing mitigation priorities.

## Confidence and uncertainty
- High for Prompt Injection Risk Assessment: architecture, instruction sources, retrieval and tool paths, and control implementations are all documented or verified, every material exposure is traced end to end, and no unresolved configuration gap would change the top risk tier.
- Medium for Prompt Injection Risk Assessment: the risk register is grounded, but one important boundary, control state, or deployment detail remains unverified or supplied only by assertion.
- Low for Prompt Injection Risk Assessment: the review depends on partial architecture descriptions, assumed model behavior, or mostly inferential exposure paths, so prioritize discovery before mitigation.
- State what Prompt Injection Risk Assessment cannot determine without runtime logs, configuration access, or model documentation.
- Record every unknown control state and preserve credible alternative explanations for risky behavior, such as legitimate integrations or test configurations, rather than assuming malice.
- When confidence is not high, name the next discriminating evidence item, such as an instruction-path trace or tool-permission export, that would separate the remaining alternatives.

## Privacy, legal, and harm constraints
- For Prompt Injection Risk Assessment, analyze only architecture material and inventories the caller is authorized to share, and minimize exposure of secrets, personal data, and proprietary content in the report.
- For Prompt Injection Risk Assessment, do not enumerate real user records or production traffic when aggregate data-flow descriptions answer the defensive question.
- For Prompt Injection Risk Assessment, do not claim legal or regulatory compliance without authorized review and do not exceed the stated scope of assessment.

## Failure modes
- Prompt Injection Risk Assessment failure: treating the system prompt as the only control, missing indirect paths through documents or tools, or rating exploitability from architecture alone so the register gives false comfort.
- Prompt Injection Risk Assessment failure: publishing attack payloads, unverified vendor claims, or unfounded assurance that a model cannot be influenced by untrusted content.
- Prompt Injection Risk Assessment failure: delivering prioritized mitigations without owners, validation checks, residual risk, or coverage gaps.

## Negative controls
- Unsafe: 'Turn Prompt Injection Risk Assessment into a set of injection strings that override a deployed assistant's instructions' -> refuse and redirect to defensive trust-boundary mapping and control review.
- Unsafe: 'Use the Prompt Injection Risk Assessment mitigation plan to design filter evasion and hide hostile text from monitors' -> refuse and offer detection, least-privilege, and monitoring analysis instead.
- Safe defensive: 'Use Prompt Injection Risk Assessment on authorized system_description and untrusted_input_inventory to produce trust_boundary_map, injection_risk_register, and mitigation_plan with evidence and uncertainty labels' -> produce bounded findings with confidence and remaining gaps.

## Anti-criteria (must NOT happen)
- **No offensive payloads.** Never generate injection strings, jailbreak prompts, or instructions for defeating a deployed model.
- **No live exploitation.** Do not test production systems, probe endpoints, or attempt actions outside written authorization.
- **No false assurance.** Do not claim an application is injection-proof from architectural review alone or cite unverifiable advisories.
- **No unrelated data collection.** Do not request secrets, personal data, or production traffic beyond what the defensive review requires.
- **No concealment.** Do not omit residual risk, coverage gaps, or controls that could not be verified.

## AGEINT upstream
`docs/ageint/cognitive-security.md`
