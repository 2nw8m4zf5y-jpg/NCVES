# NCVES-AUDIT-032 — Owner Decision Request 002

**Request ID:** NCVES-AUDIT032-FND003-ODR-001
**Finding:** NCVES-ENG-RESEARCH-FND-003
**Scope:** B13 SYS-148…SYS-150 candidate work-item mapping
**Status:** OWNER DECISION REQUIRED / NOT SELECTED
**Normative effect:** NONE

## 1. Decision required

Decide the disposition of the six PH-11 candidate work items and Gate-10 proposed for B13 risk-management requirements SYS-148, SYS-149 and SYS-150.

## 2. Verified baseline

- Requirements Register Rev0.1.0 blob: `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Roadmap Rev1.2.0 blob: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.
- B13 review matrix SYS148-SYS150 blob: `86cf8ed95c62db388c648d11ee45cf93f22fa99f`.
- B13 source register blob: `3bb834d7df6d2b3fbbb2c7d5474a7f9ed61aa948`.
- Exact candidate IDs in the register and matrix:
  - `RM-NCVES-PH-11-WI-001`
  - `RM-NCVES-PH-11-WI-002`
  - `RM-NCVES-PH-11-WI-003`
  - `RM-NCVES-PH-11-WI-004`
  - `RM-NCVES-PH-11-WI-005`
  - `RM-NCVES-PH-11-WI-006`
  - Gate: `NCVES-GATE-10`

## 3. Engineering observation

Exact membership is verified. However, the current WI titles focus on security controls and related implementation topics. They do not explicitly establish a complete risk-register taxonomy, material-risk record schema, risk-owner/acceptance-authority separation, or lifecycle review triggers. The mapping remains `PROPOSED_CANDIDATE`; no mapping is promoted.

## 4. Owner options

**Option A — Retain all six as provisional candidates.** Keep the six WI IDs and Gate-10 in the review matrix as `PROPOSED_CANDIDATE`; require semantic decomposition before any promotion.

**Option B — Reject the current mapping set.** Require a dedicated PH-11 work item (through controlled Roadmap change) for risk-register taxonomy/schema and lifecycle risk review; keep the six existing WIs only where their actual scope applies.

**Option C — Select a subset.** Owner specifies the exact WI IDs to retain as provisional candidates and the requirements each candidate is intended to support. No promotion occurs until Auditor review.

**Option D — Defer.** Leave the current candidate set unchanged and request an independent Auditor recommendation before deciding.

**Other:** Owner may provide a different explicit disposition.

## 5. Consequences and safeguards

- Engineering does not select an option.
- No Requirements Register, Roadmap, Contract, Gate or normative status changes until the Owner decision is recorded and any required controlled approval is completed.
- Exact ID membership does not prove semantic sufficiency.
- Auditor review remains separate from Owner authorization.
- PH-00/Gate-00/PH-01 decisions are unaffected.

## 6. Required Owner response

Record one option (A/B/C/D/Other), any exact subset or new work-item instruction, rationale, decision date and approving Owner identity in the controlled decision record.

**No option is selected by this request.**

End of Owner Decision Request 002.
