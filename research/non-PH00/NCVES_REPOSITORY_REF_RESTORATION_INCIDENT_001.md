# NCVES Remediation — Repository Ref Restoration Incident 001

**Incident ID:** NCVES-INC-20261225-001  
**Date UTC:** 2026-12-25  
**Severity:** PROCESS / REPOSITORY REF CONTROL  
**Status:** DETECTED / RESTORED / READ-BACK VERIFIED  
**Normative effect:** NONE

## 1. What happened

During publication of the cross-repository Sync Verification 001, two parallel GitHub create-file operations returned commits:
- NCVES commit: a536958933b5d608899a2a073b6a6a5934445e36
- Documents commit: 73ad20a9732e7ef8137b223ee976193f082dab0b

Read-back showed that these commits had advanced the two main refs instead of the intended feature branches. The verification files were not present on the intended feature branches at that point. This was an unintended mutation and a process failure.

## 2. Detection

The issue was detected by:
- Fetching the new commits directly.
- Comparing the feature branch refs with the returned commits.
- Reading the verification-file paths from main.
- Confirming that each main ref had moved to the corresponding returned commit.

No attempt was made to hide or treat the commits as feature-branch delivery.

## 3. Restoration

The exact pre-incident main SHAs were restored using expected-SHA guarded force-with-lease ref updates:

| Repository | Unexpected main SHA | Restored main SHA | Tool result |
|---|---|---|---|
| 2nw8m4zf5y-jpg/NCVES | a536958933b5d608899a2a073b6a6a5934445e36 | 6e09ce3561e8cd12d7c221c7cd948921cf4f8d5b | SUCCESS |
| 2nw8m4zf5y-jpg/Documents | 73ad20a9732e7ef8137b223ee976193f082dab0b | 50060df04e368ed511f224b6373e18c65a07de8f | SUCCESS |

Subsequent compare checks returned identical for each restored main SHA. Both verification-file paths were then confirmed absent from main.

The two unintended commits are not used as feature-branch evidence. Their objects may remain addressable by SHA, but no current main ref points to them.

## 4. Corrective process

- Do not issue parallel create-file operations for separate repository refs in a single call where branch targeting cannot be independently read back.
- Create one file at a time with an explicit feature-branch value.
- Immediately fetch the new path from the intended branch.
- Compare the branch ref/PR head before and after each publication.
- If a ref moves unexpectedly, stop further writes, preserve exact evidence, and restore only the accidental ref movement using an expected-SHA guard.

## 5. Current safety boundary

This incident is recorded as a process defect. It does not change the engineering findings or product status. No merge, release, Owner Decision, normative activation or acceptance occurred. The intended feature branches remain separate from main.
