# NCVES Lifecycle and State Machine Specification

**Document ID:** NCVES-STD-LC-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Design rule

NCVES uses independent, versioned status dimensions rather than one universal status. A source being captured does not mean it was semantically researched; execution does not mean correctness; evaluation PASS does not mean independent acceptance; independent review does not mean owner acceptance.

## 2. Required dimensions

| Dimension | Example states | Authority / evidence guard |
|---|---|---|
| Source | NOT_ACQUIRED, ACQUIRED, PINNED, STALE, INVALID, UNKNOWN | Source registry / provenance evidence |
| Itemization | NOT_STARTED, IN_PROGRESS, COMPLETE, DISPUTED, BLOCKED | Source structure reconciliation |
| Research | NOT_STARTED, IN_PROGRESS, REVIEW_READY, REVIEWED, BLOCKED, UNKNOWN | Research records and review scope |
| Requirement clarification | NOT_STARTED, IN_PROGRESS, CLARIFIED, DISPUTED, BLOCKED | Requirement record and source trace |
| Scenario design | NOT_STARTED, IN_PROGRESS, READY, REVIEWED, BLOCKED | Scenario specification and expected conditions |
| SUT execution | NOT_SCHEDULED, QUEUED, RUNNING, EXECUTED, FAILED, CANCELLED, NOT_APPLICABLE | Exact run and raw execution evidence |
| Evaluation | NOT_EVALUATED, PASS, FAIL, INCONCLUSIVE, BLOCKED, NOT_APPLICABLE | Criterion, Oracle binding and result evidence |
| Evidence | MISSING, PRESENT_UNVERIFIED, VERIFIED_INTEGRITY, STALE, INVALIDATED, DISPUTED | Read-back and integrity verification |
| Independent review | NOT_REQUESTED, PENDING, REVIEWED, DISPUTED, INDEPENDENTLY_ACCEPTED, REJECTED | Authorized reviewer and independence record |
| Owner decision | NOT_REQUIRED, PENDING, ACCEPTED, REJECTED, DEFERRED | Explicit owner action against exact revision |

Cross-cutting metadata may include AT_RISK, overdue, superseded and priority; these do not replace the dimension states.

## 3. Transition event

Every transition is an append-only event containing:
- event ID and idempotency key;
- object ID and status dimension;
- previous and requested next state;
- actor ID, role and authorization context;
- UTC timestamp and monotonic ordering token;
- reason and applicable transition-rule version;
- source revision, work item, run and evidence references;
- correlation ID and causation ID.

## 4. Transition guards

- Unauthorized actor: reject, log, no partial mutation.
- Missing mandatory evidence: BLOCKED or INCONCLUSIVE.
- SUT execution: EXECUTED only with exact run identity and raw result.
- Evaluation PASS: requires an identified claim, criterion, valid Oracle/human route and matching execution context.
- VERIFIED_INTEGRITY: means the integrity/read-back check passed; it does not mean the claim is true.
- INDEPENDENTLY_ACCEPTED: requires authorized independent reviewer, recorded independence assessment and evidence.
- OWNER ACCEPTED: requires explicit owner action against exact revision.
- Stale or invalidated evidence: cannot support a current PASS without re-evaluation.
- Conflicting expected results: DISPUTED / INCONCLUSIVE; no arbitrary winner.
- Duplicate event: idempotent logical effect only when key and payload match.
- Same key with different payload: reject.
- Out-of-order or invalid transition: reject and preserve prior state.

## 5. State projections

A current-state projection is derived from the event ledger. The projection must identify:
- event watermark;
- state-machine version;
- projection/calculation version;
- snapshot time;
- included/excluded object IDs and rules.

A projection mismatch blocks report publication until reconciled. A single percentage must never be the sole progress representation.

## 6. Metric rules

Every aggregate states numerator, denominator, inclusion/exclusion rules, snapshot watermark and drill-down IDs. UNKNOWN, BLOCKED and DISPUTED remain visible. NOT_APPLICABLE requires an authorized reason and is separately counted. SUPERSEDED remains historical and links to a successor.

## 7. Minimum transition tests

Positive:
- NOT_STARTED → IN_PROGRESS with authorized actor.
- IN_PROGRESS → REVIEW_READY with required artifacts.
- NOT_SCHEDULED → QUEUED → RUNNING → EXECUTED with run evidence.
- NOT_EVALUATED → PASS with valid criterion and Oracle.
- PENDING → INDEPENDENTLY_ACCEPTED with valid reviewer record.
- PENDING → OWNER ACCEPTED with owner action.

Negative:
- source capture cannot promote semantic research;
- test execution cannot promote evaluation;
- Engineer cannot set independent acceptance;
- Auditor cannot set owner acceptance;
- file creation cannot set VERIFIED;
- missing Oracle cannot produce PASS;
- stale evidence cannot support PASS;
- unauthorized transition has no state mutation;
- duplicate event has one logical effect;
- same idempotency key/different payload is rejected;
- out-of-order event cannot overwrite a later state.

## 8. Requirement and roadmap trace

Primary requirements: NCVES-SYS-082–097 and lifecycle/authority requirements NCVES-SYS-019–025.  
Primary work items: PH-05-WI-001 through PH-05-WI-005.  
Related gates: NCVES-GATE-04 and NCVES-GATE-05.

**Status:** DRAFT / NOT EXECUTED / OWNER REVIEW REQUIRED.