# EDIT NCGS
## Приоритетный список инженерных исправлений NCVES-AUDIT-065

Версия 1.1 | Дата 2027-01-01
Статус IN PROGRESS / NOT ACCEPTED / NOT VALIDATED
Область: только инженерный кандидат NCGS Rev0.4.0.

### 1. Проверка мандата — PASSED
Проверен NCGS RESEARCHER MANDATE.md, Documents branch governance/ncgs-researcher-mandate-20261224, blob 768a8f58abf168ffb80016effcba260b7f2deab5.
Список не противоречит мандату: не меняет main, Rev0.3.2, Frozen F001–F120, Auditor-owned records; не сливает PR #18; не объявляет Rev0.4.0 принятым; не изобретает критерии или ID; сохраняет независимость аудитора. OD-001…OD-006 применяются только в одобренной области. OD-007 не утверждён и не реализуется. Level 3 не запускается.

### 2. Baseline
Auditor baseline: candidate commit 90f59b5c32bd91c0be9d9affc705083af056160e; contract blob 5a3544cf3f10610918408ff9a04e1aabfc525657; registry blob 5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b; closeout blob ecb8388677be7f3312960498fa0a142a2cfd95fe.
Auditor verdicts: 757/757; PASS 172, PASS WITH LIMITATIONS 569, UNDERSPECIFIED 16, FAIL 0, BLOCKED 0. Overall NOT ACCEPTED / NOT VALIDATED.
Engineering branch: engineering/ncgs-level2-audit065-remediation-20261231; current code/validation SHA 0c20682e3c871078f1d8a30359c8bb4fa2dc2513; Documents last verified pre-checkpoint HEAD 04a82e65c9df42597a50835ae05e063c1aa00611; NCVES last verified pre-checkpoint HEAD ac44ef8d35de3f703b41892fe048d5621826d724; latest numbered checkpoint 019. Contract source blob 1394c265f6e4ebcd939c7752772d83b4a3e29a8d; registry blob fe1f97ade8c0eb77a9b8138fa17e70d7a46beb96; expected inventory and source provenance are CI-verified; seven core schemas and FormatChecker regression are added. Existing PR #18 is separate: head branch research/ncgs-id-normalization-rev040-20261224, head SHA 90f59b5c32bd91c0be9d9affc705083af056160e, base main, OPEN / DRAFT / NOT MERGED. It does not contain this Engineering remediation branch. The current Engineering branch has no PR; no PR is opened while Owner/Auditor gates and candidate scope remain unresolved. CI run #102 is bound to code SHA 0c20682e3c871078f1d8a30359c8bb4fa2dc2513; subsequent commits are documentation/evidence synchronization only.
Never mix Auditor baseline SHAs with Engineering candidate SHAs.

### 3. Prioritized execution queue

#### EDIT-001 — P0 — Runtime / CI execution
Status BLOCKED; tests NOT EXECUTED. Last recorded run #97 ID 53029339207, source SHA beb2e9476f8449df90c67f305412f57365adf446, job 164201640607; steps/logs null, artifacts 0. Runs #89–#97 did not establish test execution.
Actions: inspect workflow/run metadata; identify runner/service/policy cause without guessing; use an actually available permitted alternative execution environment; run Python suites, Draft 2020-12 positive/negative fixtures, contract-index CLI and preview-validator CLI on exact SHA; fix proven defects and rerun. If external infrastructure is inaccessible, preserve exact blocker and continue other independent work.
Exit: real execution evidence tied to exact SHA, or precise external blocker with all independent tasks advanced. No test pass from a run with no steps.

#### EDIT-002 — P0 / HIGH — F-005 and NCGS-AUD-2026-008
Status STATICALLY VERIFIED WITH LIMITATIONS / READY FOR AUDITOR RETEST.
OD-001 marker rule applied. Successor 434-row map blob 517d69a7ea9e4a36e68f573f9140b171706a0b18; 434 unique records; historic crosswalk 386 included / 48 omitted; every omission individually dispositioned. Static oracle 003: 758/758 preview matches, 159/159 suffix, 275/275 inline.
Actions: independently recompute uniqueness, category totals and full 434-row bijection; verify all 48 omitted IDs against source evidence; execute CLI/fixtures; submit exact final SHAs for Auditor retest.
Exit: Independent Auditor verifies map and deterministic reconstruction.

#### EDIT-003 — P0 / HIGH — NCGS-AUD-2026-010, F-009, NCGS-F-011
Status IMPLEMENTED / STATICALLY VERIFIED WITH LIMITATIONS; runtime NOT EXECUTED.
OD-005/OD-006 typed edges[] schema, validator, tests and five-entry PARTIAL index exist. Validator blob a99dbfbb7fb7d2e17224bf52140575106354b10; tests f14b87ebe94bbcbd5ba412ece1bafc6757b57e6; index fbeaf5b76546d830a5ac5326dbe840307ecfaa86.
Actions: execute Draft 2020-12 fixtures and Python suite; test missing edge controls, unknown properties, duplicate relation IDs, target revision mismatch, reciprocal parent/child, HARD_PREREQUISITE and SUPERSEDES cycles, PARTIAL warnings vs COMPLETE errors; prove index coverage against authorized inventory; keep requirement-ID existence UNKNOWN until authoritative catalogue is located; keep index PARTIAL until coverage proven.
Exit: runtime and index validation pass on exact SHA, coverage proven, Auditor retest.

#### EDIT-004 — P1 / MEDIUM — NCGS-AUD-2026-011/012
Status STATICALLY VERIFIED WITH LIMITATIONS / READY FOR AUDITOR RETEST.
34 standalone-marker cases included in static checks. Actions: verify all 34 records individually; fixtures for marker-only line, blank separator, adjacent list children and truncated paragraph; execute CLI/tests; Auditor independently reproduces all 34 on exact SHA.
Exit: 34/34 independently reproduced and accepted.

#### EDIT-005 — P1 / MEDIUM — NCGS-AUD-2026-013
Status IMPLEMENTED / STATICALLY VERIFIED WITH LIMITATIONS / READY FOR AUDITOR RETEST.
OD-003: 000748 child of 000747; 000749/000750 continuation segments of 000748, retaining their IDs and continuation_of/parent_id bindings.
Actions: verify contract/registry fields and two continuation edges; test malformed target, parent mismatch, cycles and missing target; execute parser/validator tests; Auditor checks all CODE_TREE_NODE relations.
Exit: deterministic hierarchy oracle and Auditor retest; no ID renumbering.

#### EDIT-006 — P1 — NCGS-AUD-2026-009 / F-037
Status PARTIALLY IMPLEMENTED / HISTORICAL TAIL UNPROVEN.
OD-002 approved immutable global IDs, no reuse, Owner-authorized contiguous batches tied to exact pre-allocation source blob, source order within each batch, serialized reservations and fail-closed collisions. Batches 000001–000694 and 000695–000750 have evidence. IDs 000751–000757 remain UNPROVEN because source_line order is non-monotonic in their introducing commit; do not invent sub-epochs or renumber. 000758 is allocated under NCGS-ALLOC-BATCH-001 using pre-allocation blob 5a3544cf3f10610918408ff9a04e1aabfc525657 and introducing commit 3b9b78ed49ed2704cb062df0e84385111f2d279b. Next unused ID 000759.
Actions: verify historical commits/blobs and source_line_binding; preserve seven IDs as UNPROVEN; obtain Researcher/Auditor review of 751–757 and 758.
Exit: every allocation disposition evidence-supported and Auditor retest.

#### EDIT-007 — P1 — F-006 / F-008 / F-010
Status BLOCKED / CONFLICTED.
Pinned Audit 064 43-row Findings Register lacks canonical F-006/F-008/F-010. Historical snapshot and EAX issues #132/#134/#136 recover earlier records, but 2026-12-27 legacy disposition conflicts with 2026-12-31 missing-row disposition. F-010 split-rubric criteria remain unlocated.
Actions: preserve both histories; request Researcher/Auditor restoration or immutable disposition in authoritative register; obtain exact F-010 criteria; only then define Engineering remediation. Do not edit Auditor-owned files or invent criteria.
Exit: canonical source/criteria restored and adjudicated by Researcher/Auditor.

#### EDIT-008 — P1 — F-049 / NCGS-000758
Status OPEN / CONFLICTED; ID boundary decision applied.
OD-004 approves Rev0.5 as separate revision snapshot NCGS-000758 under NAGAPLAS-SEC-001. This is not a retraction acceptance. Audit 065 closeout says independent F-049 retraction verification outstanding; earlier Auditor record says RETRACTION VERIFIED.
Actions: Auditor clarifies contradiction; verify source/revision boundary; keep 000758 semantic NOT_ASSESSED / review NOT_REVIEWED until Researcher/Auditor review; Auditor retests OD-004 and source binding.
Exit: Auditor resolves conflict and independently verifies.

#### EDIT-009 — P1 — Contract inventory / PARTIAL index / OD-007
Status BLOCKED / PARTIAL.
Five contract identities are indexed. Additional Bimob candidates and ADR-007 were found. Full Owner-authorized repository scope and complete artifact inventory are not proven. OD-007 composite identity/source_artifacts proposal remains NOT APPROVED.
Actions: continue read-only inventory only within authorized scope; preserve uncertain candidates as UNKNOWN/PENDING; do not implement OD-007; do not mark index COMPLETE without proven coverage.
Exit: authorized scope and full inventory proven; any new schema model separately approved; Auditor verifies exact index.

#### EDIT-010 — P1 — Final integration and Independent Auditor retest
Status NOT STARTED; depends on EDIT-001…009.
Actions: run tests/schema/CLI/static oracles on final exact SHA; reconcile relation, dependency and allocation checks; synchronize registers/evidence; submit read-only handoff with exact file/blob/commit/test identities and limitations; Auditor rechecks all 757 IDs and findings. Owner acceptance remains separate.
Exit: mandatory criteria evidenced and Auditor re-verification complete.

### 4. Resume rule
Resume from the first Engineering-actionable open item, not from already CI-verified work. Current next workstream: EDIT-007/008 evidence reconciliation; EDIT-001…005 have configured Engineering fixes CI-verified and await Independent Auditor retest; EDIT-006 policy enforcement is CI-verified but historical IDs 000751–000757 remain UNPROVEN; EDIT-009 known scope is 5/5 verified but global scope is PARTIAL and Owner-pending; EDIT-010 is not started. Do not edit Auditor-owned canonical records, infer missing chronology, or implement OD-007 without Owner approval. After every measurable increment update this file, Evidence Register, Remediation Register and numbered checkpoint; synchronize Documents ↔ NCVES and read back exact SHAs.

### 5. Prohibited actions
No main/protected branch changes; no PR merge or retarget; no Rev0.3.2/Frozen F001–F120 changes; no Auditor-owned file edits; no OD-007 implementation without Owner approval; no invented F-010 criteria or 751–757 allocation epochs; no automatic acceptance; no Level 3 start.


## 7. Execution update 001 — CI retry and first defect correction (2027-01-01)

EDIT-001: VERIFIED FOR CONFIGURED WORKFLOW CHECKS. Rerun #97 attempt 2 exposed real failures; after correction, run #98 completed SUCCESS on exact source SHA a58165a6ee45e89b0a065705d22f6fcfc3266592. Job 164371063341 passed all configured steps.

EDIT-002: CI VERIFIED WITH LIMITATIONS / AUDITOR RETEST PENDING. CLI reported 758 entries, 758 deterministic preview matches, 0 mismatches, 159 suffix previews, 434 raw mismatch rows, 275 inline corrections and 434 disposition rows. Independent static set comparison also found 434/434 unique IDs and exact raw/map set equality.

EDIT-003: CI VERIFIED FOR CONFIGURED CHECKS / AUDITOR RETEST PENDING. Draft 2020-12 schema/index CLI passed; 25 contract-index tests passed. Index remains PARTIAL with five entries; full authorized repository inventory and requirement catalogue are not proven.

EDIT-004: CI VERIFIED FOR CONFIGURED CHECKS / AUDITOR RETEST PENDING. Standalone paragraph boundary tests passed; the preview CLI passed all 758 entries. Auditor retest of all 34 affected records remains required.

EDIT-005: CI VERIFIED FOR CONFIGURED CHECKS / AUDITOR RETEST PENDING. Continuation regression tests passed and preview CLI passed. Auditor retest of all CODE_TREE_NODE hierarchy/continuation edges remains required.

EDIT-006: validator now accepts UNPROVEN historical allocation without inventing a batch and rejects UNPROVEN entries that claim an allocation_batch_id. This does not resolve historical provenance for IDs 000751–000757; they remain UNPROVEN.

EDIT-007/008/009 remain BLOCKED / OPEN as recorded. EDIT-010 remains NOT STARTED.

**Next engineering resume point:** EDIT-006 historical source evidence review, then EDIT-007/008/009 independent preparation. Do not mark Auditor-only blockers as Engineering-closed.


## 8. Execution update 002 — allocation policy enforcement and inventory evidence (2027-01-01)

EDIT-006: ALLOCATION POLICY ENFORCEMENT CI VERIFIED / HISTORICAL PROVENANCE STILL OPEN. The registry schema now requires allocation_status and allocation_batch_id. The validator cross-checks each declared historical/authorized batch against its exact allocated ID range, rejects undeclared batch IDs and incomplete ranges, verifies source order, checks authorized source_order, and permits UNPROVEN only for the Owner-recorded unproven range with no batch claim. CI run #99 passed 40 tests. Registry reports 750 SOURCE_ORDER_VERIFIED_HISTORICAL, seven UNPROVEN (000751–000757), and one OWNER_AUTHORIZED (000758). The seven historical IDs remain unproven; do not close EDIT-006.

EDIT-001 through EDIT-005: reverified by CI run #99 on exact source SHA 367f625412b6b5e24c427742b2ac1a48170f56d5. Auditor retest remains pending.

EDIT-009: Bimob read-only scan addendum 002 records eight unique contract/proposal candidate blobs and a one-field difference between the Bimob AI Copilot v1.2.0 variant and the original Library JSON. Bimob repository authorization and candidate classification remain Owner-pending; OD-007 remains NOT APPROVED. No candidate was added to the index and no ID was assigned.

EDIT-007 and EDIT-008 remain blocked/open pending Researcher/Auditor canonical-source and F-049 adjudication. EDIT-010 remains NOT STARTED.

**Next engineering resume point:** continue the EDIT-007/008 source-evidence reconciliation and prepare the exact Owner scope decision for EDIT-009. Historical IDs 000751–000757 remain UNPROVEN until authoritative chronology is supplied.


## 9. Execution update 003 — expected-inventory completeness validation (2027-01-01)

EDIT-009: KNOWN OD-005 SCOPE EXACT-MATCH CI VERIFIED / GLOBAL SCOPE REMAINS PARTIAL. Added an independent Owner-decision-derived expected inventory for the five currently approved/evidenced contract identities. The contract-index validator now checks exact contract-ID set equality, no extra identities, exact revision/lifecycle/classification, and exact canonical source repository/path/blob SHA. The expected-inventory schema is validated in CI. The inventory scope is explicitly PARTIAL; a PARTIAL inventory cannot be promoted to COMPLETE. Run #100 passed with exact match for all five identities. This does not claim global repository completeness.

Bimob and any additional NAGAPLAS repositories remain outside the approved known scope until Owner confirms authorization. OD-007 remains NOT APPROVED. No Bimob candidate was added to the index and no new NCGS ID was assigned.

EDIT-001 through EDIT-006: configured CI checks reverified on exact SHA 8465e5d63a8f1291f367d3dcf406f3a3f46c5211. EDIT-006 historical provenance limitation remains.

EDIT-007 and EDIT-008 remain blocked/open pending Researcher/Auditor canonical-source and F-049 adjudication. EDIT-010 remains NOT STARTED.

**Next engineering resume point:** prepare exact restoration/clarification evidence for EDIT-007 and EDIT-008, then request Owner confirmation for the global inventory scope in EDIT-009. Do not mark the global index COMPLETE.


## 10. Execution update 004 — expected inventory source-file provenance verified (2027-01-01)

EDIT-009: EXPECTED INVENTORY + SOURCE PROVENANCE CI VERIFIED FOR FIVE OD-005 IDENTITIES / GLOBAL SCOPE STILL PARTIAL. The validator now computes Git blob SHA-1 for each of the five canonical source files and the exact Owner Decision Register file in the CI checkout, and compares them with the expected inventory. Path traversal and missing source files fail closed. Run #101 passed 48 tests; expected inventory matched 5/5; all canonical source and OD-005 source-register blob checks passed. Global scope remains PARTIAL; Bimob and any additional repository scope require Owner confirmation.

EDIT-001 through EDIT-006: configured checks reverified on exact SHA 8ca3414c96993eba0b775c6853d6f7e31b7a4898. EDIT-006 historical provenance limitation remains.

EDIT-007 and EDIT-008 remain blocked/open pending Researcher/Auditor canonical-source and F-049 adjudication. EDIT-010 remains NOT STARTED.

**Next engineering resume point:** complete evidence reconciliation for EDIT-007/008 and prepare Owner scope confirmation for EDIT-009. No global COMPLETE status.


## 11. Current execution ledger — supersedes earlier provisional status notes

| Item | Current state | Remaining gate |
|---|---|---|
| EDIT-001 | Engineering runtime/CI corrections verified; runs #98–#102 successful | Independent Auditor retest |
| EDIT-002 | 758/758 preview matches; 0 mismatches; 434 raw/disposition rows; 386/48 crosswalk | Auditor retest of all affected records |
| EDIT-003 | Typed-edge/index validator, expected inventory and source-blob verification pass; five known identities exact | Global authorized repository scope and Auditor retest |
| EDIT-004 | Paragraph-boundary correction and regression tests pass | Auditor retest of affected records |
| EDIT-005 | Continuation/hierarchy correction and regression tests pass | Auditor retest of affected records |
| EDIT-006 | Allocation-policy validator passes; 750 source-order verified, seven IDs 000751–000757 UNPROVEN, one Owner-authorized 000758 | Authoritative historical chronology and Auditor review |
| EDIT-007 | F-006 proposal amendment present; F-008 FormatChecker and all 12 date/date-time assertions pass; F-010 typed relation schema candidate passes | Canonical Auditor rows, F-006 Owner approval, F-010 split/merge rubric and Owner policy, Auditor retest |
| EDIT-008 | Researcher F-049 retraction source verified on 757-ID candidate | Auditor conflict remains; exact 758-ID candidate retest required |
| EDIT-009 | OD-005 expected inventory and six source-file blobs exact, 5/5; index remains PARTIAL | Owner confirmation of Bimob/other repository scope; OD-007 remains NOT APPROVED |
| EDIT-010 | NOT STARTED | Begins only after engineering gates and Owner/Auditor dependencies are resolved |

**Latest CI:** run #102 / 50 tests / exact code SHA 0c20682e3c871078f1d8a30359c8bb4fa2dc2513. Seven core schemas validated; 12 date/date-time fields asserted with FormatChecker. Expected inventory 5/5, scope PARTIAL; registry preview 758/758, zero mismatches.

**Current resume point:** EDIT-007/008 evidence and authority reconciliation. The F-008 engineering correction is complete for the current candidate; no Auditor closure is implied. Do not mark the global index COMPLETE.


## 12. PR and branch separation

PR #18 is a separate Researcher candidate PR: head branch research/ncgs-id-normalization-rev040-20261224, head SHA 90f59b5c32bd91c0be9d9affc705083af056160e, base main, OPEN / DRAFT / NOT MERGED. It is not the current Engineering remediation branch and remains a 757-ID candidate.

Current Engineering remediation branch: engineering/ncgs-level2-audit065-remediation-20261231; last verified pre-checkpoint HEAD 04a82e65c9df42597a50835ae05e063c1aa00611. Checkpoint 019 records the exact pre-write Documents/NCVES heads. Re-read live refs on resume. No PR is associated with this branch. A separate Draft PR is not created while the candidate is not Owner-approved and F-006/F-010/F-049/global-scope Auditor gates remain open. No main write or merge occurred.
