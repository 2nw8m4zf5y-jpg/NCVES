# NCVES SYS-288 Batch007 — Aggregate, Entity, Field and Write-Authority Reassessment

**Document ID:** NCVES-RES-SYS288-B007-DATA-AUTHORITY-001  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-28  
**Status:** ENGINEERING RESEARCH / NON-NORMATIVE / NOT ACCEPTED  
**Scope:** PH-00 / Layer 00 / FND-008 Batch007; SYS-172–SYS-175  
**Baseline:** NCVES branch engineering/ncves-ph00-layer00-rev050-20261226; intake HEAD 45ff8f3cdccbdf098e5607a1a8165451d848a77c; Documents intake HEAD d02a401f1612f1f771eacd7a5ae0fe6bb9d99c71.  
**Normative effect:** NONE. No controlled source, module population, owner, WI, Gate, architecture decision or acceptance status is changed.

## 1. Executive result

The bounded review identified **35 conceptual entity/record types** across the Conceptual Data Model, identity/lifecycle, source/evidence, evaluation and extension specifications, and the synthetic three-family fixture.

**No entity-to-module ownership mapping is established.** The accompanying CSV records candidate responsibility affinities, but every row remains NOT_ESTABLISHED; ambiguous producer/consumer or lifecycle boundaries remain explicitly unresolved. No stable module IDs or accountable module owners are assigned.

**No complete entity/field write-command catalogue or per-entity transaction map exists in the inspected source set.** Several cross-cutting design invariants are present, but they do not establish concrete module authority or implementation behavior.

The inspected NCVES branch contains draft Markdown specifications, research CSVs and synthetic JSON fixtures. No implementation source tree or machine-readable generic module API/schema contract was located in the inspected repository tree. The JSON fixtures are illustrative examples, not executable schemas or proof of implementation.

## 2. Pinned source set

| Source | Blob SHA | Use |
|---|---|---|
| System Contract Rev0.3.0 | e6a0bf2f11ac32467db93595202566b9e96cc575 | 18 logical responsibilities; SYS-172–175 |
| Roadmap Rev1.2.0 | dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7 | 13 initial modules; capability/function boundaries |
| Conceptual Data Model Rev0.1.0 | c1d5bc0baaae3d0bb7562f208e8922754dc82f45 | Core aggregate/entity families and owned-truth concepts |
| Identity and Traceability Standard Rev0.1.0 | 5ca3a95ba7580137b4f82b253d20e55d916691f0 | Proposed namespaces, atomic ID allocation, graph invariants |
| Lifecycle and State Machine Rev0.1.0 | a1320ec57cd117e58fafd9edb472f6f5f704d9c3 | Status dimensions, append-only transitions, idempotency/order |
| Source and Evidence Provenance Rev0.1.0 | 8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da | Source revision immutability, transformations, evidence fields |
| Oracle and Evaluation Model Rev0.1.0 | 660ddea24f1a24ac551c3e00d968ad0772b15788 | Evaluation/Oracle record fields and independence |
| Extension and Capability Model Rev0.1.0 | 69d087a794022f71c00cebe48aa2a1fea478ce9f | Capability/function/extension lifecycle and invocation |
| Work-Package Model Rev0.1.0 | 761c9d3389165778124f9a4cd3436fdc8b1f636a | Work-item dependencies, activation, concurrency, retries |
| ConOps Rev0.1.0 | b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f | Actors, operating modes, lifecycle |
| Three-Family Synthetic Fixture Rev0.1.0 | 1e029791158a1f5daab40b5c58bada34df1a1d1f | Illustrative object/field examples only |
| Initial Threat Model Rev0.2.0 | ecdb1b1ce8832273929b1711b37aa9486cb73c68 | Assets, flows, trust boundaries and draft controls |
| Threat/Data-Flow Worksheet Rev0.2.0 (Documents) | f654cf4ff77e33990b6f802689930eae94c7e91d | Threat IDs TM-005/006/007/010/011/012/013 |
| Module Descriptor Coverage Matrix Rev0.1.0 | f0efd3a2dc746950cdbcf165a1f1d9a2f6631f8b | Existing 18-row descriptor gap evidence |
| Module Inventory Matrix Rev0.1.0 | c4a5bb24cb47e20b45f8e895a028e40eb1aa237e | 18 responsibilities; all module-to-aggregate mappings unknown |
| Directed Interface Inventory Rev0.1.0 | a558e9cc44287e92a9c3562a1d06ab9321c45cf9 | Prior bounded interface inventory |
| SYS-172–175 Acceptance/Oracle Matrix Rev0.1.0 | f2b2d0adf54dd5da0c86387771cc54b264ae14ad | Existing proposed acceptance and adversarial scenarios |
| Architecture Findings Ledger Rev0.2.0 | 0f450475ec650808a2bbb030c12986237c53794d | F-B007-ARC-001…010 reconciliation |

All cited architecture/model sources remain DRAFT / OWNER REVIEW REQUIRED unless their individual status says otherwise. Their normative effect is NONE.

## 3. Entity-to-responsibility assessment

The companion CSV contains 35 rows. It records aggregate/entity or record type, only attributes explicitly stated in the inspected conceptual specifications or illustrative fixture, candidate responsibility affinity, relationship class, authority status, known command/transaction semantics and exact source basis.

The distinction is critical:

1. **Conceptual aggregate ownership is not module ownership.** The Conceptual Data Model describes aggregate-level owned truth, but it does not allocate aggregates, entities or fields to any of the 18 Contract §14.1 responsibilities.
2. **A responsibility affinity is not an authoritative write grant.** A module's topic may suggest a likely relationship, but no accepted provider/consumer, entity authority, command permission or storage boundary follows from that resemblance.
3. **Field descriptions are not a physical schema.** Where a specification does not enumerate attributes, the matrix says so. It does not invent columns, storage tables or database ownership.
4. **Some concepts do not map cleanly to the 18 responsibilities.** Project, Subject, Actor and Role remain UNKNOWN or fixture-only association candidates. SourceItem, ResearchItem, Requirement, Finding, Defect, ChangeEvent, EvaluationMethod, MethodPack and Invocation retain unresolved producer/consumer or lifecycle boundaries.

### 3.1 Strong semantic candidates, still unaccepted

Examples of close textual affinity include:
- ResearchSession → Session Manager;
- SourceArtifact / SourceRevision / SourceLocation → Source Registry;
- Roadmap / Phase / WorkItem → Roadmap Planner;
- WorkPackageActivation → Work-Package Scheduler and Invocation Ledger;
- Scenario / Oracle / OracleBinding → Scenario and Evaluation Service;
- EvidenceRecord / EvidenceBundle → Evidence Store;
- Decision / Review → Review and Decision Boundary;
- Capability → Capability Registry;
- Function → Executable Function Registry;
- Extension → Extension Manager;
- Report → Reporting and Projection Layer.

These are candidate affinities only. The architecture population/hierarchy itself remains unresolved: 18 Contract responsibilities versus 13 initial Roadmap modules, with no approved parent/child map.

## 4. Write-command and transaction findings

### 4.1 Rules present in draft models

| Area | Draft rule located | What it establishes | What it does not establish |
|---|---|---|---|
| ID allocation | Identity Standard §4: atomic allocation; create object and ID in one durable transaction or recoverable protocol; collision-safe retry | Proposed allocation invariant | Physical allocator, registry owner, database transaction or implementation |
| Source revisions | Source/Evidence Provenance §2: SourceRevision immutable | Proposed immutable revision behavior | Concrete write API, storage immutability or enforcement |
| State transitions | Lifecycle §§3–4: append-only event with actor/role, timestamp, ordering token, reason, references; unauthorized/out-of-order transition rejected; same idempotency key + same payload is idempotent; different payload rejected | Proposed transition protocol and negative outcomes | Universal event store, entity-specific command handlers or deployed transaction semantics |
| Session scope | Conceptual Data Model §5: one active subject; pinned source/method/schema/config/policy/actor context; scope change is append-only and triggers impact analysis | Session-level consistency invariants | Atomic commit boundary across session and source pin records |
| Work-package activation | Work-Package Model §4: immutable activation record binds exact WIs/revisions, baselines, dependencies, roles/grants, budgets and stop/retry policy | Activation record content and immutability proposal | Scheduler API, durable transaction, locking or crash recovery implementation |
| Safe parallelism | Work-Package Model §5: dependencies satisfied, isolated workspaces/data, conflicts prevented/resolved, budgets, attributable event ordering, cancellation/recovery | Preconditions for safe concurrency | Actual lock strategy, serializability, isolation level or conflict resolver |
| Function invocation | Extension Model §4 and Roadmap §34: exact function revision, caller/grants, input/output digests, budget, environment, event/retry lineage; deny if disabled, unauthorized, invalid or over budget | Proposed dispatch guard and audit context | Invocation ledger's authoritative write path or atomic relationship with side effects |
| Evidence | Source/Evidence Provenance §§4,6–7: provenance-rich evidence; failed write/read-back blocks publication; storage/custody/retention/backup/restore remain decisions | Evidence completeness and failure behavior proposals | Evidence-store authority, WORM, transaction, backup or restore implementation |
| Projections | Conceptual Data Model §7 and Lifecycle §5: reports are derived; watermark/schema/calculation version required; projection mismatch blocks publication | Projection lineage and non-authoritative status | Read-only enforcement, freshness SLA or rebuild transaction |
| Decisions | Conceptual Data Model §4; Lifecycle §4; ConOps §4: decision requires authorized actor; review is not Owner acceptance | Authority separation | Role registry ownership, approval API or atomic decision event commit |

### 4.2 Critical distinctions

- An immutable SourceRevision does not imply the entire Source aggregate is immutable.
- Append-only transition events do not prove every domain entity uses the same event-store architecture.
- Atomic ID allocation does not prove atomicity of all related entity writes.
- An immutable WorkPackageActivation is not evidence that the work package executed.
- A function invocation record is not the same object as WorkPackageActivation.
- One authoritative truth source does not automatically mean one code-level writer. Multiple handlers may be legitimate when they are authorized and mediated by a clearly designated authority with explicit transaction and conflict semantics.
- “Last write wins” is not an acceptable default inference where conflict semantics are absent.

### 4.3 Missing evidence

No inspected source provides:
- an approved entity/field → module authority map;
- concrete create/update/delete commands for every aggregate/entity;
- command schemas and versioned module-to-module contracts;
- a transaction boundary for each command;
- isolation/locking/serialization semantics;
- ordering guarantees for all event classes;
- a complete idempotency-key scope for every operation;
- per-entity conflict detection, adjudication and reconciliation rules;
- durable outbox/inbox or equivalent side-effect consistency semantics;
- replay, partial-failure, backup/restore and migration rules per authoritative aggregate;
- an independently enumerated write-path inventory from implementation.

No implementation or runtime behavior is inferred from draft design prose.

## 5. Negative-test refinement

The companion test-candidate CSV refines the existing SYS-172–SYS-175 negative/abuse scenarios; it creates no new requirement and no new acceptance criterion. It focuses on observable fail-closed outcomes for undeclared private-state access or unregistered communication edges, unknown/incompatible contract versions, unauthorized state/decision transitions, idempotency-key payload mismatch and out-of-order events, mutation of immutable source revisions, conflicting authority claims and projection writes, stale projection watermarks, unauthorized cross-session or function access, evidence write/read-back failure, and replay/restore divergence.

These are **PROPOSED / NOT EXECUTED**. An executable test requires an approved architecture population, interfaces, authority map, runtime and independent expected-result source. The existing Oracle independence assessment remains NOT ESTABLISHED.

## 6. Reconciliation to existing findings

No new finding ID is created. This package supplies additional evidence to existing findings:

| Existing finding | New evidence contribution | Disposition |
|---|---|---|
| F-B007-ARC-001 — incomplete module descriptors | 35-row entity/record map shows conceptual fields and candidate responsibilities but no complete module descriptors | OPEN |
| F-B007-ARC-002 — generic module contract gap | No generic versioned module API/schema or complete command contract found; specialized function/extension contracts remain scoped | OPEN |
| F-B007-ARC-003 — undocumented-state coupling control | Negative-test candidates refine private-state and undeclared-edge checks | OPEN |
| F-B007-ARC-004 — data authority gap | No entity/field-to-module authority map, concrete write path or per-entity transaction/conflict semantics | OPEN |
| F-B007-ARC-005 — architecture decision evidence | No workload/quality-attribute measurement or topology decision addressed by this package | OPEN |
| F-B007-ARC-006 — candidate traceability ambiguity | No candidate WI/Gate/owner mapping is promoted | OPEN |
| F-B007-ARC-007 — authority/acceptance gap | All sources remain draft; no Owner disposition created | OPEN |
| F-B007-ARC-008 — 13-to-18 population gap | Candidate map does not select 13/18/hybrid hierarchy | OPEN |
| F-B007-ARC-009 — wording ambiguity | No semantic contradiction or hierarchy is inferred | OPEN |
| F-B007-ARC-010 — report metadata | Not in scope; prior remediation remains unchanged | REMEDIATED IN REV0.4.0 SUCCESSOR |

The prior 0-edge/8-inferred-candidate directed interface inventory is retained unchanged. This package does not promote any inferred edge.

## 7. Evidence classification

- **FACT:** the draft source set explicitly defines the listed conceptual entities and cross-cutting invariants.
- **OBSERVATION:** 35 entity/record types were enumerated; candidate module affinities can be proposed for many, but no authority mapping is present.
- **INFERENCE:** several candidate responsibilities are semantically plausible from their names/descriptions; those affinities are not accepted ownership.
- **UNKNOWN:** physical storage, actual commands, API schemas, module ownership, transaction boundaries, conflict semantics, event-store topology, role registry, write-path population and runtime enforcement.
- **BLOCKER:** an authoritative per-entity/field ownership and write-path map cannot be completed without an approved module population and lower-level implementation/interface evidence. This does not block the bounded conceptual map or test-design refinement.

## 8. Status

- Aggregate/entity/record candidate map: **35 rows / DRAFT / NOT ACCEPTED**.
- Accepted module-to-entity or module-to-field ownership assignments: **0**.
- Concrete per-entity write commands located: **0**.
- Per-entity transaction boundaries established: **0**.
- Cross-cutting draft invariants recovered: **10 areas**.
- Negative-test refinements: **15 / PROPOSED / NOT EXECUTED**.
- Existing F-B007-ARC-001…009: **OPEN**; no duplicate finding created.
- FND-008 execution: **NOT EXECUTED**.
- Independent Oracle: **NOT ESTABLISHED**.
- Independent Audit: **NOT STARTED**.
- Normative effect: **NONE**.

**End of Rev0.1.0 DRAFT.**