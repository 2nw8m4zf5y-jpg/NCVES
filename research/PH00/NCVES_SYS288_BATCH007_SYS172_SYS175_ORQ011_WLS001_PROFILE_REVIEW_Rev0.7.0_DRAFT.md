# WLS-001 Synthetic Profile Example — Static Specification Conformance Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-WLS001-PROFILE-REVIEW-007  
**Revision:** Rev0.7.0 DRAFT  
**Status:** PROFILE EXAMPLE / NOT EXECUTABLE / NOT ACCEPTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Scope and sources

Static review of WLS-001 Profile Parameter Example Rev0.7.0 and Readiness Matrix Rev0.6.0 against:
- Dataset/Profile Specification Rev0.3.0 (Git blob SHA: 11b6736e734285c931868f96c067636e6bf4f969);
- Workload Run Manifest Schema Rev0.5.0 (Git blob SHA: 4de17e795314a7dc9feedaf46492835a4c8e01ef).

This review is document-level static validation only. It does not execute a generator, create dataset bytes, or run a benchmark.

## 2. Validation result

The prior profile and matrix passed structural checks for JSON validity, revision pin, exact source-spec blob SHA, scenario-matrix pin existence, integer/non-negative object counts, source/revision/format arithmetic, relation-count arithmetic, session counts, concurrency declaration, event/checkpoint arithmetic, detached-digest separation, unique readiness IDs, and retained execution blockers.

Two specification clauses required more explicit profile declarations:
1. Dataset/Profile Specification §6 requires explicit session/subject ownership and isolation declarations. Counts and zero cross-session relations alone did not state the assignment and the limit of the isolation claim.
2. Dataset/Profile Specification §6 requires export scope to identify included object families and revisions. ALL_GENERATED_OBJECTS did not explicitly name revision coverage.

## 3. Corrections

Profile Parameter Example Rev0.7.0:
- advances the profile parameter revision to 0.2.0;
- explicitly assigns the sole standard session to the sole subject in this fixture;
- states that cross-session sharing is not exercised because the profile contains one subject and one session;
- explicitly includes all generated revisions in retention/export scope.

Readiness Matrix Rev0.6.0:
- clarifies R-009;
- adds R-025 for session ownership/isolation;
- adds R-026 for export revision scope.

## 4. Schema alignment and detached digest

The profile uses the exact generator specification revision and Git blob pin. Its generator/PRNG/catalogue/resource blockers remain explicit. The profile does not embed parameter_manifest_sha256; the detached digest remains NOT_CALCULATED in the readiness matrix and is intended for the run manifest under the schema's exact field name.

Run Manifest Schema Rev0.5.0 keeps run identity, execution state, review state, run-kind conditional fields, environment, measurements and provenance separate. The profile is a parameter example, not a run manifest instance. No run-only environment or observed measurement values were fabricated.

## 5. Residual state and limits

- Generator implementation: NOT_AVAILABLE.
- PRNG: NOT_SELECTED / NOT_AVAILABLE.
- Serialization implementation: NOT_AVAILABLE.
- Fixture catalogue: NOT_AVAILABLE.
- Resource budgets: NOT_APPROVED.
- Detached parameter manifest SHA-256: NOT_CALCULATED.
- Dataset: NOT_GENERATED.
- Benchmark: NOT_EXECUTED.
- Production representativeness: NOT_ESTABLISHED.
- ORQ-011: PENDING; SYS-172 SHOULD preserved.

**Verdict:** DOCUMENT-LEVEL STATIC CONFORMANCE CORRECTIONS PREPARED; PROFILE REMAINS NOT_EXECUTABLE AND NOT ACCEPTED.

**End of review.**