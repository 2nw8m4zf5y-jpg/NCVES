# NCVES FND-003 — B13 Owner-Directed Candidate Mapping Reconciliation

**Artifact ID:** NCVES-FND003-B13-MAPPING-REVIEW-001  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-31  
**Finding:** NCVES-ENG-RESEARCH-FND-003  
**Status:** B13 TITLE-LEVEL RECONCILIATION COMPLETE / OWNER REJECTION PRESERVED / AUDITOR REVIEW REQUIRED  
**Normative effect:** NONE  
**Scope:** SYS-148…SYS-150; all six candidate WI assignments in the live Requirements Register (18 pairs).

## 1. Purpose and authority

This package reviews the 18 current register candidate pairs while preserving the explicit Owner disposition already recorded for SYS-148…SYS-150.

The earlier FND-008 review and its Owner-directed successor are separate existing artifacts:
- Preliminary review Rev0.1.0: blob `66f95bcf41950ef78d920bca01a96347f0d64db8`.
- Owner-directed successor Rev0.2.0: blob `49c72db2c21e3357e6f602659c84f8beff34d256`.
- Owner-directed successor matrix Rev0.2.0: blob `153e5df6ff086fd3bb9ebfa0b4ec655a5d55aea6`.

The successor records Owner Disposition ODR-REQ-002 Option B: the existing six PH-11 WIs are rejected as a **complete** semantic mapping for the risk-register taxonomy/schema/lifecycle requirements. The existing WIs remain relevant to their actual security/access/evidence scopes. A dedicated PH-11 risk taxonomy/schema/lifecycle work-item proposal exists separately but has no final Roadmap WI ID. Gate-10 remains a candidate only.

This B13 review does not override or reinterpret the Owner decision. It does not create or assign a new WI ID.

## 2. Verified source baseline

- NCVES branch before B13: `d978573c37becd6056d2d6a4a4bc06cee8d4d791`.
- Documents branch before B13: `2c9df1ed5704d9a8e53162c10105e951c3a98c05`.
- System Contract Rev0.3.0: blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Requirements Register Rev0.1.0 DRAFT: blob `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Current Roadmap Rev1.2.0: blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.
- Historical Roadmap Rev1.0.0 pinned by original B13: blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`.
- Original B13 report: blob `0ea1f12f92574b941a9fd2c14eae57a5480e0ce1`.

The live register contains three rows SYS-148…SYS-150, each repeating six PH-11 candidate WIs and Gate-10. All six WI IDs resolve in Roadmap Rev1.2.0. The original B13 report covers SYS-148…SYS-159; this package scope is only SYS-148…SYS-150, matching the FND-003 scope.

## 3. Candidate WI title baseline

| Candidate WI | Roadmap Rev1.2.0 title |
|---|---|
| `RM-NCVES-PH-11-WI-001` | Threat model and data classification |
| `RM-NCVES-PH-11-WI-002` | Least-privilege access model |
| `RM-NCVES-PH-11-WI-003` | Separate research execution, review, audit, and owner decision capabilities |
| `RM-NCVES-PH-11-WI-004` | Protect evidence integrity and status history |
| `RM-NCVES-PH-11-WI-005` | Define secret handling, data retention, export, and deletion controls |
| `RM-NCVES-PH-11-WI-006` | Test unauthorized changes, role escalation, and evidence substitution |

## 4. Title-level screening

| Classification | Pair count |
|---|---:|
| DIRECT_TITLE_ALIGNMENT | 0 |
| PARTIAL_TITLE_ALIGNMENT | 13 |
| NO_DIRECT_TITLE_SIGNAL | 5 |
| **Total** | **18** |

No WI title explicitly identifies the risk-register taxonomy, material-risk record schema or lifecycle-wide risk-management process. Some titles describe adjacent threat, access, evidence and retention controls. This title-level observation is consistent with, but does not independently create, the Owner's rejection of the six-WI set as a complete mapping.

## 5. Owner disposition and mapping treatment

- The six existing PH-11 WIs remain exact historical candidate IDs in the register.
- Their use as a complete mapping for SYS-148…SYS-150 is **OWNER_REJECTED_AS_COMPLETE_MAPPING / NOT_PROMOTED**.
- The separate risk taxonomy/schema/lifecycle proposal has no final WI ID.
- Gate-10 remains candidate-only.
- No register row, Roadmap item, Gate, Contract or normative baseline is changed.
- No title-level classification may be used to circumvent the Owner's disposition.

## 6. Auditor handoff requirements

Independent Auditor should verify:
1. ODR-REQ-002 Option B provenance and exact scope.
2. That the six PH-11 WIs are not represented as a complete mapping.
3. That the separate proposal is not assigned a final WI ID without controlled Roadmap governance.
4. That Gate-10 remains candidate-only.
5. That cross-batch Roadmap Rev1.0.0/Rev1.2.0 baseline reconciliation remains open and is not conflated with the semantic Owner decision.

## 7. Acceptance boundary

- 3 requirements and all 18 candidate pairs screened.
- Owner rejection preserved; no final WI mapping assigned.
- No semantic acceptance, register mutation or normative change.
- FND-003 remains OPEN pending independent review and outstanding cross-batch/change-history evidence.

**End of B13 Owner-Directed Candidate Mapping Reconciliation Rev0.1.0 DRAFT.**
