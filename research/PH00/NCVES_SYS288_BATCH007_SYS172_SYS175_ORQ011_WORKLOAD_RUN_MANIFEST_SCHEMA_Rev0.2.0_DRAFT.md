# ORQ-011 Workload Run Manifest — Candidate Schema

**Artifact ID:** NCVES-SYS288-B007-ORQ011-RUN-MANIFEST-SCHEMA-001  
**Revision:** Rev0.2.0 DRAFT  
**Status:** SCHEMA CANDIDATE / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Canonical Owner question:** ORQ-011

## 1. Purpose

Specify the typed evidence fields needed to bind a workload run to its scenario, dataset, generator, architecture profile, build, configuration, environment, resource budgets, measurements and provenance.

This is a schema candidate, not a production record contract. It does not authorize a benchmark run or define pass/fail thresholds.

## 2. Canonical field groups

| Group | Fields | Type/requiredness and validation |
|---|---|---|
| Identity | run_id, run_revision, schema_revision, run_status | Local non-reusable ID; positive integer revision; run_status is PLANNED/NOT_EXECUTED/EXECUTED/INVALIDATED/REVIEWED |
| Scenario | scenario_id, scenario_revision, scenario_matrix_git_blob_sha | Exact local scenario ID/revision; 40-hex Git blob SHA |
| Profile | profile_id, profile_revision, parameter_manifest_sha256, generator_spec_revision, generator_revision, prng_algorithm_id, prng_version, seed, serialization_version | All required for reproducible generation; unavailable generator is NOT_AVAILABLE and cannot support EXECUTED dataset generation |
| Dataset | dataset_manifest_sha256, object_counts, byte_sizes, content_digest_algorithm, content_digest_set, data_classification | SHA-256 for fixture content; counts are non-negative integers; byte sizes are integer bytes; synthetic classification explicit |
| Architecture | architecture_profile_id, topology_revision, configuration_sha256 | Local candidate profile only; no topology acceptance implied |
| Build | repository, branch, commit_sha, build_artifact_sha256, runtime_version | Exact values required for EXECUTED; if missing, use NOT_AVAILABLE and run cannot be EXECUTED |
| Environment | host/device, OS, CPU, memory_bytes, storage_bytes, network_profile, region, dependency_versions, clock_source | Exact environment; memory/storage in bytes; unknown fields carry reason |
| Execution | started_at_utc, ended_at_utc, duration_monotonic_ns, measurement_window_ns, repetitions, sample_size, concurrency, worker_count, warm_cold_state, resource_budgets | UTC ISO-8601 timestamps; monotonic durations in integer nanoseconds; counts are positive integers; units explicit |
| Measurements | throughput_value/unit, latency_samples_or_percentiles, quantile_method, queue_depth, resource_usage, failures, retries, cancellations, recovery, integrity_results | Every metric includes unit, method and raw evidence; percentiles require sample size and quantile method |
| Provenance | raw_log_refs, output_refs, digest_algorithm, digest_list, custody_record, measurement_method, reviewer | SHA-256 for generated raw artifacts; Git blob SHA separately for repository files; exact refs and read-back |
| Analysis | uncertainty, exclusions, deviations, alternative_explanations, limitations | Required narrative; invalidated runs retained |
| Decision use | evidence_dimension_ids, alternatives_compared, owner_target_ref, decision_ref, comparison_status | Comparison status COMPARABLE/NON_COMPARABLE/PARTIAL; no target means NO_APPROVED_TARGET and no PASS/FAIL |

## 3. Run-state invariants

1. EXECUTED requires exact scenario revision, dataset manifest SHA-256, generator/parameter identity, architecture profile, build/commit identity, environment, execution parameters, sample size, repetitions and raw output references.
2. If generator/build/runtime identity is NOT_AVAILABLE, run status must remain PLANNED or NOT_EXECUTED.
3. INVALIDATED runs remain in the manifest and summary with an invalidation reason; they are never silently removed.
4. NOT_EXECUTED records contain no observed measurement values.
5. Every numeric measurement includes a unit, method, sample size and raw evidence reference.
6. Derived metrics identify the exact raw inputs and calculation method.
7. Wall-clock timestamps use UTC; durations use a monotonic clock. Record the clock source and any synchronization uncertainty.
8. Blank values are invalid. Use UNKNOWN, NOT_AVAILABLE or NOT_APPLICABLE with a reason.

## 4. Comparison invariants

A comparison is COMPARABLE only when:
- scenario ID/revision matches;
- dataset manifest SHA-256 matches;
- parameter manifest and generator identity match;
- input operation mix and concurrency profile match;
- environment differences are equivalent or a documented normalization is applied;
- resource budgets and measurement methods are comparable.

Different dataset digests without a documented normalization produce NON_COMPARABLE. Synthetic-only results remain SYNTHETIC_ONLY and cannot establish production workload distribution.

## 5. Digest identity separation

- SHA-256 identifies generated fixture and raw measurement content.
- Git blob SHA identifies a repository file object.
- Git commit SHA identifies a repository commit.
These values serve different purposes and must not be substituted for one another.

## 6. Current status

No generator implementation, run manifest instance, benchmark result, numeric target or architecture decision exists. All fields and validation rules remain candidate design pending review.

**End of schema candidate.**
