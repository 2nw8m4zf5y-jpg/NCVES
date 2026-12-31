# NCVES FND-003 — Register Creation History Addendum 001

**Artifact ID:** NCVES-FND003-REGISTER-HISTORY-ADD-001  
**Date:** 2026-12-31T15:34:28.152Z  
**Parent report:** NCVES-FND003-CROSS-BATCH-BASELINE-RECON-001 Rev0.1.0 DRAFT  
**Finding:** NCVES-ENG-RESEARCH-FND-003 (existing stable ID)  
**Status:** TEMPORAL PROVENANCE CLARIFICATION / SEMANTIC REVIEW OPEN  
**Normative effect:** NONE

## 1. Purpose

This addendum records a read-only Git-history check performed after the cross-batch baseline reconciliation. It refines the temporal interpretation of the 27 candidate WI references that resolve in Roadmap Rev1.2.0 but not in historical Roadmap Rev1.0.0. It does not modify the parent report or matrix; both remain immutable.

## 2. Exact commit chronology

| Artifact event | Repository | Commit SHA | UTC timestamp | Observed |
|---|---|---|---|---|
| Roadmap Rev1.2.0 draft creation | Documents | `138af4f4be935bcfd1213a6d3bcad355ecba8f63` | 2026-12-24 07:05:27Z | Commit history |
| Roadmap Rev1.2.0 revision-lineage completion | Documents | `4ad2fb9d7e1e7cc57a27bf7851fbb30c4ebdc80d` | 2026-12-24 07:05:44Z | Commit history |
| Requirements Register Rev0.1.0 initial materialization | NCVES | `dcb400789edb9258acc6fa5283b440917b90dea7` | 2026-12-24 08:31:12Z | Commit history |
| Requirements Register attribute enrichment | NCVES | `aa8e93262a4a13a98e741940c8293eb833c2c334` | 2026-12-24 08:48:22Z | Commit history |

The initial Requirements Register blob was `318a5ed9058a54ee1d9236acec3f85a0ebfb0192`. The current Requirements Register blob is `48ba9c818ce27ba001fef303e790782f726b39fe`.

## 3. Candidate mapping field comparison

The exact `candidate_wi_ids` field was compared between the initial materialization commit and the current register for all 104 FND-003 affected requirement IDs.

- Affected rows compared: 104.
- Candidate WI field changes after initial materialization: 0.
- Current mapping status: PROPOSED_CANDIDATE for 104/104.
- Current `change_history_ref`: PENDING_CHANGE_CONTROL_RECORD for 104/104.

The 27 post-Rev1.0 references (10 rows SYS-072…SYS-081 to PH-04-WI-006 and 17 rows SYS-120…SYS-136 to PH-08-WI-007) were already present in the initial Requirements Register materialization commit at 08:31:12Z. They were not introduced by the later attribute-enrichment commit.

## 4. Corrected interpretation

**FACT:** Roadmap Rev1.2.0 existed before the Requirements Register was initially materialized. The 27 references absent from Roadmap Rev1.0.0 are present in the initial candidate mapping fields of the register.

**FACT:** The original B05–B13 research reports independently record Roadmap Rev1.0.0 as their historical input.

**INFERENCE:** The discrepancy is therefore a cross-artifact baseline lineage issue: the original research reports preserve a Rev1.0.0 research baseline, while the later Requirements Register candidate mapping was materialized after Rev1.2.0 existed. This is not evidence that the 27 mappings were added to the register in a later correction commit.

**UNKNOWN:** The per-row rationale, authoring intent, review event and change-control decision for the candidate mappings are not recorded in the register. The `change_history_ref` field remains pending for all 104 affected rows. The Git commit establishes when the initial register artifact was committed; it does not establish semantic approval or who independently validated each mapping.

## 5. Acceptance boundary and next action

- The 27 mappings resolve in current Roadmap Rev1.2.0.
- The mappings remain candidates, not accepted assignments.
- The 104 affected requirements remain PROPOSED_CANDIDATE.
- The six PH-11 WIs remain rejected as a complete mapping for SYS-148…SYS-150 under ODR-REQ-002 Option B.
- No final WI ID, mapping promotion, Roadmap/Contract/Register edit, Gate change, phase transition or finding closure is made.
- Next: bounded semantic review of the 27 references to PH-04-WI-006 and PH-08-WI-007, followed by the remaining FND-003 scope.

**End of Register Creation History Addendum 001.**
