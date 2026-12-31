# NCVES-AUDIT-032 — Owner Decision Request 003

**Request ID:** NCVES-AUDIT032-FND012-ODR-001
**Finding:** NCVES-ENG-RESEARCH-FND-012
**Scope:** B06 SYS-056/SYS-059 candidate mapping discrepancy
**Status:** OWNER DECISION REQUIRED / NOT SELECTED
**Normative effect:** NONE

## 1. Decision required

Decide whether `RM-NCVES-PH-03-WI-003` should remain an additional provisional candidate for SYS-056 and SYS-059, or whether the B06 report's additional mapping claim should be rejected.

## 2. Verified baseline

- B06 successor report Rev0.2.3 blob: `9ae9ce7e63fa0c52a167989ac752d725281d7794`.
- B06 review matrix SYS051-SYS062 blob: `6df83535650c5e56ce099da9e836e87188cdfa8d`.
- Requirements Register Rev0.1.0 blob: `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Roadmap Rev1.2.0 blob: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.

## 3. Exact discrepancy

For both SYS-056 and SYS-059:
- Requirements Register candidate IDs: `RM-NCVES-PH-02-WI-001` through `RM-NCVES-PH-02-WI-005`, plus `RM-NCVES-PH-03-WI-004`.
- B06 report and review matrix additionally cite `RM-NCVES-PH-03-WI-003`.
- Roadmap Rev1.2.0 defines WI-003 as “define split, merge, supersede, and duplicate handling.”

The additional work item is an exact, existing Roadmap ID and appears semantically relevant to the subject matter, but it is not present in the Requirements Register candidate_wi_ids fields. No mapping has been promoted.

## 4. Owner options

**Option A — Accept WI-003 as an additional provisional candidate** for SYS-056 and SYS-059. Preserve the Requirements Register as historical baseline and record the extra candidate separately; no mapping promotion until Auditor review.

**Option B — Reject the additional WI-003 candidate.** Require a successor B06 report/review matrix to remove WI-003 from the candidate mapping and retain only the Requirements Register candidate IDs.

**Option C — Defer.** Keep the discrepancy explicitly open and request an independent Auditor recommendation before deciding.

**Other:** Owner may provide a different explicit disposition.

## 5. Consequences and safeguards

- Engineering does not choose between report and register.
- No Requirements Register, Roadmap, Contract or candidate mapping changes until the Owner decision and required controlled approval are recorded.
- Roadmap ID existence does not itself establish semantic mapping approval.
- Auditor review remains separate from Owner authorization.
- PH-00/Gate-00/PH-01 decisions are unaffected.

## 6. Required Owner response

Record one option (A/B/C/Other), rationale, exact treatment of WI-003, decision date and approving Owner identity in the controlled decision record.

**No option is selected by this request.**

End of Owner Decision Request 003.
