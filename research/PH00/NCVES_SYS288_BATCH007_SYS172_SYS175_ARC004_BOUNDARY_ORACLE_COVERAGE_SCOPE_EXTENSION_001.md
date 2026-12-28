# Scope Extension — SYS-175 Boundary/Oracle Coverage Reassessment

**Related report blob:** `9b325fee4d176be21466ec7dc9cb8388b3f4fd79`  
**Date:** 2026-12-28  
**Status:** DRAFT / NON-NORMATIVE / NOT ACCEPTED  
**Additional source artifact:** `NCVES_SYS288_BATCH007_SYS172_SYS175_BOUNDARY_DATA_AUTHORITY_NEGATIVE_TEST_CANDIDATES_Rev0.1.0_DRAFT.csv`, blob `c75c90f39cff101cebb95994575413bd0135b5e8`.

## 1. Scope clarification

The related report compared the 35-row authority map with the 165 boundary rows, 99 existing assertions and seven later dimension-specific candidate vectors. It did not include the separate 15-row Boundary Data Authority Negative Test Candidates file. Its conclusion is therefore bounded to the expressly inspected sets, not the entire candidate-test corpus.

The additional file contains SYS-175 candidates NEG-005 through NEG-009. They must be assessed separately; their presence does not mean they are accepted, source-complete, executable or independently verified.

## 2. SYS-175 candidate reconciliation

| Candidate | Source support | Defect / limit | Disposition |
|---|---|---|---|
| NEG-005 Unauthorized entity/field write | SYS-173 names owned data as a mandatory module descriptor; SYS-175 requires authoritative data ownership and prevention of conflicting sources | No approved authority map or operation-specific write grant exists. “Reject without partial mutation” is not a general SYS-175 guarantee; no-partial-mutation is source-scoped to lifecycle transitions, not every entity write | RETAIN AS PROVISIONAL; authority-map prerequisite; partial-mutation result UNKNOWN |
| NEG-006 Conflicting authority claims | SYS-175 directly requires prevention of conflicting sources of truth | Supports a documentary/static consistency assertion that two competing claims for the same data scope cannot both be accepted as authoritative. It does not specify a runtime response code, quarantine, adjudicator, or “fail closed” implementation | SOURCE-BOUNDED STATIC CHECK CANDIDATE; runtime disposition UNKNOWN |
| NEG-007 Concurrent conflicting updates | SYS-175 requires conflict prevention at architecture level | No per-entity transaction, isolation, lost-update, serialization or concurrent conflict-resolution algorithm is specified | BLOCKED / UNKNOWN; do not assert “no lost update” as an accepted runtime expected result |
| NEG-008 Projection write attempt | SYS-176 and Conceptual Data Model §§2,7 say dashboards/reports/projections are derived, not independent mutable truth stores | Static architecture check is supported; runtime write-denial mechanics are not specified by these clauses | STATIC PROJECTION-AUTHORITY CHECK CANDIDATE; runtime write response UNKNOWN |
| NEG-009 Stale projection watermark | Conceptual Data Model §7 requires watermark identification; Lifecycle §5 says projection mismatch blocks report publication | The bounded expected result is about publication currency/reconciliation, not authoritative ownership of source entities | RETAIN UNDER PROJECTION/REPORTING SCOPE; not an ARC-004 ownership test |

## 3. Duplicate and mixed-scope risks in the remaining candidates

- **NEG-014 Idempotency key payload mismatch** overlaps existing NEG-009 for stable identity allocation and other idempotency/replay vectors. It lacks an operation-specific scope. Do not count it as a new independent case until it is scoped and deduplicated.
- **NEG-015** combines out-of-order event handling and evidence write/read-back failure. These are separate dimensions/operations already represented by NEG-020 and NEG-026 in the 99-case decomposition. Split only if a distinct source-backed condition remains after deduplication.
- NEG-010 (immutable SourceRevision) is supported by provenance rules but belongs to source revision integrity, not the missing entity/module authority map.
- NEG-011 (typed relation endpoints) is supported by identity/relation constraints, not SYS-175 data ownership.
- NEG-012 (cross-session access) still depends on an approved role/scope model; do not invent its authorization schema.
- NEG-013 (disabled function or missing grant) is scoped to the function/extension permission model, not generic module write authority.

## 4. Corrected conclusion

The 99-row assertion set and seven later dimension-specific vectors contain no direct test of the competing-authority static invariant. The separate 15-row candidate file does contain NEG-006, which is a valid **source-bounded documentary/static candidate** under SYS-175, but not a complete runtime test. It should be retained as a candidate and not duplicated into the 99-row operation-level Oracle matrix without an explicit decision about scope and evidence ownership.

A bounded static check may assert:
1. the authority register identifies the authoritative owner for each in-scope data concept;
2. the same data scope is not simultaneously accepted as authoritative under conflicting owner claims;
3. unresolved claims remain UNKNOWN and do not silently become accepted authority.

It must not decide which module owns a row, whether the owner count is one physical writer, or how a runtime conflict is resolved. Those remain dependent on the approved module population, authority map and explicit transaction/conflict semantics.

## 5. Status

- F-B007-ARC-004: OPEN.
- F-B007-ARC-001 and ARC-008: OPEN.
- New finding IDs: 0.
- Existing finding status changes: 0.
- No new executable test, no test execution, no Oracle acceptance, no implementation or normative change.

This addendum extends the evidence scope of the related report without rewriting the original artifact.
