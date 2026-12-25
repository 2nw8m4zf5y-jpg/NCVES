# NCVES ID Universe — Occurrence Extraction Batch 002

**Artifact ID:** NCVES-ID-OCC-B002  
**Status:** DRAFT / ENGINEERING OBSERVATION / UNCLASSIFIED CANDIDATES  
**Source commit:** 85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb  
**Source ref:** engineering/ncves-audit031-remediation-20261225-v2  
**Source manifest:** NCVES_ID_UNIVERSE_SOURCE_TREE_MANIFEST_Rev0.1.0_DRAFT.csv (blob f9cd55f5a0ed0656fb035ad6511462d1bdfbcfc6)

## Scope
Eight pinned NCVES files were scanned by a deterministic identifier-token regular expression. The companion CSV preserves every matched occurrence, line number, source blob, and a bounded context excerpt.

| File | Lines | Matches | Unique tokens |
|---|---:|---:|---:|
| `ROADMAP.md` | 668 | 118 | 115 |
| `reports/foundation/20261224_NCVES_PH00_COVERAGE_GAP_REVIEW.md` | 180 | 64 | 39 |
| `reports/foundation/20261224_NCVES_PHASE_STATUS_TRACKER.md` | 251 | 100 | 41 |
| `reports/foundation/20261224_NCVES_THREE_FAMILY_FIXTURE_STRUCTURAL_CHECK.md` | 95 | 7 | 4 |
| `research/PH00/NCVES_NONPH00_CONTINUATION_SESSION_LOG_001.md` | 32 | 7 | 5 |
| `research/PH00/NCVES_NONPH00_CONTINUITY_HANDOFF_001.md` | 22 | 7 | 5 |
| `research/PH00/NCVES_NONPH00_ORIGIN_SYS288_ASSESSMENT_Rev0.1.0_DRAFT.md` | 102 | 29 | 16 |
| `research/PH00/NCVES_NONPH00_ORIGIN_SYS288_MATRIX_Rev0.1.0_DRAFT.csv` | 274 | 1064 | 290 |
| **Total** | **1624** | **1396** | **439** |

## Prefix distribution
- F: 13 unique candidate tokens
- FND: 6 unique candidate tokens
- NCVES: 389 unique candidate tokens
- ODR: 1 unique candidate tokens
- PH: 16 unique candidate tokens
- SN: 6 unique candidate tokens
- SYS: 8 unique candidate tokens

## Interpretation limits
- 1,396 matches and 439 unique tokens are lexical observations, not 439 confirmed canonical objects.
- The corpus includes roadmap definitions, status reports, assessment documents, and a 288-row origin matrix. Repeated mentions and source/alias pairs are expected.
- `NCVES-SYS-*` and bare `SYS-*` must not be merged automatically. The origin matrix contains legacy-style identifiers and references that require explicit mapping evidence.
- The extraction pattern is intentionally broad and may capture filenames, document IDs, issue references, examples, and malformed trailing punctuation. The ledger retains the raw source-line excerpt for adjudication.
- This is not a full scan of all 204 NCVES files, the 272 Documents files, or 1,011 EAX files.

## Status
Layer 1: IN PROGRESS.  
Batch B002: EXTRACTED / NOT CLASSIFIED / NOT AUDITED.  
Canonical-object count contributed by this batch: NOT DETERMINED.  
No production IDs allocated. No source registers or protected contracts modified.
