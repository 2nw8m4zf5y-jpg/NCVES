# Engineering control incident 001 — accidental default-branch targeting

**Classification:** CONTROL INCIDENT / BRANCH-TARGETING ERROR / CONTAINED  
**Date:** 2026-12-27  
**Affected repository:** `2nw8m4zf5y-jpg/Documents`  
**Protected branch:** `main`  
**Incident file:** `contracts/NCGS/evidence/engineering/NCGS_AUD_008_CI_RUNNER_ALLOCATION_BLOCKER_20261227.md`

## Event

A GitHub create-file operation intended for the NCGS Engineering branch unexpectedly committed to the repository default branch despite the call including the Engineering branch value.

The temporary commit was:
- commit `be978f43960208afef825d791c821ae0c6b013e9`;
- parent/original main HEAD `1977a862225b41d32d9dad3b95a4f209194fd144`;
- temporary file blob `25b3063b702fa17957c36e3e465d4fef007b95d7`.

The unexpected branch movement was detected immediately by reading the main ref and file display URL.

## Containment and restoration

1. The temporary file was deleted from `main` in commit `ae178610cc9b2407527681ee4773a15c6d73c791`.
2. The main ref was restored using force-with-lease from exact expected SHA `ae178610cc9b2407527681ee4773a15c6d73c791` to original SHA `1977a862225b41d32d9dad3b95a4f209194fd144`.
3. Post-restoration read-back confirmed `main` HEAD is exactly `1977a862225b41d32d9dad3b95a4f209194fd144`.
4. The restored main commit has tree SHA `d93445a5e79ca35747d6b52c0904636b42f432e0`, identical to the original parent tree.
5. The incident file returns NOT_FOUND on `main`.

The temporary add/delete commits are no longer reachable from `main`. The final main ref and tree are restored to the exact pre-incident state.

## Scope impact

- No persistent file or tree change remains on `main`.
- No candidate branch, NCGS Rev0.3.2, Frozen Master Test Register F001–F120, Researcher branch or Independent Auditor branch was modified by this incident.
- The intended CI blocker report was subsequently committed to the Engineering branch through explicit Git Data API tree/commit/ref operations and read back there.

## Prevention

For all subsequent protected-branch and Engineering-branch writes in this workflow:
- fetch the exact target branch ref and commit/tree SHA first;
- create blobs explicitly;
- create a tree based on that exact tree SHA;
- create a commit with the exact branch HEAD as parent;
- update only the named branch using `expected_sha` and `force=false`;
- fetch the branch ref and exact file after the write;
- stop if the target ref does not equal the intended branch.

The GitHub Contents create-file shortcut will not be used for these protected multi-branch writes.

**Containment status:** RESTORED / VERIFIED.  
**Residual:** The incident remains recorded for audit transparency; no outstanding repository content change remains on `main`.
