# NCVES PH-00 Research Scope Reconciliation — Rev0.1.0 DRAFT

**Document ID:** NCVES-PH00-SCOPE-RECON-20261224  
**Date:** 2026-12-24  
**Status:** CORRECTIVE SCOPE RECONCILIATION / DRAFT  
**Normative effect:** NONE  
**Pinned register:** `NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`, blob `48ba9c818ce27ba001fef303e790782f726b39fe`  
**Contract:** Rev0.3.0, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`

## 1. Executive correction

The register contains **310 unique system requirements**, not 171. PH-00 scope is determined by the register's `candidate_phase_ids` field, not by sequential SYS-ID ranges.

Exact parsing of all 310 requirement rows identifies **38 requirements mapped to PH-00**:

- SYS-001 through SYS-034: 34 requirements.
- SYS-287 through SYS-289: 3 requirements.
- SYS-309: 1 requirement.

Therefore, the prior assumption that PH-00 research should continue sequentially through SYS-171 was incorrect.

## 2. Correct PH-00 requirement set

The authoritative PH-00 set from the pinned register is:

- SYS-001–SYS-034
- SYS-287–SYS-289
- SYS-309

All 38 are candidate mappings, not approved requirements. The register still marks them as PROPOSED_CANDIDATE / PROPOSED / DRAFT_INPUT_ONLY / INCOMPLETE_DRAFT, subject to the exact per-row attributes.

## 3. Batch disposition

| Batch | SYS range | Actual phase mapping from register | PH-00 disposition |
|---|---|---|---|
| 01 | SYS-001–SYS-007 | PH-00 plus PH-02/06/08/11 | In PH-00 scope |
| 02 | SYS-008–SYS-018 | PH-00 plus PH-02/06/08/11 | In PH-00 scope |
| 03 | SYS-019–SYS-025 | PH-00 plus PH-11 | In PH-00 scope |
| 04 | SYS-026–SYS-034 | PH-00 plus PH-01/09/12 | In PH-00 scope |
| 05 | SYS-035–SYS-048 | PH-01, PH-06, PH-11 | Cross-phase research; not PH-00 scope |
| 06 | SYS-049–SYS-062 | PH-02, PH-03 | Cross-phase research; not PH-00 scope |
| 07 | SYS-063–SYS-071 | PH-03 | Cross-phase research; not PH-00 scope |
| 08 | SYS-072–SYS-081 | PH-04, PH-05 | Cross-phase research; not PH-00 scope |
| 09 | SYS-082–SYS-097 | PH-05, PH-10 | Cross-phase research; not PH-00 scope |
| 10 | SYS-098–SYS-119 | PH-07, PH-08 | Cross-phase research; not PH-00 scope |
| 11 | SYS-120–SYS-139 | PH-06, PH-08, PH-12, PH-14 | Cross-phase research; not PH-00 scope |
| 12 | SYS-140–SYS-147 | PH-06 | Cross-phase research; not PH-00 scope |
| 13 | SYS-148–SYS-159 | PH-11 | Cross-phase research; not PH-00 scope |
| 14 | SYS-160–SYS-171 | PH-11 | Cross-phase research; not PH-00 scope |

Batches 05–14 are preserved as research artifacts. They may be valuable inputs for their mapped phases, but they must not be counted as PH-00 research completion. They remain in their current repository paths pending an owner-approved re-homing decision; no files were moved, renamed or deleted.

## 4. PH-00 evidence coverage reconciliation

### SYS-001–SYS-007

Batch 01 report and evidence matrix cover all seven PH-00 requirements.

### SYS-008–SYS-018

Batch 02 base matrix does not map SYS-017. Batch 02 Evidence Matrix Addendum 001 does map SYS-017 and preserves supplementary coverage for SYS-008–SYS-018. The addendum must be used together with the base matrix.

### SYS-019–SYS-025

Batch 03 report includes all seven findings, including SYS-023. The base evidence matrix E-01–E-07 maps SYS-019, SYS-020, SYS-021, SYS-022, SYS-024 and SYS-025, but omits SYS-023. This is a real traceability gap. Batch 03 Report Addendum 001 and Evidence Matrix Addendum 002 now add E-08–E-10 for SYS-023. The base report and base matrix remain unchanged.

### SYS-026–SYS-034

Batch 04 report and evidence matrix cover all nine PH-00 requirements. SYS-034 remains UNDERSPECIFIED in the preliminary research verdict because “where practical” lacks criteria.

### SYS-287–SYS-289 and SYS-309

Not yet researched in the PH-00 workstream. They are the remaining four PH-00 candidate requirements and must be researched next using their exact declarations and mapped work items.

## 5. Current PH-00 coverage status

- PH-00 candidate requirements in register: 38.
- Requirements researched in correct PH-00 scope: 34.
- Remaining PH-00 requirements: 4 (SYS-287, SYS-288, SYS-289, SYS-309).
- SYS-023 report finding exists; evidence matrix omission is corrected by Addendum 002.
- SYS-017 base-matrix omission is covered by Batch 02 Addendum 001.
- PH-00 completion: **NOT COMPLETE**.
- PH-00 acceptance: **NOT CLAIMED**.
- Independent audit: **NOT PERFORMED**, per owner instruction.
- Tests/implementation: **NOT PERFORMED**.

## 6. Preservation and correction rules

- No prior report or matrix is overwritten.
- Batch 01–04 remain the PH-00 in-scope research set for SYS-001–SYS-034.
- Batch 05–14 remain preserved but are classified as cross-phase research.
- No normative contract, register, roadmap, traceability companion or Owner Decisions are modified.
- No branch is merged and no main branch is changed.
- Re-homing Batch 05–14 to phase-specific folders requires a separate owner-approved operation.

## 7. Next authorized research sequence

1. Research SYS-287–SYS-289 as one coherent requirement-engineering/stakeholder-baseline group.
2. Research SYS-309 as a human-factors/accessibility validation group.
3. Reconcile all 38 PH-00 requirement records, source evidence and acceptance criteria.
4. Only then prepare a PH-00 consolidated report and readiness recommendation.
5. Independent audit remains deferred until the owner explicitly requests it.

## 8. Critical-thinking verdict

The previous sequential expansion from SYS-035 onward was a scope error. The research artifacts themselves remain available and useful, but they are not PH-00 completion evidence. The correct decision is to preserve them, correct the phase classification, fill the remaining PH-00 requirements and avoid claiming completion until all 38 candidate mappings have been addressed and their evidence matrices reconciled.
