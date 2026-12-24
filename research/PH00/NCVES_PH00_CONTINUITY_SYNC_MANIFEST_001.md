# NCVES PH-00 Continuity Reconciliation — Synchronization Manifest

**Manifest ID:** NCVES-PH00-SYNC-MANIFEST-20261224-001  
**Status:** PRE-VERIFICATION MANIFEST  
**Date:** 2026-12-24  
**Normative effect:** NONE  
**NCVES branch:** `research/ncves-ph00-continuity-reconciliation-20261224`  
**Documents branch:** `research/ncves-ph00-continuity-reconciliation-20261224`

## 1. Branch heads observed before manifest publication

- NCVES: `abea084c77fa55c73bc919217e6ac848881953d1`
- Documents: `d64ef3b41cf5e3f97d5d888d3fb94179c5d79be7`

## 2. New artifacts requiring exact cross-repository read-back

| Artifact | NCVES path | Documents path | Expected blob SHA |
|---|---|---|---|
| Batch 01 report | `research/PH00/NCVES_PH00_RESEARCH_BATCH_01_SYS001_SYS007_Rev0.1.0_DRAFT.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_BATCH_01_SYS001_SYS007_Rev0.1.0_DRAFT.md` | `600ada4483f351c918130cbefe5c3586e1d7e558` |
| Batch 01 evidence matrix | `research/PH00/NCVES_PH00_RESEARCH_BATCH_01_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv` | `ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_BATCH_01_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv` | `8683dc030772b37a9c495447badfc5c04610241a` |
| Coverage matrix Rev0.2.1 | `research/PH00/NCVES_PH00_COVERAGE_MATRIX_Rev0.2.1_DRAFT.csv` | `ncves отчеты/исследования/PH00/NCVES_PH00_COVERAGE_MATRIX_Rev0.2.1_DRAFT.csv` | `4364c6be43e1c68faf655470a9181dbe98297451` |
| Matrix correction note | `research/PH00/NCVES_PH00_COVERAGE_MATRIX_CORRECTION_001.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_COVERAGE_MATRIX_CORRECTION_001.md` | `6d5c3333916577ddcab48effc74e0ea74a4b76d4` |
| Scope addendum 001 | `research/PH00/NCVES_PH00_SCOPE_RECONCILIATION_ADDENDUM_001_Rev0.1.0_DRAFT.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_SCOPE_RECONCILIATION_ADDENDUM_001_Rev0.1.0_DRAFT.md` | `1b56b3547dea1bdb6045aeb6a4880dbdaf9f10e1` |
| Continuity recovery record | `research/PH00/NCVES_PH00_CONTINUITY_RECOVERY_20261224.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_CONTINUITY_RECOVERY_20261224.md` | `440500edcb9a91d53d214272f35f05942ddba18a` |
| Continuity recovery addendum 001 | `research/PH00/NCVES_PH00_CONTINUITY_RECOVERY_ADDENDUM_001.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_CONTINUITY_RECOVERY_ADDENDUM_001.md` | `b845931d5017f2c4fafa4d62d4e96b8e95e56a2e` |

## 3. Historical PH-00 artifact identities and disposition

| Batch | Research set | Report blob | Matrix blob | Sync disposition |
|---|---|---|---|---|
| 01 | SYS-001–007 | `600ada4483f351c918130cbefe5c3586e1d7e558` | `8683dc030772b37a9c495447badfc5c04610241a` | Exact copy now added to Documents; verify this manifest |
| 02 base | SYS-008–018 | `bdf9a6a200de9741df29c7b25e1d6893c9c8dccb` | `244b7de1d116a8ba222995dcfdc8d54e51c0e830` | Exact pair verified in Documents group02 branch |
| 02 expanded variant | SYS-008–018 | `063dcc7cfe3a6c771583388f5e40207aca37677d` | `7b0a84aa2b31bbd43188d5924237954bd7824561` | Documents supplementary variant; distinct and preserved |
| 03 | SYS-019–025 | `0f704a9fb6a06e1c2b81ce0cf85da90a6b9219d9` | `12ee0a786267b3dbd80363ade190a195b18e853e` | Exact pair verified |
| 04 | SYS-026–034 | `4c4e1834bb961096d459472dcf6ccb2e715e2283` | `404f56ed7ac093648bfb1c68d6e79f4aaa36e5d7` | Exact pair verified |
| 15 | SYS-287–289 | `764026c6ab223e261078baeeb2883af617a056e3` | `9e9dd0872f444a93b2138cd363a7734776b4c52e` | Exact pair verified |
| 16 | SYS-309 | `6aff7d4c48818bb634c28db29de7d474eebbef69` | `5ccb2b42f7de300066cb46d1609170e5bb43b88a` | Exact pair verified |

Supplemental matrices:
- Batch 02 SYS-017 addendum: `12348711e6f7c8014e5f50e1528638726fe72e35`.
- Batch 03 SYS-023 addendum: `b43447623de2d55a4ab395e6ab2ae35f6f405dfb`.

## 4. Corrected coverage matrix

- Rev0.2.0 blob `cef288d98db69e9dfda596c60863c003aa86424f` is malformed CSV and must not be used.
- Rev0.2.1 blob `4364c6be43e1c68faf655470a9181dbe98297451` is the corrected successor.
- Expected: 38 data rows, 11 columns, 38 unique IDs, all 38 PH-00 candidates marked RESEARCHED.
- Research status is not acceptance status.

## 5. Scope and authority boundary

- PH-00 candidate set: SYS-001–SYS-034, SYS-287–SYS-289, SYS-309.
- Batches 05–14 remain cross-phase artifacts and are excluded from PH-00 coverage.
- PH-00 remains IN_PROGRESS / NOT ACCEPTED.
- NCVES-GATE-00 remains OPEN / NOT ACCEPTED.
- No contract, roadmap, requirement register, traceability companion, Owner Decision register or audit report was changed.
- No implementation, acceptance-test execution, audit closure, merge or release is claimed.

This manifest is a pre-verification plan. Final status is determined only by the subsequent exact read-back verification record.
