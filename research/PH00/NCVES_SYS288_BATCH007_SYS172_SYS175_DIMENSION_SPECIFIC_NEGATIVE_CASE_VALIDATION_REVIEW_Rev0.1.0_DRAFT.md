# Dimension-Specific Negative Case Validation Review — Rev0.1.0

**Status:** DRAFT / NON-NORMATIVE / NOT ACCEPTED  
**Workstream:** PH-00 / Layer 00 / Batch007 / SYS-172–SYS-175  
**Review type:** Source-support, coverage, duplicate and decomposition integrity review

## 1. Scope

Validate the seven candidate vectors recorded in Dimension-Specific Negative Cases Rev0.1.0 against the 165-row / 33-operation × 5-dimension adversarial boundary challenge, the existing 99-row / 33-case negative-oracle decomposition, the new 21-row assertion decomposition, the four SYS-172–SYS-175 acceptance/oracle rows and the ten existing F-B007-ARC findings.

This is a static source and artifact review. No runtime test, independent Oracle execution, implementation, or acceptance is claimed.

## 2. Pinned evidence

| Evidence | Git blob SHA | Observed structure |
|---|---|---|
| Operation Contract Boundary Matrix Rev0.1.0 | `8e38f5fdd47a7a944564b6c3e2ff8d7a45a7687c` | 33 operations |
| Adversarial Boundary Dimension Challenge Rev0.1.0 | `201746f8065576c576ee13930cc95e83dc757eee` | 165 rows |
| Negative Oracle Decomposition Rev0.3.0 | `ad72d9288402ca8fbacb31fc1939700aa43673c0` | 99 assertions / 33 existing case IDs |
| Dimension-Specific Negative Cases Rev0.1.0 | `899c5872268c81f55b068af27b606b1dd3564199` | 7 vectors: 6 new + 1 refinement |
| Dimension-Specific Oracle Assertions Rev0.1.0 | `c6a663eae8ff83eb81d550dd00a804c1140c8f27` | 21 assertions |
| Acceptance/Oracle Matrix Rev0.1.0 | `f2b2d0adf54dd5da0c86387771cc54b264ae14ad` | 4 SYS requirement rows |
| Architecture Findings Ledger Rev0.2.0 | `0f450475ec650808a2bbb030c12986237c53794d` | 10 findings |

Draft source revisions:
- System Contract Rev0.3.0: `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Identity and Traceability Standard Rev0.1.0: `5ca3a95ba7580137b4f82b253d20e55d916691f0`.
- Lifecycle and State Machine Rev0.1.0: `a1320ec57cd117e58fafd9edb472f6f5f704d9c3`.
- Work-Package and Roadmap Model Rev0.1.0: `761c9d3389165778124f9a4cd3436fdc8b1f636a`.
- ConOps Rev0.1.0: `b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f`.

## 3. Structural verification

| Check | Result |
|---|---|
| Boundary dimension cardinality | 165 = 33 operations × 5 dimensions |
| Existing negative decomposition | 99 rows = 33 existing case IDs × 3 assertion layers |
| New candidate vectors | 7 rows = 6 new IDs + 1 explicit refinement to NEG-009 |
| New assertion decomposition | 21 rows = 7 vectors × 3 layers |
| Layer completeness | Every new vector has DISPOSITION, AUTHORITATIVE_STATE_INTEGRITY, LINEAGE_EVIDENCE_AND_RECOVERY |
| Operation referential integrity | Every new vector's OP-ID exists in the 33-operation boundary catalogue |
| Dimension referential integrity | Every vector's dimensions exist in the 165-row challenge for its linked operation |
| Existing assertion ID collision | None observed against the 99 existing assertion IDs |
| Existing case ID collision | None; NEG-009 is referenced as a refinement, not reissued |
| Findings duplication | No distinct new ARC finding justified |

## 4. Source-support assessment

| Vector | Operation / dimension | Source support | Verdict |
|---|---|---|---|
| DIM-NEG-034 | OP-020 / same-key, same-payload replay | Lifecycle §4: duplicate event has an idempotent logical effect only when key and payload match; Work-Package §6 permits reference to prior logical operation; SYS-259 defines duplicate same-payload and conflicting-payload tests. | SOURCE-BOUNDED DRAFT CANDIDATE |
| DIM-NEG-035 | OP-019 / replay with mismatched pinned run identity | SYS-276 binds every run to exact pins and explicitly states replay rejects any mismatched pin or run identity; SYS-260 preserves run identity across retries. | SOURCE-BOUNDED DRAFT CANDIDATE |
| DIM-NEG-036 | OP-022 / retry after partial write and compensation | SYS-258 requires declared side effects, touched resources, transaction boundaries and compensation/recovery; SYS-260 requires classified bounded retries, preserved run identity and idempotent effects or explicit compensation, with transient/permanent/partial-write/compensation-failure tests; SYS-306 requires representative partial-write fault injection on critical paths. | SOURCE-BOUNDED DRAFT CANDIDATE |
| DIM-NEG-037 | OP-019 / stale or incompatible checkpoint | SYS-277 requires checkpoint identity for durable completed/pending work and source/schema/policy versions/recovery preconditions, and explicitly rejects stale/incompatible checkpoints. | SOURCE-BOUNDED DRAFT CANDIDATE |
| DIM-NEG-038 | OP-019 / interruption after durable progress | Work-Package §6 requires retention of completed durable evidence, explicit incomplete steps, and closure only with evidence or authorized NOT_APPLICABLE for every exit criterion; ConOps §7 independently states interruption behavior. | SOURCE-BOUNDED DRAFT CANDIDATE |
| DIM-NEG-039 | OP-026 / evidence write/read-back interruption | ConOps §7 explicitly says not to publish completion and to preserve partial state plus recovery reference. SYS-306 requires fault-injection for critical evidence/recovery paths. | SOURCE-BOUNDED DRAFT CANDIDATE; LINKED TO NEG-026 |
| EXT-NEG-009-ATOMIC-01 | OP-009 / concurrent identity allocation atomicity and retry | Identity Standard §4 defines atomic authoritative-registry allocation, object+ID durable transaction or equivalent recoverable protocol, duplicate/mismatch rejection and retry without a second logical object; required tests include concurrent collision and same-key/same-payload retry. | SOURCE-BOUNDED REFINEMENT TO NEG-009 |

### 4.1 Explicit limits

- SYS-276 replay rejection is limited to pinned run identity. It is not generalized to all application commands.
- Identity Standard §4 atomicity applies to stable identity allocation. It does not create universal transaction atomicity for the other 32 operations.
- SYS-258 requires each function to declare its own write/transaction/recovery boundary; it does not define one global rollback policy.
- DIM-NEG-039 does not require zero writes or deletion of partial state. It asserts only the ConOps-defined no-completion publication and preservation of partial state/recovery reference.
- Exact response codes, retention periods, checkpoint storage format, retry numeric limits, isolation mechanisms and function-specific compensation outcomes remain UNKNOWN unless separately specified.

## 5. Duplicate and overlap challenge

1. **DIM-NEG-034 vs NEG-003 / NEG-020:** existing cases cover conflicting payload, invalid transition and ordering. They do not test the positive idempotency condition of identical key + identical payload as the primary duplicate-delivery/retry condition. No duplicate found.
2. **DIM-NEG-035 vs NEG-025 / NEG-026:** those cases address missing/mismatched Oracle, fixture or evidence binding. They do not exercise SYS-276 rejection of a replay with a mismatched pinned run identity. No duplicate found.
3. **DIM-NEG-036 vs NEG-019 / NEG-026:** existing cases cover authorization/budget preconditions and missing evidence binding/read-back. They do not cover retry policy and observed write set after injected partial-write failure. No duplicate found.
4. **DIM-NEG-037 vs NEG-032:** session lifecycle transition failures are not stale/incompatible checkpoint recovery. No duplicate found.
5. **DIM-NEG-038 vs NEG-019 / NEG-032:** incomplete evidence and session lifecycle are adjacent, but not the combined interruption-after-durable-progress condition with explicit preservation of completed work and incomplete-step accounting. No duplicate found.
6. **DIM-NEG-039 vs NEG-026:** retain the link. NEG-026 concerns missing/incorrect binding/digest/read-back conditions; DIM-NEG-039 injects a real write/read-back interruption after partial progress. It is a distinct failure mode, not a replacement for NEG-026.
7. **EXT-NEG-009-ATOMIC-01 vs NEG-009:** retain as a test-vector refinement only. It adds concurrent collision and same-key/same-payload retry observation within the identity allocator's narrow atomicity boundary. Do not allocate a new negative-case ID.

## 6. Findings reconciliation

The 10-row ARC ledger was inspected. This review does not justify a new finding ID or a status change:
- F-B007-ARC-001…009 remain OPEN under their existing dispositions.
- F-B007-ARC-010 remains REMEDIATED IN REV0.4.0 SUCCESSOR.
- No module IDs, ownership assignments, dependency edges, WIs, Gates, hierarchy, ODR decisions, or normative changes are introduced.

## 7. Oracle and execution boundary

All 21 new assertions remain `ORACLE_DESIGN_CANDIDATE_NOT_ESTABLISHED`, `NOT_EXECUTED`, and `NOT_ACCEPTED`. Static source review is not an independent Oracle run. No implementation, build, CI, replay test, concurrency test, fault injection, crash/restart, recovery drill, Independent Audit, or human acceptance occurred.

The draft source specifications do not become normative by being cited here. Their Owner approval remains separate.

## 8. Verdict and next discriminating check

**Primary verdict: CONDITIONAL.**

The seven vectors are structurally traceable and source-bounded as draft test candidates. Their expected-result statements are supported by the cited draft clauses within the narrow scopes stated above. They are not executable acceptance tests until implementation fixtures, authoritative state access, independent Oracle authority and exact execution bindings exist.

Next bounded check: validate the operation-specific authorization/grant candidate set against the actual SYS-257 preflight rule and existing authorization cases, while keeping grant schema, scope resolution, delegation, expiry and revocation UNKNOWN where no source defines them.
