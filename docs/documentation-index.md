# Documentation index — CogSecSkills

Agentic tool-use skills for Cognitive Security and analytic tradecraft, with a harness-neutral registry, validation gates, and manuscript evidence.

This index lists every Markdown document tracked under `docs/` in this repository.

| Document | Title / purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | AGENTS.md - Public Documentation |
| [DESIGN.md](DESIGN.md) | CogSecSkills Design System |
| [README.md](README.md) | CogSecSkills Documentation |
| [ageint/AGENTS.md](ageint/AGENTS.md) | AGENTS.md — AGEINT primers |
| [ageint/README.md](ageint/README.md) | AGEINT — Educational Upstream for CogSecSkills |
| [ageint/adversarial-assurance.md](ageint/adversarial-assurance.md) | Adversarial Assurance |
| [ageint/cognitive-security.md](ageint/cognitive-security.md) | Cognitive Security |
| [ageint/counterintelligence.md](ageint/counterintelligence.md) | Counterintelligence (Defensive) |
| [ageint/information-environment.md](ageint/information-environment.md) | The Information Environment |
| [ageint/osint-integrity.md](ageint/osint-integrity.md) | OSINT Integrity |
| [ageint/research-methods.md](ageint/research-methods.md) | Research Methods for Analysis |
| [ageint/structured-analytic-techniques.md](ageint/structured-analytic-techniques.md) | Structured Analytic Techniques (SATs) |
| [analyst-output-review.md](analyst-output-review.md) | Analyst Output Review Protocol |
| [api/AGENTS.md](api/AGENTS.md) | AGENTS.md — API references |
| [api/README.md](api/README.md) | CogSecSkills interfaces |
| [api/index.md](api/index.md) | API Reference — `CogSecSkills` |
| [architecture.md](architecture.md) | Architecture |
| [audit/AGENTS.md](audit/AGENTS.md) | AGENTS.md — Historical audit reports |
| [audit/CORE-01-generated-skill-md-front-matter-embeds-unescaped-registry.md](audit/CORE-01-generated-skill-md-front-matter-embeds-unescaped-registry.md) | CORE-01: Generated SKILL.md front matter embeds unescaped registry summary, producing invalid YAML for entries whose summary contains ': ' |
| [audit/CORE-02-documented-usage-scaffold-skill-id-root-path-work.md](audit/CORE-02-documented-usage-scaffold-skill-id-root-path-work.md) | CORE-02: Documented usage `scaffold <skill-id> [--root PATH]` cannot work: --root is registered only on the top-level parser |
| [audit/CORE-03-author-batch-s-per-item-exception-tuple-too.md](audit/CORE-03-author-batch-s-per-item-exception-tuple-too.md) | CORE-03: author_batch's per-item exception tuple is too narrow; a malformed _def.json aborts the whole batch with a raw traceback instead of the promised failed-report |
| [audit/CORE-04-render-definition-writes-definition-fields-tags-triggers-inputs.md](audit/CORE-04-render-definition-writes-definition-fields-tags-triggers-inputs.md) | CORE-04: render_definition writes definition fields (tags/triggers/inputs/outputs) without validation, so authored skills can fail SkillSpec parsing while the author command exits 0 |
| [audit/CORE-05-skillspec-mapping-str-coerces-harness-version-values-harness.md](audit/CORE-05-skillspec-mapping-str-coerces-harness-version-values-harness.md) | CORE-05: SkillSpec.from_mapping str()-coerces harness and version values: `harness: {claude: null}` becomes the adapter path 'None' and passes the conformance has_adapter check |
| [audit/CORE-06-str-list-strips-list-items-returns-single-string.md](audit/CORE-06-str-list-strips-list-items-returns-single-string.md) | CORE-06: _as_str_list strips list items but returns the single-string form unstripped |
| [audit/CORE-07-load-config-bool-coerces-require-references-quoted-false.md](audit/CORE-07-load-config-bool-coerces-require-references-quoted-false.md) | CORE-07: load_config bool()-coerces require_references, so quoted `"false"` silently becomes true |
| [audit/CORE-08-load-registry-raises-typeerror-instead-specerror-skills-empty.md](audit/CORE-08-load-registry-raises-typeerror-instead-specerror-skills-empty.md) | CORE-08: load_registry raises TypeError instead of SpecError when `skills:` is empty/null |
| [audit/CORE-09-definition-path-definition-skill-unpack-split-1-two.md](audit/CORE-09-definition-path-definition-skill-unpack-split-1-two.md) | CORE-09: definition_path / definition_from_skill unpack `split('.', 1)` into two variables and crash with an opaque ValueError on a dot-less id |
| [audit/CORE-10-catalogue-output-writes-without-creating-parent-directories.md](audit/CORE-10-catalogue-output-writes-without-creating-parent-directories.md) | CORE-10: `catalogue --output` writes without creating parent directories |
| [audit/CORE-11-list-limit-accepts-negative-integers-silently-returns-all.md](audit/CORE-11-list-limit-accepts-negative-integers-silently-returns-all.md) | CORE-11: `list --limit` accepts negative integers and silently returns all-but-last-N rows |
| [audit/CORE-12-load-config-str-coerces-harness-list-entries-null.md](audit/CORE-12-load-config-str-coerces-harness-list-entries-null.md) | CORE-12: load_config str()-coerces harness list entries: null/number elements become harness names 'None'/'3' |
| [audit/CORE-13-promote-implemented-regex-surgery-silently-ops-registry-formatting.md](audit/CORE-13-promote-implemented-regex-surgery-silently-ops-registry-formatting.md) | CORE-13: promote_to_implemented regex surgery silently no-ops when registry formatting drifts |
| [audit/CORE-14-duplicate-yaml-keys-silently-last-wins-every-spec.md](audit/CORE-14-duplicate-yaml-keys-silently-last-wins-every-spec.md) | CORE-14: Duplicate YAML keys are silently last-wins in every spec/config/registry load path |
| [audit/CORE-15-discover-skills-tolerates-duplicate-skill-ids-disk-unlike.md](audit/CORE-15-discover-skills-tolerates-duplicate-skill-ids-disk-unlike.md) | CORE-15: discover_skills tolerates duplicate skill ids on disk (unlike the registry, which raises), and dict-based consumers silently drop one |
| [audit/DOCS-01-docs-harness-cookbook-md-references-non-existent-skill.md](audit/DOCS-01-docs-harness-cookbook-md-references-non-existent-skill.md) | DOCS-01: docs/harness-cookbook.md references a non-existent skill id counterintelligence.elicitation_resistance |
| [audit/DOCS-04-claude-md-misstates-ci-coverage-gate-90-ci.md](audit/DOCS-04-claude-md-misstates-ci-coverage-gate-90-ci.md) | DOCS-04: CLAUDE.md misstates the CI coverage gate as >=90% when CI enforces 97 |
| [audit/DOCS-07-cli-md-calls-implementation-modules-sibling-modules-omits.md](audit/DOCS-07-cli-md-calls-implementation-modules-sibling-modules-omits.md) | DOCS-07: cli.md calls the implementation modules 'sibling modules' and omits four commands from the cli.py module summary |
| [audit/DOCS-08-docs-readme-md-gives-incomplete-regeneration-command-docs.md](audit/DOCS-08-docs-readme-md-gives-incomplete-regeneration-command-docs.md) | DOCS-08: docs/README.md gives an incomplete regeneration command for docs/catalogue.md |
| [audit/DOCS-09-isa-md-constraint-still-describes-private-sidecar-layout.md](audit/DOCS-09-isa-md-constraint-still-describes-private-sidecar-layout.md) | DOCS-09: ISA.md constraint still describes the private-sidecar layout that no longer exists |
| [audit/DOCS-10-readme-md-renders-two-example-links-without-separator.md](audit/DOCS-10-readme-md-renders-two-example-links-without-separator.md) | DOCS-10: README.md renders two example links without a separator |
| [audit/EVAL-01-eval-fixtures-machine-generated-very-expected-answers-they.md](audit/EVAL-01-eval-fixtures-machine-generated-very-expected-answers-they.md) | EVAL-01: Eval fixtures are machine-generated from the very expected answers they 'review' (same-source circularity) |
| [audit/EVAL-02-rubric-scoring-tautological-gate-fails-unless-every-dimension.md](audit/EVAL-02-rubric-scoring-tautological-gate-fails-unless-every-dimension.md) | EVAL-02: Rubric scoring is tautological: the gate fails unless every dimension scores the maximum 2 |
| [audit/EVAL-03-grader-reduces-substring-presence-fixture-s-own-text.md](audit/EVAL-03-grader-reduces-substring-presence-fixture-s-own-text.md) | EVAL-03: 'Grader' reduces to substring presence in the fixture's own text; rubric dimensions are not measurable in code |
| [audit/EVAL-04-router-validation-circular-scenario-queries-were-authored-route.md](audit/EVAL-04-router-validation-circular-scenario-queries-were-authored-route.md) | EVAL-04: Router 'validation' is circular: scenario queries were authored to route, and routing is only checked against the author's own expectation |
| [audit/EVAL-05-reviewed-local-fixture-provenance-has-review-process-behind.md](audit/EVAL-05-reviewed-local-fixture-provenance-has-review-process-behind.md) | EVAL-05: 'Reviewed local fixture' provenance has no review process behind it; selection is 1:1 authored self-consistent fixtures (survivorship) |
| [audit/EVAL-07-hardcoded-28-fixture-constant-presented-coverage-metric.md](audit/EVAL-07-hardcoded-28-fixture-constant-presented-coverage-metric.md) | EVAL-07: Hardcoded '28 fixture' constant presented as a coverage metric |
| [audit/EVAL-08-scenario-expected-response-contract-never-checked-against-expected.md](audit/EVAL-08-scenario-expected-response-contract-never-checked-against-expected.md) | EVAL-08: Scenario expected_response contract is never checked against the expected answer that supposedly satisfies it |
| [audit/EVAL-09-stale-contradictory-statistical-claims-across-documentation-coverage-test.md](audit/EVAL-09-stale-contradictory-statistical-claims-across-documentation-coverage-test.md) | EVAL-09: Stale and contradictory statistical claims across documentation (coverage %, test counts, score matrix presentation) |
| [audit/README.md](audit/README.md) | Red-Team Audit Reports — 2026-09-10 |
| [audit/REG-01-malformed-official-doc-url-autogen-profile-doubled-slash.md](audit/REG-01-malformed-official-doc-url-autogen-profile-doubled-slash.md) | REG-01: Malformed official_doc_url for autogen profile (doubled slash) |
| [audit/REG-02-registryentry-obj-coerces-required-keys-str-contradicting-spec.md](audit/REG-02-registryentry-obj-coerces-required-keys-str-contradicting-spec.md) | REG-02: RegistryEntry.from_obj coerces required keys with str(), contradicting the spec layer's explicit anti-coercion policy |
| [audit/REG-03-group-vocabulary-enforcement-silently-degrades-groups-yaml-absent.md](audit/REG-03-group-vocabulary-enforcement-silently-degrades-groups-yaml-absent.md) | REG-03: Group-vocabulary enforcement silently degrades when groups.yaml is absent |
| [audit/REPRO-01-zenodo-json-version-1-0-0-drifts-1.md](audit/REPRO-01-zenodo-json-version-1-0-0-drifts-1.md) | REPRO-01: .zenodo.json version (1.0.0) drifts from the 1.7.0 declared everywhere else, and the drift gate cannot see it |
| [audit/REPRO-02-citation-cff-uses-invalid-cff-version-version-doi.md](audit/REPRO-02-citation-cff-uses-invalid-cff-version-version-doi.md) | REPRO-02: CITATION.cff uses an invalid cff-version and a version DOI mislabeled for the wrong release |
| [audit/REPRO-03-release-claim-matrix-hard-codes-doi-status-contradicts.md](audit/REPRO-03-release-claim-matrix-hard-codes-doi-status-contradicts.md) | REPRO-03: Release claim matrix hard-codes a DOI status that contradicts the files it reads |
| [audit/REPRO-04-figure-drift-gate-detect-semantic-staleness-100-skills.md](audit/REPRO-04-figure-drift-gate-detect-semantic-staleness-100-skills.md) | REPRO-04: Figure drift gate cannot detect semantic staleness; '100 skills' is hard-coded in figure code |
| [audit/REPRO-05-ci-enforces-gates-contributor-docs-never-mention-docs.md](audit/REPRO-05-ci-enforces-gates-contributor-docs-never-mention-docs.md) | REPRO-05: CI enforces gates the contributor docs never mention; docs mention a gate CI does not run |
| [audit/REPRO-06-coverage-gate-numbers-conflict-across-pyproject-contributing-ci.md](audit/REPRO-06-coverage-gate-numbers-conflict-across-pyproject-contributing-ci.md) | REPRO-06: Coverage gate numbers conflict across pyproject, CONTRIBUTING, and CI |
| [audit/REPRO-07-release-metadata-check-never-enforces-clean-worktree-requirement.md](audit/REPRO-07-release-metadata-check-never-enforces-clean-worktree-requirement.md) | REPRO-07: release-metadata --check never enforces the clean-worktree requirement in CI |
| [audit/REPRO-08-committed-generated-surface-includes-raw-latex-build-byproducts.md](audit/REPRO-08-committed-generated-surface-includes-raw-latex-build-byproducts.md) | REPRO-08: Committed generated surface includes raw LaTeX build byproducts with no provenance manifest |
| [audit/REPRO-09-pyproject-comment-claims-pandas-figures-extra.md](audit/REPRO-09-pyproject-comment-claims-pandas-figures-extra.md) | REPRO-09: pyproject comment claims pandas is in the figures extra; it is not |
| [audit/TEST-01-contributing-md-s-mocks-tests-rule-violated-monkeypatching.md](audit/TEST-01-contributing-md-s-mocks-tests-rule-violated-monkeypatching.md) | TEST-01: CONTRIBUTING.md's 'No mocks in tests' rule violated by monkeypatching that fakes real behavior in 6 files |
| [audit/TEST-02-vacuous-tautological-assertions-tests-only-check-doesn-t.md](audit/TEST-02-vacuous-tautological-assertions-tests-only-check-doesn-t.md) | TEST-02: Vacuous/tautological assertions: tests that only check 'it doesn't crash' or 'list is non-empty' |
| [audit/TEST-03-hard-coded-catalogue-totals-100-28-7-8.md](audit/TEST-03-hard-coded-catalogue-totals-100-28-7-8.md) | TEST-03: Hard-coded catalogue totals (100/28/7/8) pinned in many tests — silent drift pins acknowledged in CONTRIBUTING but spread across 5+ files |
| [audit/TEST-04-cwd-dependent-live-tree-tests-use-path-cwd.md](audit/TEST-04-cwd-dependent-live-tree-tests-use-path-cwd.md) | TEST-04: CWD-dependent live-tree tests use Path.cwd() — order/environment-sensitive |
| [audit/TEST-05-chmod-000-permission-test-root-unsafe-environment-dependent.md](audit/TEST-05-chmod-000-permission-test-root-unsafe-environment-dependent.md) | TEST-05: chmod-000 permission test is root-unsafe and environment-dependent |
| [audit/TEST-06-coverage-driven-test-files-assert-implementation-lines-constants.md](audit/TEST-06-coverage-driven-test-files-assert-implementation-lines-constants.md) | TEST-06: Coverage-driven test files assert implementation lines and constants, not behavior |
| [audit/TEST-07-massive-duplication-between-coverage-variant-test-files-same.md](audit/TEST-07-massive-duplication-between-coverage-variant-test-files-same.md) | TEST-07: Massive duplication between coverage-variant test files (same fixtures/asserts copied verbatim) |
| [audit/TEST-08-contract-tests-pin-exact-doc-prose-heading-inventory.md](audit/TEST-08-contract-tests-pin-exact-doc-prose-heading-inventory.md) | TEST-08: Contract tests pin exact doc prose and heading inventory — high churn coupling |
| [audit/TEST-09-cli-output-asserted-via-substring-json-fragments-order.md](audit/TEST-09-cli-output-asserted-via-substring-json-fragments-order.md) | TEST-09: CLI output asserted via substring JSON fragments — order/format-coupled |
| [audit/TEST-10-coverage-gaps-negative-path-tests-missing-registry-config.md](audit/TEST-10-coverage-gaps-negative-path-tests-missing-registry-config.md) | TEST-10: Coverage gaps: negative-path tests missing for registry/config edge interactions exercised only via happy path in live conformance |
| [audit-remediation-20261018.md](audit-remediation-20261018.md) | Audit remediation, 2026-10-18 |
| [authoring-skills.md](authoring-skills.md) | Authoring skills |
| [briefs.md](briefs.md) | Handoffs and Operational Briefs |
| [bundles.md](bundles.md) | Portable Skill Bundles |
| [catalogue.md](catalogue.md) | CogSecSkills — Skill Catalogue |
| [claim-boundaries.md](claim-boundaries.md) | What The Gates Prove |
| [claude-code-skills.md](claude-code-skills.md) | Installing CogSecSkills As Native Claude Code Skills |
| [cli.md](cli.md) | CogSecSkills CLI Reference |
| [configuration.md](configuration.md) | Configuration — `cogsecskills.yaml` |
| [connector-boundaries.md](connector-boundaries.md) | Connector Boundary Notes |
| [cross-repo-scoping.md](cross-repo-scoping.md) | Cross-Repo Scoping |
| [evaluation-readiness.md](evaluation-readiness.md) | CogSecSkills Evaluation Readiness |
| [future-validation-protocols.md](future-validation-protocols.md) | Future Validation Protocols |
| [guides/getting-started.md](guides/getting-started.md) | Getting started |
| [guides/manuscript-rendering.md](guides/manuscript-rendering.md) | Manuscript rendering |
| [guides/testing.md](guides/testing.md) | Testing |
| [guides/versioning-and-releases.md](guides/versioning-and-releases.md) | Versioning and releases |
| [harness-cookbook.md](harness-cookbook.md) | Agent Harness Cookbook |
| [harness-installation.md](harness-installation.md) | Installing CogSecSkills Into An Agent Harness |
| [live-eval.md](live-eval.md) | Live Evaluation |
| [manuscript/00_abstract.md](manuscript/00_abstract.md) | Abstract {#sec:abstract} |
| [manuscript/01_introduction.md](manuscript/01_introduction.md) | Library Purpose, Scope, and Reader Map {#sec:introduction} |
| [manuscript/02_system_context.md](manuscript/02_system_context.md) | Source Boundary and the Harness-Neutral Skill Contract {#sec:system_context} |
| [manuscript/03_methods.md](manuscript/03_methods.md) | Source-Owned Skill Authoring and Manuscript Generation {#sec:methods} |
| [manuscript/04_artifacts_and_evidence.md](manuscript/04_artifacts_and_evidence.md) | Evidence Surfaces, Generated Views, and Claim Discipline {#sec:artifacts_evidence} |
| [manuscript/05_reproducibility.md](manuscript/05_reproducibility.md) | Reproducibility, Local Verification, and Render Gates {#sec:reproducibility} |
| [manuscript/06_limitations_and_next_steps.md](manuscript/06_limitations_and_next_steps.md) | Evidence Boundaries, Defensive Governance, and Next Steps {#sec:limitations_next_steps} |
| [manuscript/07_ethics_and_responsible_use.md](manuscript/07_ethics_and_responsible_use.md) | Ethics, Dual-Use, and Responsible Use {#sec:ethics_responsible_use} |
| [manuscript/08_static_evidence_verification.md](manuscript/08_static_evidence_verification.md) | Static Source-Record Verification {#sec:static_evidence_verification} |
| [manuscript/09_ergonomics_and_discovery.md](manuscript/09_ergonomics_and_discovery.md) | Ergonomics, Discovery, and Installation {#sec:ergonomics_discovery} |
| [manuscript/10_operational_playbooks.md](manuscript/10_operational_playbooks.md) | Operational Playbooks {#sec:operational_playbooks} |
| [manuscript/98_symbols_glossary.md](manuscript/98_symbols_glossary.md) | Symbols and Skill-System Glossary {#sec:symbols_glossary} |
| [manuscript/99_references.md](manuscript/99_references.md) | References {#sec:references} |
| [manuscript/AGENTS.md](manuscript/AGENTS.md) | Manuscript Agent Notes - CogSecSkills |
| [manuscript/MANUSCRIPT_STATUS.md](manuscript/MANUSCRIPT_STATUS.md) | Manuscript Status |
| [manuscript/README.md](manuscript/README.md) | Manuscript - CogSecSkills |
| [manuscript/S01_source_surface.md](manuscript/S01_source_surface.md) | Supplemental Claim-Provenance Source Map {#sec:source_surface} |
| [manuscript/S02_release_manifest.md](manuscript/S02_release_manifest.md) | Supplemental Local Release and Render Manifest {#sec:release_manifest} |
| [manuscript/S10_skill_catalogue.md](manuscript/S10_skill_catalogue.md) | Supplemental 156-Skill Catalogue {#sec:supplemental_skill_catalogue} |
| [manuscript/S11_skill_metadata_matrix.md](manuscript/S11_skill_metadata_matrix.md) | Supplemental Skill Metadata and Figure Matrix {#sec:supplemental_skill_metadata_matrix} |
| [manuscript/SYNTAX.md](manuscript/SYNTAX.md) | Manuscript Syntax - CogSecSkills |
| [manuscript/figures/README.md](manuscript/figures/README.md) | Manuscript figures |
| [manuscript/preamble.md](manuscript/preamble.md) | LaTeX Preamble |
| [playbooks.md](playbooks.md) | Operational Playbooks |
| [quality-dashboard.md](quality-dashboard.md) | CogSecSkills Quality Dashboard |
| [release-1.8.0-acceptance.md](release-1.8.0-acceptance.md) | CogSecSkills v1.8.0 — local release acceptance |
| [release-1.8.0-publication.md](release-1.8.0-publication.md) | CogSecSkills v1.8.0 — publication receipt |
| [release-1.9.0-acceptance.md](release-1.9.0-acceptance.md) | CogSecSkills v1.9.0 — local source candidate acceptance |
| [release-1.10.0-acceptance.md](release-1.10.0-acceptance.md) | CogSecSkills v1.10.0 — local release candidate acceptance |
| [release-1.10.0-publication.md](release-1.10.0-publication.md) | CogSecSkills v1.10.0 — publication receipt |
| [release-checklist.md](release-checklist.md) | Release Checklist |
| [release-claim-matrix.md](release-claim-matrix.md) | CogSecSkills Release Claim Matrix |
| [releases/v1.9.0.md](releases/v1.9.0.md) | v1.9.0 — 2026-12-26 |
| [releases/v1.10.0.md](releases/v1.10.0.md) | v1.10.0 — 2026-12-26 |
| [repository-standard.md](repository-standard.md) | docxology public-repository standard (v0.1.0) |
| [review-2026-10-01.md](review-2026-10-01.md) | Repository review and local acceptance — 2026-10-01 |
| [skill-contract.md](skill-contract.md) | The Skill Conformance Contract |
| [skill-graph.md](skill-graph.md) | CogSecSkills Skill Handoff Graph |
| [skill-scorecard.md](skill-scorecard.md) | CogSecSkills Skill Readiness Scorecard |
| [skill-worked-examples.md](skill-worked-examples.md) | CogSecSkills Skill Worked Examples |
| [static-evidence-verification.md](static-evidence-verification.md) | Static evidence verification |
| [verification.md](verification.md) | Verification — CogSecSkills |
