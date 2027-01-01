# EDIT-009 — complete 40-branch candidate artifact scan and classification

Date: 2027-01-01
Scope: 2nw8m4zf5y-jpg/Bimob, all 40 branches returned by GitHub at the captured tip commits
Status: ENGINEERING DISCOVERY AND CLASSIFICATION COMPLETE / GLOBAL NCGS INDEX PARTIAL

## 1. Scan method

For each of the 40 captured branch tips, the recursive Git tree was fetched. Every tree was untruncated. The candidate-discovery set includes all Markdown, JSON, YAML, YML and TOML blobs under docs/ and all root-level files of those formats. The exact branch tip, path and blob SHA are preserved in four batch CSVs; no source branch was modified.

## 2. Aggregate result

- Branches scanned: 40/40.
- Recursive trees truncated: 0.
- Exact branch/path/blob occurrences: 889.
- Unique document paths: 61.
- Distinct path/blob variants: 66.
- Paths with content variants across branches: 2.
- All other 59 paths have one identical blob SHA across their observed branch occurrences.

The two divergent status artifacts are docs/BIMOB_CORE_STATUS.md (2 blob variants) and docs/engineering/assistant-completion-status.md (5 blob variants). These are mutable status snapshots, not normative contract texts. Their variants are retained separately; no branch copy was silently selected as canonical.

## 3. Classification

The 66 path/blob variants classify as:

- 18 potential normative/architecture/protocol candidates: 2 AI interop schema versions, 8 ADRs, 3 architecture documents, 1 UI grid spec, 1 workspace design contract, 1 workspace grid contract, 1 render protocol spec and 1 NAS project-format contract.
- 2 explicit engineering proposals: wall-length/room-boundary and wall-X-junction. Both explicitly state proposal-only/non-normative and require owner decision.
- 4 D1 recovery artifacts: one incomplete reconstruction and three recovered corrective-patch sources. They are recovery evidence, not an approved final D1 contract.
- 24 audit/source evidence artifacts: 21 ADR-006 audit source bundle files, one BIMOB core audit, one D1 red-team review and one PC-018.2/A03 test archive.
- 7 status snapshots: 2 BIMOB core status variants and 5 A–Z assistant completion ledger variants.
- 2 engineering prompts.
- 2 Stage F implementation-step records.
- 6 test-registry/source-discovery artifacts, explicitly draft/partial/not canonical.
- 1 G2 verification record.

## 4. Index disposition

No external contract was promoted into the NCGS normative Contract Index and no external contract ID was invented. The 18 candidate contracts/specifications still require exact source-owner identity, canonical revision, lifecycle/approval evidence and stable contract-ID binding. Explicit proposals and recovery artifacts remain excluded from normative indexing. Audit, status, prompt, test and verification artifacts remain evidence/support material.

This completes Engineering's 40-branch discovery and first-pass classification, but it does not establish a globally COMPLETE normative contract inventory. NCGS Contract Index remains PARTIAL until the remaining owner/approval/ID provenance is established and independently audited.

## 5. Exact evidence files

- NCGS_EDIT009_BRANCH_TIP_REGISTER_20270101.csv
- NCGS_EDIT009_BRANCH_GROUPS_20270101.csv
- NCGS_EDIT009_BRANCH_PATH_BLOB_MATRIX_BATCH01_20270101.csv
- NCGS_EDIT009_BRANCH_PATH_BLOB_MATRIX_BATCH02_20270101.csv
- NCGS_EDIT009_BRANCH_PATH_BLOB_MATRIX_BATCH03_20270101.csv
- NCGS_EDIT009_BRANCH_PATH_BLOB_MATRIX_BATCH04_20270101.csv
- NCGS_EDIT009_COMPLETE_PATH_BLOB_CLASSIFICATION_MATRIX_20270101.csv

The raw batch matrices preserve exact branch, branch-tip commit, path and blob SHA. This report is an Engineering inventory, not an independent Auditor verdict or acceptance of any external contract.


**Supersession note:** The earlier 41-row regex-filtered candidate matrix is a narrower discovery slice and is superseded by the broad four-batch path/blob matrices plus the 66-variant aggregate classification matrix. The broad scan includes every docs/ Markdown/JSON/YAML/YML/TOML blob and root-level documents of those formats; all 40 trees were untruncated.
