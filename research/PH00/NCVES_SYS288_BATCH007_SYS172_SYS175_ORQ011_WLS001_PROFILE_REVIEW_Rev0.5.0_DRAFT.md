# WLS-001 Synthetic Profile Example — Canonical Field Alignment Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-WLS001-PROFILE-REVIEW-005  
**Revision:** Rev0.5.0 DRAFT  
**Status:** PROFILE EXAMPLE / NOT EXECUTABLE / NOT ACCEPTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Finding

Static validation of Rev0.4.0 found a field-name mismatch: the profile used `dataset_spec_revision` and `dataset_spec_git_blob_sha`, while the canonical run-manifest/schema and readiness matrix use `generator_spec_revision` and `generator_spec_git_blob_sha`.

## 2. Correction

Profile Rev0.5.0 renames the two fields to the canonical identifiers and pins Dataset/Profile Specification Rev0.3.0 with its exact Git blob SHA. No parameter values or readiness status changed.

## 3. Status

Profile JSON syntax valid. Profile remains NOT_EXECUTABLE because generator implementation, PRNG, fixture catalogue, resource budgets and detached profile digest remain unavailable/unapproved. Dataset NOT_GENERATED; benchmark NOT_EXECUTED. ORQ-011 pending; SYS-172 SHOULD preserved.

**Verdict:** FIELD NAME ALIGNED; PROFILE STILL NOT EXECUTABLE.

**End of review.**
