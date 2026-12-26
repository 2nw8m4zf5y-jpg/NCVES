# NCVES FND-008 Batch007 — SYS-172–SYS-175 Acceptance and Oracle Design

**Artifact ID:** NCVES-FND008-B007-SYS172-175-ACCEPTANCE-ORACLE-001  
**Revision:** 0.1.0  
**Status:** DRAFT / PROPOSED ONLY / NOT EXECUTED  
**Date:** 2026-12-26

## 1. Scope and source baseline

This package completes the row-level acceptance/oracle design for the final four requirements in FND-008 Batch007: SYS-172–SYS-175. It is a PH-00 global requirement-quality research activity only. These records are outside the 38 direct PH-00 phase-mapped candidates and inside the 310-record FND-008 review denominator.

Pinned sources:
- System Contract Rev0.3.0: `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Register Rev0.1.0 DRAFT: `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Traceability Rev0.3.0: `05ba18d3297d5ca7704c451868cb8a361de22b81`.
- Roadmap Rev1.2.0 working source: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.
- Conceptual Data Model Rev0.1.0 DRAFT: `c1d5bc0baaae3d0bb7562f208e8922754dc82f45`.
- Extension and Capability Model Rev0.1.0 DRAFT: `69d087a794022f71c00cebe48aa2a1fea478ce9f`.
- Oracle and Evaluation Model Rev0.1.0 DRAFT: `660ddea24f1a24ac551c3e00d968ad0772b15788`.
- Prior typed traceability reassessment: `fa9c8bcb8141b835f78e92c58657c51bd550a6e0`.
- Prior typed matrix Rev0.2.0: `77576986900f49e1f163c75309053a6b273ef844`.
- Prior non-PH00 row-level reconciliation matrix Rev0.1.1: `b638a1d0ff91ef910956308b7dca7a06c9b51f61`.

The selected working Roadmap Rev1.2.0 is DRAFT. The NCVES branch `ROADMAP.md` still declares Rev1.0.0; this configuration discrepancy remains open and is not changed here.

## 2. Row-level design

### SYS-172 — Modular monolith default

The source uses **SHOULD**, not MUST. The proposal preserves a modular monolith as the default starting hypothesis, not a permanent constraint or ban on distribution.

A distributed alternative is justified only if measured requirements show the modular-monolith baseline fails an Owner-approved workload or non-functional threshold and the alternative addresses that failure without unacceptable reliability, security, operational or cost trade-offs. No service count or arbitrary benchmark threshold is invented.

**Oracle:** reproducible benchmark and failure/isolation evidence, pinned workload/environment, plus an architecture review not authored solely by the decision proposer. If workload and thresholds are not approved, the decision Oracle is NOT ESTABLISHED.

**Traceability:** PH-02-WI-001 and PH-09-WI-001 are nearest design loci; no dedicated architecture-decision/technology-selection WI was identified. PH-08-WI-001/WI-003 support criteria and evaluation. GATE-02 is relevant only to model impact, GATE-07 only if the architecture is exercised in the vertical slice, and GATE-06 only if extension architecture is in scope.

### SYS-173 — Logical module descriptors

Each logical module must have stable identity and a versioned descriptor with responsibility, owned data, public interfaces, dependencies and failure behavior. Every in-scope module must be represented or explicitly excluded; dependencies must resolve; unknown failure behavior cannot be silently assumed to be success.

**Oracle:** compare the descriptor catalogue against separately maintained architecture/interface inventories and dependency graph. A catalogue cannot prove its own completeness.

**Traceability:** PH-02-WI-001/WI-003 and PH-09-WI-001 are relevant; PH-09-WI-001 is partial because it defines boundaries/APIs but not every descriptor field. PH-07-WI-005 applies only to extension modules. GATE-02 applies to model fit, GATE-07 to exercised vertical-slice behavior, GATE-06 only to extension module boundaries.

### SYS-174 — Versioned cross-module contracts

Every in-scope cross-module communication edge must have a stable, versioned contract, schema/interface, compatibility policy and error semantics. Missing or incompatible versions must be rejected or handled through an approved compatibility rule. Undocumented private-state reliance is prohibited.

**Oracle:** independent static interface/dependency inventory, contract registry reconciliation and runtime observation where implemented. PH-09-WI-008 covers registered executable functions, not all generic module APIs/events; it must not be overclaimed.

**Traceability:** PH-07-WI-001, PH-03-WI-007 and PH-09-WI-008 have distinct scopes. PH-07-WI-005 covers extension conformance. PH-08-WI-003/WI-004/WI-007 support compatibility and Oracle coverage. GATE-03 covers stable identity, GATE-06 extension interfaces, GATE-07 contracts exercised in the vertical slice.

### SYS-175 — Authoritative data ownership

Every in-scope authoritative entity/field must have one designated owner and write authority. Derived projections must identify authoritative inputs, schema/calculation version and watermark and must not silently become competing write authorities. Conflicting writers or ambiguous ownership must be rejected, quarantined or resolved through an authorized rule; reconciliation discrepancies remain visible.

**Oracle:** independently enumerate write paths, stores and projection consumers; compare with the ownership map and authoritative record/event set; challenge duplicate writers, stale projections, replay and restore. The Conceptual Data Model is a design input, not proof of implementation. PH-05-WI-005 projection validation alone does not prove authoritative ownership.

**Traceability:** PH-02-WI-001/WI-003 provide model coverage; PH-09-WI-003 is a registry/traceability locus, not complete authority enforcement; PH-05-WI-005 is supporting projection reconciliation. Dedicated implementation and verification ownership for authoritative writer designation and conflict prevention remains unidentified. GATE-02 covers model ownership, GATE-03 stable identity, GATE-07 only when conflict controls are exercised end-to-end.

## 3. Adversarial challenge

- SYS-172: reject architecture choices justified only by fashion, unrepresentative benchmarks or thresholds selected after results; challenge hidden operational/security costs and unmodular monolith boundaries.
- SYS-173: challenge omitted modules, unresolved dependencies, overlapping responsibilities, missing data owner and failure behavior silently assumed to be success.
- SYS-174: challenge undocumented shared state, unknown contract versions, incompatible schema changes, stale clients and overclaiming function registry as generic contract enforcement.
- SYS-175: challenge multiple writers, dashboard/cache treated as authority, silent last-write-wins, stale projection and restore-induced authority conflicts.

## 4. Traceability correction carried forward

The Register/Traceability candidate list repeats all five PH-07 WIs plus PH-09-WI-001 and GATE-06/GATE-07 for all four rows. This remains PROPOSED_CANDIDATE and is not semantic ownership.

The prior reassessment is retained:
- SYS-172 has no dedicated architecture decision/technology selection WI.
- SYS-173 has partial, not complete, module descriptor ownership.
- SYS-174 separates extension interfaces, capability/function registry and generic cross-module contracts.
- SYS-175 separates authoritative ownership/conflict prevention from projection consistency.

No Owner-approved mapping is inferred.

## 5. Register attribute status

Live Register values for all four rows remain:
- accountable owner: PENDING_OWNER_ASSIGNMENT;
- priority, risk/criticality and applicability: UNASSESSED;
- acceptance criterion: PENDING_DECOMPOSITION;
- validation method: PENDING_VALIDATION_PLAN;
- change-history reference: PENDING_CHANGE_CONTROL_RECORD;
- attribute assessment: INCOMPLETE_DRAFT.

This proposal does not populate or approve those fields. Origin remains UNKNOWN / NOT ESTABLISHED in the separate lineage work.

## 6. Status

SYS-172–SYS-175 acceptance/oracle design: DRAFT / PROPOSED ONLY / NOT EXECUTED.  
FND-008 execution: NOT EXECUTED.  
Batch007: OPEN / INCOMPLETE_DRAFT pending complete quality dispositions and full group reconciliation.  
PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.  
GATE-00: OPEN.  
Independent Audit: NOT STARTED.  
PH-01: NOT AUTHORIZED.  
PH-07/PH-09/GATE-06/GATE-07: NOT IMPLEMENTED / NOT VERIFIED / NOT ACCEPTED by this work.

No Contract, Register, Traceability, Roadmap, architecture model, Mandate or Owner Decision was changed. No implementation, tests, CI, independent audit, or acceptance is claimed.

**End of draft.**
