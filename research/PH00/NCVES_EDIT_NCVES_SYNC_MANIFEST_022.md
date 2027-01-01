# NCVES Sync Manifest 022 — NCVES-INC-002 Revert Verification

**Date:** 2027-01-01  
**Branch:** `engineering/ncves-ph00-layer00-rev050-20261226`  
**Status:** PAIRED ARTIFACTS / READ-BACK VERIFIED WHEN ALL ROWS MATCH  
**Normative effect:** NONE

## 1. Main-branch evidence

- NCVES/main: `d3285b848945fd3a40bab93d8c5196d3cd566a7e`.
- Revert parent: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- Revert tree equals pre-incident parent tree: `b66743add3f261ab660706bfa3f4f872930818a8`.
- Exactly one file removed: `research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040.md` (80 deletions, 0 additions).
- Direct main file read-back: NOT_FOUND.
- Documents/main unchanged: `3963e3963a031dccd9deacf180dfe2d572087fd2`.
- CI: NOT VERIFIED; no workflow run/status returned for the revert SHA.
- Signature: unsigned.
- Execution attribution: UNKNOWN; commit appeared between read-only observations.

## 2. Mirrored working-branch artifacts

| Artifact | NCVES path | Documents path |
|---|---|---|
| EDIT Rev0.3.7 | `research/PH00/EDIT_NCVES.md` | `ncves отчеты/исследования/PH00/EDIT_NCVES.md` |
| Incident Addendum 003 | `research/PH00/NCVES_INCIDENT_002_FORWARD_REVERT_VERIFICATION_ADDENDUM_003.md` | `ncves отчеты/исследования/PH00/NCVES_INCIDENT_002_FORWARD_REVERT_VERIFICATION_ADDENDUM_003.md` |
| Session Log 159 | `research/PH00/NCVES_PH00_LAYER00_SESSION_LOG_041_ADDENDUM_159.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_LAYER00_SESSION_LOG_041_ADDENDUM_159.md` |

This manifest is valid only after every paired file has been fetched from both exact branch paths and exact content/blob equality has been verified. It does not record its own commit SHA.

## 3. Governance boundary

NCVES-INC-002 is remediated at repository-tree level but not independently closed. FND-003 remains INCOMPLETE; FND-012 remains OPEN / AUDITOR RETEST REQUIRED. PH-00 remains IN_PROGRESS / NOT ACCEPTED; Gate-00 and Gate-08 remain open; PH-01 remains NOT AUTHORIZED. No normative source or Auditor-owned artifact is modified.

**End of Sync Manifest 022.**
