# NCGS-F-006 — Rev0.4.0 §9 document-control correction

Date: 2027-01-01
Decision: ENG-NCGS-OD-010 under delegation ENG-NCGS-OD-009
Status: APPLIED TO ENGINEERING CANDIDATE / CI VERIFICATION PENDING / AUDITOR RETEST PENDING

## Finding and source

NCGS-F-006 is preserved by NAGAPLAS-EAX issue #132 (HIGH), which identifies a conflict between the generic §9 document-control checklist and the immutable lifecycle/approval metadata rules. The issue remains OPEN. Its body is source evidence, not the missing canonical Audit 064 row.

## Correction

The Rev0.4.0 candidate's §9 item 1 previously required mutable status, reviewer and date fields. Candidate §29.1 already specified the correct immutable identity wording, but the original §9 item remained in place. Under delegated NCGS authority, ENG-NCGS-OD-010 applies §29.1's exact wording to §9 item 1 while retaining object ID NCGS-000214 and its source-line/parent binding. No other ID is changed.

The wording now requires stable contract ID, title, revision, accountable owner role and canonical location, plus a static pointer to authoritative metadata and lifecycle records. Mutable lifecycle/approval/reviewer/review-outcome/generated-timestamp data remains outside normative Markdown.

## Exact candidate binding

- Candidate contract blob: f9bffd2a824b6ad648c4d35696147dcc4dfe0ac5
- Candidate contract SHA-256: b92a9a48a1842d4a2404929145f2ed56970edc48fdddd71938498cde64de1f92
- Registry target and NCGS-000214 preview were updated to these bytes.
- Contract Index and OD-005 expected inventory now point to the same candidate Git blob.

## Regression and CI history

- NCGS-ENG-TST-036 adds three source-consistency assertions: §9/§29.1 wording equivalence, correct prohibition of mutable workflow fields, and the static metadata pointer.
- Workflow #113 failed because the test resolved the repository root one level too high. This was corrected in commit 62f32dea28233922c735938b39b342193f46da9d.
- Workflow #114 then failed because the negative test incorrectly treated prohibited terms appearing in a prohibition sentence as a defect. The test now checks the normative prohibition sentence directly; correction commit 8ed0c9fbcc0151db48b6f49d3f7c55221c09732a.
- A successful workflow on the final exact candidate SHA is still required. No CI pass is claimed yet.

## Limits

This is a Rev0.4.0 Engineering candidate correction only. It does not modify Rev0.3.2 on main, the frozen register, or Auditor-owned reports/registers. It does not close F-006 or establish independent acceptance. The missing canonical F-006 row remains a Researcher/Auditor restoration/disposition dependency.


## 6. OD-012 correction — exact inline whitespace preservation (2027-01-01)

The longer OD-010 wording exceeded the registry preview limit and caused the F-006 whitespace validator to fail. The raw mismatch record requires exactly one U+0020 before the inline marker for NCGS-000214. Under OD-009, OD-012 replaces the exact wording in both §9 item 1 (NCGS-000214) and §29.1 replacement (NCGS-000664) with a concise identical 336-character wording. Both source lines retain exactly one space before the marker; registry excerpts preserve that trailing space.

Current exact source blob: 01940d6ecb0d4fda6cb5df54ee9dba33cfd06a59. SHA-256: 6a64fd38fdd234aa81af89d672b26df2e3df70555f8ae88c6de0c55a8400e1e5. Registry, source-line binding, Contract Index and expected inventory were rebound in the same commit.

CI run #119 exposed this whitespace requirement. The correction is now applied; successful exact-SHA CI is pending. This does not close F-006 or replace Independent Auditor retest.


## 7. CI run #122 and controlled crosswalk exception

Run #122 failed after the source/registry/index bindings were correct because the existing 434-row disposition validator still required every inline correction to equal the old baseline excerpt plus one space. That rule did not permit a separately delegated NCGS-000214 content correction under OD-012.

The raw mismatch register and baseline registry remain unchanged. The Engineering-owned 434-row disposition map now explicitly marks only NCGS-000214 as OWNER_DELEGATED_CONTENT_CORRECTION_PENDING_AUDITOR_RETEST, with engineering_differs=YES and OD-012 reference. The validator permits exactly this one exception and requires the current registry excerpt to reconstruct the exact source line and end with one U+0020. All other 274 inline correction rows retain the prior baseline_excerpt + one-space rule. The 386/48 crosswalk split and 275 inline correction accounting remain unchanged.

A regression test was added for the OD-012 exception predicate. Exact-SHA CI is pending; the run #122 raw failure log is preserved at NCGS_F006_CI_RUN_122_FAILURE_LOG_20270101.txt.


## 8. Exact-SHA CI pass — workflow #125 (2027-01-01)

**Status:** PASS. Exact commit: 8572d8806ec5a04f3b34d0f88d6f068d0d968e4d. Workflow run: 53186563360. Job: 164702065173.

- Execution-gate regression: 5 tests passed.
- Contract-index/preview/date-time regression fixtures: 60 tests passed.
- Draft 2020-12 index and entry schemas: PASS.
- Unified typed-edge graph invariants: PASS.
- Expected inventory: exact match of 5 identities; scope remains PARTIAL.
- Registry preview reconciliation: 758 entries; 758 deterministic preview matches; 0 mismatches.
- Suffix previews reconstructed after Owner decision: 159.
- Confirmed inline preview corrections: 275.
- Raw mismatch rows: 434; prior crosswalk included: 386; omitted: 48; disposition map: 434 rows.
- Candidate source blob: 01940d6ecb0d4fda6cb5df54ee9dba33cfd06a59; SHA-256: 6a64fd38fdd234aa81af89d672b26df2e3df70555f8ae88c6de0c55a8400e1e5.

This is configured Engineering CI evidence only. The validator report explicitly says normative acceptance NOT ESTABLISHED. Independent Auditor retest and canonical finding-row restoration remain required.


## 9. Latest full configured workflow — run #128

**PASS** on exact Documents commit 8e5b37130ec322273d7d0895452a6a955413d54c (run ID 53187042023; job 164703566718).

- Mandatory execution gate: PASS; 5 tests.
- Contract-index/preview/date-time regression suite: PASS; 60 tests.
- Contract Index/entry schemas and typed-edge graph: PASS.
- Registry reconciliation: 758 deterministic preview matches, 0 mismatches; 159 suffix previews; 275 inline corrections.
- Raw Audit 065 mismatch crosswalk: 434 rows, 386 included and 48 omitted.
- Source Git blob: 01940d6ecb0d4fda6cb5df54ee9dba33cfd06a59; SHA-256 6a64fd38fdd234aa81af89d672b26df2e3df70555f8ae88c6de0c55a8400e1e5.
- Validator output still reports normative acceptance NOT ESTABLISHED.

This is the latest full configured Engineering CI evidence. Independent Auditor retest and canonical finding-row restoration remain pending.
