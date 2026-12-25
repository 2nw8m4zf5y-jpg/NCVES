# NCVES ID Universe — Occurrence Extraction Batch 003

**Artifact ID:** NCVES-ID-OCC-B003  
**Status:** DRAFT / ENGINEERING OBSERVATION / UNCLASSIFIED CANDIDATES  
**Source commit:** 85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb  
**Source ref:** engineering/ncves-audit031-remediation-20261225-v2  
**Source manifest:** blob f9cd55f5a0ed0656fb035ad6511462d1bdfbcfc6

## Scope and metrics
Eight additional pinned NCVES research/verification documents were scanned. The companion CSV preserves every match with path, line, source blob and context.

| File | Lines | Matches | Unique tokens |
|---|---:|---:|---:|
| `research/PH00/NCVES_NONPH00_ORIGIN_SYS288_PASS001_SYNC_MANIFEST.md` | 22 | 5 | 5 |
| `research/PH00/NCVES_NONPH00_ORIGIN_SYS288_PASS001_SYNC_VERIFICATION_001.md` | 37 | 12 | 9 |
| `research/PH00/NCVES_NONPH00_RESEARCH_INDEX_ADDENDUM_018_Rev0.1.0_DRAFT.md` | 27 | 6 | 3 |
| `research/PH00/NCVES_NONPH00_RESEARCH_INDEX_ADDENDUM_019_Rev0.1.0_DRAFT.md` | 15 | 7 | 7 |
| `research/PH00/NCVES_PH00_AUDIT029_ENGINEERING_REMEDIATION_REPORT_Rev0.1.0_DRAFT.md` | 113 | 31 | 13 |
| `research/PH00/NCVES_PH00_AUDIT029_ENGINEERING_SYNC_VERIFICATION_001.md` | 29 | 12 | 8 |
| `research/PH00/NCVES_PH00_AUDITOR_MANDATE_BATCH15_BATCH16_Rev0.1.0_DRAFT.md` | 301 | 53 | 30 |
| `research/PH00/NCVES_PH00_AUDITOR_MANDATE_BATCH15_BATCH16_Rev0.1.1_DRAFT.md` | 301 | 53 | 30 |
| **Total** | **845** | **179** | **54** |

## Prefix distribution
- F: 4 unique candidate tokens
- NCVES: 21 unique candidate tokens
- PH: 8 unique candidate tokens
- SYS: 21 unique candidate tokens

## Observations requiring reconciliation
- Bare legacy tokens `SYS-287`, `SYS-288`, `SYS-289`, `SYS-309` co-occur with canonical-looking `NCVES-SYS-*` forms. No automatic alias mapping is authorized.
- `NCVES-AUDIT-028` and `NCVES-AUDIT-029` appear as audit/report references. They are candidate audit-record identifiers, not necessarily native product IDs.
- The two Auditor Mandate revisions are distinct source documents but substantially repeat the same identifiers; duplicate occurrences are not new objects.
- `F-001..004` appear as defect/finding-style IDs. Their exact namespace ownership and relationship to FND test IDs require semantic classification.
- These files contain cross-references, sync manifests, and repeated text. Candidate count is not canonical-object count.

## Status
Batch B003: EXTRACTED / NOT CLASSIFIED / NOT AUDITED.  
Canonical-object count contributed: NOT DETERMINED.  
Layer 1 remains IN PROGRESS. No production ID allocation or source-document mutation.
