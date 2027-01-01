# NCGS-F-010 — implementation status addendum 002

Date: 2027-01-01
Status: ENGINEERING CANDIDATE IMPLEMENTATION PRESENT / CONFIGURED CI VERIFIED ON RUN #112 / AUDITOR RETEST PENDING
Finding source: NAGAPLAS-EAX issue #136 (HIGH)
Owner decision: ENG-NCGS-OD-006 (approved 2026-12-31)

## 1. Supersession notice

The 2026-12-31 Relation-Edge Schema Investigation and F-010 Source Restoration Blocker Addendum 001 were accurate snapshots before the OD-006 implementation. Their statements that the unified edge model was only a recommendation and implementation had not started are superseded by this addendum. The original source-restoration blocker remains valid for the missing canonical Auditor finding row and finding-specific acceptance criteria.

## 2. Current candidate implementation

The Rev0.4.0 Engineering candidate now uses one edges[] collection. The current entry schema requires each edge to carry relation_id, source, target, target_revision, relation_type, dependency_type, owner, version, rationale, exit_condition and relation-specific control fields. source and target both require contract_id, revision and requirement_id. The two type axes remain distinct.

The validator implements:

1. source binding to the containing contract and exact revision;
2. equality between explicit target_revision and target.revision, plus revision matching where the target is indexed;
3. globally unique relation IDs;
4. reciprocal parent/child declarations where both endpoints are indexed;
5. explicit unresolved-target warnings in PARTIAL indexes and errors for missing targets in COMPLETE indexes;
6. HARD_PREREQUISITE cycle detection with STAGED_BOOTSTRAP required on every cycle edge;
7. forbidden SUPERSEDES cycles while allowing other relation cycles;
8. DEPRECATED as a lifecycle projection; and
9. relation-type-specific control requirements.

The five-entry index currently has empty edge arrays, so no populated-edge migration was needed. Synthetic negative/positive tests exercise the schema and graph rules; this does not prove a populated production graph.

## 3. Evidence

- Owner decision: Owner Decision Register, Section G, ENG-NCGS-OD-006.
- Candidate source requirements: NCGS-000456–000458 and NCGS-000466.
- Schema: contracts/NCGS/schemas/contract-index-entry.schema.json.
- Validator: contracts/NCGS/validation/validate_contract_index.py.
- Test coverage: NCGS-ENG-TST-021 through NCGS-ENG-TST-034.
- Configured CI: run #112, job 164482324783, exact Documents commit 1380ce4641b6f613cd184b49935180dd4e8e5770 — SUCCESS.

## 4. Remaining limitations

- Requirement-ID existence cannot yet be validated against an authoritative requirement catalogue; no such catalogue is in the current index package.
- The current five-entry index has no populated edges, so real-world graph data and migration behaviour remain unproven.
- The pinned 43-row Auditor Findings Register lacks a canonical F-010 row and complete finding-specific acceptance rubric. The recovered EAX issue #136 is stable source evidence, not a substitute for that canonical row.
- Engineering CI is not independent Auditor verification and does not close F-010.

## 5. Engineering verdict

The OD-006 unified edge schema and validator implementation are present and configured CI verified on the exact commit above. EDIT-007's Engineering implementation portion for F-010 may be marked IMPLEMENTED / CI VERIFIED WITH LIMITATIONS. The finding remains OPEN / AUDITOR RETEST PENDING. Do not claim full closure, complete production graph validation or final Owner acceptance.
