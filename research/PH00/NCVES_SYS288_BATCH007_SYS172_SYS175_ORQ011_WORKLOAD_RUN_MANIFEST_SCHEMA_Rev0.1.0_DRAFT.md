# ORQ-011 Workload Run Manifest — Candidate Schema

**Artifact ID:** NCVES-SYS288-B007-ORQ011-RUN-MANIFEST-SCHEMA-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** SCHEMA CANDIDATE / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Canonical Owner question:** ORQ-011

## 1. Purpose

Specify the minimum evidence fields needed to bind a workload run to its scenario, dataset, generator, architecture profile, build, configuration, environment, resource budgets, measurements and provenance.

This is a schema candidate, not a production record contract. It does not authorize a benchmark run or define pass/fail thresholds.

## 2. Required field groups

| Group | Fields | Required handling |
|---|---|---|
| Identity | run_id, run_revision, status | Local run ID only; never reuse an ID; status is PLANNED/NOT_EXECUTED/EXECUTED/INVALIDATED/REVIEWED |
| Scenario | scenario_id, scenario_revision, scenario_matrix_blob_sha | Exact pin to WLS-001…WLS-008 and matrix revision |
| Profile | profile_id, profile_revision, parameter_manifest_sha, generator_spec_revision, generator_revision, seed | All parameters and seed explicit; generator revision NOT_AVAILABLE if not implemented |
| Dataset | dataset_manifest_sha, object_counts, byte_sizes, content_digest_set, data_classification | Synthetic status explicit; no real user data |
| Architecture | architecture_profile_id, topology_revision, configuration_digest | Candidate profile label only; no topology acceptance implied |
| Build | repository, branch, commit_sha, build_artifact_sha, runtime_version | If no build exists, NOT_AVAILABLE with reason; never substitute a planned build |
| Environment | host/device, OS, CPU, memory, storage, network, region, dependency versions | Capture exact environment; unknown values remain UNKNOWN |
| Execution | start/end, measurement_window, repetitions, concurrency, worker_count, warm_cold_state, resource_budgets | Explicit values and units; no implicit defaults |
| Measurements | throughput, latency_percentiles, queue_depth, resource_usage, failures, retries, cancellations, recovery, integrity_results | Observed values only; raw output references required |
| Provenance | raw_log_refs, output_refs, digest_list, custody_record, measurement_method, reviewer | Exact artifact references and content digests |
| Analysis | uncertainty, exclusions, deviations, alternative_explanations, limitations | No unsupported causal claim |
| Decision use | evidence_dimension_ids, alternatives_compared, owner_target_ref, decision_ref | If no approved target/decision exists, state NO_APPROVED_TARGET / NO_DECISION |

## 3. Validation rules

1. A run cannot be EXECUTED without exact scenario, dataset manifest, architecture profile, environment and execution parameters.
2. A missing build or generator implementation must be recorded NOT_AVAILABLE; the record remains PLANNED or NOT_EXECUTED.
3. Synthetic-only results must be labelled SYNTHETIC_ONLY and cannot establish production workload distribution.
4. Every numeric measurement must include a unit and method.
5. Every derived metric must identify its raw inputs and calculation.
6. Invalidated runs remain in the record with a reason; they are not silently removed.
7. No run receives PASS/FAIL against a target unless an Owner-approved target and decision reference exist.
8. Comparisons across profiles must use equivalent scenarios/datasets or document normalization and its limitations.
9. Every referenced artifact must be content-hash pinned and read-back verifiable.

## 4. Unknown and unavailable values

Use explicit states:
- UNKNOWN: required fact is not established;
- NOT_AVAILABLE: expected artifact/tool does not exist;
- NOT_APPLICABLE: reasoned exclusion for the run;
- NOT_EXECUTED: no run has occurred.

Blank values are not an allowed substitute for these states.

## 5. Current status

No generator implementation, run manifest instance, benchmark result, numeric target or architecture decision exists. All fields and validation rules remain candidate design pending review.

**End of schema candidate.**
