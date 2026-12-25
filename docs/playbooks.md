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

# Validate the playbook registry against registered skills and groups
uv run python -m cogsecskills playbooks --check
```

Text search exits `1` when a query has no match; JSON returns `count: 0`.
Playbook matching uses lexical overlap over id, title, triggers, summary, tags,
and step text. The `playbooks` repository gate checks that every step names a
registered implemented skill and every group is valid.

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

## Boundaries

A playbook asserts only that the listed skills form a useful authored sequence
for the named task under their individual defensive boundaries. It does not
establish field effectiveness, empirical routing quality, or authorization to
act. Each step’s `action` is a short handoff instruction; full evidence,
uncertainty, privacy, and anti-criteria requirements remain in the referenced
skill’s `SKILL.md` and `workflow.md`.
