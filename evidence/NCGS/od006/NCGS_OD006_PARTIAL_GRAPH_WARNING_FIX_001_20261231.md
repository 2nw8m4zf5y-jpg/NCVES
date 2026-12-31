# OD-006 — Partial-index parent/child warning defect correction 001

Date: 2026-12-31
Status: SOURCE FIXED / REGRESSION TESTS ADDED / RUNTIME NOT EXECUTED

## Exact source identity
- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-level2-audit065-remediation-20261231
- Validator fix commit: 513be18821334d9eaba1a73ce0218c236e861dfe
- Validator blob: b6f2adfaaa20d3aff77dfa5302337c3767942d28
- Regression-test commit: 4a1fd0ba9cb8fbb6dafbaafa0806d5a342747887
- Test blob: 1caa0dcc6797ea44016853932503eb98c6f0b3fb

## Defect found

In `graph_warnings()`, the function iterated the partial-index entries as `for i, e in enumerate(entries)`, but the parent/child warning loop dereferenced `entry.get(collection, [])`. The name `entry` was undefined in that scope. A PARTIAL index containing any parent_contracts or child_contracts reference could therefore raise NameError rather than return the required unresolved-target warning.

The existing edge-target warning test did not cover parent_contracts or child_contracts, so this path was untested.

## Correction

- Changed the nested collection access to use the current loop object `e`.
- Added two regression methods:
  - `test_partial_index_emits_unresolved_parent_warning`
  - `test_partial_index_emits_unresolved_child_warning`
- The test source now contains 22 test methods (20 prior methods plus these two).
- Both source files were fetched after update and exact content/blob read-back was verified.

## Static source checks

- The validator contains the corrected `e.get(collection, [])` access.
- The previous undefined `entry.get(collection, [])` access is absent.
- Both new tests assert that the relevant unresolved parent/child warning is emitted for a PARTIAL index.
- This is source-level verification only. Python syntax, unittest execution and runtime behavior are not yet verified.

## CI observations after correction

- Run #92: ID 53027762013, source SHA 513be18821334d9eaba1a73ce0218c236e861dfe, job 164196391714, FAILURE, steps=null, logs_url=null.
- Run #93 attempt 1: ID 53027774297, source SHA 4a1fd0ba9cb8fbb6dafbaafa0806d5a342747887, job 164196431162, FAILURE, steps=null, logs_url=null.
- Run #93 attempt 2 (rerun): same run ID, job 164196585489, FAILURE, steps=null, logs_url=null.

No Python test, Draft 2020-12 runtime check or CLI execution is established by these attempts. The exact cause of the pre-step job failure remains UNKNOWN; no repository/organization Actions settings were changed.

## Scope and boundaries

This correction is within the Owner-approved OD-006 validator/test scope. It does not change canonical NCGS Markdown, populated edge data, normative status, finding dispositions, PR #18, main, release or deployment. Independent Auditor retest remains required.
