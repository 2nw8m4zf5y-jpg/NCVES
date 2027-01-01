# NCGS Audit 065 — Engineering Continuation Checkpoint 011

Date: 2027-01-01
Status: IN PROGRESS / NOT ACCEPTED / NOT VALIDATED
Parent: Engineering checkpoint 010
Scope: CI failure diagnosis, two source corrections, successful configured workflow verification.

## 1. Exact branch baseline
Documents repository: 2nw8m4zf5y-jpg/Documents
Documents branch: engineering/ncgs-level2-audit065-remediation-20261231
Documents pre-checkpoint HEAD: a58165a6ee45e89b0a065705d22f6fcfc3266592
NCVES repository: 2nw8m4zf5y-jpg/NCVES
NCVES branch: engineering/ncgs-level2-audit065-continuation-20261231
NCVES pre-checkpoint HEAD: 119209c290f1b1f8cd2b5f2ca0f4334f9d4f338c

## 2. CI run #97 attempt 2 — observed failures
Run ID 53029339207, attempt 2, source SHA beb2e9476f8449df90c67f305412f57365adf446, job 164370723096. 35 tests ran: 33 passed, 2 failed.
- target_revision test failed because graph-level validation ignored a standalone single-entry object.
- UNPROVEN allocation test failed because recognized unresolved status fell through to unknown status.
Raw log blob: 80ebfe92915bbefa84e01fd43963723d2e08d6a5.

## 3. Corrective implementation
Documents commit: a58165a6ee45e89b0a065705d22f6fcfc3266592.
- Standalone contract entries now enter the graph validator.
- UNPROVEN is an explicit accepted unresolved allocation status only when no allocation_batch_id is claimed.
- Added regression test rejecting a claimed batch for UNPROVEN.
Exact source blobs:
- validator: d3ebd9dc39a271c2357671da5023836090b54813.
- preview validator: 878d88696bc99f68391d094268c9202c46e08cc6.
- preview tests: a94d974275f7e714865ce449b3e80cb96a1676cd.
NCVES mirror commit: 119209c290f1b1f8cd2b5f2ca0f4334f9d4f338c; source blobs matched exactly.

## 4. CI run #98 — SUCCESS
Run 53081188360, attempt 1, exact source SHA a58165a6ee45e89b0a065705d22f6fcfc3266592, job 164371063341.
- 36 unittest methods passed.
- Draft 2020-12 index and entry schema validation passed.
- Contract-index CLI passed.
- Preview CLI: 758 entries, 758 deterministic matches, 0 mismatches; 159 suffix cases; 434 raw mismatch rows; 275 inline corrections; 434 disposition rows.
- Artifact ncgs-rev040-validation: ID 18378476289, size 1346 bytes, GitHub-reported ZIP SHA-256 1dd21b9963693f447585e18e159b90d209976f2795b47f5f9171cab5f6558397. Artifact archive not retrieved for byte-level inspection.
- Success log preserved in NCGS_OD006_CI_RUN_098_SUCCESS_LOG_20270101.txt.

## 5. Updated item states
EDIT-001: configured workflow checks now VERIFIED on exact SHA a58165a6ee45e89b0a065705d22f6fcfc3266592.
EDIT-002: 434-row map and 758-preview reconciliation CI VERIFIED; Independent Auditor retest pending.
EDIT-003: schema, index CLI and 25 contract-index tests CI VERIFIED; index remains PARTIAL.
EDIT-004: paragraph boundary tests and preview CLI CI VERIFIED; 34-case Auditor retest pending.
EDIT-005: continuation tests and preview CLI CI VERIFIED; Auditor retest pending.
EDIT-006: UNPROVEN allocation handling regression now CI VERIFIED; IDs 000751–000757 remain historically UNPROVEN.
EDIT-007: BLOCKED / CONFLICTED pending Researcher/Auditor canonical source and F-010 criteria.
EDIT-008: OPEN / CONFLICTED pending Auditor clarification of F-049.
EDIT-009: BLOCKED / PARTIAL pending complete authorized inventory; OD-007 not approved.
EDIT-010: NOT STARTED.

## 6. Next action
Continue EDIT-006 historical source evidence review and EDIT-009 authorized inventory work. Do not hand off to Auditor until Engineering-only corrections are complete. No finding closure, normative activation, Level 3 authorization or Owner acceptance is inferred.
