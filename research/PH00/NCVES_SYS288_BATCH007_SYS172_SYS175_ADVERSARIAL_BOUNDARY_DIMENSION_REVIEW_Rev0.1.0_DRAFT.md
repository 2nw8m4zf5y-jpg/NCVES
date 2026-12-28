# NCVES Batch007 — Adversarial Boundary-Dimension Challenge

**Document ID:** NCVES-PH00-B007-SYS172-SYS175-BOUNDARY-DIMENSION-CHALLENGE-004  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-28  
**Status:** ENGINEERING RESEARCH / NON-NORMATIVE / NOT ACCEPTED / NOT EXECUTED  
**Scope:** PH-00 / Layer 00 / FND-008 Batch007 / SYS-172–SYS-175; 33 candidate operations  
**Normative effect:** NONE

## 1. Objective and authority boundary

This bounded package challenges five remaining contract dimensions for each of the 33 candidate operations: authorization/grants, idempotency/replay, transaction atomicity, ordering/concurrency and failure/recovery. It distinguishes (a) a rule explicitly present in an inspected draft source, (b) a general draft rule that may be relevant but is not operation-complete, and (c) no operation-specific rule located in the bounded source set.

All referenced architecture documents and System Contract Rev0.3.0 remain DRAFT / OWNER REVIEW REQUIRED or PROPOSED ONLY. A draft clause is evidence that a design statement exists; it is not an effective normative requirement or implemented guarantee.

No runtime tests, fault injection, concurrency tests, implementation inspection or independent Oracle execution occurred. All challenge rows remain NOT_EXECUTED / NOT_ESTABLISHED / NOT_ACCEPTED.

## 2. Pinned source set

- System Contract Rev0.3.0: `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- ConOps Rev0.1.0: `b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f`.
- Identity and Traceability Standard Rev0.1.0: `5ca3a95ba7580137b4f82b253d20e55d916691f0`.
- Lifecycle and State Machine Rev0.1.0: `a1320ec57cd117e58fafd9edb472f6f5f704d9c3`.
- Source and Evidence Provenance Rev0.1.0: `8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da`.
- Oracle and Evaluation Model Rev0.1.0: `660ddea24f1a24ac551c3e00d968ad0772b15788`.
- Work-Package and Roadmap Model Rev0.1.0: `761c9d3389165778124f9a4cd3436fdc8b1f636a`.
- Extension and Capability Model Rev0.1.0: `69d087a794022f71c00cebe48aa2a1fea478ce9f`.
- Conceptual Data Model Rev0.1.0: `c1d5bc0baaae3d0bb7562f208e8922754dc82f45`.

Supporting candidate artifacts:
- Operation Boundary Matrix Rev0.1.0: `8e38f5fdd47a7a944564b6c3e2ff8d7a45a7687c`.
- Candidate Operation/Event Catalogue Rev0.1.0: `6e9ed2edf401a661c7f9477547064d10b5860af4`.
- Versioned Module Contract Field Candidates Rev0.1.0: `6fe02cd24b27b4b6868257c48e221e9ad82e0dba`.
- Negative Oracle Decomposition Matrix Rev0.2.0: `9068d19af78850fd75d90908bff7ab256ebf369b`.
- Architecture Findings Ledger Rev0.2.0: `0f450475ec650808a2bbb030c12986237c53794d`.

## 3. Coverage results

Each of 33 operations was assessed across all five dimensions: **165 operation-dimension rows**.

| Dimension | Rows | Source-linked but incomplete | General / candidate context only | No operation-specific rule / recovery protocol |
|---|---:|---:|---:|---:|
| AUTHORIZATION | 33 | 12 | 21 | 0 |
| IDEMPOTENCY_REPLAY | 33 | 8 | 13 | 12 |
| TRANSACTION_ATOMICITY | 33 | 6 | 0 | 27 |
| ORDERING_CONCURRENCY | 33 | 25 | 3 | 5 |
| FAILURE_RECOVERY | 33 | 29 | 0 | 4 |

Source-linked but incomplete means a draft clause is linked to the operation and dimension, but leaves material semantics open. General/candidate context means only a broad role, context or candidate boundary statement exists, not a source-defined operation rule. No operation-specific rule/recovery protocol means the bounded source set did not establish one; this is not proof that no rule exists elsewhere. None of these classes means complete coverage.

No dimension is classified COMPLETE for any operation. The 165 rows are a coverage challenge, not 165 approved requirements or executable tests.

## 4. Dimension-by-dimension findings

### 4.1 Authorization and grants

Direct draft coverage exists for transition authorization (Lifecycle §4), work-package activation/execution (Work-Package §§4–5), function registry approval and invocation grants (Extension §§3–4), extension default-deny (Extension §5), reviewer independence (Oracle §4), Owner decision authority (ConOps §4; Lifecycle §4), and export/data-policy boundaries (ConOps §6; Provenance §7).

Still unknown: a single accepted principal/role/grant schema; exact per-operation authority; project/session/resource scope evaluation; delegation; expiry/revocation; conflict handling when one actor holds multiple roles; separation between administrator and research/acceptance authority at runtime; authoritative grant source and revocation race behavior.

Challenge candidate: no grant, revoked/expired grant, valid role with wrong project/session scope, and out-of-scope delegation. Observe authoritative state and attributable denial evidence. Exact expected results remain blocked where grant policy is not specified.

### 4.2 Idempotency and replay

Direct draft coverage exists for ID allocation (Identity §4), lifecycle event duplicate semantics (Lifecycle §§3–4), bounded work-package retry and same-key/same-payload logical replay (Work-Package §6), and declared function idempotency/retry lineage (Extension §§2,4).

Still unknown: per-operation key namespace and scope; key lifetime/retention; canonical payload serialization/digest rule; replay response equivalence; behavior after the underlying state advances; concurrent duplicate arbitration; cross-process persistence; whether an operation is safely retryable after external side effects. Generic event-key language must not be generalized into universal exactly-once processing.

Challenge candidate: same key/same payload after lost response; same key/different payload; concurrent duplicate submissions; replay after a state transition. Compare authoritative state and side effects independently.

### 4.3 Transaction atomicity

Only 6 of 33 operations have a linked draft guard/proposal relevant to atomicity; 27 have no operation-specific transaction rule in the bounded source set. The narrow explicit proposal is Identity Standard §4 for object+ID allocation in one durable transaction or equivalent recoverable protocol. This is not a generic transaction architecture.

Lifecycle §4 says unauthorized transitions must be rejected with no partial mutation; that is a guard outcome, not a complete transaction/isolation protocol. Extension §4 requires some denied invocations to fail before side effects; it does not define atomicity after execution begins. SYS-175 requires authoritative ownership/conflict prevention but does not define storage transactions, isolation or commit protocol.

Still unknown: per-operation transaction boundary; atomic multi-record split/merge; event-plus-state/projection persistence; raw-object-plus-metadata/evidence relation commit; outbox/inbox semantics; partial commit visibility; compensation; crash recovery; durability and isolation. No global rollback or exactly-once guarantee is assumed.

Challenge candidate: inject interruption between each candidate durable effect and compare authoritative pre/post state, event/relationship lineage and recovery references. If the source does not define the boundary, record UNKNOWN/BLOCKED rather than inventing a pass criterion.

### 4.4 Ordering and concurrency

The matrix identifies 25 source-linked partial rules, 3 general context-only statements and 5 operations with no operation-specific ordering/concurrency rule in the bounded source set. Direct draft coverage exists for monotonic lifecycle event tokens and out-of-order transition rejection (Lifecycle §§3–4), collision-safe identity allocation (Identity §4), dependency graph/cycle controls (Work-Package §3), safe parallelism and sequential fallback when isolation is unknown (Work-Package §5), and report/evidence watermarks (Lifecycle §5; Provenance §6).

Still unknown: authoritative clock/token source; per-operation serialization; optimistic/pessimistic conflict policy; stale-write detection; concurrent split/merge/revise behavior; revocation-vs-active-invocation fencing; late evidence ordering; invalidation propagation order; projection snapshot isolation; deterministic conflict resolution. A monotonic token in one lifecycle design does not establish a universal total order across all records.

Challenge candidate: stale-version and out-of-order requests, concurrent conflicting updates, schedule permutation, late evidence arrival and watermark drift. Verify only source-defined rules; record the remaining concurrency policy as UNKNOWN.

### 4.5 Failure and recovery

Twenty-nine operations have a linked draft failure disposition, but 4 operations still lack a source-defined recovery protocol in the bounded source set. Direct draft dispositions exist for partial/unavailable sources and extraction uncertainty (ConOps §7), missing/conflicting Oracles (ConOps §7; Oracle §5), interrupted work (Work-Package §6), invalidated evidence (Provenance §5), evidence write/read-back failure (ConOps §7), projection mismatch (Lifecycle §5), and extension failure isolation (Extension §5).

Still unknown: operation-specific error taxonomy and retryability; checkpoint durability; resume cursor; compensation/saga protocol; restore and replay order; recovery ownership; maximum retry policy and backoff; reconciliation completion evidence; idempotent recovery after partial external effects. A declared failure disposition is not a tested recovery procedure.

Challenge candidate: inject dependency unavailability, timeout/interruption, write/read-back failure and restart at each declared boundary; verify completed durable work, incomplete markers, stale evidence and publication gating. Resume/compensation/restore behavior remains UNKNOWN where not specified.

## 5. Cross-reference to candidate contract fields

- Authorization: CF-010, CF-011, CF-017, CF-020, CF-021.
- Idempotency/replay: CF-015, CF-016, CF-018.
- Transaction atomicity: CF-012, CF-013, CF-019.
- Ordering/concurrency: CF-014, CF-018, CF-020.
- Failure/recovery: CF-013, CF-016, CF-017, CF-019, CF-021.

The field catalogue labels these as CANDIDATE; exact definitions and approval remain open. No new contract field IDs were created.

## 6. Reconciliation against existing findings

- F-B007-ARC-001: operation-dimension detail does not establish complete module population or accepted five-field descriptors.
- F-B007-ARC-002: candidate fields expose missing grant, idempotency, transaction, ordering and failure semantics; no generic contract policy is approved.
- F-B007-ARC-003: independent authoritative-state observation is proposed but no accepted private-state prohibition or enforcement mechanism is established.
- F-B007-ARC-004: transaction and concurrency gaps remain material; no write authority, conflict resolver or transaction boundary is assigned.
- F-B007-ARC-005…009 remain unchanged and open.
- F-B007-ARC-010 remains REMEDIATED IN REV0.4.0 SUCCESSOR.

No new finding ID is created. The gaps remain within existing generic contract, private-state coupling, authority and transaction/control findings.

## 7. FACT / OBSERVATION / INFERENCE / UNKNOWN / BLOCKER

- FACT: The pinned draft sources contain the rules cited in §4; the five candidate dimensions are already represented by CF-010–CF-021.
- OBSERVATION: Some direct draft rules exist, but no operation has a complete accepted contract across all five dimensions.
- INFERENCE: General draft clauses cannot by themselves establish operation-specific guarantees; scope, lifetime, commit and recovery semantics must be bound before executable acceptance criteria can be authored.
- UNKNOWN: runtime grant authority, key persistence/scope, transaction/isolation protocol, clock/order authority, conflict resolution, compensation, resume and restore behavior.
- BLOCKER: no implementation path and no independent Oracle authority are available for execution or semantic verification.

## 8. Authority and program status

No normative document, mandate, Roadmap, ODR, protected branch, application code or architecture decision changed. No module ID, owner, provider/consumer edge, hierarchy, WI, Gate, new contract-field ID or acceptance criterion was created. No build, test, fault injection, concurrency run, CI, independent audit, release, deployment or merge occurred.

- Batch007: **OPEN / INCOMPLETE_DRAFT**
- PH-00: **ENGINEERING IN PROGRESS / NOT ACCEPTED**
- GATE-00: **OPEN**
- FND-008 execution: **NOT EXECUTED**
- Independent Oracle: **NOT ESTABLISHED**
- Independent Audit: **NOT STARTED**
- PH-01: **NOT AUTHORIZED**
- Batch008 sequencing deviation: **UNRESOLVED**
- Batch009: **NOT STARTED**

**End of Rev0.1.0 DRAFT.**
