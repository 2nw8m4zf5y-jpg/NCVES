# NCVES-INC-002 — Forward-Revert Verification Addendum 002

**Date:** 2027-01-01  
**Addendum ID:** NCVES-INC-002-CORR-002  
**Status:** REVERT VERIFIED IN GIT / CI NOT VERIFIED / EXECUTION ATTRIBUTION UNKNOWN / AUDITOR RETEST REQUIRED  
**Normative effect:** NONE

## 1. Owner authorization

The Owner's exact visible instruction was: `Да разрешаю!` in response to the explicit question whether to forward-revert commit `bdd1f4382de6eed0aa59cd49da86034c414691ca`. The authorization is limited to this one commit and the one-file revert described below.

## 2. Resulting Git state

- Incident commit: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- Forward-revert commit observed on NCVES/main: `d3285b848945fd3a40bab93d8c5196d3cd566a7e`.
- Parent of revert: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- Pre-incident parent: `b380fb6ce776f5df094e1275cdeef5dfc84c9b5a`.
- Tree of revert: `b66743add3f261ab660706bfa3f4f872930818a8`.
- Tree of pre-incident parent: `b66743add3f261ab660706bfa3f4f872930818a8`.
- Git compare confirms exactly one removed path: `research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040.md`, 0 additions and 80 deletions.
- Direct read-back from NCVES/main returns NOT_FOUND for that path.
- Current NCVES/main HEAD at verification: `d3285b848945fd3a40bab93d8c5196d3cd566a7e`.
- Documents/main remains `3963e3963a031dccd9deacf180dfe2d572087fd2`.

## 3. Attribution and execution boundary

The revert commit appeared on NCVES/main between two read-only observations during the current assistant turn. This assistant execution did not issue the commit-creation or ref-update call. The exact actor and initiating operation are therefore UNKNOWN. The commit's existence, parent, tree and exact one-file diff are directly verified. No claim is made that this assistant performed the Git write.

No force-push, reset or history rewrite is evidenced. Git branch-protection details could not be retrieved by the connected integration (HTTP 403); branch-protection configuration is UNKNOWN, not assumed enabled or disabled.

## 4. CI and signature

- No push workflow run was returned for the revert SHA at verification time.
- Combined commit status returned no statuses.
- CI status: NOT VERIFIED / NOT OBSERVED.
- Git commit signature: unsigned; GitHub verification reports `verified=false`, reason `unsigned`.

## 5. Required follow-up

1. Independent Auditor must verify the exact revert commit and incident-control remediation.
2. Engineering must establish a deterministic write guard that fails closed when an explicit authorized branch and expected HEAD are absent or stale; this must be validated before any future write.
3. CI/static checks for the exact revert SHA remain unverified; do not infer success from the tree comparison.
4. NCVES-INC-002 may be considered technically remediated at the repository-tree level, but it is not independently closed. The broader PH-00 gate and programme acceptance are unaffected.

## 6. Programme boundary

FND-003 remains INCOMPLETE. FND-012 remains OPEN / AUDITOR RETEST REQUIRED. PH-00 remains IN_PROGRESS / NOT ACCEPTED; Gate-00 OPEN; Gate-08 NOT STARTED / OPEN / NOT ACCEPTED; PH-01 NOT AUTHORIZED.

**End of NCVES-INC-002 Forward-Revert Verification Addendum 002.**
