# NCGS-ENG-PKG-001 — F-005 Mechanical Preview Remediation

**Package status:** IMPLEMENTED / CI NOT EXECUTED / INDEPENDENT AUDIT PENDING  
**Candidate:** NCGS Rev0.4.0 DRAFT  
**Implementation branch:** engineering/ncgs-rev040-audit064-remediation-20261227  
**Implementation source SHA:** d866a0741b2dda5a5e9699a8d60db82d97c29e8b  
**Parent implementation commit:** 3c50ff341a268949b7f5006f9a4d103e83b01b46  
**Date:** 2026-12-27

## 1. Scope

Correct only the 275 independently reproduced LIST_ITEM preview values that omitted one trailing U+0020 after removal of the inline HTML identity marker. Do not trim source text, normalize whitespace, change contract prose, alter marker grammar, or change any other registry field.

## 2. Source and artifact identity

| Artifact | Path | Git blob SHA |
|---|---|---|
| Source contract | contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md | 5a3544cf3f10610918408ff9a04e1aabfc525657 |
| Original registry | contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json | 5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b |
| Corrected registry | contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json | cb4e63da7cd4f0790b0bb0198d29d6959cd45535 |
| Preview validator | contracts/NCGS/tests/validators/preview_validator.py | e65009cea6c648e5f0850a6d5802393d65f03ecf |
| Baseline fixture | contracts/NCGS/tests/fixtures/registry-preview-baseline.csv | 54a9e9f57cbeb2bc3c974054b4b733f2fd8425aa |
| Independent Auditor expectations | contracts/NCGS/tests/fixtures/audit-064-preview-expectations.csv | e121f7dd35d298a2ea4c7bb4b76560adea15563b |
| Preview tests | contracts/NCGS/tests/test_preview_validator.py | 2c90364dcd02254ce7080083fbba785bc0befa35 |
| Schema tests | contracts/NCGS/tests/test_registry_schema.py | ae51ebff621a7d5cf5c071511ac7c9d926aa9b79 |
| CI workflow | .github/workflows/ncgs-validation.yml | 595aec02d3b734cd7036878406a274f483fc0f80 |

The contract Git blob is unchanged. The Auditor expectations fixture is byte-identical to the original AUDIT-064 CSV (same Git blob SHA). The original registry remains available on the pinned Researcher branch and was not edited.

## 3. Reproduction and correction

Engineering reconstructed all 757 previews from the pinned contract and registry using a separate session-side implementation.

- Registry objects processed: 757.
- Identity markers found exactly once: 757.
- Marker/source-line reconstruction errors: 0.
- Baseline preview mismatches: 275.
- Mismatch kinds: LIST_ITEM only, 275.
- Exact mismatch ID set: identical to the Independent Auditor's 275-row CSV.
- Corrected preview values: identical to the Auditor's reconstructed_preview values for all 275.
- Other previews unchanged: 482/482.
- Corrected registry entries: 757.
- Contract text changes: 0.
- Other registry fields changed: 0 (only the 275 excerpt strings).

Example:
- Before: "1. one stable requirement identifier;"
- After: "1. one stable requirement identifier; "
- Preserved character: U+0020 at the end of the preview.

This session-side reconstruction is an independent engineering observation, not a Python unit-test run and not CI evidence.

## 4. Implementation

Added:
- kind-aware preview reconstruction validator;
- 757-row pre-correction preview snapshot;
- byte-identical AUDIT-064 expected-preview fixture;
- positive, negative, boundary, Unicode, whitespace and source-locator tests;
- Draft 2020-12 registry schema meta-validation and instance tests;
- pinned jsonschema==4.23.0 test dependency;
- push-triggered CI workflow for the isolated engineering branch.

The validator normalizes CRLF/CR line endings to LF only. It does not trim, strip, collapse whitespace, normalize Unicode, or rewrite code points. It implements observed marker conventions for the pinned candidate only; it does not claim that the normative marker grammar is resolved.

## 5. CI execution evidence and blocker

Workflow: NCGS Rev0.4.0 Draft Validation

| Run | Head SHA | Run ID | GitHub result | Job evidence |
|---|---|---:|---|---|
| Initial implementation commit | 3c50ff341a268949b7f5006f9a4d103e83b01b46 | 52127607070 | FAILURE | runner_id=0; no steps; no logs; no artifacts |
| Corrected baseline fixture commit | d866a0741b2dda5a5e9699a8d60db82d97c29e8b | 52127735931 | FAILURE | runner_id=0; no steps; no logs; no artifacts |

Both runs created a job record but did not allocate a runner. The job payload has no step records; logs are unavailable (GitHub returned 404 for the job log blob); no workflow artifacts exist. The second run was triggered after the baseline fixture was corrected. Therefore no Python test, Draft 2020-12 validation, or preview CLI step is proven executed.

**CI status: BLOCKED / TESTS NOT EXECUTED.** The underlying runner/Actions cause is UNKNOWN from the available GitHub evidence. Do not interpret the run conclusion as a test failure: no test step ran. Preserve both failed attempts.

## 6. Finding disposition

- NCGS-F-005: mechanical 275-preview data defect corrected in the Engineering branch; overall finding remains OPEN because normative marker grammar, CODE_BLOCK/CODE_TREE_NODE semantics, source_line positioning and independent reproducibility remain unresolved.
- NCGS-AUD-2026-003: remains OPEN; auditor-owned finding cannot be closed by Engineering.
- Independent Auditor retest is required against the exact final implementation SHA.
- Owner decision is required for any normative clarification of marker grammar or locator semantics.
- No claim of TEST VERIFIED, AUDIT VERIFIED, CLOSED, HUMAN ACCEPTED or NCGS acceptance is made.

## 7. Required next actions

1. Restore a functioning authorized GitHub Actions runner or provide another Owner-authorized execution environment.
2. Execute the full test suite and Draft 2020-12 schema checks on the exact branch HEAD.
3. Preserve raw logs, dependency versions, workflow run ID, attempt and artifact checksum.
4. Submit the exact implementation SHA and all evidence to the Independent Auditor.
5. Keep F-005 and AUD-003 OPEN until the Auditor verifies the mechanical correction and the Owner resolves normative ambiguities.
