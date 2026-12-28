# WLS-001 Synthetic Profile Example — Detached Digest Correction Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-WLS001-PROFILE-REVIEW-004  
**Revision:** Rev0.4.0 DRAFT  
**Status:** PROFILE EXAMPLE / NOT EXECUTABLE / NOT ACCEPTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Defect and correction

Static validation found a self-referential field: Rev0.3.0 embedded `parameter_manifest_sha256` inside the same profile file whose content it purported to hash. This is not a valid digest model.

Dataset/Profile Specification Rev0.3.0 now requires a detached SHA-256 digest over canonical profile bytes. The detached digest is stored in the workload run manifest or controlled sidecar, not inside the profile file.

Profile Rev0.4.0:
- removes the self-digest field;
- pins Dataset/Profile Specification Rev0.3.0 and its Git blob SHA;
- retains the detached digest as an external readiness blocker;
- leaves generated dataset digests/counts/sizes NOT_GENERATED.

## 2. Profile integrity

- Profile JSON parses successfully.
- Exact parameter groups remain explicit: counts, source format mix, source sizes, generated-object sizes, revision policy, relation count/types, session partition, concurrency, event/checkpoint history, retention/export and fault cases.
- Source format counts equal source artifact count.
- Source revision counts and relation counts reconcile.
- No self-referential digest field remains.
- The external detached profile digest is NOT_CALCULATED and remains a blocker.

## 3. Status

Profile NOT_EXECUTABLE. Generator NOT AVAILABLE; PRNG NOT SELECTED; fixture catalogue NOT ESTABLISHED; resource budgets NOT APPROVED; detached parameter digest NOT_CALCULATED; dataset NOT GENERATED; benchmark NOT EXECUTED. ORQ-011 pending; SYS-172 SHOULD preserved.

**Verdict:** SELF-REFERENCE REMOVED; PROFILE STILL BLOCKED BY EXPLICIT DEPENDENCIES.

**End of review.**
