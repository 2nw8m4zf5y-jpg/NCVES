# NCGS-ENG-PKG-016 Addendum 001 — mandatory verification-path enforcement

**Date:** 2026-12-28  
**Finding:** NCGS-F-015  
**Mode:** Authorized non-normative Engineering remediation  
**Status:** IMPLEMENTED / 25 SYNTHETIC TEST METHODS / TESTS NOT EXECUTED / PRODUCTION GRAPH ABSENT / F-015 OPEN

## 1. Baseline and governing source

- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-rev040-audit064-remediation-20261227
- Baseline commit: 1e8e7cd49ccd65be141608ffb83fe67ed66c9be1
- Contract: contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md
- Contract blob: 5a3544cf3f10610918408ff9a04e1aabfc525657
- Governing clauses: §11.1, NCGS-000262–000265
- Prior validator blob: 68d08fdff2d75d7029460f4e5357837c1b8b17df
- Prior test blob: dfee1a14fe5fefd582e4c0818845bdf2e37f3835

NCGS-000263–000264 require an applicable traceability chain for every in-scope normative requirement. NCGS-000265 allows non-executable verification by review, inspection, formal analysis or other suitable evidence, but requires the method and rationale to be explicit.

## 2. Adversarial counterexample

The previous validator required SOURCE/OWNER_DECISION → REQUIREMENT and REQUIREMENT → CONTRACT links. It only checked later stages when an optional required_paths entry was supplied.

Therefore a graph containing:
- one SOURCE node;
- one REQUIREMENT node;
- one CONTRACT node;
- the two corresponding edges;
- no IMPLEMENTATION, TEST, PROOF or EVIDENCE nodes;
- an empty required_paths object;

could satisfy the existing checks. This is a false-PASS boundary: it contains no explicit verification method/evidence path, despite NCGS-000265.

A second gap was that an EVIDENCE node's node_id was not required to resolve against the separately declared evidence_ids inventory. Edge evidence_refs were checked, but an unregistered EVIDENCE node could remain in the graph.

## 3. Bounded correction

Updated the semantic validator to require, for every explicitly in-scope normative requirement, at least one exact path of one of these forms:

1. SOURCE/OWNER_DECISION → REQUIREMENT → CONTRACT → IMPLEMENTATION → TEST → EVIDENCE
2. SOURCE/OWNER_DECISION → REQUIREMENT → CONTRACT → IMPLEMENTATION → PROOF → EVIDENCE
3. SOURCE/OWNER_DECISION → REQUIREMENT → CONTRACT → PROOF → EVIDENCE

The third path preserves the §11.1 non-executable review/inspection/formal-analysis case. Optional required_paths remain available for additional downstream stages such as INTEGRATION, DELIVERY and OWNER_ACCEPTANCE; the validator does not infer those stages.

The validator now also rejects any EVIDENCE node whose node_id is absent from evidence_ids.

Added two negative regression tests:
- a source/requirement/contract-only graph with no verification path is rejected even when required_paths is empty;
- an EVIDENCE node absent from evidence_ids is rejected.

The test module increases from 23 to 25 methods. The README was updated to describe the mandatory verification path and new test count.

## 4. Boundaries

- No NCGS normative text or registry entries changed.
- No normative requirement scope was inferred from the 757 object registry.
- No implementation, proof, evidence, integration, delivery or acceptance records were fabricated.
- No Owner applicability decision was inferred.
- The production normative-requirement inventory and production graph remain absent/UNKNOWN.
- The validator verifies graph structure and declared paths; it does not authenticate source artifacts or prove evidence truth.

## 5. Verification status

- Static source transformation and exact file read-back: pending.
- Test method inventory: 25 expected.
- Python unittest execution: NOT EXECUTED.
- CI execution: NOT EXECUTED until the exact push run is inspected; runner allocation remains blocked.
- Independent Auditor retest: PENDING.
- Owner acceptance: NOT RECORDED.

## 6. Finding disposition

F-015 remains OPEN. This correction closes a validator false-PASS path but does not establish 757/757 traceability completeness. Closure still requires an authoritative normative requirement inventory, complete production graph, explicit applicable evidence paths, actual test execution, Independent Auditor retest and Owner acceptance.

**Package verdict:** IMPLEMENTED / NOT TEST VERIFIED / PRODUCTION GRAPH ABSENT / NOT ACCEPTED.
