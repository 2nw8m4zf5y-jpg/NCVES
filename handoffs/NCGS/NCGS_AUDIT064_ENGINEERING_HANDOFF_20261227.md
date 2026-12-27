# NCVES Engineering Evidence Handoff — NCGS Rev0.4.0 / AUDIT-064

**Evidence packages:** NCGS-ENG-PKG-000, PKG-001, PKG-002  
**Date:** 2026-12-27  
**Role:** Engineering execution; not independent audit and not Owner approval.

## Current baseline

- Documents candidate commit: 90f59b5c32bd91c0be9d9affc705083af056160e.
- Documents Engineering branch: engineering/ncgs-rev040-audit064-remediation-20261227.
- Current Documents Engineering HEAD: a8810cd869927085054746f96ebee78901d40c46.
- NCVES evidence branch: engineering/ncgs-rev040-audit064-evidence-20261227.
- AUDIT-064 report blob: 5962a6f619e4f48c1337decc06c01e0721dee628.
- Researcher findings: 41 OPEN / 2 BLOCKED; Auditor findings: 5 OPEN.
- Current verdict differences: 118.
- Researcher manifest: 5 stale blob SHAs / 166 entries.
- Unresolved finding references: 9 distinct values / 19 occurrences in 17 ID rows.

## NCGS-ENG-PKG-001 — F-005 preview correction

Implementation commit: d866a0741b2dda5a5e9699a8d60db82d97c29e8b.  
Corrected registry blob: cb4e63da7cd4f0790b0bb0198d29d6959cd45535.
- 275 preview values corrected; all match the Independent Auditor's literal expected values.
- 482 other preview values unchanged.
- 757/757 previews independently reconstructed in the Engineering session.
- Contract text unchanged.
- Preview validator, fixtures, tests and CI workflow added.
- F-005 and Auditor finding AUD-003 remain OPEN pending normative marker semantics and independent retest.

## NCGS-ENG-PKG-002 — F-001 applicability schema enforcement

Implementation commit: 8f61ba01906bff8214ed47ef2b97e40dd7c990a5.  
Schema blob: 2bbab28c541cbcb72420a65953e156f33af62779.  
Semantic validator blob: d2d0587b37f4636e245afb2904c1f0529d283cf4.  
Tests blob: 10b6560901da7d76054ec184cf4e95fa2f63589d.
- Seven always-applicable dimensions are enforced as APPLICABLE.
- Three role dimensions are constrained by cross-field status/applicability/rationale rules.
- NOT_APPLICABLE requires matching status and a non-empty field-specific rationale.
- UNASSESSED role applicability requires NOT_ASSESSED status.
- Orphan/unknown rationales are rejected.
- Session-side independent cross-field check: zero violations across 757 current entries.
- Registry values remain unchanged: all 757 implementation/integration/delivery dimensions remain UNASSESSED / NOT_ASSESSED.
- Owner decision proposal is stored; role-assessment criteria remain unresolved.
- F-001 remains OPEN; schema implementation is not acceptance.

## Auditor finding intake and GitHub Issues

No pre-existing NCGS GitHub Issues were found in Documents, Bimob or NCVES. Five Engineering tracking Issues were created in Documents and each received an explicit acknowledgement comment:

- NCGS-AUD-2026-003 — Issue #35: https://github.com/2nw8m4zf5y-jpg/Documents/issues/35
- NCGS-AUD-2026-004 — Issue #36: https://github.com/2nw8m4zf5y-jpg/Documents/issues/36
- NCGS-AUD-2026-005 — Issue #37: https://github.com/2nw8m4zf5y-jpg/Documents/issues/37
- NCGS-AUD-2026-006 — Issue #38: https://github.com/2nw8m4zf5y-jpg/Documents/issues/38
- NCGS-AUD-2026-007 — Issue #39: https://github.com/2nw8m4zf5y-jpg/Documents/issues/39

All five remain OPEN. The issue register is an Engineering mirror, not the Auditor's source register. No Auditor report, findings CSV, handoff, evidence ledger or branch was modified. Auditor-owned findings remain open pending Independent Auditor verification.

## CI execution blocker

Four push-triggered runs were recorded: 52127607070, 52127735931, 52128106768 and 52128973176. Each completed with FAILURE before any test step: steps=null, logs_url=null, artifacts empty. The first two API job payloads showed runner_id=0. No Python tests, Draft 2020-12 validation, preview validator or applicability validator are proven executed. Root cause of runner allocation failure is UNKNOWN.

The four attempts are preserved in NCGS_ENG_PKG_001_CI_RUNS_ADDENDUM_20261227.md. Do not describe the failures as test failures; no test command ran. Owner/repository-administrator action is required to restore an authorized runner or provide another approved execution environment.

## Authority and source protection

The Owner's 2026-12-27 instruction authorizes bounded Engineering remediation. Normative contract changes, ambiguous policy choices, canonical identity decisions and Owner-controlled approvals remain blocked pending the specific Owner decision. Auditor findings remain OPEN until the Independent Auditor verifies exact corrected SHAs.

This NCVES branch stores evidence/handoff artifacts only. It does not modify the NCVES roadmap or system contract, both DRAFT / OWNER REVIEW REQUIRED / NO NORMATIVE EFFECT. No Documents Researcher or Auditor branch/report is modified. No merge, release, approval, activation or Owner acceptance is performed.

## Current files synchronized

- evidence/NCGS/NCGS_ENGINEERING_BASELINE_20261227.md
- evidence/NCGS/NCGS_ENG_PKG_001_F005_REMEDIATION_REPORT.md
- evidence/NCGS/NCGS_ENG_PKG_001_CI_RUNS_ADDENDUM_20261227.md
- evidence/NCGS/NCGS_ENG_PKG_002_F001_SCHEMA_ENFORCEMENT_20261227.md
- evidence/NCGS/NCGS_F001_OWNER_DECISION_PROPOSAL_20261227.md
- handoffs/NCGS/NCGS_AUDIT064_ENGINEERING_HANDOFF_20261227.md
- registers/NCGS/NCGS_ENGINEERING_FINDING_MATRIX_20261227.csv
- registers/NCGS/NCGS_AUDIT_FINDING_REGISTER.md

Documents also contains the 3,370-row source-locator crosswalk. No tests are claimed as executed.

## Next bounded work

Continue with non-normative schema/index/validator work whose requirements are explicit. Keep Owner-dependent role-assessment criteria, normative contradictions, missing authority and unresolved lifecycle semantics blocked; continue independent work in parallel.
