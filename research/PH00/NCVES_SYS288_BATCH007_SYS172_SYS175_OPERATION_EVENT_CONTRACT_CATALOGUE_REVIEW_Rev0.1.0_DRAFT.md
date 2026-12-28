# NCVES SYS-288 Batch007 — Candidate Operation, Event and Versioned Contract Field Catalogue

**Document ID:** NCVES-RES-SYS288-B007-OPERATION-CONTRACT-CATALOGUE-001  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-28  
**Status:** ENGINEERING RESEARCH / NON-NORMATIVE / NOT ACCEPTED  
**Scope:** PH-00 / Layer 00 / FND-008 Batch007; SYS-172–SYS-175  
**Baseline:** NCVES branch `engineering/ncves-ph00-layer00-rev050-20261226`; intake HEAD `a044c472474d3a1cfb4e56cfef45ad729e93305b`; Documents intake HEAD `226b0723f452acf718fe85997de7872e32931018`.  
**Normative effect:** NONE. This catalogue does not establish API endpoints, module ownership, event-store architecture, physical transaction guarantees, schemas, permissions, module IDs, WIs, Gates or acceptance criteria.

## 1. Executive result

The bounded review produced:
- **33 candidate operations** across project/session, source/provenance, identity/relations, work planning/execution, lifecycle, function/extension, evaluation/Oracle, evidence/review/decision, reporting and export.
- **22 candidate fields** for a future generic versioned module contract.
- **0 accepted API operations or endpoints**.
- **0 accepted generic module contracts or schemas**.
- **0 established entity/field authority assignments**.
- **0 concrete per-operation transaction guarantees**.
- **0 implementation-level command handlers or event producers verified** in the inspected repository.

The operation catalogue deliberately distinguishes:
1. explicit design behavior/data requirements in draft specifications;
2. conceptual workflow actions in ConOps/CDM;
3. candidate operation decomposition inferred to make a future contract testable.

A specification describing a behavior is not evidence that a command, endpoint, event type, handler or deployed capability exists.

## 2. Pinned source set

| Source | Blob SHA | Relevant material |
|---|---|---|
| System Contract Rev0.3.0 | e6a0bf2f11ac32467db93595202566b9e96cc575 | SYS-172–175; 18 logical responsibilities |
| Roadmap Rev1.2.0 | dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7 | §7 module list; §34 function and work distinctions |
| Conceptual Data Model Rev0.1.0 | c1d5bc0baaae3d0bb7562f208e8922754dc82f45 | entities, relations, session, projections |
| Identity and Traceability Standard Rev0.1.0 | 5ca3a95ba7580137b4f82b253d20e55d916691f0 | allocation, create/revise/split/merge/duplicate/supersede/retire, relation validation |
| Lifecycle and State Machine Rev0.1.0 | a1320ec57cd117e58fafd9edb472f6f5f704d9c3 | transition event, guards, idempotency, ordering, projections |
| Source and Evidence Provenance Rev0.1.0 | 8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da | source revision, transformation, evidence, invalidation, bundle |
| Oracle and Evaluation Model Rev0.1.0 | 660ddea24f1a24ac551c3e00d968ad0772b15788 | evaluation record, Oracle registry, validity, independence |
| Extension and Capability Model Rev0.1.0 | 69d087a794022f71c00cebe48aa2a1fea478ce9f | function contract, registry lifecycle, invocation, extension trust |
| Work-Package Model Rev0.1.0 | 761c9d3389165778124f9a4cd3436fdc8b1f636a | WorkItem, dependency graph, activation, parallelism, retry/closure |
| ConOps Rev0.1.0 | b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f | end-to-end workflows, actors, operating modes, degraded operation |
| Aggregate/Entity/Field Map Rev0.1.0 | 4c10752ca2b7dfadc64b9f1f902eecc2ef5a6411 | 35 conceptual entity/record types |
| Write-Authority Assessment Rev0.1.0 | f54aeafe6574ba2b22a108057a2c4eaa6af03948 | prior transaction/authority findings |
| Directed Interface Inventory Rev0.1.0 | a558e9cc44287e92a9c3562a1d06ab9321c45cf9 | 0 explicit edges / 8 inferred candidates, none accepted |
| Architecture Findings Ledger Rev0.2.0 | 0f450475ec650808a2bbb030c12986237c53794d | F-B007-ARC-001…010 reconciliation |

All architecture/model sources listed above remain draft / non-normative. Their statements are design proposals, not implementation evidence.

## 3. Candidate operation catalogue

The companion CSV contains 33 operation candidates with:
- operation identity and object/aggregate;
- operation class;
- input and precondition candidates;
- actor/authority requirements and unknowns;
- observable effects/events;
- side effects and dependencies;
- idempotency/retry behavior;
- ordering/concurrency constraints;
- transaction/atomicity status;
- failure/recovery behavior;
- evidence classification and source basis.

### 3.1 Evidence classification

| Classification | Count | Interpretation |
|---|---:|---|
| EXPLICIT_DATA_CONTRACT_NOT_API | 13 | Draft source explicitly lists data/contract fields, but does not define a deployed endpoint or handler |
| EXPLICIT_OPERATION_SEMANTICS_NOT_API | 5 | Draft identity model explicitly names lifecycle/relationship operations, but API/transaction details remain absent |
| EXPLICIT_BEHAVIOR_NOT_API | 5 | Draft model states behavior/guard/transition rules, not a concrete interface |
| EXPLICIT_AUTHORITY_RULE_NOT_API | 1 | Draft authority boundary is explicit; command schema is not |
| CONCEPTUAL_WORKFLOW | 9 | ConOps/CDM implies an operation in the workflow; no concrete command contract is declared |

All 33 are **CANDIDATE_NOT_API**. None is approved for implementation or counted as a discovered interface edge.

### 3.2 Event vocabulary

Explicitly described event concepts include:
- session start and lifecycle events;
- append-only scope-change and status-transition events;
- ID allocation and identity-change events;
- relation creation/correction/supersession events;
- dependency-change events;
- function invocation start/end events and retry lineage;
- evidence invalidation events;
- source and transformation history;
- work-package activation and run evidence;
- review, decision and report/projection snapshots.

The specifications do not define a single universal event envelope, canonical event registry, event schema/version catalogue, partitioning key, delivery semantics, replay contract, retention policy or event-store implementation. Lifecycle §3 defines fields for **transition events**, not necessarily every event family above. Do not silently generalize it into a universal event schema.

## 4. Candidate future versioned-contract fields

The companion field matrix identifies **22 candidate fields**. The baseline groups are:

1. Identity/version: contract ID, contract version, operation ID and purpose.
2. Direction: provider responsibility and consumer responsibility.
3. Type safety: request/response schema IDs and versions, preconditions, postconditions and invariants.
4. Authority: actor/principal, role, grant, scope, data classification and permitted purpose.
5. State effects: authoritative records, mutations, emitted events and external side effects.
6. Consistency: transaction/atomicity boundary, durability/recovery, ordering, concurrency and conflict rules.
7. Replay safety: idempotency key scope, payload equivalence, retry and duplicate-effect semantics.
8. Execution control: timeout, resource budget, cancellation and failure taxonomy.
9. Traceability: event identity, timestamp/order, correlation/causation, evidence and audit outputs.
10. Evolution: compatibility, deprecation, revocation and rollback.
11. Verification: observability, independent Oracle, scenario and acceptance boundary.

The matrix marks requiredness as a **candidate**, often conditional on mutation, retries, data exchange or material evidence. It does not settle a normative schema. In particular:
- provider/consumer cannot be assigned until the 13-to-18 module population is resolved;
- authorization cannot be made executable until the Actor/Role/grant authority model exists;
- transaction fields cannot assert ACID, isolation or exactly-once behavior absent an approved persistence design;
- event metadata cannot establish delivery order or replay semantics absent an event architecture;
- independent Oracle fields cannot manufacture independence where authority/common-mode analysis is absent.

## 5. Cross-cutting consistency rules recovered

The following rules recur in the draft sources and should be traceable in any later operation-specific contract:

- **Identity:** stable IDs; atomic allocation in one durable transaction or equivalent recoverable protocol; collision-safe retry; same idempotency key with different payload rejected.
- **Relations:** typed endpoints must exist; endpoint types must be allowed; relation corrections append a new event and supersede the prior relation.
- **Lifecycle:** transition event records object/status dimension, event ID/idempotency key, actor/role, timestamp/order token, reason/rule version and applicable source/WI/run/evidence references; unauthorized, invalid and out-of-order transitions reject without partial mutation.
- **Source fidelity:** SourceRevision immutable; raw-source identity is not replaced by normalized/translated content; each transformation is attributable.
- **Evidence freshness:** material dependency changes append invalidation; old evidence remains historical; new evaluation links to prior attempt.
- **Work planning:** dependency endpoints validated; self-dependencies and cycles rejected; dependency changes preserved as events.
- **Activation:** WorkPackageActivation is immutable and binds exact WI revisions, baselines, graph, roles/grants, budgets, deadlines, stop/retry/cancel rules and expected evidence.
- **Concurrency:** parallel work only with satisfied dependencies, isolated workspaces/data, conflict prevention/resolution, explicit budgets, attributable event/evidence ordering and recovery; default sequential when isolation unknown.
- **Function invocation:** exact enabled function revision, caller/grant, valid schema, budget and dependency policy required before invocation; function contract must declare side effects and idempotency.
- **Evaluation:** no PASS from SUT output alone; missing Oracle => BLOCKED/INCONCLUSIVE; conflicting Oracle => DISPUTED.
- **Evidence publication:** failed write/read-back prevents completion publication; preserve partial state and recovery reference.
- **Projection/report:** derived, not authoritative; watermark/schema/calculation version required; mismatch blocks publication.
- **Authority:** Review is not Owner acceptance; Owner decision binds an exact revision and authorized actor.

These are draft-level design statements. They do not prove that the behaviors are implemented or enforced.

## 6. Operation-specific gaps and risks

### 6.1 No complete transaction map

The operation matrix leaves transaction guarantees UNKNOWN unless a draft source states a narrow invariant. In particular, no inspected source establishes atomicity across:
- raw source object + SourceRevision metadata;
- transformation output + TransformationRecord;
- source item batch + extraction coverage;
- identity object + allocation event + relation graph;
- dependency edge + graph revision;
- immutable activation record + scheduler reservation;
- invocation record + external side effects;
- evidence bytes + EvidenceRecord + graph links;
- invalidation propagation + re-evaluation scheduling;
- Owner Decision + lifecycle projection;
- report snapshot + watermark/checksum publication.

Do not infer a shared database transaction across separate responsibilities.

### 6.2 No universal idempotency policy

The sources establish selected rules:
- same key/same payload may produce one logical effect;
- same key/different payload rejects;
- retries are bounded by error class and idempotency;
- identity allocation must not create a second logical object.

But key namespace, lifetime, payload canonicalization, deduplication retention, replay response, cross-operation scope and external side-effect handling are not defined globally.

### 6.3 Event ordering is only partially specified

Lifecycle transition events include a monotonic ordering token. That does not establish:
- a global order across unrelated aggregates;
- event delivery guarantees;
- exactly-once delivery;
- consumer offset/acknowledgement behavior;
- replay/rebuild cutover;
- causal consistency between invocation side effects and event persistence.

Each of these remains UNKNOWN.

### 6.4 Authority and trust are incomplete

Actor/Role records exist conceptually, and draft rules require authorized actors and grants. However, the identity provider, role/grant registry, delegation/revocation model, scope evaluator, privileged administration, service identities and audit authority are not mapped to responsibilities or operations. No authorization matrix is executable.

## 7. Reconciliation to existing findings

No new finding ID is created.

| Existing finding | Contribution of this package | Disposition |
|---|---|---|
| F-B007-ARC-001 — incomplete module descriptors | Operation/field catalogues expose missing module-specific operation and contract descriptors | OPEN |
| F-B007-ARC-002 — generic module contract gap | 33 candidate operations and 22 candidate contract fields; no accepted generic API/schema | OPEN |
| F-B007-ARC-003 — undocumented-state coupling | Contract candidate requires declared side effects/authoritative records; negative checks remain proposals | OPEN |
| F-B007-ARC-004 — data authority gap | Operations expose unknown actor grants, entity authority, atomicity and conflict behavior | OPEN |
| F-B007-ARC-005 — architecture decision evidence | No workload/topology measurement or decision supplied | OPEN |
| F-B007-ARC-006 — candidate traceability ambiguity | No WI/Gate/owner assignments promoted | OPEN |
| F-B007-ARC-007 — authority/acceptance gap | All sources remain draft; no Owner disposition created | OPEN |
| F-B007-ARC-008 — 13-to-18 population gap | Provider/consumer fields cannot be resolved until module population/hierarchy is decided | OPEN |
| F-B007-ARC-009 — wording ambiguity | No hierarchy or semantic contradiction inferred | OPEN |
| F-B007-ARC-010 — report metadata | Not changed by this package | REMEDIATED IN REV0.4.0 SUCCESSOR |

The prior 0-explicit-edge / 8-inferred-candidate inventory remains unchanged. This catalogue does not promote an inferred relationship into an accepted edge.

## 8. Required next evidence

The next bounded research slice should:
1. Map each operation candidate to the exact SYS requirement and draft clause, distinguishing primary requirement from supporting behavior.
2. Identify which operation families are generic lifecycle/identity primitives versus domain-specific operations.
3. Extract any lower-level schema or interface declarations from all PH-00 source material; absence in the inspected sources must remain bounded, not universal.
4. Define operation-specific negative cases and independent expected outcomes, without executing tests against nonexistent implementation.
5. Reconcile all proposed fields with the existing module descriptor matrix and SYS-172–175 acceptance/oracle matrix.
6. Keep provider/consumer, entity authority, transaction semantics and event delivery UNKNOWN until supported by approved evidence.

## 9. Status

- Candidate operations: **33 / DRAFT / NOT ACCEPTED**.
- Candidate future contract fields: **22 / DRAFT / NOT ACCEPTED**.
- Accepted API endpoints/contracts/schemas: **0**.
- Implementation handlers/events verified: **0**.
- Per-operation transaction guarantees established: **0**.
- New finding IDs: **0**.
- F-B007-ARC-001…009: **OPEN**.
- FND-008 execution: **NOT EXECUTED**.
- Independent Oracle: **NOT ESTABLISHED**.
- Independent Audit: **NOT STARTED**.
- Normative effect: **NONE**.

**End of Rev0.1.0 DRAFT.**