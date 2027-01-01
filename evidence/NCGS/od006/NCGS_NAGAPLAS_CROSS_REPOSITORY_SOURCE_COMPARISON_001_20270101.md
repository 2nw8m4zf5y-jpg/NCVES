# NAGAPLAS Candidate Source Cross-Repository Comparison 001

Date: 2027-01-01
Workstream: NCGS EDIT-009
Status: OBSERVED SOURCE COMPARISON / APPROVAL AND CANONICALITY PARTLY UNRESOLVED
Scope: Bimob (NAGAPLAS product repository) versus Documents canonical source tree

## 1. AI Copilot contract v1.2 — exact source comparison

Product source:
- Repository: `2nw8m4zf5y-jpg/Bimob`
- Branch: `feature/nagaplas-foundation-001`
- HEAD: `79249b74a83459ae35926950add68d556e502dc8`
- Path: `ai-copilot-contract-v1.2.json`
- Blob: `2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4`
- Parsed version: `1.2.0`
- UTF-8 content length: 47,284 characters

Documents source:
- Repository: `2nw8m4zf5y-jpg/Documents`
- Branch: `engineering/ncgs-level2-audit065-remediation-20261231`
- Path: `contracts/canonical/sources/ai-copilot-contract-v1.2.json`
- Blob: `f741574358a746b576890db1592775abeaee55e1`
- Parsed version: `1.2.0`
- UTF-8 content length: 47,322 characters

Both files parse as JSON and have the same top-level key set. A recursive structural comparison found exactly one value difference:
- JSON Pointer: `/performance_budgets_v1_2/status`
- Documents canonical source: `ЦЕЛЕВЫЕ ПОКАЗАТЕЛИ_НЕ ИЗМЕРЕННЫЕ ГАРАНТИИ`
- Bimob product source: `TARGETS_NOT_MEASURED_GUARANTEES`

No other parsed JSON value/key/array-length differences were found by the comparison routine. Exact byte/content equality is false and Git blob identities differ. The discrepancy is a localization/value mismatch, not evidence that either file is automatically authoritative for the other. It must be resolved by explicit provenance/owner rule, not mass replacement.

## 2. AI Copilot contract v1.1

- Bimob path: `ai-copilot-contract-v1.1.json`
- Blob: `0ed919e2ab86cb318e8454555397550b55d6d0e7`
- Parsed version: `1.1.0`
- No corresponding v1.1 path was found in the Documents branch recursive tree scan.
- No v1.1 canonical lineage or supersession/compatibility record has yet been established. The fact that v1.2 exists does not prove that v1.1 is formally superseded or that it should be deleted.

## 3. Workspace and grid artifacts

Bimob feature branch sources:
- `docs/NAGAPLAS_WORKSPACE_DESIGN.md`, blob `4ae34c259198a1190ebd60288030d6e914eb4bcb`. Its status line claims “Approved design baseline; implementation not yet accepted”. No matching path was found in the Documents branch recursive tree scan; approval provenance was not independently established in this comparison.
- `docs/NAGAPLAS_WORKSPACE_GRID_CONTRACT.md`, blob `7e9361becdb11509d8ab8267a8f75ba84f9f9646`. Compact 104×48 layout contract with zone ranges. No matching Documents path found.
- `docs/NAGAPLAS_GRID_104X48.md`, blob `73ed16a50482857df84157399f27339f3662cda1`. Describes 104 columns × 48 rows = 4,992 cells and a 1-based row-major ID mapping, with implementation references. No matching Documents path found.

The two grid files are distinct blobs and distinct documents. Their relationship may be complementary (zone layout vs coordinate mapping) but no explicit canonical parent/supersession/approval relation was proven here. Do not collapse or promote them without that relation.

## 4. ADR-001…ADR-005 cross-repository presence

The following Bimob source blobs were individually read on `feature/nagaplas-foundation-001`; no matching path/name was found in the Documents branch recursive tree scan:
- `docs/adr/001-commandbus-snapshot-transaction.md` — `5cf120f81367d8ddc6171df6a2b72dff19cbe4ee`
- `docs/adr/001-persistence-format.md` — `79316b0e10c38fa1ba7cfdd4442534098ccd5a31`
- `docs/adr/002-dependency-engine.md` — `97fd1ad399cc2156ab5c39b6da75703b1bde9567`
- `docs/adr/003-model-session-ui-ownership.md` — `7d67381eeda0ec09c48b4b9970223d61c06b8d08`
- `docs/adr/004-native-core-port.md` — `59ef70f533758afab88dd4c772c5c623fe03743c`
- `docs/adr/005-native-transaction-engine.md` — `94d617ad9efeb41c38c78966eafb64e8a63915a9`

The two ADR-001 files have different titles, contents and blob identities; they are not one artifact and must retain distinct source identities.

Source statuses/claims observed:
- ADR-001 CommandBus: accepted for Kotlin prototype; C++20 parity review remains.
- ADR-001 Persistence: approved for implementation; later implementation claims include a CI-green snapshot but subsequent changes require new CI and full parity gates remain.
- ADR-002: proposed/accepted for design phase in header; body separately says owner-approved staged implementation and Stage E accepted/closed. This internal lifecycle wording requires reconciliation before any NCGS classification.
- ADR-003: Stage F code CI green, but full-branch acceptance blocked by unrelated Stage G2 compile failure.
- ADR-004: accepted for Stage G1 implementation only.
- ADR-005: initial implementation pending remote CI and Kotlin golden parity acceptance.

These status strings are source claims, not independent evidence of Owner acceptance, current implementation conformance or NCGS normative approval.

## 5. Main comparison

At Bimob main HEAD `57d2d3b1ec1db9c9aa23779dad9973a52c6110d4`, none of the 11 inspected feature-branch paths (AI Copilot v1.1/v1.2, three workspace/grid documents, ADR-001×2 through ADR-005) were present. They are present at current product feature HEAD `79249b74a83459ae35926950add68d556e502dc8` and at the inspected model-core/feature branch snapshots with the same blobs.

This is a branch-distribution observation, not proof of artifact invalidity. It means the product main branch cannot be used as evidence that these exact documents are current mainline baselines.

## 6. Classification and next actions

1. AI Copilot v1.2: canonical-source discrepancy found (one localized value). Preserve both exact blobs; determine the authoritative source and whether localization normalization is permitted. No automatic overwrite.
2. AI Copilot v1.1: lineage and supersession relationship UNKNOWN.
3. Workspace design: approval claim present in file; approval provenance UNKNOWN.
4. Grid pair: distinct, potentially complementary documents; relationship and approval provenance UNKNOWN.
5. ADR-001…ADR-005: preserve distinct file identities and stage-specific status; validate Owner approval records and exact implementation/CI evidence before NCGS lifecycle classification.
6. Continue the branch/path/blob occurrence matrix and retain all occurrences by branch HEAD/path/blob. This report does not claim that matrix is complete.
7. Do not assign new NCGS IDs, promote index entries, change product main, rewrite either AI contract, or alter any normative baseline based on this comparison alone.

## 7. Verdict

FACT: one exact parsed-value discrepancy exists between the two v1.2 source files; v1.1 has no matching Documents path in the scanned branch tree; the three workspace/grid paths and six ADR paths also have no matching path in that Documents tree; the 11 paths are absent from Bimob main and present on the inspected feature branch.

UNKNOWN: canonical authority for the v1.2 value, v1.1 lifecycle, workspace/grid approval and relation, ADR approval provenance and current implementation conformance.

EDIT-009 remains IN PROGRESS. The canonical index remains PARTIAL. No ID or normative promotion is made.
