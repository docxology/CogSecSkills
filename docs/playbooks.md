# Operational Playbooks

Operational playbooks are authored, deterministic sequences of existing skills
for recurring defensive tasks. They live in
[`registry/playbooks.yaml`](../registry/playbooks.yaml) and are discovery
surfaces over the canonical skill definitions — not new skill definitions and
not evidence of live harness behavior.

## CLI

```bash
# List all playbooks or rank them for a need
uv run python -m cogsecskills playbooks
uv run python -m cogsecskills playbooks "verify a viral claim"
uv run python -m cogsecskills playbooks --group information_environment
uv run python -m cogsecskills playbooks "prompt injection audit" --format json

# Show the full ordered sequence for one playbook
uv run python -m cogsecskills playbooks --id verify_viral_claim
uv run python -m cogsecskills playbooks --id verify_viral_claim --format json

# Show every playbook that includes one implemented skill
uv run python -m cogsecskills playbooks --skill osint_integrity.claim_provenance_verification
uv run python -m cogsecskills playbooks --skill osint_integrity.claim_provenance_verification --format json

# Validate the playbook registry against registered skills and groups
uv run python -m cogsecskills playbooks --check

# Report implemented-skill coverage by group
uv run python -m cogsecskills playbooks --coverage
```

Text search exits `1` when a query has no match; JSON returns `count: 0`.
Playbook matching uses lexical overlap over id, title, triggers, summary, tags,
and step text. The `playbooks` repository gate checks that every step names a
registered implemented skill and every group is valid, and requires every
implemented skill to appear in at least two playbooks. `--coverage` reports
per-group coverage, membership depth, below-minimum skills, and cross-group
playbook counts. `--skill` returns the playbooks that include one skill together
with its 1-based step positions. Each rendered `SKILL.md` also has a
`## Playbooks` section listing those memberships, and a `## Handoffs` section
listing deterministic next-step targets from adjacent playbook steps, so a skill
loaded alone still points back to the workflows and the skills that commonly
follow it. The handoff graph currently has 242 directed edges across all 156 skills,
including 42 cross-group edges; use `cogsecskills brief` to assemble route
candidates, playbooks, and handoffs for one request (see [`briefs.md`](briefs.md)).

## Catalogue

| Playbook | Group | Steps | Sequence |
| --- | --- | --- | --- |
| `verify_viral_claim` | `information_environment` | 4 | claim provenance → source vetting → cross-source corroboration → confidence assessment |
| `election_rumor_response` | `information_environment` | 4 | election narrative threat → crisis rumor monitoring → claim provenance → counter-messaging |
| `agent_prompt_injection_audit` | `cognitive_security` | 4 | indirect injection triage → tool manipulation review → memory poisoning review → test coverage review |
| `synthetic_media_triage` | `cognitive_security` | 4 | deepfake triage → media forensics → synthetic chain of custody → claim provenance |
| `source_provenance_investigation` | `osint_integrity` | 4 | claim provenance → web archive review → chain of custody → provenance graph validation |
| `executive_decision_brief` | `sat` | 4 | customer AIMS → key assumptions check → ACH → structured reporting and BLUF |
| `structured_analysis_sprint` | `sat` | 5 | issue redefinition → starbursting → hypothesis generation → ACH → indicators |
| `ai_model_release_review` | `critical_review` | 5 | model card → dataset bias → safety evaluation → AI governance → reproducibility |
| `benchmark_claim_review` | `critical_review` | 4 | benchmark contamination → measurement validity → statistical validity → reproducibility |
| `research_evidence_synthesis` | `research_methods` | 5 | literature synthesis → evidence grading → meta-analysis appraisal → confidence → BLUF |
| `survey_poll_interpretation` | `research_methods` | 4 | poll interpretation → measurement validity → statistical validity → BLUF |
| `incident_postmortem` | `critical_review` | 4 | postmortem review → chronology → assumption surfacing → BLUF |
| `vendor_supply_chain_review` | `counterintelligence` | 4 | supply-chain trust → supply-chain integrity → threat model → evidence grading |
| `insider_risk_triage` | `counterintelligence` | 4 | insider report triage → indicators review → deception analysis → chain of custody |
| `business_email_compromise_review` | `counterintelligence` | 4 | BEC review → voice/video impersonation triage → deception indicators → confidence assessment |
| `platform_amplification_audit` | `information_environment` | 4 | algorithmic amplification → coordinated inauthentic behavior → automation detection → transparency review |
| `narrative_ecosystem_review` | `information_environment` | 4 | narrative mapping → narrative competition → influence operation mapping → trend monitoring |
| `health_claim_review` | `cognitive_security` | 4 | health misinformation assessment → source vetting → claim-evidence audit → BLUF |
| `election_observation_osint` | `osint_integrity` | 4 | collection planning → geolocation → timestamp/timezone verification → source vetting |
| `public_ai_trust_audit` | `critical_review` | 4 | human oversight review → ethics and harms → AI governance policy → project critical review |
| `trust_resilience_program` | `cognitive_security` | 5 | epistemic trust repair → epistemic security posture → media literacy → resilience metrics → prebunking inoculation |
| `influence_campaign_anatomy` | `cognitive_security` | 5 | cognitive attack kill chain → belief attack surface → audience vulnerability → narrative threat → disinformation campaign |
| `persuasion_fallacy_audit` | `cognitive_security` | 5 | propaganda classification → manipulation identification → logical fallacy detection → framing/priming → emotional manipulation |
| `provenance_laundering_audit` | `cognitive_security` | 5 | source credibility → information provenance → information laundering → trust modeling → synthetic media provenance |
| `coordinated_influence_review` | `cognitive_security` | 5 | astroturfing detection → algorithmic feed manipulation → rumor and virality → AI-generated text triage → cognitive bias audit |
| `social_engineering_agent_review` | `cognitive_security` | 3 | prompt injection risk → social engineering pretext → voice clone triage |
| `deception_detection_review` | `counterintelligence` | 4 | adversarial deception → denial and deception → disinformation attribution → analytic process hardening |
| `human_source_risk_program` | `counterintelligence` | 4 | tradecraft profiling → recruitment recognition → elicitation recognition → honeypot/canary design |
| `research_and_security_review` | `critical_review` | 5 | citation integrity → logical coherence → research design critique → code security → red-team review |
| `information_ecosystem_risk_review` | `information_environment` | 5 | ecosystem health → information-flow network → platform affordance risk → censorship/overreach → synthetic persona |
| `dataset_and_model_provenance` | `osint_integrity` | 4 | dataset provenance → model output provenance → metadata integrity → platform metadata forensics |
| `crowdsourced_and_exposure_triage` | `osint_integrity` | 3 | crowdsourced evidence → sock puppet detection → exposure incident triage |
| `quantitative_evidence_review` | `research_methods` | 5 | causal inference → replication/multiverse → calibrated estimation → forecasting evaluation → prediction market appraisal |
| `scenario_planning_suite` | `sat` | 5 | alternative futures → assumption-based planning → what-if analysis → outside-in thinking → structured analogies |
| `risk_resilience_workshop` | `sat` | 5 | bow-tie risk → risk assessment matrix → premortem → cross-impact matrix → signposts of change |
| `structured_deliberation` | `sat` | 5 | structured brainstorming → nominal group → red-hat → Team A/Team B → devil's advocacy |
| `mapping_workshop` | `sat` | 5 | concept maps → argument mapping → causal flow → network analysis → process/Gantt |
| `decision_quality_suite` | `sat` | 5 | decision matrix → ranking/prioritization → analysis of alternatives → diagnostic reasoning → capability and intent |
| `analytic_triage_suite` | `sat` | 5 | getting started → quality of information → indicators validation → sorting → analytic matrices |
| `morphological_stakeholder_review` | `sat` | 4 | quadrant crunching → morphological analysis → stakeholder analysis → structured self-critique |
| `analytic_setup_and_framing` | `sat` | 6 | getting started → customer AIMS → issue redefinition → key assumptions check → assumption surfacing review → multiple hypothesis generation |
| `evidence_organization_and_ranking` | `sat` | 6 | sorting → ranking and prioritization → analytic matrices → mind maps and concept maps → argument mapping → causal flow diagramming |
| `timeline_network_and_process_mapping` | `sat` | 6 | chronologies and timelines → network analysis → process and Gantt mapping → information flow network analysis → stakeholder analysis → capability and intent assessment |
| `ideation_and_group_deliberation` | `sat` | 6 | structured brainstorming → nominal group technique → starbursting → devil's advocacy → Team A/Team B → structured self-critique |
| `scenario_and_risk_planning` | `sat` | 6 | alternative futures → cross-impact matrix → quadrant crunching → morphological analysis → risk assessment matrix → bow-tie risk analysis |
| `indicators_and_assumption_planning` | `sat` | 6 | indicators generation → indicators validation → signposts of change → assumption-based planning → what-if analysis → premortem analysis |
| `option_and_decision_analysis` | `sat` | 6 | analysis of alternatives → structured decision matrix → diagnostic reasoning → structured analogies → red-hat analysis → outside-in thinking |
| `analytic_challenge_and_review` | `critical_review` | 6 | project critical review → research design critique → logical coherence review → claim-evidence audit → citation integrity review → quality of information check |
| `model_evaluation_and_safety` | `critical_review` | 6 | AI safety evaluation review → model card review → dataset bias and representation review → benchmark contamination review → human-AI oversight review → prompt-injection test coverage review |
| `agent_and_tool_security` | `cognitive_security` | 6 | prompt-injection risk assessment → indirect prompt-injection triage → agentic memory poisoning review → agent tool manipulation review → code security review → red-team review |
| `synthetic_media_verification` | `cognitive_security` | 6 | deepfake triage → voice-clone triage → synthetic media provenance review → AI-generated text triage → image and media forensics triage → synthetic media chain of custody |
| `identity_impersonation_and_social_engineering` | `counterintelligence` | 6 | business email compromise review → voice and video impersonation triage → elicitation attempt recognition → recruitment approach recognition → social engineering pretext review → threat model review |
| `insider_threat_and_deception` | `counterintelligence` | 6 | insider threat indicator review → denial and deception detection → adversarial deception review → analytic process hardening → honeypot and canary design → adversary tradecraft profiling |
| `supply_chain_and_dataset_integrity` | `counterintelligence` | 6 | supply chain trust assessment → supply chain integrity review → dataset provenance audit → model output provenance review → ethics and harms review → incident postmortem review |
| `narrative_and_platform_analysis` | `information_environment` | 6 | narrative ecosystem mapping → narrative competition analysis → trend and emergence monitoring → platform affordance risk assessment → algorithmic amplification review → transparency report review |
| `audience_and_trust_resilience` | `information_environment` | 6 | information ecosystem health assessment → censorship and overreach risk review → epistemic security posture review → prebunking inoculation design → media literacy assessment → epistemic trust repair plan |
| `malicious_amplification_detection` | `information_environment` | 6 | coordinated inauthentic behavior detection → bot and automation detection → synthetic persona detection → astroturfing detection → sock-puppet detection → algorithmic feed manipulation review |
| `narrative_attack_surface_and_response` | `cognitive_security` | 6 | narrative threat assessment → influence operation mapping → disinformation campaign analysis → cognitive attack kill chain → attack surface of belief mapping → audience vulnerability segmentation |
| `persuasion_and_laundering_analysis` | `cognitive_security` | 6 | manipulation technique identification → propaganda technique classification → logical fallacy detection → framing and priming analysis → emotional manipulation analysis → information laundering tracing |
| `provenance_and_metadata_review` | `osint_integrity` | 6 | information provenance tracing → metadata integrity check → platform metadata forensics → timestamp and timezone verification → provenance graph validation → web archive preservation review |
| `collection_and_field_verification` | `osint_integrity` | 6 | collection plan design → geolocation verification → cross-source corroboration → source credibility evaluation → crowdsourced evidence verification → exposure incident triage |
| `research_synthesis_and_causal_review` | `research_methods` | 6 | structured literature synthesis → meta-analysis appraisal → causal inference review → replication and multiverse review → survey and poll interpretation → prediction market evidence appraisal |
| `crisis_and_health_communication` | `information_environment` | 6 | crisis rumor monitoring → rumor and virality assessment → health misinformation assessment → election narrative threat assessment → counter-messaging strategy → resilience metrics design |
| `calibrated_judgment_and_attribution` | `research_methods` | 6 | cognitive bias audit → trust and credibility modeling → disinformation attribution → insider report triage → calibrated estimation → probabilistic forecasting evaluation |

## Boundaries

A playbook asserts only that the listed skills form a useful authored sequence
for the named task under their individual defensive boundaries. It does not
establish field effectiveness, empirical routing quality, or authorization to
act. Each step’s `action` is a short handoff instruction; full evidence,
uncertainty, privacy, and anti-criteria requirements remain in the referenced
skill’s `SKILL.md` and `workflow.md`.
