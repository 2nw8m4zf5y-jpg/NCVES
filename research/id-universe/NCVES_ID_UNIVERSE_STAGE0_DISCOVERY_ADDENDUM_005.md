# NCVES ID Universe — Stage 0 Discovery Addendum 005

**Document ID:** NCVES-ID-STAGE0-ADD-005  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING OBSERVATIONS / CORRECTION RECORD / NO NORMATIVE EFFECT  
**Prepared:** 2026-12-25  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Parent plan:** NCVES-PLAN-ID-001 Rev0.1.0  
**Purpose:** Record the first bounded content scan of core NCVES registers and correct the acceptance-test prefix classification without rewriting historical artifacts.

## 1. Scan scope and reproducibility

A deterministic token-pattern scan was executed against eight pinned NCVES source files:
1. `specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv` — blob `48ba9c818ce27ba001fef303e790782f726b39fe`.
2. `specifications/traceability/NCVES_ROADMAP_REFERENCE_CATALOG_Rev1.2.0_DRAFT.csv` — blob `fca850ea86d2925b52462286c36350ec3cd8db66`.
3. `specifications/verification/NCVES_FOUNDATION_ACCEPTANCE_TESTS_Rev0.1.0_DRAFT.csv` — blob `ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075`.
4. `specifications/governance/NCVES_PH00_OWNER_DECISION_REGISTER_Rev0.1.0_DRAFT.csv` — blob `62b984a8d950c4e67fbe8ae4ff39af6be4614fda`.
5. `specifications/requirements/NCVES_STAKEHOLDER_NEEDS_Rev0.1.0_DRAFT.md` — blob `18757f851eeac672415671c5b7dcf812e1007eca`.
6. `specifications/architecture/NCVES_IDENTITY_AND_TRACEABILITY_STANDARD_Rev0.1.0_DRAFT.md` — blob `5ca3a95ba7580137b4f82b253d20e55d916691f0`.
7. `specifications/architecture/NCVES_SOURCE_AND_EVIDENCE_PROVENANCE_Rev0.1.0_DRAFT.md` — blob `8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da`.
8. `specifications/architecture/NCVES_WORK_PACKAGE_AND_ROADMAP_MODEL_Rev0.1.0_DRAFT.md` — blob `761c9d3389165778124f9a4cd3436fdc8b1f636a`.

Source ref: `engineering/ncves-audit031-remediation-20261225-v2`.  
Source commit: `85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb`.

The scan produced 4,296 regex matches and 508 distinct candidate tokens across these eight files. These are lexical scan metrics, not counts of logical objects. References, examples, prefixes, embedded cross-links and repeated mentions remain mixed; no global object count is inferred.

## 2. Confirmed correction: 55 acceptance-test rows are not 55 FND IDs

The acceptance-test register contains exactly 55 data rows. Its ID column has nine distinct prefixes:

| Prefix | Rows | Subfamily |
|---|---:|---|
| FND | 21 | Foundation |
| SRC | 6 | Source provenance |
| DM | 5 | Domain model |
| ID | 4 | Identity |
| WP | 4 | Work package |
| ST | 3 | Status |
| EVD | 4 | Evidence |
| EXT | 2 | Extension |
| ORC | 6 | Oracle/evaluation |
| **Total** | **55** | **Nine test subfamilies** |

Therefore the previous catalogue entry that represented all 55 records as `FND-*` was incorrect. The actual FND test-ID population observed in this register is 21, not 55. The other 34 records retain their native prefixes. No renumbering or migration is proposed.

The 55-row exact ID list and its phase/work-item links are preserved in the companion `NCVES_ID_UNIVERSE_TEST_REGISTER_ID_CATALOGUE_Rev0.1.0_DRAFT.csv`. The prefix totals and source pin are preserved in `NCVES_ID_UNIVERSE_TEST_REGISTER_PREFIX_RECONCILIATION_Rev0.1.0_DRAFT.csv`.

## 3. Impact on the known registered-record subtotal

The earlier subtotal of 512 remains arithmetically unchanged because it counts 55 test-register rows as one test-definition population, not 55 FND-prefixed identifiers:
- 310 system requirements;
- 15 roadmap phases;
- 94 roadmap work items;
- 11 roadmap gates;
- 55 acceptance-test definitions across nine prefixes;
- 15 owner-decision register rows;
- 12 stakeholder needs.

The corrected statement is: **512 provisional native register records across seven register populations; the acceptance-test population has nine native ID prefixes.** It is not a complete NCVES ID-universe count and remains subject to source/semantic review.

## 4. New finding

**IDU-011 / HIGH / OPEN — Acceptance-test prefix misclassification.**  
The Rev0.1.0 candidate family catalogue and baseline inventory describe the 55-row acceptance-test register as `FND-*`. Direct parsing of the pinned register disproves that description. The error could create false namespace coverage, distort collision analysis and misstate the FND family population. Corrected draft catalogue and inventory revisions are supplied; prior revisions remain preserved as historical records.

## 5. Additional candidate tokens observed

The bounded scan also surfaced `ORC-001…006`, `SRC-001…006`, `EVD-001…004`, and `EXT-001…002` in the test register, alongside `DM-*`, `ID-*`, `WP-*` and `ST-*`. These are test-definition IDs in this register. Their presence does not prove that the corresponding runtime entity registries are populated or that these prefixes are approved for production allocation.

The identity standard and Oracle instantiation plan remain draft design documents. Their modeled entity classes and proposed prefixes must be kept separate from observed test-definition records.

## 6. Status and next actions

Stage 0: IN PROGRESS.  
Layer 1: IN PROGRESS.  
Core eight-file lexical scan: EXECUTED / ENGINEERING OBSERVATION.  
Full 1,487-file occurrence scan: NOT EXECUTED.  
Occurrence-level line/context ledger: NOT COMPLETE.  
IDU-011: OPEN pending broader cross-source reconciliation and later Auditor review.  
Auditor: NOT STARTED.  
Production UITS allocation: DISABLED.  
Owner baseline decision: PENDING.

**Verdict: CONDITIONAL.** Preserve all source IDs. Use the corrected draft catalogue for subsequent discovery, continue scanning the remaining pinned corpus, and do not freeze Layer 1 or advance to Layer 2.
