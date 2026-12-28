# NCGS-ENG-PKG-011 — F-015 traceability graph validator

**Status:** IMPLEMENTED / STATIC REVIEW ONLY / TESTS NOT EXECUTED / ACTUAL 757-REQUIREMENT GRAPH ABSENT / FINDING OPEN  
**Date:** 2026-12-28  
**Baseline:** Documents Engineering branch before this package, `2e36eb362d50dac0fe39cfd15bad8d38fe4e21b8`  
**Contract candidate:** NCGS Rev0.4.0 draft; contract blob `5a3544cf3f10610918408ff9a04a1eabfc525657`  
**Normative source:** §11.1, NCGS-000262–000265.

## 1. Investigation result

The candidate §11.1 requires an applicable traceability chain for every in-scope normative requirement:

`SOURCE / OWNER DECISION → REQUIREMENT → CONTRACT → IMPLEMENTATION → TEST / PROOF → EVIDENCE → INTEGRATION → DELIVERY → OWNER ACCEPTANCE`.

It also expressly allows review, inspection, formal analysis or other suitable evidence for requirements that do not require executable code. Therefore Engineering must not infer that every downstream stage is applicable to every requirement.

The exact Engineering tree before this package contained the traceability-edge schema and synthetic fixtures, but no authoritative production traceability graph or requirement-node inventory. Tree search at candidate Engineering HEAD `2e36eb362d50dac0fe39cfd15bad8d38fe4e21b8` found only:
- `contracts/NCGS/schemas/traceability-edge.schema.json`
- `contracts/NCGS/tests/fixtures/traceability-graph/valid-full-chain.json`
- `contracts/NCGS/tests/test_traceability_graph.py`
- `contracts/NCGS/tests/validators/traceability_graph_validator.py`

No 757-requirement production graph is claimed.

## 2. Implemented

Added `contracts/NCGS/tests/validators/traceability_graph_validator.py`.

It validates:
- graph container shape and typed node identity;
- duplicate node identity and ambiguous endpoint identity;
- Draft 2020-12 validation of each edge against the existing traceability-edge schema;
- unique edge IDs and duplicate source-target edges;
- exact source and target endpoint resolution against the declared node inventory;
- resolution of every declared evidence reference against the evidence inventory;
- exactly one REQUIREMENT node for each explicitly in-scope requirement;
- SOURCE/OWNER_DECISION predecessor and CONTRACT successor for every in-scope requirement;
- optional per-requirement `required_paths`, which are explicit applicability declarations and are checked as exact graph paths;
- rejection of required-path declarations for out-of-scope requirement IDs.

The validator does not infer applicability of IMPLEMENTATION, TEST/PROOF, INTEGRATION, DELIVERY or OWNER_ACCEPTANCE. It does not authenticate source artifacts, establish the truth of evidence, verify Owner authority, or create an Owner Acceptance event.

Added:
- `contracts/NCGS/tests/test_traceability_graph.py`
- `contracts/NCGS/tests/fixtures/traceability-graph/valid-full-chain.json`
- F-015 section in `contracts/NCGS/tests/README.md`

The tests cover a valid synthetic full chain and negative boundaries for unresolved source, unresolved evidence, duplicate edge ID, duplicate edge, missing source link, missing contract link, missing declared applicable stage, ambiguous endpoint identity and unresolved in-scope requirement.

## 3. Verification status

- Source files were read back from the Engineering branch; full content equality and Git blob SHA equality were verified.
- Static review of validator/test/fixture structure: COMPLETED.
- Python test execution: **NOT EXECUTED**.
- CI execution: **NOT EXECUTED**; runner allocation remains an external blocker.
- Actual 757-requirement graph validation: **NOT EXECUTED / BLOCKED BY ABSENT AUTHORITATIVE GRAPH INPUT**.
- Independent Auditor retest: PENDING.

No test PASS is claimed. Synthetic fixtures demonstrate intended validator inputs only; they are not production evidence.

## 4. Finding disposition

F-015 remains **OPEN / PARTIALLY IMPLEMENTED / RETEST PENDING**.

Closure still requires:
1. an authoritative node inventory for every in-scope requirement and every referenced source, contract, implementation, test/proof, evidence, integration, delivery and acceptance record;
2. explicit per-requirement applicability declarations for optional downstream stages, grounded in source requirements rather than inferred by this validator;
3. a complete traceability graph with exact revisions and source identities;
4. execution of the complete test suite and graph validator on an exact candidate SHA with retained raw logs and exit status;
5. Independent Auditor retest and its own closure decision.

## 5. Boundaries and impact

No NCGS normative text, registry entries, IDs, status semantics, Owner decisions, frozen materials, Researcher artifacts, Auditor artifacts or protected branches were changed. No synthetic production traceability records were fabricated. This package adds a non-normative validation capability only.

**Overall package verdict:** IMPLEMENTED / EVIDENCE READ-BACK VERIFIED / TEST NOT EXECUTED / F-015 OPEN.
