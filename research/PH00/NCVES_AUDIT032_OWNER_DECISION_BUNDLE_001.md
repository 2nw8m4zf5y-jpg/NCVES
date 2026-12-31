# NCVES-AUDIT-032 — Consolidated Owner Decision Bundle 001

**Bundle ID:** NCVES-AUDIT032-OWNER-BUNDLE-001  
**Date:** 2026-12-31  
**Status:** OWNER DECISION REQUIRED / NO OPTION SELECTED  
**Authority:** Owner retains final authority  
**Normative effect:** NONE

## 1. Purpose

This bundle consolidates Owner-dependent decisions identified during NCVES-AUDIT-032 remediation and its Batch007/carry-forward evidence review. It does not itself make decisions or change the Contract, Roadmap, Requirements Register, controlled ODR, Gate, PH status or any mapping.

Existing requests Gate-08 / FND-003 / FND-012 remain separate and are referenced below. New decisions 004–008 are described here.

## 2. Existing Owner requests

| Decision | Existing request | State |
|---|---|---|
| Gate-08 canonical name/semantics | `NCVES_AUDIT032_GATE08_OWNER_DECISION_REQUEST_001.md` | WAITING_OWNER |
| FND-003 B13 SYS-148…SYS-150 risk mapping | `NCVES_AUDIT032_FND003_OWNER_DECISION_REQUEST_001.md` | WAITING_OWNER |
| FND-012 B06 SYS-056/SYS-059 WI-003 mapping | `NCVES_AUDIT032_FND012_OWNER_DECISION_REQUEST_001.md` | WAITING_OWNER |

## 3. Decision 004 — SYS-180 architecture/technology decision-record work item

**Evidence baseline**
- Non-PH00 SYS-172…SYS-187 traceability matrix Rev0.1.1: `b638a1d0ff91ef910956308b7dca7a06c9b51f61`.
- Requirements Register Rev0.1.0: `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Roadmap Rev1.2.0: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.

**Observed issue**

SYS-180 prohibits freezing distributed architecture or a technology stack before data lifecycle, scale, security, offline, concurrency and budget requirements are evaluated. The traceability matrix identifies PH-09-WI-001 as the nearest locus, with PH-02-WI-001 and PH-07-WI-001 as supporting candidates. PH-09-WI-001 is titled “define core service boundaries and APIs”; no dedicated architecture/technology decision-record WI is identified. The matrix explicitly marks the nearest-locus mapping as a candidate only.

**Owner options**
- **A:** Authorize a dedicated PH-09 work item through a controlled Roadmap successor for architecture/technology decision records, evidence inputs, decision criteria, review and reconsideration triggers.
- **B:** Retain PH-09-WI-001 as the candidate locus but require a separately scoped decision-record deliverable and acceptance criteria within its controlled work package.
- **C:** Defer; retain the prohibition on architecture/technology freeze until the relevant evidence and work item exist.
- **Other:** Owner specifies another disposition.

No Roadmap change or mapping promotion occurs before the decision and required controlled approval.

## 4. Decision 005 — Batch007 cross-context model, SYS-172…SYS-175

**Evidence baseline**
- Cross-context reconciliation report: `b46b86cf8faa016c82b952841803d62499ba25cd`.
- Cross-context matrix: `0254894669c66ef91997afbe6ae41b03ca5f2c30`.
- Source register: `a50346df6dc4c858d66454e81a6e150fbe22f2a9`.
- Owner questions ORQ-011…ORQ-014 are all pending.

**Separate questions requiring Owner disposition**

| Question | Subject | Unresolved decision |
|---|---|---|
| ORQ-011 / SYS-172 | Architecture topology | Whether modular monolith is retained only as a conditional starting hypothesis; topology criteria, evidence threshold and reconsideration trigger are not approved. |
| ORQ-012 / SYS-173 | Module population/hierarchy | Contract §14.1 has 18 responsibilities; Roadmap §7 has 13 top-level modules. No approved 18-to-13 crosswalk or parent/child hierarchy exists. |
| ORQ-013 / SYS-174 | Generic module-edge contracts | Specialized extension/adapter contracts do not establish a generic directed module-edge inventory, compatibility/deprecation policy or hidden-state prohibition/test. |
| ORQ-014 / SYS-175 | Authoritative data ownership | No complete module/entity/field authority map, transaction boundaries, consistency, concurrency, idempotency or conflict-resolution policy is approved. |

**Owner options for each ORQ**
- Accept the current proposal only as a provisional research hypothesis and require explicit evidence/acceptance criteria before promotion.
- Reject the proposed relation and require a dedicated work item or corrected mapping.
- Defer pending additional research and independent Auditor recommendation.
- Other explicit disposition.

The four questions are independent. Selecting one does not decide the other three. All current cross-context mappings remain `PROPOSED_ONLY_NOT_OWNER_APPROVED`.

## 5. Decision 006 — Oracle authority and independence for SYS-151…SYS-171

**Evidence baseline**
- Acceptance/Oracle matrix Rev0.1.3: `b8f7c30561f317528d42035455e34d0a9ab1ae38`.
- Adversarial challenge matrix Rev0.1.0: `1e58f9874ceb87a45765efad68d2850b1e21511f`.
- Owner input dependency crosswalk: `6eac64b46499be8d1fa94db60917f629db4db4ec`.

**Observed issue**

The acceptance/Oracle matrix has 21 rows; all are `INCOMPLETE_DRAFT; CHALLENGE_INCORPORATED; PROPOSED_ONLY; NOT_EXECUTED`. The Owner input dependency crosswalk has 21 rows; all are `PENDING_OWNER_DECISION`, `CANDIDATE_ONLY_NOT_IMPORTED`, and `NOT_RECORDED`. No independent expected-result authority, external custodian, signing identity, trust root or independent execution environment is registered.

**Owner options**
- **A:** Appoint/designate the accountable Oracle authority, independent custodian/reviewer and trust-root/evidence-custody authority, with explicit conflict-of-interest constraints.
- **B:** Authorize a controlled selection process with Owner-approved qualification and independence criteria; no Oracle is instantiated until selection is accepted.
- **C:** Defer; keep all Oracle statuses `NOT_ESTABLISHED / NOT_VERIFIED` and block dependent acceptance.
- **Other:** Owner specifies a different route.

This decision does not itself create an Oracle instance or prove independence.

## 6. Decision 007 — ODR mapping for SYS-151…SYS-171

**Evidence baseline**
- Owner Decision Reconciliation Rev0.2.0: `ff69069ec67f8850df6bf90cbdee3ef09c22923e`.
- Owner Input Dependency Crosswalk: `6eac64b46499be8d1fa94db60917f629db4db4ec`.
- Controlled Owner Decision Register Rev0.1.0: `62b984a8d950c4e67fbe8ae4ff39af6be4614fda`.

**Observed issue**

The crosswalk contains 21 requirement rows. Each has candidate related ODR IDs and an explicit Owner input requirement, but `direct_owner_decision_reference=NO`, candidate status `PENDING_OWNER_DECISION`, promotion status `CANDIDATE_ONLY_NOT_IMPORTED`, and owner disposition `NOT_RECORDED`. The controlled ODR has 15 existing decisions; candidate relatedness is not a direct mapping.

**Owner options**
- **A:** Authorize a controlled successor ODR/crosswalk that records each proposed SYS-151…SYS-171 relation, relationship type, rationale, evidence needed and Owner disposition. No candidate becomes accepted automatically.
- **B:** Reject the candidate ODR relations and retain the existing 15 ODR decisions without importing SYS-151…SYS-171.
- **C:** Require new ODR decision rows for uncovered requirement areas before any mapping is accepted.
- **D:** Defer pending independent Auditor review.
- **Other:** Owner specifies another disposition.

No controlled ODR row or crosswalk is changed by this request.

## 7. Decision 008 — Documents mirror destination for Owner-controlled governance artifacts

**Live branch check**
- NCVES branch HEAD: `ffa871089258621244ab69f763b604ff86c4da57`.
- Documents branch HEAD: `a6916e5c27c81e0828e723ddae6de4393a4e0745`.
- NCVES Owner Decision Register Rev0.1.0 blob: `62b984a8d950c4e67fbe8ae4ff39af6be4614fda`; no exact blob or same-basename path found in the current Documents branch tree.
- NCVES Owner Decision Reconciliation Proposal Rev0.1.0 blob: `11be46938c57cd4709929c60e21784e03b6515b9`; no exact blob or same-basename path found in the current Documents branch tree.
- Owner Decision Reconciliation Rev0.2.0 blob `ff69069ec67f8850df6bf90cbdee3ef09c22923e` is present in Documents at the established alternate path `ncves отчеты/исследования/PH00/NCVES_PH00_OWNER_DECISION_RECONCILIATION_Rev0.2.0_DRAFT.csv`.

**Owner options**
- **A:** Authorize exact-blob mirrors of the missing Owner Decision Register and Proposal under an Owner-specified PH-00 Documents path.
- **B:** Specify a different exact destination path and naming convention for each artifact.
- **C:** Defer; preserve both source files only in NCVES and keep the mirror exception open.
- **Other:** Owner specifies another path/disposition.

Engineering will not copy, rename, rewrite or infer a destination path before explicit Owner approval.

## 8. Existing PH-00 Owner decisions

The controlled PH-00 Owner Decision Register contains 15 rows. The reconciliation file records all 15 as `PENDING_OWNER_DECISION` with `NOT_RECORDED` dispositions. This bundle does not replace those 15 decisions; they remain separate Owner inputs.

## 9. Decision integrity

- No option in this bundle is selected.
- No decision is inferred from silence, a prior recommendation or a candidate mapping.
- No normative source, Roadmap, Requirements Register, ODR, Gate, main branch or PH authorization is changed.
- Independent Auditor review remains separate from Owner authorization.
- PH-00 acceptance, Gate-00 closure and PH-01 authorization remain separate decisions.

**Owner response:** reference the Decision ID and selected option or provide an explicit alternative. Until then, each item remains `OWNER DECISION REQUIRED`.

End of Owner Decision Bundle 001.
