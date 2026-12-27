# NCVES Engineering Evidence Handoff — NCGS Rev0.4.0 / AUDIT-064

**Evidence packages:** NCGS-ENG-PKG-000, PKG-001, PKG-002, PKG-003  
**Date:** 2026-12-27  
**Role:** Engineering execution; not independent audit and not Owner approval.

## Authority and recovered mandate

- Recovered owner-authorized NCGS Researcher Mandate from Documents branch governance/ncgs-researcher-mandate-20261224; it is research-only and does not itself grant engineering authority.
- Recovered the Engineering execution prompt at Prompts/001_engineering_ncgs_promt.md; it is operational guidance, not a separate normative engineering mandate.
- The Owner's current 2026-12-27 message is the explicit separate authorization for this bounded Engineering remediation.
- The NCGS completion roadmap places engineering remediation and researcher re-verification next; it is a tracking aid, not a normative contract amendment.
- Canonical NCGS Rev0.3.2 remains protected. NCGS Rev0.4.0 is a draft candidate.

## Current baseline

- Documents candidate commit: 90f59b5c32bd91c0be9d9affc705083af056160e.
- Documents Engineering branch: engineering/ncgs-rev040-audit064-remediation-20261227.
- Current Documents Engineering HEAD: 1d1401e9ddbaef75f6c138217c5a277e062106bd.
- NCVES evidence branch: engineering/ncgs-rev040-audit064-evidence-20261227.
- AUDIT-064 report blob: 5962a6f619e4f48c1337decc06c01e0721dee628.
- Researcher findings: 41 OPEN / 2 BLOCKED; Auditor findings: 5 OPEN.
- Current verdict differences: 118.
- Researcher manifest: 5 stale blob SHAs / 166 entries.
- Unresolved finding references: 9 distinct values / 19 occurrences in 17 ID rows.

## NCGS-ENG-PKG-001 — F-005 preview correction

Implementation commit: d866a0741b2dda5a5e9699a8d60db82d97c29e8b.  
Corrected registry blob: cb4e63da7cd4f0790b0bb0198d29d6959cd45535.
- 275 preview values corrected; all match the Independent Auditor's literal expected values.
- 482 other preview values unchanged.
- 757/757 previews independently reconstructed in the Engineering session.
- Contract text unchanged.
- Preview validator, fixtures, tests and CI workflow added.
- F-005 and Auditor finding NCGS-AUD-2026-003 remain OPEN pending normative marker semantics and independent retest.

## NCGS-ENG-PKG-002 — F-001 applicability schema enforcement

Implementation commit: 8f61ba01906bff8214ed47ef2b97e40dd7c990a5.  
Schema blob: 2bbab28c541cbcb72420a65953e156f33af62779.  
Semantic validator blob: d2d0587b37f4636e245afb2904c1f0529d283cf4.  
Tests blob: 10b6560901da7d76054ec184cf4e95fa2f63589d.
- Seven always-applicable dimensions are enforced as APPLICABLE.
- Three role dimensions are constrained by cross-field status/applicability/rationale rules.
- NOT_APPLICABLE requires matching status and a non-empty field-specific rationale.
- UNASSESSED role applicability requires NOT_ASSESSED status.
- Orphan/unknown rationales are rejected.
- Session-side independent cross-field check: zero violations across 757 current entries.
- Registry values remain unchanged: all 757 implementation/integration/delivery dimensions remain UNASSESSED / NOT_ASSESSED.
- Owner decision proposal is stored; role-assessment criteria remain unresolved.
- F-001 remains OPEN; schema implementation is not acceptance.

## NCGS-ENG-PKG-003 — F-009 contract-index validation

Implementation commit: dc84bdb957554f677c08ebb14aa54fa997313d53.
- Entry schema enforces primary subject family membership in applicable families.
- Top-level Draft 2020-12 index schema added.
- Entry schema now requires title and typed authoritative source location.
- Semantic validator enforces canonical family/refinement ordering, derived cross_cutting, duplicate identity and source integrity.
- One SEC-001 index entry is based on the explicit NCGS example; this is a PARTIAL validation instance, not a full index.
- Coverage register lists six canonical Documents contracts; five require Owner-approved classification and index-scope decision.
- F-009 remains OPEN.

## Auditor finding intake and GitHub Issues

No pre-existing NCGS GitHub Issues were found in Documents, Bimob or NCVES. Five Engineering tracking Issues were created in Documents and each received an explicit acknowledgement comment:

- NCGS-AUD-2026-003 — Issue #35: https://github.com/2nw8m4zf5y-jpg/Documents/issues/35
- NCGS-AUD-2026-004 — Issue #36: https://github.com/2nw8m4zf5y-jpg/Documents/issues/36
- NCGS-AUD-2026-005 — Issue #37: https://github.com/2nw8m4zf5y-jpg/Documents/issues/37
- NCGS-AUD-2026-006 — Issue #38: https://github.com/2nw8m4zf5y-jpg/Documents/issues/38
- NCGS-AUD-2026-007 — Issue #39: https://github.com/2nw8m4zf5y-jpg/Documents/issues/39

All five remain OPEN. The issue register is an Engineering mirror, not the Auditor's source register. No Auditor report, findings CSV, handoff, evidence ledger or branch was modified. Auditor-owned findings remain open pending Independent Auditor verification.

## CI execution blocker

Five push-triggered runs were recorded: 52127607070, 52127735931, 52128106768, 52128973176 and 52131825414. Each completed with FAILURE before any test step: steps=null, logs_url=null, artifacts empty. The first two API job payloads showed runner_id=0. No Python tests, Draft 2020-12 validation, preview validator, applicability validator or contract-index validator are proven executed. Root cause of runner allocation failure is UNKNOWN.

The five attempts are preserved in NCGS_ENG_PKG_001_CI_RUNS_ADDENDUM_20261227.md. Do not describe the failures as test failures; no test command ran. Owner/repository-administrator action is required to restore an authorized runner or provide another approved execution environment.

## Draft PR

- Documents PR #40: https://github.com/2nw8m4zf5y-jpg/Documents/pull/40
- Base: research/ncgs-id-normalization-rev040-20261224.
- Head: engineering/ncgs-rev040-audit064-remediation-20261227 @ 1d1401e9ddbaef75f6c138217c5a277e062106bd.
- PR remains DRAFT / OPEN / NOT MERGED.

## Authority and source protection

The Owner's 2026-12-27 instruction authorizes bounded Engineering remediation. Normative contract changes, ambiguous policy choices, canonical identity decisions and Owner-controlled approvals remain blocked pending the specific Owner decision. Auditor findings remain OPEN until the Independent Auditor verifies exact corrected SHAs.

This NCVES branch stores evidence/handoff artifacts only. It does not modify the NCVES roadmap or system contract, both DRAFT / OWNER REVIEW REQUIRED / NO NORMATIVE EFFECT. No Documents Researcher or Auditor branch/report is modified. No merge, release, approval, activation or Owner acceptance is performed.

## Current files synchronized

- evidence/NCGS/NCGS_ENGINEERING_BASELINE_20261227.md
- evidence/NCGS/NCGS_ENG_PKG_001_F005_REMEDIATION_REPORT.md
- evidence/NCGS/NCGS_ENG_PKG_001_CI_RUNS_ADDENDUM_20261227.md
- evidence/NCGS/NCGS_ENG_PKG_002_F001_SCHEMA_ENFORCEMENT_20261227.md
- evidence/NCGS/NCGS_F001_OWNER_DECISION_PROPOSAL_20261227.md
- evidence/NCGS/NCGS_ENG_PKG_003_F009_CONTRACT_INDEX_VALIDATION_20261227.md
- evidence/NCGS/NCGS_F009_CONTRACT_INDEX_CLASSIFICATION_OWNER_DECISION_20261227.md
- handoffs/NCGS/NCGS_AUDIT064_ENGINEERING_HANDOFF_20261227.md
- registers/NCGS/NCGS_ENGINEERING_FINDING_MATRIX_20261227.csv
- registers/NCGS/NCGS_AUDIT_FINDING_REGISTER.md
- registers/NCGS/NCGS_CONTRACT_INDEX_COVERAGE_20261227.csv

Documents also contains the 3,370-row source-locator crosswalk. No tests are claimed as executed.

## Next bounded work

Continue with non-normative schema/index/validator work whose requirements are explicit. Keep Owner-dependent role-assessment criteria, normative contradictions, missing authority and unresolved lifecycle semantics blocked; continue independent work in parallel.


## NCGS-ENG-PKG-004 — F-011 §11.2 contract-index model

Documents implementation commit: 717641a2cffba24a7ccaedb771dacecae5aba342. Current Documents branch head at synchronization: 74a32985b37441f8b048079ea0ce619caba8c419.

Implemented strict Draft 2020-12 entry and top-level index schemas requiring the §11.2 minimum fields, exact source revision identity, parent/child links, typed relationships, dependencies, implementation/verification/integration/delivery/acceptance states, and conflict/deviation/blocker collections. Added generation provenance, semantic duplicate/reciprocity/target checks, synthetic complete fixture and seven tests. Existing SEC-001 example remains deliberately incomplete and is expected to fail closed; no Owner-controlled approver, spec_hash or state was invented.

CI run 52153521054 completed FAILURE before test steps; steps list empty. Tests and schema validation remain NOT EXECUTED in CI. F-011 remains OPEN pending full authoritative index generation, full graph/cycle validation, exact-SHA test execution and Independent Auditor retest.

Evidence report: evidence/NCGS/NCGS_ENG_PKG_004_F011_CONTRACT_INDEX_MODEL_20261227.md. Engineering matrix copy updated; F-011 engineering status IMPLEMENTED / RETEST_PENDING. PR #40 remains DRAFT / OPEN / NOT MERGED.


## NCGS-ENG-PKG-005 — F-022 mandatory record schemas

Documents implementation commit: 3f759a497e8d7c0b32f1f4924788a0367c65e01c. Documents tracking update commit: b9a1b35cfa394227c0832b41831ea433098b0858.

Added six Draft 2020-12 schema files: contract-record, evidence-bundle, revocation-record, human-review-attestation, delegation-record and transition-event. Added positive/negative synthetic fixtures and test_record_schemas.py. Schemas encode the explicit minimums in NCGS §§24.3–24.8, including automated-test evidence requirements, retroactive revocation rationale, human-only reviewer field, delegation signature envelope and legal lifecycle event tuples.

These schemas do not establish trusted keys, cryptographic verification, actor authority, event-chain integrity, immutable custody, artifact byte hashes or human identity. Semantic validators and trust/identity infrastructure remain outstanding. CI run 52153971720 failed before steps; all tests and schema checks are NOT EXECUTED. F-022 remains OPEN.


## NCGS-ENG-PKG-006 — F-018 / F-025 / F-032; F-014 Owner boundary

Documents implementation commit: d81282ce022f05b9c32f2c50398728685dc48b87. Documents tracking update commit: 3277c08d1917d3747c959d1c3d00ddc63e3a4d8f.

F-025: created contracts/NCGS/templates/CONTRACT_TEMPLATE_Rev0.1.md with all 16 §9 sections, requirement metadata and explicit N/A rationale process; added synthetic sample and structural tests. F-018: added contracts/NCGS/README.md and a mode-120000 symlink to the existing canonical NCGS Rev0.4.0 file. Canonical Markdown bytes and location remain unchanged; Auditor must decide whether symlink satisfies §15. F-032: added validate_schema_set.py and a CI step to meta-validate every NCGS schema. Run 52154324464 failed before steps; all new tests and schema checks are NOT EXECUTED.

F-014: normative edit remains blocked. No contract text changed. Owner proposal evidence/NCGS/NCGS_F014_OWNER_DECISION_PROPOSAL_20261227.md presents options A/B/C for a controlled candidate-only amendment. The engineering matrix records F-014 BLOCKED — OWNER NORMATIVE DECISION REQUIRED.


## NCGS-ENG-PKG-007 — F-013 / F-015 / F-036

Documents implementation commit: 3310a749ca8850c889b85dc8ff707d2237944d22. Documents tracking update commit: feddc4de1b8349f3551f3db3927d3533fe7d290f.

F-013: added requirement-record schema for seven exact §10.3 states plus separate implementation/verification states and traceability fields. The normative source does not define requirement-status transitions; no transition matrix was invented. Owner proposal is included. F-015: added strict traceability-edge schema for adjacent node pairs in §11.1. F-036: registry schema now requires a single DOCUMENT root with null parent and non-root NCGS parent IDs; added graph validator and SPLIT/MERGE lineage event schema with semantic checks. Baseline inspection observed 757 records, one DOCUMENT root and no unresolved parent refs; this was not a committed validator run.

CI run 52154790553 failed before steps; all new tests are NOT EXECUTED. F-013, F-015 and F-036 remain OPEN pending exact-SHA execution and Independent Auditor retest. F-013 additionally requires Owner decision on lifecycle transition semantics.


## NCGS-ENG-PKG-008 — F-019 source snapshot

Documents implementation commit: 5a2d38d80d64223c3d0b6bdc3d1e230372f2f491. Tracking update commit: 1514fa7b87407cd0d47d9c867034332db1a349e4.

Created a machine-readable immutable source-locator manifest for exact Researcher candidate commit 90f59b5c32bd91c0be9d9affc705083af056160e and tree 2da40b162456e81f3e7d347d2a0d88c44abb917a. It records all 101 blob paths/SHAs, capture time, tree search scope and absence-claim limitations, test baseline and separate Engineering workflow evidence. Git blob SHA is not conflated with SHA-256. No content SHA-256 digests were computed. F-019 remains OPEN pending Auditor review of completeness and any additional digest/custody requirements.


## NCGS-ENG-PKG-009 — F-021 AI/automation delegation guard

Documents implementation commit: 327c72333d6b5af0a4e3f534e5c7ed76ed4ea473. Tracking update commit: ea6ae0501c7945a47d8d3308c6de1f20d8bc1bc2.

Delegation schema now requires delegate_type HUMAN/AI/AUTOMATION. Semantic validator rejects the explicit AI/automation prohibited capabilities from NCGS-000514/000518 and reversed validity intervals. Added positive/negative policy tests. NCGS-000390 still contains the broader “unless separately delegated” exception; normative edit is blocked pending Owner decision ODR-002. Cryptographic signature verification and trusted key registry are not established. CI run 52155335880 was queued at last observation; no step results were available. F-021 remains CRITICAL / OPEN.

Consolidated Owner decision register: evidence/NCGS/NCGS_OWNER_DECISION_REGISTER_20261227.md.


## NCGS-ENG-PKG-004 Addendum 001 — F-011 graph integrity

Documents implementation commit: 5433e1d5cbba44354175ef562b5fc51f61ff272b. Tracking update commit: bdf94e81fe7c32ecb3da530b45a0b5be1b5dcbb7.

Contract-index semantic validator now checks reciprocal exact-revision parent/child links, matching parent requirement coverage on both sides, duplicate references and acyclic parent hierarchy. Added negative tests for coverage mismatch and hierarchy cycles. CI run 52155756891 failed before steps; tests NOT EXECUTED. F-011 remains OPEN pending complete authoritative index, exact-SHA execution and Independent Auditor retest.
