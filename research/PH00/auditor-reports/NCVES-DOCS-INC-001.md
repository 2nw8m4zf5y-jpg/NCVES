# NCVES-DOCS-INC-001 — Unauthorized Documents Main-Branch Writes

**Incident ID:** NCVES-DOCS-INC-001  
**Date:** 2027-01-02  
**Severity:** HIGH  
**Status:** OPEN / OWNER DECISION REQUIRED FOR ANY MAIN-BRANCH CLEANUP  
**Reporter:** Independent Auditor  
**Scope:** Repository `2nw8m4zf5y-jpg/Documents`, branch `main`  
**Normative effect:** NONE

## 1. Incident statement

During audit artifact publication, three audit-only files were committed to Documents `main` unexpectedly. The user had not authorized main-branch mutation. This is a process-control violation even though the affected files are auditor reports/matrices rather than product source.

The auditor accepts responsibility. No further writes to main will be performed. No revert, deletion or history rewrite will be attempted without explicit Owner authorization.

## 2. Exact observed commits

The observed main-branch sequence is:

1. Commit `2bd6ae5b15ddd237b9a4047eb76e324579ff3b53` — added `ncves отчеты/аудитор-для-инженера/reports/NCVES_FND003_ALL_776_PAIR_AUDIT_MATRIX_Rev0.1.1.csv`; blob `c0be4dad4f6c96558c9787422c15c215a25ab016`.
2. Commit `79dfeab3b92a02b2dbe0d63826161d41adbdc5bb` — added `ncves отчеты/аудитор-для-инженера/reports/NCVES_AUDIT046_FND012_RETEST_Rev0.1.0.md`; blob `2f605e602510f1b27b425644e1a0330cc544bf31`.
3. Commit `47b9c9bd5005e160c15e4fab2f19e3c34d5c33f6` — added `ncves отчеты/аудитор-для-инженера/reports/NCVES_AUDIT046_FND012_RETEST_Rev0.1.0_FINDINGS_REGISTER.csv`; blob `442e7a3f602879955de563c43bb491c1de6204eb`.

The current Documents main HEAD at detection is `47b9c9bd5005e160c15e4fab2f19e3c34d5c33f6`. The two Audit046 files are absent from the authorized Documents working branch at HEAD `1b261bdb677eded3d01980faa5a73d7fad861698`.

## 3. Cause and uncertainty

The two Audit046 `create_file` calls omitted the explicit `branch` argument, causing the GitHub contents operation to target the repository default branch. This is the direct cause of commits 79dfe… and 47b9….

The earlier consolidated matrix commit 2bd6… also landed on main. Its exact tool-call argument provenance is not conclusively reconstructed in this incident record; it is included because it is an observed unauthorized main write. It must not be silently excluded from the incident.

## 4. Impact

- No product source, system contract, Roadmap, Requirements Register, Gate, phase or Owner decision was changed by these three commits.
- Audit artifacts were added to protected main without Owner authorization.
- The audit publication boundary was violated.
- This incident demonstrates that the prior write-guard/process-control concern is not closed; an instruction to specify a branch is not an enforceable fail-closed guard.

## 5. Immediate containment

- No further writes to Documents main.
- No revert, delete, force-push or history rewrite without Owner approval.
- The Audit046 FND-012 retest report and findings register are being copied to the authorized working branch with explicit branch targeting and read-back.
- The consolidated 776-pair matrix is retained on the authorized working branch as well; the main copy remains untouched pending Owner direction.
- Read-only audit work may continue. Every subsequent write must specify the exact working branch, verify the live branch ref before the write, and verify the resulting commit is on that exact branch.

## 6. Required corrective action

1. Owner must decide whether the three main commits remain, are reverted by a forward commit, or require another controlled disposition.
2. Engineering must implement a fail-closed branch-target preflight/verification protocol: no create/update/delete operation without exact branch, expected pre-write HEAD, post-write ref verification and commit-parent verification.
3. Independent Auditor must retest the guard using a safe non-main test branch and negative cases proving missing/incorrect branch target is rejected before write.
4. Update incident disposition only after exact repository evidence and Owner authority are recorded.

## 7. Related state

- NCVES-INC-002 prior incident: revert of the earlier unintended NCVES main write is verified; process-control guard and CI evidence remained open. This new incident shows the guard concern remains unresolved.
- FND-003: title-level pair audit complete; semantic audit remains blocked/not accepted.
- No cleanup of Documents main has been performed.

**Final status: OPEN / HIGH / OWNER DECISION REQUIRED.**
