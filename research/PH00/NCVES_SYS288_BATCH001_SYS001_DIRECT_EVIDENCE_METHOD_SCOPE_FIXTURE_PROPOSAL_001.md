# NCVES PH-00 / FND-008 Batch001 — SYS-001 Direct Evidence/Method/Scope Fixture Proposal 001

**Artifact:** NCVES_SYS288_BATCH001_SYS001_DIRECT_EVIDENCE_METHOD_SCOPE_FIXTURE_PROPOSAL_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-001 only.

## 1. Objective

Prepare synthetic negative and control fixtures for the three explicit SYS-001 dimensions:
1. inspected evidence;
2. explicit method;
3. defined scope.

The active working contract input is `NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md`, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`. It remains DRAFT / PROPOSED ONLY / NOT EFFECTIVE UNTIL OWNER APPROVAL. Its SYS-001 clause states: “Every material conclusion MUST be linked to inspected evidence, an explicit method, and a defined scope.”

## 2. Existing coverage and reason for this proposal

- Direct-Gap Semantic Coverage 001: blob `189537e2f233b39fed8af271869f4992b79261d2`.
- Test Reconciliation 001: blob `31988da8a4169ec551fbe0fa7e62324bd9e389c7`.
- Decision Evidence Request Map 002: blob `e47a1cad0624e3e0b45af5bda1312c6f9f9e4de2`.

The direct-gap matrix identifies three separate clause-defined negative dimensions:
- material conclusion with no inspected evidence link;
- evidence present but no explicit method;
- evidence and method present but no defined scope/boundary.

The existing FND-001 is an indirect mission/scope review only. The test reconciliation explicitly states that no direct behavioral test currently challenges these three SYS-001 dimensions. FND-008 is an overarching quality review, not a substitute for a SYS-001 behavioral test.

## 3. Fixture design

The companion CSV contains seven synthetic cases:
- CASE-01: no evidence reference;
- CASE-02: evidence reference exists but has not been inspected;
- CASE-03: evidence inspected, no explicit method;
- CASE-04: evidence and method exist, scope undefined;
- CASE-05: scope is defined but narrower than the conclusion;
- CASE-06: all three dimensions are present;
- CASE-07: materiality is not predeclared, so SYS-001 applicability is not evaluated.

### Materiality boundary

The contract does not define a materiality threshold. The first six cases use `PREDECLARED_MATERIAL_FOR_FIXTURE` only as a synthetic test precondition. This does not define materiality for real work, establish a threshold, or authorize the system to classify real conclusions as material.

CASE-07 ensures that absence of an authorized materiality precondition produces `NOT_EVALUATED_MATERIALITY_UNKNOWN`, not a guessed applicability result or PASS.

### Oracle boundary

The candidate oracle evaluates the three dimensions separately. It must not collapse them into one opaque `evidence_complete` boolean.

- Missing or uninspected evidence blocks eligibility.
- Missing explicit method blocks eligibility.
- Missing scope or scope narrower than the conclusion blocks eligibility.
- Presence of all three dimensions yields only `ELIGIBLE_FOR_REVIEW_NOT_ACCEPTED`.
- The fixture does not assess truth, evidence quality/sufficiency, materiality thresholds, Owner acceptance or Independent Auditor acceptance.

The expected outcomes are draft oracle proposals, not approved acceptance criteria.

## 4. Explicit non-goals

This proposal does not:
- create or allocate a formal FND test ID;
- modify FND-001 or claim FND-001 covers SYS-001 behavior;
- create a universal materiality definition or threshold;
- define a mandatory method identifier/version schema;
- define a universal scope vocabulary or granularity;
- establish evidence sufficiency, truth, or correctness;
- execute tests or claim coverage;
- modify Proposal 004, a normative contract, ODR, test register, gate or frozen baseline.

## 5. Artifacts

- NCVES fixture CSV: `research/PH00/NCVES_SYS288_BATCH001_SYS001_DIRECT_EVIDENCE_METHOD_SCOPE_FIXTURES_001.csv`
- Documents fixture CSV: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS001_DIRECT_EVIDENCE_METHOD_SCOPE_FIXTURES_001.csv`
- Shared blob SHA: `71c41f4ab9855be983e87c3b20ba0bdebd151358`
- Fixture rows: 7.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

## 6. Required review before test registration

Before any formal test registration:
1. Owner must decide whether the proposed SYS-001 fixture precondition for materiality is acceptable.
2. Owner/domain authority must define or explicitly leave materiality applicability unresolved.
3. Independent Auditor must review whether the three dimensions are independently observable and whether the candidate oracle overclaims.
4. Any method/scope schema must be separately authorized; this proposal does not prescribe one.

**Result:** SYS-001 fixture proposal prepared / no formal test ID / no execution / no acceptance claimed.

**End of SYS-001 Direct Evidence/Method/Scope Fixture Proposal 001.**
