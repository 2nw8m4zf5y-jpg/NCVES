# ORQ-011 Workload Run Manifest — Candidate Schema

**Artifact ID:** NCVES-SYS288-B007-ORQ011-RUN-MANIFEST-SCHEMA-001  
**Revision:** Rev0.4.0 DRAFT  
**Status:** SCHEMA CANDIDATE / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Canonical Owner question:** ORQ-011

## 1. Purpose

Specify typed evidence fields for dataset-generation runs, workload-measurement runs and simulation runs. Keep execution state separate from review state and distinguish the system under test from the generator or simulator.

This is a candidate schema, not a production record contract. It does not authorize benchmarks or define pass/fail thresholds.

## 2. Run identity and state

Required fields:
- run_id: local, non-reusable identifier;
- run_revision: positive integer;
- schema_revision: exact schema revision;
- run_kind: DATASET_GENERATION / WORKLOAD_MEASUREMENT / SIMULATION;
- execution_status: PLANNED / NOT_EXECUTED / EXECUTED / INVALIDATED;
- review_status: NOT_REVIEWED / REVIEWED / DISPUTED.

Execution and review states are independent. REVIEWED is not an execution status. An INVALIDATED run remains in the record with reason and evidence; it is not deleted.

## 3. Common evidence fields

| Group | Fields | Type/validation |
|---|---|---|
| Scenario | scenario_id, scenario_revision, scenario_matrix_git_blob_sha | Exact local scenario and revision; Git blob SHA is a 40-hex repository object identity |
| Profile | profile_id, profile_revision, parameter_manifest_sha256 | Exact parameter manifest; all profile values explicit |
| Dataset input | input_dataset_manifest_sha256, input_fixture_catalogue_revision | SHA-256 content digest and exact catalogue revision |
| Dataset output | output_dataset_manifest_sha256, output_object_counts, output_byte_sizes | Required for DATASET_GENERATION; optional for other kinds if output data is produced |
| Architecture | architecture_profile_id, topology_revision, configuration_sha256 | Required for WORKLOAD_MEASUREMENT; candidate profile label only |
| Environment | host/device, OS, CPU, memory_bytes, storage_bytes, network_profile, region, dependency_versions, clock_source | Exact environment; unknown values carry reason |
| Time | started_at_utc, ended_at_utc, duration_monotonic_ns, measurement_window_ns | UTC ISO-8601 wall-clock timestamps; monotonic durations in integer nanoseconds |
| Provenance | raw_log_refs, output_refs, digest_algorithm, digest_list, custody_record, measurement_method, reviewer | SHA-256 for generated fixture/raw content; Git blob/commit SHA separately |
| Analysis | uncertainty, exclusions, deviations, alternative_explanations, limitations | Required narrative; no unsupported causal claim |
| Decision use | evidence_dimension_ids, alternatives_compared, owner_target_ref, decision_ref, comparison_status | COMPARABLE / NON_COMPARABLE / PARTIAL; no target means NO_APPROVED_TARGET and no PASS/FAIL |

## 4. Run-kind-specific requirements

### 4.1 DATASET_GENERATION

For execution_status EXECUTED, require these exact fields:
- generator_spec_revision;
- generator_implementation_revision;
- prng_algorithm_id and prng_version;
- seed and serialization_version;
- parameter_manifest_sha256;
- input_fixture_catalogue_revision;
- output_dataset_manifest_sha256;
- generation_environment and raw_output_refs/custody_record.

A product SUT build is NOT_APPLICABLE to a dataset-generation run. Do not report generation throughput as product workload performance unless that is a separately declared measurement objective.

### 4.2 WORKLOAD_MEASUREMENT

For execution_status EXECUTED, require these exact fields:
- sut_repository, sut_branch, sut_commit_sha, build_artifact_sha256 and runtime_version;
- architecture_profile_id, topology_revision and configuration_sha256;
- scenario_id, scenario_revision and input_dataset_manifest_sha256;
- environment, resource_budgets, concurrency and execution_parameters;
- repetitions, sample_size, metric_units, quantile_method and raw_measurement_refs.

If the SUT build/runtime identity is NOT_AVAILABLE, execution_status must remain PLANNED or NOT_EXECUTED.

### 4.3 SIMULATION

For execution_status EXECUTED, require these exact fields:
- simulator_id and simulator_implementation_revision;
- model_revision and model_parameter_manifest_sha256;
- scenario_id, scenario_revision and input_dataset_manifest_sha256;
- simulation_environment and output_artifact_sha256.

Simulation outputs must be labelled SIMULATION_ONLY. They must not be represented as measured SUT behavior or production workload evidence.

## 5. Conditional field identity

The field names above are part of this candidate schema. They must be serialized exactly; aliases or inferred defaults are not allowed. Fields not applicable to a run_kind must be explicitly NOT_APPLICABLE with a reason. Field types and units remain as stated in §§2–4 and are not an approved production contract.

## 6. Run-state invariants

1. run_kind, execution_status and review_status are separate required fields.
2. NOT_EXECUTED records contain no observed measurement values.
3. INVALIDATED records remain in the manifest and summary with reason and evidence.
4. Every numeric measurement includes a unit, method, sample size and raw evidence reference.
5. Every derived metric identifies exact raw inputs and calculation method.
6. Every required field is non-empty; use UNKNOWN, NOT_AVAILABLE or NOT_APPLICABLE with a reason.
7. NOT_APPLICABLE is permitted only when consistent with run_kind and supported by a reason.
8. Wall-clock timestamps use UTC; durations use a monotonic clock; record clock source and synchronization uncertainty.

## 7. Comparability invariants

- DATASET_GENERATION outputs are identical only when generator revision, PRNG ID/version, seed, parameter manifest, scenario revision and serialization version match.
- WORKLOAD_MEASUREMENT comparisons require matching scenario revision, dataset manifest SHA-256, parameter manifest, operation mix, concurrency profile and comparable environment/resource budgets. Otherwise NON_COMPARABLE unless explicit normalization is documented.
- SIMULATION runs are comparable only under the same simulator/model revision and equivalent inputs. They are never directly comparable to actual SUT workload measurements.
- Synthetic-only results remain SYNTHETIC_ONLY and cannot establish production workload distributions.

## 8. Digest identity separation

- SHA-256 identifies generated fixture, dataset and raw measurement content.
- Git blob SHA identifies a repository file object.
- Git commit SHA identifies a repository commit.
These values serve different purposes and must not be substituted for one another.

## 9. Current status

No generator implementation, run manifest instance, benchmark result, numeric target or architecture decision exists. All fields and validation rules remain candidate design pending review.

**End of schema candidate.**
