# NCVES PH-00 Cross-Repository Mirror Inventory — Bounded Working-Branch Reconciliation

**Artifact ID:** NCVES-PH00-SYNC-INVENTORY-001  
**Revision:** Rev0.1.0 DRAFT / ENGINEERING EVIDENCE / NOT ACCEPTED  
**Date:** 2026-12-27  
**Normative effect:** NONE  
**Scope:** Current working branches only; PH-00 research, non-PH-00 research artifacts referenced by PH-00, and PH-00 governance proposals. This is a repository mirror inventory, not an audit of all branches or historical commits.

## 1. Objective

Verify whether the PH-00-related files in the NCVES working branch have exact Git-blob counterparts in the Documents working branch, identify alternate-path mirrors, and preserve unresolved content divergence without overwriting either side.

## 2. Pinned baseline and method

- NCVES: `2nw8m4zf5y-jpg/NCVES`
- Documents: `2nw8m4zf5y-jpg/Documents`
- Branch in both repositories: `engineering/ncves-ph00-layer00-rev050-20261226`
- NCVES HEAD: `aeb49a38be465cbc7b1d5485d903339c34f1f941`
- Documents HEAD: `b53608c0938260bea5452028c7be7813590d5c9f`
- Method: fetched each branch ref, fetched its exact commit and recursive Git tree, selected NCVES blobs under `research/PH00/`, `research/non-PH00/` and `specifications/governance/`, then compared Git blob SHA against the complete Documents branch tree. Basename/path matches were inspected where the expected transformed path did not match.
- Source set: 261 blob entries. Documents tree: 262 files under `ncves отчеты/исследования/` at the pinned branch.
- The recursive trees were not truncated.

Git blob SHA equality is treated as exact Git-object identity. It is not described as SHA-256 content hashing. Two divergent files were fetched in full and compared by content length, CSV schema/row structure and Markdown section structure.

## 3. Inventory result

| Disposition | Count | Meaning |
|---|---:|---|
| Exact blob present at expected transformed path | 246 | Same Git blob SHA at the expected Documents path. |
| Exact blob present at an alternate Documents path | 9 | Same Git blob SHA exists, but the file is stored under a different established Documents folder/name. |
| Exact blob not found in Documents | 4 | No matching Git blob SHA was found anywhere in the Documents branch tree. |
| Same-basename divergent content | 2 | Documents contains a file with the same basename, but a different Git blob SHA and materially different content. |
| **Total NCVES source-set entries** | **261** | 255 exact Git-blob counterparts; 6 unresolved mirror exceptions. |

### 3.1 Exact blob found at an alternate path — 9

| NCVES source path | Documents exact-blob path | Common Git blob SHA |
|---|---|---|
| `research/PH00/NCVES_NONPH00_RESEARCH_INDEX_ADDENDUM_018_Rev0.1.0_DRAFT.md` | `ncves отчеты/исследования/non-PH00/NCVES_NONPH00_RESEARCH_INDEX_ADDENDUM_018_Rev0.1.0_DRAFT.md` | `95fde4903eb78e2170b58151ff8ad12e18b0cddd` |
| `research/PH00/NCVES_PH00_AUDIT029_ENGINEERING_REMEDIATION_REPORT_Rev0.1.0_DRAFT.md` | `ncves отчеты/инженер-для-аудитора/reports/20261224T232500Z-037_NCVES_AUDIT029_ENGINEERING_REMEDIATION.md` | `01992193a59fce8a8188bc15d869f38cb3f673e8` |
| `research/PH00/NCVES_PH00_AUDIT029_ENGINEERING_SYNC_VERIFICATION_001.md` | `ncves отчеты/инженер-для-аудитора/reports/20261224T232700Z-037-ADDENDUM-001_AUDIT029_SYNC_VERIFICATION.md` | `4ed17da49399315e1051044dd8f2c47e244260c1` |
| `research/PH00/NCVES_PH00_AUDITOR_MANDATE_BATCH15_BATCH16_Rev0.1.0_DRAFT.md` | `ncves отчеты/инженер-для-аудитора/NCVES_PH00_AUDITOR_MANDATE_BATCH15_BATCH16_Rev0.1.0_DRAFT.md` | `b03d7406d91c930eccaf26ab42ef101d062820b0` |
| `research/PH00/NCVES_PH00_AUDITOR_MANDATE_BATCH15_BATCH16_Rev0.1.1_DRAFT.md` | `ncves отчеты/инженер-для-аудитора/NCVES_PH00_AUDITOR_MANDATE_BATCH15_BATCH16_Rev0.1.1_DRAFT.md` | `b341a5b34300f01f370fe62b78de912eaf5097c3` |
| `research/PH00/NCVES_PH00_AUDITOR_MANDATE_SYNC_VERIFICATION_001.md` | `ncves отчеты/инженер-для-аудитора/NCVES_PH00_AUDITOR_MANDATE_SYNC_VERIFICATION_001.md` | `095b35e657cba28f45415e52c6457cd0a004a8ca` |
| `research/PH00/NCVES_PH00_SYS288_BATCH001_PROVENANCE_QUALITY_ADDENDUM_002.md` | `ncves отчеты/исследования/NCVES_PH00_SYS288_BATCH001_PROVENANCE_QUALITY_ADDENDUM_002.md` | `b815fd2cbb95bdd0321310a33f463ef74ccd4453` |
| `research/PH00/NCVES_PH00_SYS288_BATCH001_TWO_LEVEL_PROVENANCE_QUALITY_MATRIX_Rev0.1.0_DRAFT.csv` | `ncves отчеты/исследования/NCVES_PH00_SYS288_BATCH001_TWO_LEVEL_PROVENANCE_QUALITY_MATRIX_Rev0.1.0_DRAFT.csv` | `7e98628d661dd5e8f6e1834b13dce7b12f583472` |
| `specifications/governance/NCVES_PH00_OWNER_DECISION_RECONCILIATION_Rev0.2.0_DRAFT.csv` | `ncves отчеты/исследования/PH00/NCVES_PH00_OWNER_DECISION_RECONCILIATION_Rev0.2.0_DRAFT.csv` | `ff69069ec67f8850df6bf90cbdee3ef09c22923e` |

These are exact content-identity matches by Git blob SHA. The path differences are recorded, not silently renamed.

### 3.2 Four exact blobs not found in Documents

| NCVES source path | Git blob SHA | Disposition |
|---|---|---|
| `research/PH00/NCVES_PH00_RESEARCH_BATCH_02_SYNC_MANIFEST_Rev0.1.0_DRAFT.md` | `4f74dd9e3ecdef99fde96d80531e4c63c8fee21f` | No exact blob counterpart located. |
| `research/PH00/NCVES_PH00_RESEARCH_SESSION_LOG_Rev0.1.0_DRAFT.md` | `8e6919093a2a7e205cd3c52dfb85a6ce79531041` | No exact blob counterpart located. |
| `specifications/governance/NCVES_PH00_OWNER_DECISION_RECONCILIATION_PROPOSAL_Rev0.1.0_DRAFT.md` | `11be46938c57cd4709929c60e21784e03b6515b9` | No exact blob counterpart located; destination path for governance material is not established. |
| `specifications/governance/NCVES_PH00_OWNER_DECISION_REGISTER_Rev0.1.0_DRAFT.csv` | `62b984a8d950c4e67fbe8ae4ff39af6be4614fda` | No exact blob counterpart located; destination path for the Owner-controlled draft register is not established. |

No files were copied or rewritten as part of this inventory. The two governance artifacts are not assigned an invented mirror path. Their content and Owner-controlled values remain untouched.

## 4. Two same-basename content divergences

### 4.1 Batch 02 evidence matrix

- NCVES path: `research/PH00/NCVES_PH00_RESEARCH_BATCH_02_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv`
- NCVES blob: `244b7de1d116a8ba222995dcfdc8d54e51c0e830`; content length 4,430 characters; 12 data rows and 11 columns.
- Documents path: `ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_BATCH_02_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv`
- Documents blob: `7b0a84aa2b31bbd43188d5924237954bd7824561`; content length 7,762 characters; 16 data rows and 10 columns.
- The two copies use different column schemas and row populations. Same filename/revision label does not establish which one is authoritative.

### 4.2 Batch 02 SYS-008–SYS-018 research report

- NCVES path: `research/PH00/NCVES_PH00_RESEARCH_BATCH_02_SYS008_SYS018_Rev0.1.0_DRAFT.md`
- NCVES blob: `bdf9a6a200de9741df29c7b25e1d6893c9c8dccb`; 35,486 characters / 399 lines.
- Documents path: `ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_BATCH_02_SYS008_SYS018_Rev0.1.0_DRAFT.md`
- Documents blob: `063dcc7cfe3a6c771583388f5e40207aca37677d`; 45,637 characters / 503 lines.
- The section structure differs. The Documents version includes an architecture-input baseline and a substantially expanded cross-requirement analysis, while the NCVES copy has a separate source-inventory section and a different research-method structure.
- Both files carry the same Rev0.1.0 label. No commit-lineage or Owner direction was established here that would justify overwriting one with the other.

**Disposition for both divergences:** PRESERVE BOTH / SOURCE AUTHORITY UNRESOLVED. Do not overwrite either copy or merge them automatically. A controlled successor or Owner direction is required to establish canonical content.

## 5. Interpretation and limits

- This comparison is limited to the two pinned working branches and the 261 selected NCVES source-set entries. It is not an exhaustive scan of all branches, tags, forks, deleted files or external archives.
- An exact Git blob match proves identical Git-object content at the compared tree entries; it does not prove that the content is normatively approved or that the path is the canonical mirror location.
- A missing exact blob does not prove that no semantically similar document exists elsewhere.
- The four missing exact blobs and two divergent copies are historical mirror exceptions, not evidence that the current Session 038 deliverables failed to synchronize.
- The seven current Batch007 research deliverables from Session 038 were independently fetched from both repositories and all seven had identical content and Git blob SHA.
- The non-PH-00 SYS-172–187 matrix/report and its Batch007 cross-context references are mirrored with exact blob identity in both working branches.

## 6. Verdict and required next action

**VERDICT: CURRENT BATCH007 DELIVERABLE MIRRORING VERIFIED; HISTORICAL PH-00 MIRROR INVENTORY HAS FOUR ABSENT BLOBS AND TWO CONTENT DIVERGENCES.**

The current package's seven deliverables are fully synchronized. Historical exceptions remain preserved and explicitly listed. Do not claim that the entire 261-file source set is fully mirrored. Resolve the four absent governance/research mirrors and two content divergences only after the correct destination path and source authority are established.

**End of Rev0.1.0 DRAFT.**
