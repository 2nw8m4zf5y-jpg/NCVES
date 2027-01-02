# NCVES Independent Audit Report 047 — Main-Branch Incident Retests

**Report ID:** NCVES-AUDIT-047  
**Revision:** Rev0.1.0  
**Date:** 2027-01-02  
**Scope:** NCVES-INC-002 forward-revert retest; NCVES-DOCS-INC-001 unauthorized Documents main writes  
**Status:** NCVES-INC-002 REVERT VERIFIED / PROCESS CONTROL OPEN; NCVES-DOCS-INC-001 OPEN / OWNER DECISION REQUIRED  
**Authority:** Owner-authorized NCVES-INC-002 forward revert; active Engineering Mandate Rev0.7.1; strict read-only audit

## 1. NCVES-INC-002 — independent retest

**PASS — the Git-state correction is verified.**

- Current NCVES main HEAD: `d3285b848945fd3a40bab93d8c5196d3cd566a7e`.
- Revert commit message: `Revert NCVES-INC-002 accidental checkpoint file (owner-authorized)`.
- Revert parent: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- Pre-incident main SHA: `b380fb6ce776f5df094e1275cdeef5dfc84c9b5a`.
- Current main tree SHA: `b66743add3f261ab660706bfa3f4f872930818a8`.
- Pre-incident tree SHA: `b66743add3f261ab660706bfa3f4f872930818a8`.
- Tree equality: PASS.
- Accidental checkpoint path `research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040.md`: absent from current main tree.
- Workflow runs queried for exact revert HEAD: none returned.

The forward revert restores the exact pre-incident Git tree. No CI run is evidenced for the revert SHA, so CI status remains NOT OBSERVED / NOT VERIFIED. The process-control guard is not independently verified.

## 2. NCVES-DOCS-INC-001 — new incident

**OPEN — unauthorized audit-artifact writes to Documents main were independently verified.**

The Documents main branch contains three unauthorized commits after its prior baseline:
- `2bd6ae5b15ddd237b9a4047eb76e324579ff3b53` — consolidated 776-pair matrix.
- `79dfeab3b92a02b2dbe0d63826161d41adbdc5bb` — FND-012 retest report.
- `47b9c9bd5005e160c15e4fab2f19e3c34d5c33f6` — FND-012 findings register.

The latter two writes were caused by omitting the explicit branch argument from create-file operations. The exact cause of the earlier matrix commit is not conclusively reconstructed. The files are audit artifacts; no product source or normative artifact was changed. Nevertheless, main-branch governance was violated.

The incident was recorded in `NCVES-DOCS-INC-001` and mirrored to both authorized working branches. The FND-012 retest report and findings register were also copied to the authorized Documents working branch and mirrored to the NCVES auditor workspace. No main cleanup, revert or history rewrite was performed.

## 3. Required action

- NCVES-INC-002: keep the revert correction PASS; process-control guard and CI evidence remain open.
- NCVES-DOCS-INC-001: Owner decision is required for the three main commits. No cleanup is authorized by this report.
- Engineering must implement a fail-closed branch-target guard and provide negative-test evidence before the process-control issue can close.
- Independent Auditor must retest the guard on a safe non-main branch and verify exact pre-write/post-write refs and commit parents.

## 4. Finding register

- `NCVES-AUDIT-047-F-001`: NCVES-INC-002 Git revert PASS; CI/guard remains OPEN.
- `NCVES-AUDIT-047-F-002`: NCVES-DOCS-INC-001 unauthorized main writes OPEN / OWNER DECISION REQUIRED.

No source, normative artifact, Roadmap, Contract, Requirements Register, Gate or phase was changed by this retest.
