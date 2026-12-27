# NCGS-AUD-2026-005 — Engineer-owned handoff manifest reconciliation

**Disposition:** CORRECTED SUCCESSOR CREATED / 166 OF 166 SOURCE LOCATORS RECONCILED / INDEPENDENT AUDITOR RETEST PENDING  
**Original Researcher artifact:** `ncves отчеты/исследователь/handoff/NCGS-RESEARCH-065_FINAL_757_ID_HANDOFF_MANIFEST.csv`  
**Original blob SHA:** `9f4c7506442c499f381816745ca6d34669a11735`  
**Researcher branch:** `research/ncgs-full-registry-20261224`  
**Pinned source commit:** `a2979e680f33143388e6eadbd803174e398be950`  
**Pinned source tree:** `4335dfddbf10894f49fc30bbb4aefcf785a8a3e1`  
**Corrected engineer-owned artifact:** `contracts/NCGS/evidence/engineering/NCGS_RESEARCH_065_HANDOFF_MANIFEST_ENGINEERING_CORRECTED_20261227.csv`

## Independent reproduction

The complete recursive Git tree was fetched for the pinned Researcher commit. The tree response was not truncated and contained 468 entries. The manifest contains 166 data rows. Each manifest path was resolved against the pinned tree and its declared Git blob SHA compared byte-for-byte as an identifier.

| Result | Count |
|---|---:|
| Original manifest rows | 166 |
| Original SHA matches | 161 |
| Stale SHA references | 5 |
| Missing paths | 0 |
| Corrected successor SHA matches | 166 |
| Corrected successor missing paths | 0 |

## Exact corrections

| Path | Original manifest SHA | Verified tree SHA |
|---|---|---|
| `ncves отчеты/исследователь/INDEX.md` | `70842cd1576e4a0a4d007508e77ace6a17c225e0` | `7b0807f650a9d68aa1989ebcf5ca67a92261e029` |
| `ncves отчеты/исследователь/LATEST.md` | `5d50f47c8b4c6e3b7e7b9ad1a04bf06265fe6ee5` | `b74838fdceece83cfb462c0d787e79d6760c5c63` |
| `ncves отчеты/исследователь/RESEARCH_CHANGELOG.md` | `292adc7bbe534abd72c78949138fc568b4bf2c41` | `a9c20c9b72f2b4e3d7b410d9ca01c4d5ecfa6312` |
| `ncves отчеты/исследователь/RESEARCH_LATEST.md` | `7d7db0c675447f19ef9701d38f936923c86b52ab` | `7efff344d5f8f70b4085d36399894aa9d4c5438f` |
| `ncves отчеты/исследователь/RESEARCH_MASTER_REPORT.md` | `58f329aa403408c9cd05150803d5bcc5d76e5110` | `9fcea0e72473e55d040571eeb7f14f4ace7520cd` |

## Method and boundaries

1. Original manifest was read from the exact Researcher branch.
2. Source commit and its recursive Git tree were fetched by exact SHA.
3. All 166 manifest paths were resolved against that tree; all 166 were compared.
4. Only the five stale SHA values were replaced in the engineer-owned successor copy. The 161 already-correct entries and all paths/categories were preserved.
5. The corrected copy is a derived engineering reconciliation artifact. It does not replace, rewrite, or claim authorship over the original Researcher manifest.
6. No Researcher, Auditor, `main`, Rev0.3.2, or Frozen Master Test Register files were changed.

## Remaining verification

- The corrected successor must be read back and independently re-compared against all 166 entries.
- The artifact must be synchronized to NCVES and read back there.
- Independent Auditor must review the exact corrected artifact SHA and decide whether NCGS-AUD-2026-005 can be closed.
- This engineering reproduction does not close the Auditor finding.

**Test status:** NOT APPLICABLE to source-code tests; exact tree/manifest reconciliation executed in this session.  
**Acceptance:** NOT CLAIMED.  
