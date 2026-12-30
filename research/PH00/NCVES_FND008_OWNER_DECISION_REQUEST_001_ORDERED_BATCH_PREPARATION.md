# NCVES FND-008 — Owner Decision Request 001: Ordered Batch Preparation

**Decision ID:** OWNER-DECISION-REQUEST-FND008-SEQUENCE-001
**Date:** 2026-12-30
**Status:** DRAFT / OWNER DECISION REQUIRED
**Normative effect:** NONE until the Owner records an authoritative decision through the approved governance process.

## 1. Exact decision question

May engineering prepare research drafts for a future FND-008 group while the immediately preceding ordered group remains OPEN / INCOMPLETE_DRAFT, provided that the future group is not accepted, executed, promoted or used to advance the sequence?

This request concerns preparation policy only. It does not approve Batch008 content, close Batch007, authorize FND-008 test execution, or start Batch009.

## 2. Evidence

1. Engineering Mandate Rev0.7.1 §45.2 defines 13 ordered FND-008 groups of at most 25 SYS IDs, covering SYS-001…SYS-310 without gaps or duplicates.
2. Engineering Mandate Rev0.7.1 §47.15.2 requires queue reconciliation after a package reaches terminal status. It does not expressly state whether future-group draft preparation may occur in parallel.
3. Batch007 SYS-151…SYS-175 remains OPEN / INCOMPLETE_DRAFT / NOT ACCEPTED.
4. Batch008 SYS-176…SYS-200 research report, dated 2026-12-26, explicitly states that Batch007 remains OPEN / INCOMPLETE_DRAFT and that Batch008 does not close it.
5. Batch008 remains DRAFT / PROPOSED ONLY / NOT EXECUTED. Its clarification addendum did not change that status.
6. Batch009 is NOT STARTED.

## 3. Decision alternatives

### Option A — Strict sequential preparation

No research or package preparation for a later FND-008 group may begin until the preceding group reaches a terminal status and the required queue reconciliation is complete.

**Consequences:** strongest sequence control and least ambiguity; Batch008 remains quarantined until Batch007 is terminal; later work is delayed while Owner/Auditor dependencies remain unresolved.

### Option B — Parallel draft preparation with quarantine

A future group may be researched in draft form while the preceding group is open, but the future group must remain DRAFT / INACTIVE / NOT ACCEPTED / NOT EXECUTED. It cannot be promoted, accepted, used to close or bypass the preceding group, or trigger work on a still-later group.

**Consequences:** allows independent research to progress while preserving the ordered acceptance sequence; requires explicit queue isolation and strict status labels.

### Option C — Parallel acceptance/progression

Later groups may be accepted or progressed before the preceding group is terminal.

**Consequences:** risks contradicting the ordered 13-group review sequence and is not recommended.

## 4. Engineering recommendation

**Recommend Option A** as the default until the Owner explicitly authorizes Option B. It is the conservative interpretation of “13 ordered groups” and avoids silently treating parallel preparation as authorized.

Existing Batch008 artifacts should remain preserved but quarantined. No deletion or retrospective status rewrite is recommended.

## 5. Required Owner response

Select one:
- A — Strict sequential preparation.
- B — Parallel draft preparation allowed, with mandatory quarantine until the preceding group is terminal.
- C — Parallel acceptance/progression allowed (not recommended).
- DEFER — keep current quarantine and provide a rationale/review date.

The Owner may add scope, exceptions, effective date and review trigger. The decision must be recorded through the approved Owner Decision process before the operating rule changes.

## 6. Current safe state pending decision

- Batch007: OPEN / INCOMPLETE_DRAFT; remains the active FND-008 group.
- Batch008: DRAFT / INACTIVE / NOT ACCEPTED / NOT EXECUTED; quarantined.
- Batch009: NOT STARTED.
- No SYS IDs, requirements, Owner Decision Register rows, Gate statuses or normative documents are changed by this request.

**End of Owner Decision Request 001.**
