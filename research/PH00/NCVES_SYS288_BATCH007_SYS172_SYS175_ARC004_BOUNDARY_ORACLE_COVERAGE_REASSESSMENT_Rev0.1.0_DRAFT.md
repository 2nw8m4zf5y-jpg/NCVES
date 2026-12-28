# NCVES PH-00 / FND-008 Batch007 — SYS-175 Authority Coverage Against Boundary Dimensions and Negative Oracles

**Artifact ID:** NCVES-B007-ARC004-ORACLE-COVERAGE-REASSESSMENT-001  
**Revision:** Rev0.1.0 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Session:** 070  
**Date:** 2026-12-28  
**Active Engineering Mandate:** NCVES-ENG-MANDATE-001 Rev0.7.0 APPROVED / ACTIVE; blob `eb3e054a56ff038403a7271825373c6be6fbdae0`  
**System Contract:** Rev0.3.0 DRAFT / OWNER APPROVAL REQUIRED; blob `e6a0bf2f11ac32467db93595202566b9e96cc575`  
**Baseline:** NCVES branch `engineering/ncves-ph00-layer00-rev050-20261226`; pre-package HEAD `891799c2fcd527efa7ad26662fa2c6b7756177d6`.  
**Normative effect:** NONE. No test is executed or accepted; no finding, source, module authority, transaction guarantee, WI, Gate or Owner decision is changed.

## 1. Objective and verdict

Compare the 35-row Aggregate/Entity/Field authority map with:
- 165 operation-boundary dimension rows;
- 99 existing negative-Oracle assertion rows;
- the 165-row boundary-to-Oracle alignment crosswalk;
- seven later dimension-specific negative-case candidates.

Determine whether the existing test material directly tests SYS-175 authoritative data ownership, write authority, or competing sources of truth, and distinguish such coverage from adjacent authorization, idempotency, atomicity and recovery checks.

**Primary verdict: NO DIRECT SOURCE-BOUNDED TEST OF ENTITY/MODULE DATA-AUTHORITY OWNERSHIP OR COMPETING SOURCES OF TRUTH IS ESTABLISHED IN THE INSPECTED 99 ASSERTIONS OR SEVEN LATER CASE CANDIDATES.** Existing cases provide adjacent evidence about authorization, identity allocation, event state, idempotency and partial-failure handling. They do not close F-B007-ARC-004.

## 2. Pinned evidence

| Artifact | Revision / scope | Blob SHA |
|---|---|---|
| 35-row Aggregate/Entity/Field Responsibility Map | Rev0.1.0 | `4c10752ca2b7dfadc64b9f1f902eecc2ef5a6411` |
| 35-row Authority Claim Classification | Rev0.1.0 | `627c044d29673905d904117944468cf842c385bb` |
| 165 Boundary-Dimension Challenge | Rev0.1.0 | `201746f8065576c576ee13930cc95e83dc757eee` |
| 99 Negative-Oracle Decomposition Matrix | Rev0.3.0 | `ad72d9288402ca8fbacb31fc1939700aa43673c0` |
| 165 Boundary/Oracle Alignment Crosswalk | Rev0.1.0 | `72b153a7ec4dae686fae994ed47868cf228ab72e` |
| 21 Dimension-Specific Oracle Assertions | Rev0.1.0 | `c6a663eae8ff83eb81d550dd00a804c1140c8f27` |
| Seven Dimension-Specific Negative-Case Candidates | Rev0.1.0 | `899c5872268c81f55b068af27b606b1dd3564199` |
| Write-Authority Transaction Assessment | Rev0.1.0 | `f54aeafe6574ba2b22a108057a2c4eaa6af03948` |
| System Contract §14.1 / SYS-175 | Rev0.3.0 | `e6a0bf2f11ac32467db93595202566b9e96cc575` |

## 3. Population and structure reconciliation

### 3.1 Boundary-dimension matrix

The 165-row matrix is exactly 33 candidate operations × 5 dimensions:

| Dimension | Rows |
|---|---:|
| AUTHORIZATION | 33 |
| IDEMPOTENCY_REPLAY | 33 |
| TRANSACTION_ATOMICITY | 33 |
| ORDERING_CONCURRENCY | 33 |
| FAILURE_RECOVERY | 33 |
| **Total** | **165** |

These are operation-dimension coverage records, not 165 approved requirements or executable tests.

### 3.2 Existing 99 assertions

The 99-row decomposition is exactly 33 negative cases × 3 assertion layers:

| Assertion layer | Rows |
|---|---:|
| DISPOSITION | 33 |
| AUTHORITATIVE_STATE_INTEGRITY | 33 |
| LINEAGE_EVIDENCE_AND_RECOVERY | 33 |
| **Total** | **99** |

The 99 rows are not 99 independent negative cases. Each case has three complementary assertion layers. The linked-boundary-dimension labels contain:
- AUTHORIZATION: 30 assertion rows;
- IDEMPOTENCY_REPLAY: 6;
- TRANSACTION_ATOMICITY: 9;
- ORDERING_CONCURRENCY: 18;
- FAILURE_RECOVERY: 3;
- NONE_DIRECTLY_MATCHED: 48.

These are assertion-row tags, not unique case counts. The nine transaction-linked assertions represent three cases with three layers each, not nine independent transaction scenarios.

### 3.3 Alignment result across all 165 operation-dimension rows

| Alignment status | Rows |
|---|---:|
| DIRECT_NEGATIVE_CASE_MATCH_LIMITED | 22 |
| NO_DIMENSION_SPECIFIC_NEGATIVE_CASE | 142 |
| RELATED_GUARD_NOT_RECOVERY | 1 |
| **Total** | **165** |

Per dimension:
- AUTHORIZATION: 10 direct limited matches; 23 without a dimension-specific negative case.
- IDEMPOTENCY_REPLAY: 2 direct limited matches; 31 without.
- TRANSACTION_ATOMICITY: 3 direct limited matches; 30 without.
- ORDERING_CONCURRENCY: 6 direct limited matches; 27 without.
- FAILURE_RECOVERY: 1 direct limited match; 1 related guard that is not recovery; 31 without.

The 22 direct matches are limited matches to existing negative cases, not proof of complete coverage or execution.

## 4. What the existing assertions actually test

### 4.1 The three transaction-linked cases

Only three negative cases align directly with TRANSACTION_ATOMICITY:

| Case | Operation | Adversarial condition | Actual supported focus | Why it does not close SYS-175 |
|---|---|---|---|---|
| NEG-003 | OP-003 ChangeSessionScope | Out-of-order event or reused key/different payload | Lifecycle ordering and idempotency/replay constraints | Does not assign entity ownership or define the full session-scope transaction |
| NEG-009 | OP-009 AllocateStableIdentity | Same idempotency key with different payload or collision | Identity allocation and collision-safe/idempotent behavior | Identity registry allocation is narrow; it is not a general entity/module authority map |
| NEG-020 | OP-020 AppendStateTransition | Unauthorized/invalid/out-of-order transition | State-transition authorization and guards | A denied transition/no-partial-mutation guard is not a general transaction or data-owner model |

Each case has A/B/C assertion layers. The 9 transaction-linked assertion rows therefore reduce to 3 unique cases.

### 4.2 Authorization cases are not data-ownership cases

Examples:
- NEG-001 challenges missing Owner/lead authority for project creation.
- NEG-014 challenges reviewer authority or unresolved review conflict for duplicate resolution.
- NEG-019/021/022/023 challenge work-package, function or extension authorization.
- NEG-029/030 challenge reviewer and Owner decision authority.

These test actor permissions, role/approval boundaries or reviewer conflicts. They do not establish which module owns authoritative data for an entity or how two competing data-source claims are resolved.

In particular, NEG-014's “unresolved conflict” is scoped to the duplicate/review operation. It is not evidence of an entity-to-module ownership conflict test.

### 4.3 Authoritative-state integrity is an observation layer, not a source of ownership authority

The AUTHORITATIVE_STATE_INTEGRITY layer requires independent pre/post observation and avoids relying only on SUT projections. That improves evidence quality for the paired operation condition. It does not itself specify:
- which module is the authoritative owner;
- which command handlers may write;
- whether multiple handlers are allowed;
- which data source wins when authority claims conflict;
- the transaction boundary or conflict adjudication rule.

A good observation method cannot supply a missing expected-result authority.

## 5. Seven later dimension-specific candidates

The later candidate set contains six DIM-NEG cases and one extension atomicity case:

| Candidate | Operation | Dimension | Source-backed core | Main UNKNOWN |
|---|---|---|---|---|
| DIM-NEG-034 | OP-020 AppendStateTransition | IDEMPOTENCY_REPLAY | Same key/same payload has one logical effect | Response code, retention, duplicate-attempt audit |
| DIM-NEG-035 | OP-019 ExecuteWorkItemOrPackage | IDEMPOTENCY_REPLAY | Reject replay when required pinned identities differ | Exact response and subtype-specific mandatory pins |
| DIM-NEG-036 | OP-022 InvokeFunctionRevision | IDEMPOTENCY_REPLAY / TRANSACTION_ATOMICITY / FAILURE_RECOVERY | Function must declare touched resources, transaction boundaries and compensation/recovery before enablement; bounded retry and fault-injection expectations | Numeric retry cap, isolation, rollback vs forward recovery vs compensation |
| DIM-NEG-037 | OP-019 ExecuteWorkItemOrPackage | FAILURE_RECOVERY | Reject stale/incompatible checkpoint | Checkpoint format and fallback recovery |
| DIM-NEG-038 | OP-019 ExecuteWorkItemOrPackage | FAILURE_RECOVERY | Preserve completed durable evidence and mark incomplete work; do not close without exit evidence | Cadence, recovery reference and exact interruption statuses |
| DIM-NEG-039 | OP-026 AppendEvidenceRecord | FAILURE_RECOVERY | Do not publish completion after failed evidence write/read-back; preserve partial state/recovery reference | Retain/quarantine/retry/compensate/remove and atomicity of bytes/metadata |
| EXT-NEG-009-ATOMIC-01 | OP-009 AllocateStableIdentity | TRANSACTION_ATOMICITY / IDEMPOTENCY_REPLAY | Object and ID are created in one durable transaction or equivalent recoverable protocol; reject duplicate IDs and same-key/different-payload; retry has one logical object | Locking/serialization, loser response, isolation and exact recovery |

These seven candidates do not add a direct entity/module ownership or competing-source-of-truth case. EXT-NEG-009-ATOMIC-01 is a narrow identity-allocation guarantee, not a universal transaction model.

The separate 21-row Dimension-Specific Oracle Assertions file contains three assertion layers for each of DIM-NEG-034 through DIM-NEG-040. It is not part of the 99-row NEG-001…NEG-033 decomposition and must not be silently added to the 99 denominator.

## 6. SYS-175 / ARC-004 coverage gap

The 35-row authority classification currently shows:
- 35 conceptual entity/record rows;
- 0 accepted authoritative module-owner assignments;
- 0 concrete write paths or grants;
- 0 entity-specific transaction boundaries, isolation rules or conflict algorithms;
- 32 candidate responsibility affinities only; three rows with no candidate module affinity;
- 10 true multi-affinity rows, with Subject excluded as fixture-only association.

The inspected 165/99 test materials do not supply the missing ownership map. They mostly test operation-level authorization, identity, lifecycle, replay, ordering, evidence and recovery behavior. None establishes a source-backed operation-specific expected result for competing authoritative owners of the same data concept.

**No new executable negative case is added in this package.** SYS-175 states that architecture must identify authoritative data ownership and prevent conflicting sources of truth, but the current sources do not identify the 35 entities' authoritative owners or define the operation-level conflict adjudication response. A test that invents “reject”, “quarantine”, “last writer wins”, “single writer” or a specific resolver would exceed the evidence.

A bounded documentary conformance check may later assess whether an approved authority map:
1. identifies the authoritative owner for each in-scope data concept;
2. does not declare competing sources of truth simultaneously authoritative for the same scope;
3. explicitly preserves unresolved ownership as UNKNOWN rather than silently selecting a candidate.

That check cannot be marked complete until the module population and authority assignments are approved. It does not prescribe one physical writer or a particular runtime conflict algorithm.

## 7. Duplicate, overlap and finding disposition

- The three transaction-linked cases are not duplicate cases: they concern different operations and source rules, but their scope remains narrow.
- The three assertion layers per case are complementary evidence views, not independent scenario counts.
- Authorization cases do not duplicate data-authority checks because the latter are absent.
- The seven later cases refine replay/atomicity/recovery and do not duplicate an ownership case.
- No duplicate data-authority negative test was found because no direct one is present in the inspected set.

**F-B007-ARC-004 remains OPEN.** No new finding ID is justified: the missing authority/write/transaction evidence remains within the existing finding scope. ARC-001 and ARC-008 remain OPEN and distinct. No status change is made.

## 8. Epistemic classification

- **FACT:** 165 rows = 33 operations × 5 dimensions; 99 assertions = 33 cases × 3 layers; seven later dimension-specific case candidates exist.
- **OBSERVATION:** 3/33 operations have direct limited atomicity-case matches; 30/33 do not. None of the 7 later candidates directly tests entity/module data ownership.
- **INFERENCE:** operation-level authorization and authoritative-state observation are adjacent controls, not proof of SYS-175 ownership authority.
- **UNKNOWN:** approved module population; authoritative owner for each entity/field; command/write grants; competing-owner adjudication; per-entity transactions and conflict semantics.
- **BLOCKER:** no source-backed expected result exists for a concrete operation-level competing-owner scenario until ownership scope and adjudication are defined.

## 9. Status and next bounded work

- Static alignment of 165 boundary rows to 99 assertions: COMPLETED for the inspected artifacts.
- 7 later dimension-specific cases reconciled: COMPLETED for the inspected file.
- Direct data-authority ownership/competing-source-of-truth negative cases: 0 established.
- F-B007-ARC-004: OPEN.
- New finding IDs / finding status changes: 0.
- Tests, fault injection, runtime, build, CI, independent Oracle execution and Independent Audit: NOT EXECUTED / NOT ESTABLISHED.

**Next bounded work:** inspect the source-backed clauses and the 35-row map for whether a purely documentary SYS-175 authority-map completeness check can be specified without inventing owner assignments or conflict-resolution behavior. If the source supports only a presence/consistency check, define only that bounded check and leave runtime conflict behavior UNKNOWN.

**End of Rev0.1.0 DRAFT.**
