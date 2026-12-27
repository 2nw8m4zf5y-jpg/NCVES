# NCVES Engineering Evidence Handoff — NCGS Rev0.4.0 / AUDIT-064

**Evidence package:** NCGS-ENG-PKG-000 + NCGS-ENG-PKG-001  
**Date:** 2026-12-27  
**Role:** Engineering execution; not independent audit and not Owner approval.

## Baseline

- Documents candidate commit: 90f59b5c32bd91c0be9d9affc705083af056160e.
- Documents engineering branch: engineering/ncgs-rev040-audit064-remediation-20261227.
- Current Documents engineering HEAD: b08f93b08a5fa98333d070e743b9152bc6173681.
- NCVES evidence branch: engineering/ncgs-rev040-audit064-evidence-20261227; prior NCVES evidence commit: 236fa91ed8a59181b4e477f4ed993fe1ddea737c.
- AUDIT-064 report blob: 5962a6f619e4f48c1337decc06c01e0721dee628.
- Researcher findings: 41 OPEN / 2 BLOCKED; Auditor findings: 5 OPEN.
- Current verdict differences: 118.
- Preview mismatches: 275, independently reproduced by Engineering, all LIST_ITEM trailing-space differences.
- Researcher manifest: 5 stale blob SHAs / 166 entries.
- Unresolved finding references: 9 distinct values / 19 occurrences in 17 ID rows.

## NCGS-ENG-PKG-001 — F-005 mechanical preview correction

Implementation commit: d866a0741b2dda5a5e9699a8d60db82d97c29e8b.  
Evidence report blob in Documents: bc31a8bdca3dd51f5a42161d08df0a517a9a0741.  
Corrected registry blob: cb4e63da7cd4f0790b0bb0198d29d6959cd45535.  
Source contract blob unchanged: 5a3544cf3f10610918408ff9a04e1aabfc525657.

- 275 excerpt values corrected by preserving one trailing U+0020 after inline HTML marker removal.
- All 275 corrected values match the Independent Auditor's literal reconstructed_preview column.
- 482 other preview values remain identical to the exact baseline.
- 757/757 identity markers and source-line locations were independently reconstructed in the current engineering session.
- No contract text or other registry fields were changed.
- Added a kind-aware preview validator, baseline and Auditor expectation fixtures, positive/negative/boundary tests, Draft 2020-12 schema tests, pinned test dependency and a push-triggered workflow.
- This is not a test-suite or CI pass.

## CI blocker

Workflow: NCGS Rev0.4.0 Draft Validation.

- Run 52127607070, head 3c50ff341a268949b7f5006f9a4d103e83b01b46: conclusion FAILURE; job runner_id=0; no steps, no logs and no artifacts.
- Run 52127735931, head d866a0741b2dda5a5e9699a8d60db82d97c29e8b: conclusion FAILURE; job runner_id=0; no steps, no logs and no artifacts.
- Job-log retrieval returned 404 because no log blob exists.
- Root cause of runner allocation failure is UNKNOWN from available GitHub evidence.
- Python unit tests, Draft 2020-12 validation and CLI execution are NOT EXECUTED.

F-005 is only partially implemented. It remains OPEN because the normative marker grammar, CODE_BLOCK/CODE_TREE_NODE semantics and source_line positioning remain unresolved. NCGS-AUD-2026-003 remains OPEN. Independent Auditor retest is required. Owner decision is required for normative marker/locator semantics.

## Authority and source protection

The Owner's 2026-12-27 instruction separately authorizes bounded Engineering remediation. Normative contract changes, ambiguous policy choices, canonical identity decisions and Owner-controlled approvals remain blocked pending the specific Owner decision. Auditor findings remain OPEN until the Independent Auditor verifies the exact corrected SHA.

This NCVES branch stores evidence/handoff artifacts only. It does not modify the NCVES roadmap or system contract, both DRAFT / OWNER REVIEW REQUIRED / NO NORMATIVE EFFECT. No Documents Researcher or Auditor branch/report is modified. No merge, release, approval, activation or Owner acceptance is performed.

## Files synchronized

- evidence/NCGS/NCGS_ENGINEERING_BASELINE_20261227.md
- evidence/NCGS/NCGS_ENG_PKG_001_F005_REMEDIATION_REPORT.md
- handoffs/NCGS/NCGS_AUDIT064_ENGINEERING_HANDOFF_20261227.md
- registers/NCGS/NCGS_ENGINEERING_FINDING_MATRIX_20261227.csv

The detailed Documents finding matrix has 48 unique findings and a separate 3,370-row source-locator crosswalk. The same 48-row matrix is copied here. No tests are claimed as executed.

## Next bounded work package

Continue with non-normative, explicitly specified validator/schema work that does not require Owner interpretation. Keep normative contradictions, missing authority and unresolved lifecycle semantics blocked; continue independent work in parallel.
