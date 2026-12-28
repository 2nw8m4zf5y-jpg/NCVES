# ORQ-011 Synthetic Dataset and Run Manifest — Adversarial Static Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-ADVERSARIAL-REVIEW-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** ENGINEERING ADVERSARIAL REVIEW / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Objective

Challenge the dataset/profile specification, run-manifest schema, measurement record template and scenario matrix using determinism, boundary, misuse, provenance, integrity, isolation and comparability counterexamples.

This is an engineering static review, not an Independent Audit and not execution of a generator or benchmark.

## 2. Counterexample coverage

24 local counterexamples cover:
- generator revision and PRNG identity;
- serialization ordering and wall-clock contamination;
- missing/negative counts, units and distribution parameters;
- synthetic ID collisions and duplicate preservation;
- dangling relations and revision cycles;
- cross-session leakage;
- undeclared fault injection;
- EXECUTED status without build identity;
- different dataset digests in comparisons;
- missing metric units/sample sizes/quantile method;
- silent removal of invalidated runs;
- clock source ambiguity;
- real/copyrighted data in fixtures;
- digest algorithm ambiguity and Git/content digest confusion;
- blank unknown values;
- qualitative profile labels without exact parameters;
- false production-representativeness claims.

All 24 cases are NOT_EXECUTED. Expected dispositions are proposed specification rules only.

## 3. Material defects found in Rev0.1.0

- Deterministic PRNG algorithm/version and canonical serialization behavior were not fully pinned.
- Synthetic identifier syntax and dataset-wide uniqueness were not explicit.
- Profile parameter types, units and distribution algorithm metadata were underspecified.
- Content digest algorithm and separation from Git object SHAs were unspecified.
- Run-manifest field types, timestamp/clock semantics and percentile calculation method were incomplete.
- Comparison comparability needed exact dataset/profile/build binding.
- The baseline scenario wording could be misread as production representativeness.

## 4. Corrections in successor artifacts

- Dataset/Profile Specification Rev0.2.0 pins generator/PRNG/serialization identity, synthetic ID shape, canonical encoding, SHA-256 fixture digests, exact parameter types/units, and stronger integrity/privacy rules.
- Run Manifest Schema Rev0.2.0 defines field types, run-state invariants, UTC/monotonic clock semantics, metric units/sample-size/quantile method, comparison comparability and separate Git/content digest identities.
- Measurement Record Template Rev0.2.0 mirrors these provenance and clock requirements.
- Scenario Matrix Rev0.2.0 removes ambiguous production-representative wording and requires complete parameter manifests.

## 5. Residual unknowns

- No PRNG algorithm implementation or generator code exists.
- No exact profile parameter sets are approved.
- SHA-256 is a fixture-local candidate rule, not a project-wide integrity policy.
- No benchmark or runtime measurement has been executed.
- No sample-size sufficiency rule, SLO, cost ceiling or architecture trigger is approved.
- Independent Oracle is not established.

## 6. Status

Successor documents are DRAFT / NOT ACCEPTED. All 24 counterexamples NOT_EXECUTED. Generator NOT AVAILABLE; dataset generation NOT EXECUTED; benchmark NOT EXECUTED. ORQ-011 remains NO DECISION / CANDIDATE ONLY. SYS-172 SHOULD preserved. No topology or technology selected.

**Verdict:** Rev0.1.0 had material underspecification; successor drafts correct fixture-level ambiguities. Execution remains BLOCKED / NOT AVAILABLE.

**End of review.**
