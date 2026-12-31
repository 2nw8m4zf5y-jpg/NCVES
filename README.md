# NCVES — Universal Research Platform

**Product status:** FOUNDATION / DRAFT  
**Current starting phase:** PH-00 — Mission, user needs and research charter  
**Current gate:** NCVES-GATE-00 — Charter / OPEN / NOT ACCEPTED  
**System contract input:** Rev0.3.0 — DRAFT / NOT EFFECTIVE  
**Roadmap input:** Rev1.2.0 — DRAFT / NOT EFFECTIVE

NCVES is a new, standalone, domain-neutral research platform. It is designed to turn research of a clearly scoped subject into a traceable workflow with stable identities, finite work, explicit uncertainty, independently challengeable evaluation and reproducible evidence.

## Clean-start rule

This product starts at PH-00. The historical NAGAPLAS Level 4 250-case register is not the starting backlog, product requirements baseline, architecture, acceptance suite or progress denominator. Historical artifacts remain separate and preserved. Any future reuse requires an explicit scope and owner-authorized migration decision.

## Current foundation

- [Product Charter](specifications/architecture/NCVES_PRODUCT_CHARTER_DRAFT.md)
- [Concept of Operations](specifications/architecture/NCVES_CONOPS_Rev0.1.0_DRAFT.md)
- [Stakeholder Needs](specifications/requirements/NCVES_STAKEHOLDER_NEEDS_Rev0.1.0_DRAFT.md)
- [Initial Threat Model](specifications/security/NCVES_INITIAL_THREAT_MODEL_Rev0.1.0_DRAFT.md)
- [Conceptual Data Model](specifications/architecture/NCVES_CONCEPTUAL_DATA_MODEL_Rev0.1.0_DRAFT.md)
- [Identity and Traceability](specifications/architecture/NCVES_IDENTITY_AND_TRACEABILITY_STANDARD_Rev0.1.0_DRAFT.md)
- [Lifecycle and State Machine](specifications/architecture/NCVES_LIFECYCLE_AND_STATE_MACHINE_Rev0.1.0_DRAFT.md)
- [Source and Evidence Provenance](specifications/architecture/NCVES_SOURCE_AND_EVIDENCE_PROVENANCE_Rev0.1.0_DRAFT.md)
- [Roadmap and Work-Package Model](specifications/architecture/NCVES_WORK_PACKAGE_AND_ROADMAP_MODEL_Rev0.1.0_DRAFT.md)
- [Engineering Mandate Rev0.7.1 — APPROVED / ACTIVE](specifications/NCVES_ENGINEERING_MANDATE_Rev0.7.1.md)
- [Oracle and Evaluation Model](specifications/architecture/NCVES_ORACLE_AND_EVALUATION_MODEL_Rev0.1.0_DRAFT.md)
- [Capability and Extension Model](specifications/architecture/NCVES_EXTENSION_AND_CAPABILITY_MODEL_Rev0.1.0_DRAFT.md)
- [310-item Proposed Requirements Register](specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv)
- [PH-00 to PH-08 Foundation Acceptance Suite](specifications/verification/NCVES_FOUNDATION_ACCEPTANCE_TESTS_Rev0.1.0_DRAFT.csv)
- [Three-Family Synthetic Fixtures](specifications/fixtures/synthetic/NCVES_THREE_FAMILY_MODEL_FIXTURES_Rev0.1.0_DRAFT.json)
- [Bounded Structural Check Record](reports/foundation/20261224_NCVES_THREE_FAMILY_FIXTURE_STRUCTURAL_CHECK.md)
- [PH-00 Coverage Gap Review](reports/foundation/20261224_NCVES_PH00_COVERAGE_GAP_REVIEW.md)
- [PH-00 to PH-14 Phase Tracker — Rev0.4.0](reports/foundation/20261226_NCVES_PHASE_STATUS_TRACKER_Rev0.4.2_DRAFT.md)
- [Stakeholder Needs Traceability](specifications/traceability/NCVES_STAKEHOLDER_NEEDS_TRACEABILITY_Rev0.1.0_DRAFT.csv)
- [Public Engineering Method Adaptation](specifications/architecture/NCVES_ENGINEERING_METHOD_ADAPTATION_Rev0.1.0_DRAFT.md)
- [Pinned Roadmap Rev1.2.0 Identifier Catalog](specifications/traceability/NCVES_ROADMAP_REFERENCE_CATALOG_Rev1.2.0_DRAFT.csv)
- [Requirement Origin and SYS-288 Completion Worksheet](specifications/requirements/NCVES_REQUIREMENT_ORIGIN_AND_SYS288_COMPLETION_WORKSHEET_Rev0.1.0_DRAFT.csv)
- [Requirement Origin and SYS-288 Method](specifications/verification/NCVES_REQUIREMENT_ORIGIN_AND_SYS288_COMPLETION_METHOD_Rev0.1.0_DRAFT.md)
- [Threat and Data-Flow Assessment Worksheet](specifications/security/NCVES_THREAT_AND_DATA_FLOW_ASSESSMENT_WORKSHEET_Rev0.1.0_DRAFT.csv)
- [PH-00 Acceptance Readiness Matrix](specifications/verification/NCVES_PH00_ACCEPTANCE_READINESS_MATRIX_Rev0.1.0_DRAFT.csv)
- [Oracle Registry Schema](specifications/verification/NCVES_ORACLE_REGISTRY_SCHEMA_Rev0.1.0_DRAFT.csv)
- [Owner Decision Reconciliation Proposal](specifications/governance/NCVES_PH00_OWNER_DECISION_RECONCILIATION_PROPOSAL_Rev0.1.0_DRAFT.md)
- [NCVES-AUDIT-032 Remediation Plan Rev0.2.0](research/PH00/NCVES_AUDIT032_REMEDIATION_PACKAGE_PLAN_Rev0.6.0_DRAFT.md)
- [NCVES-AUDIT-032 Checkpoint 019](research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_019.md)
- [PH-00 Active Evidence Index 006](research/PH00/NCVES_PH00_RESEARCH_REVIEW_SYS051_SYS062_INDEX_002.md)
- [Gate-08 Alignment Change Log 004](research/PH00/NCVES_GATE08_ALIGNMENT_CHANGELOG_004.md)
- [Audit032 Branch Integration Blocker 001](research/PH00/NCVES_AUDIT032_BRANCH_INTEGRATION_BLOCKER_001.md)

## Engineering sequence

The initial roadmap order is PH-00 through PH-08 foundation definition and validation, followed by PH-09 execution core, PH-10 interface/dashboard, PH-11 security hardening, PH-12 first vertical slice, PH-13 domain pilots and carefully governed historical knowledge migration, and PH-14 production hardening.

The execution engine is deliberately not being started before the foundational data model, identity, state, evidence, work-package, extension and Oracle contracts are reviewed and validated. Technology selection remains open until the roadmap's data, security, scale, offline, concurrency and budget constraints are established.

## Current truthful status

- Foundation specifications: DRAFT / OWNER REVIEW REQUIRED.
- System requirements: 310 records; all PROPOSED / DRAFT_INPUT_ONLY.
- Foundation acceptance suite: 55 cases defined; all NOT_EXECUTED (21 PH-00 cases).
- Three-family fixture structural check: bounded OBSERVATION recorded; not a gate verdict.
- Gate-08 Independent review: NOT STARTED / OPEN / NOT ACCEPTED. ODR-REQ-001 Option A selects the canonical name; Oracle/evaluation readiness remains required acceptance criteria; Oracle independence is NOT ESTABLISHED.
- Gate-08 static alignment validation: exact-head CI run 52968314636 passed on commit 075068615cd8dac5a2256248dc3950ade126b02e. Gate-08 itself remains NOT STARTED / OPEN / NOT ACCEPTED; Oracle independence is NOT ESTABLISHED.
- NCVES-AUDIT-032: FND-003/FND-012 successor corrections prepared; independent Auditor retest pending.
- PH-01: NOT AUTHORIZED.
- Owner approval of the PH-00 charter: NOT RECORDED. The separate Audit032 Owner dispositions do not constitute charter acceptance.
- Runtime engine, real-source connectors, production persistence, build, deployment and production use: NOT IMPLEMENTED.

ODR-REQ-001 Option A resolves the Gate-08 label only. A document, commit, test definition or successful structural check does not by itself pass an acceptance gate.
