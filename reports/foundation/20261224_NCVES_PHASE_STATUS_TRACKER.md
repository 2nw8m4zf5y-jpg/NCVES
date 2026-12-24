# NCVES Phase Status Tracker — Working Snapshot

**Document ID:** NCVES-STATUS-PHASE-001  
**Revision:** 0.1.0  
**Status:** WORKING SNAPSHOT / DRAFT  
**Snapshot date:** 2026-12-24  
**Product:** NCVES Universal Research Platform  
**Starting point:** PH-00 / NCVES-GATE-00  
**Normative effect:** NONE  
**Owner acceptance:** NOT RECORDED

## 1. Status rules

This tracker is a navigation aid, not a substitute for the canonical roadmap, work-item registry, evidence ledger or owner decisions.

- `IN_PROGRESS`: work is actively being developed or reconciled; exit criteria are not yet met.
- `DRAFT_ARTIFACTS_PRESENT`: design material exists, but phase acceptance is not established.
- `NOT_STARTED`: no phase execution has been authorized/recorded.
- `BLOCKED`: a named dependency or authority decision prevents progress.
- `ACCEPTED`: only after all phase exit criteria pass and the authorized owner decision is recorded.

Document existence, a green structural CI job, or a proposed mapping does not advance a phase to ACCEPTED.

## 2. Current phase

**PH-00 — Mission, user needs, and research charter: IN_PROGRESS.**

Current work includes the Product Charter, ConOps, Stakeholder Needs Register, Initial Threat Model, initial PH-00 acceptance coverage, and owner-decision preparation.

PH-00 is not complete because:
- the owner has not recorded approval of the Charter or its scope decisions;
- the stakeholder-needs-to-requirement crosswalk remains a candidate mapping;
- the requirement register now exposes all SYS-288 attribute fields, but owner, priority, risk, applicability, acceptance, validation and change-history values remain explicitly pending/unassessed;
- retention/deletion policy decisions and accessibility target decisions remain open;
- threat/risk review is preliminary and has not been independently reviewed;
- all acceptance test definitions remain NOT_EXECUTED.

## 3. Phase register

| Phase | Roadmap title | Current status | Exit evidence required |
|---|---|---|---|
| PH-00 | Mission, user needs, and research charter | IN_PROGRESS | Owner-approved charter; reviewed stakeholder needs and ConOps; scope, data/security entry rules, measurable outcomes and stopping rules; PH-00 acceptance evidence |
| PH-01 | Source baseline and provenance foundation | DRAFT_ARTIFACTS_PRESENT | Source artifact/revision model, authorized intake, exact pin/read-back, drift and data lifecycle controls |
| PH-02 | Universal domain model and taxonomy | DRAFT_ARTIFACTS_PRESENT | Domain-neutral model passes materially different synthetic subject families without subject-specific core fields |
| PH-03 | Identity, registries, and traceability | DRAFT_ARTIFACTS_PRESENT | Stable IDs, collision/retry/import tests, resolvable typed graph and end-to-end traceability |
| PH-04 | Roadmap and work decomposition model | DRAFT_ARTIFACTS_PRESENT | Finite work packages, dependency/cycle rules, capacity limits, stop conditions and revision history |
| PH-05 | Progress state machine and reporting logic | DRAFT_ARTIFACTS_PRESENT | Separate status dimensions, permitted transitions, denominator rules and projection reconciliation |
| PH-06 | Evidence and reproducibility foundation | DRAFT_ARTIFACTS_PRESENT | Evidence schemas, provenance/custody, freshness/invalidation and reproducible export/read-back |
| PH-07 | Research methods and extension architecture | DRAFT_ARTIFACTS_PRESENT | Versioned method packs, extension permissions/isolation and conformance tests |
| PH-08 | Scenario, evaluation, and Oracle model | DRAFT_ARTIFACTS_PRESENT | Claim criteria, suitable evaluation methods, Oracle authority/independence and common-mode controls |
| PH-09 | Research orchestration and execution core | NOT_STARTED | Authorized, bounded runtime implementation after foundation prerequisites |
| PH-10 | User interface, dashboard, and export | NOT_STARTED | User-facing workflows, status/evidence views and controlled export |
| PH-11 | Security, privacy, permissions, and audit boundaries | NOT_STARTED | Implemented and tested least privilege, data protection, audit separation and security controls |
| PH-12 | First vertical slice and foundation acceptance | NOT_STARTED | One representative end-to-end research session with independent review and owner acceptance |
| PH-13 | Domain pilots and legacy knowledge migration | NOT_STARTED | Multiple domain pilots and separately authorized historical crosswalk/migration |
| PH-14 | Production hardening and controlled expansion | NOT_STARTED | Durability, recovery, workload-based objectives, operational readiness and owner production decision |

**Important:** PH-01 through PH-08 have draft design artifacts in the current branch. Their status is not ACCEPTED and their exit criteria have not been demonstrated. Their presence does not mean work has skipped ahead of PH-00.

## 4. Gate register

The pinned Roadmap Rev1.2.0 defines eleven gates:

| Gate | Name | Status |
|---|---|---|
| NCVES-GATE-00 | Charter | OPEN / NOT ACCEPTED |
| NCVES-GATE-01 | Source foundation | OPEN / NOT ACCEPTED |
| NCVES-GATE-02 | Universal model | OPEN / NOT ACCEPTED |
| NCVES-GATE-03 | Identity and traceability | OPEN / NOT ACCEPTED |
| NCVES-GATE-04 | Roadmap and progress | OPEN / NOT ACCEPTED |
| NCVES-GATE-05 | Evidence | OPEN / NOT ACCEPTED |
| NCVES-GATE-06 | Extension model | OPEN / NOT ACCEPTED |
| NCVES-GATE-07 | Vertical slice | NOT STARTED |
| NCVES-GATE-08 | Independent review | NOT STARTED |
| NCVES-GATE-09 | Pilot universality | NOT STARTED |
| NCVES-GATE-10 | Production readiness | NOT STARTED |

A gate status can advance only with its defined proof package, exact revision identity, review disposition and required owner decision.

## 5. Current quantitative snapshot

- Contract source: Rev0.3.0, 310 declared requirements.
- Derived requirement register: 310 records, all PROPOSED / DRAFT_INPUT_ONLY.
- Traceability matrix: 310 rows, all candidate mappings remain PROPOSED_CANDIDATE.
- Foundation acceptance suite: 55 test definitions.
- PH-00 acceptance definitions: 21.
- Executed acceptance tests: 0/55.
- Independent review: PENDING.
- Owner approval: NOT RECORDED.
- Runtime engine: NOT IMPLEMENTED.
- Real-source connectors: NOT ENABLED.
- Production persistence/deployment: NOT IMPLEMENTED.

The 55 test definitions include design-level checks for later-phase constraints where the roadmap requires an early boundary to be established. Such checks do not claim that later-phase implementation is complete.

## 6. Phase transition discipline

A phase can be marked ACCEPTED only when:
1. its exact entry baseline is pinned;
2. all required work items have evidence-backed dispositions;
3. acceptance tests have actually executed with results;
4. defects and unresolved risks have explicit dispositions;
5. required independent review is complete;
6. required owner decision is recorded;
7. the next phase's entry conditions are met.

**Current decision:** remain in PH-00. Do not start PH-09 runtime implementation merely because draft artifacts exist.
