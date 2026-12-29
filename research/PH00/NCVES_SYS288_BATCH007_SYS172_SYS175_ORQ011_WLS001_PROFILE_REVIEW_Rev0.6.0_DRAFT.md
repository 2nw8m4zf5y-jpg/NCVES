# WLS-001 Synthetic Profile Example — Generator Specification Pin Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-WLS001-PROFILE-REVIEW-006  
**Revision:** Rev0.6.0 DRAFT  
**Status:** PROFILE EXAMPLE / NOT EXECUTABLE / NOT ACCEPTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Finding

Static validation found that profile Rev0.5.0 used the canonical field name `generator_spec_revision` but retained the prior value Rev0.2.0 while its Git blob SHA pointed to Dataset/Profile Specification Rev0.3.0. The readiness matrix also retained the prior revision text.

## 2. Correction

Profile Rev0.6.0 sets:
- generator_spec_revision = 0.3.0;
- generator_spec_git_blob_sha = 11b6736e734285c931868f96c067636e6bf4f969.

Readiness Matrix Rev0.5.0 now identifies Rev0.3.0. The profile parameters and blockers are otherwise unchanged.

## 3. Status

Profile NOT_EXECUTABLE. Generator implementation NOT_AVAILABLE; PRNG NOT_SELECTED; fixture catalogue NOT_ESTABLISHED; resource budgets NOT_APPROVED; detached profile digest NOT_CALCULATED; dataset NOT_GENERATED; benchmark NOT_EXECUTED. ORQ-011 pending; SYS-172 SHOULD preserved.

**Verdict:** GENERATOR SPECIFICATION REVISION AND BLOB PIN ALIGNED; EXECUTION STILL BLOCKED.

**End of review.**
