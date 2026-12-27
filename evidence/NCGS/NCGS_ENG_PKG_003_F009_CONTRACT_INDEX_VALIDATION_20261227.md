# NCGS-ENG-PKG-003 — F-009 Contract-Index Validation

**Package status:** PARTIALLY IMPLEMENTED / RETEST PENDING / FINDING OPEN  
**Implementation commit:** dc84bdb957554f677c08ebb14aa54fa997313d53  
**Branch:** engineering/ncgs-rev040-audit064-remediation-20261227  
**Date:** 2026-12-27  
**Candidate baseline:** 90f59b5c32bd91c0be9d9affc705083af056160e

## 1. Finding and source basis

Stable finding: F-009 — Contract-index classification schema and executable validation. Severity HIGH / OPEN.

Primary source: RESEARCH_FINDINGS_REGISTER.csv F-009. Related objects include NCGS-000267 (minimum contract-index classification requirements), NCGS-000755–000757 (subject-family and refinement taxonomy), and NCGS-000690 (broader hierarchy requirement). The latter's typed relationship/dependency graph scope overlaps F-011/F-036 and is not silently folded into this bounded package.

The existing entry schema blob before remediation was 9fc40171387162f20a94cbc92e6f22dba6a8ed83. Its primary-family membership and canonical-order requirements were comments, not executable membership/order checks. No top-level index schema or index instance existed in the candidate tree.

## 2. Implemented changes

### Entry schema
Path: contracts/NCGS/schemas/contract-index-entry.schema.json  
New blob: c68931dcc06f83c33af586055cf397b8e19a3217

- Primary subject family must occur in applicable_subject_families, enforced by 13 explicit Draft 2020-12 if/then rules.
- title is required and non-empty.
- canonical_source is required and typed.
- canonical_source requires repository, branch and path; optional commit_sha/blob_sha must be 40-character lowercase hexadecimal Git SHAs.
- Existing cross_cutting derivation remains machine-enforced.
- Existing allowed family and refinement enums remain authoritative.

### Top-level index schema
Path: contracts/NCGS/schemas/contract-index.schema.json  
Blob: cd69cc28e5223f74b84bc74c6767dd29c4e14376

Defines a non-empty array of contract-index entries and rejects exact duplicate objects.

### Index instance
Path: contracts/NCGS/index/contract-index.json  
Blob: 8da64ea925402ceda98a0139045b4d55a704be34

Contains one SEC-001 entry using the explicit NCGS Rev0.4.0 example:
- primary: SECURITY_PRIVACY_IP;
- applicable families in canonical enum order: PRODUCT, ARCHITECTURE, INTERFACE_PROTOCOL, DATA_PERSISTENCE, SECURITY_PRIVACY_IP, BUILD_RELEASE_DELIVERY;
- refinement levels: L1, L2, L3, L4;
- cross_cutting: true;
- canonical source points to the exact SEC-001 main-branch commit/blob.

This is a PARTIAL validation instance, not a complete repository-wide index. SEC-001 itself remains PROPOSED / DRAFT FOR REVIEW; its inclusion is a schema/validator fixture, not an acceptance decision.

### Coverage register
Path: contracts/NCGS/index/contract-index-coverage.csv  
Blob: 6b92ca452d7d42807a21992baf4b38676ae1fd26

Inventories six canonical Documents contract files. SEC-001 is included from the explicit example. Five other entries remain OWNER_CLASSIFICATION_REQUIRED:
- NCGS Rev0.3.2;
- NCGS Rev0.4.0 draft candidate;
- ADR-006 Rev3.1 candidate;
- AI Copilot C++20 Interop Protocol v1.2.0;
- NAGAPLAS 120 Functions Product Contract Rev0.1.

The coverage file does not classify these five by inference.

### Semantic validator, tests and CI
- Validator: contracts/NCGS/tests/validators/contract_index_validator.py, blob db35b335ce05239623ae7c4dcc1d308cff27cbb8.
- Tests: contracts/NCGS/tests/test_contract_index.py, blob caec9b4ff71f18d93f2a82b95b736d4146a0ad63.
- Positive and negative fixtures cover primary-family membership, family order, refinement order and cross_cutting.
- The semantic validator enforces canonical family/level order, derived cross_cutting, duplicate contract identity, source fields and optional SHA format.
- CI workflow updated to run the validator and retain its JSON report; workflow blob 6a0e90b5001b0b001ea4de9834208dd3fa90ede0.

Canonical array ordering is enforced by the semantic validator. The entry schema enforces allowed values, membership, uniqueness and cross_cutting derivation. No normative contract text was changed.

## 3. Local supplementary checks

The committed validator logic was syntax-checked and exercised in the session's Python 3.13.5 environment with jsonschema 4.26.0 using synthetic positive/negative fixtures. The equivalent Draft 2020-12 schema fragment passed check_schema and valid/invalid fixture checks.

Observed local outcomes:
- valid SEC-001 semantic fixture: PASS;
- primary-family omission: rejected;
- reversed subject-family order: rejected by semantic validator;
- reversed refinement order: rejected by semantic validator;
- cross_cutting mismatch: rejected;
- duplicate contract identity: rejected;
- malformed nested arrays: handled without validator crash.

These are supplementary session checks, not execution of the committed repository test suite, not a full validation of the committed schema file under the pinned CI dependency set, and not CI evidence.

## 4. CI status

Workflow run: 52131825414  
Head SHA: dc84bdb957554f677c08ebb14aa54fa997313d53  
Conclusion: FAILURE before test execution. The job returned steps=null, logs_url=null and no artifacts.

Therefore:
- repository contract-index tests: NOT EXECUTED;
- pinned jsonschema 4.23.0 Draft 2020-12 meta-validation: NOT EXECUTED;
- actual index CLI: NOT EXECUTED.

This is an execution-infrastructure failure, not a failed test result. Runner allocation root cause remains UNKNOWN.

## 5. Remaining F-009 work and Owner decision

F-009 remains OPEN because the committed index contains only the one classification example explicitly stated in the NCGS candidate. Five other canonical Documents contract files require Owner-approved primary family, applicable-family set and refinement-level classification. Owner must also decide whether the index includes only accepted contracts or also candidate/draft revisions, whether revisions are separate entries, and whether authorized repositories beyond Documents are in scope.

Owner decision proposal: NCGS_F009_CONTRACT_INDEX_CLASSIFICATION_OWNER_DECISION_20261227.md.

No canonical contract, NCGS Rev0.3.2, main branch, Researcher branch, Auditor branch or Frozen Master Test Register was modified. No merge, release, independent closure or Owner acceptance is claimed.
