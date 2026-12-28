# ORQ-011 Workload Measurement Record Template

**Artifact ID:** NCVES-SYS288-B007-ORQ011-MEASUREMENT-RECORD-TEMPLATE-001  
**Revision:** Rev0.5.0 DRAFT  
**Status:** TEMPLATE / NOT EXECUTED / NON-NORMATIVE  
**Canonical Owner question:** ORQ-011  
**Affected requirement:** NCVES-SYS-172

> Copy this template for each run. Do not estimate unknown values. Use UNKNOWN, NOT_AVAILABLE or NOT_APPLICABLE with a reason. This template defines no acceptance threshold.

## 1. Identity and lifecycle

- run_id:
- run_revision:
- schema_revision:
- run_kind: DATASET_GENERATION / WORKLOAD_MEASUREMENT / SIMULATION
- execution_status: PLANNED / NOT_EXECUTED / EXECUTED / INVALIDATED
- review_status: NOT_REVIEWED / REVIEWED / DISPUTED
- scenario_id:
- scenario_revision:
- scenario_matrix_git_blob_sha:
- profile_id:
- profile_revision:
- parameter_manifest_sha256:

## 2. Dataset and generator identity

- input_fixture_catalogue_revision:
- input_dataset_manifest_sha256:
- output_dataset_manifest_sha256:
- output_object_counts:
- output_byte_sizes:
- content_digest_algorithm:
- content_digest_set:
- dataset_classification: SYNTHETIC_ONLY / SIMULATION_ONLY / OTHER
- generator_spec_revision:
- generator_implementation_revision:
- prng_algorithm_id:
- prng_version:
- seed:
- serialization_version:

## 3. System identity (WORKLOAD_MEASUREMENT only)

- sut_repository:
- sut_branch:
- sut_commit_sha:
- build_artifact_sha256:
- runtime_version:
- architecture_profile_id:
- topology_revision:
- configuration_sha256:
- If SUT build/runtime is unavailable, execution_status cannot be EXECUTED.

## 4. Simulator identity (SIMULATION only)

- simulator_id:
- simulator_implementation_revision:
- model_revision:
- model_parameter_manifest_sha256:
- output_artifact_sha256:
- dataset_classification=SIMULATION_ONLY:
- Do not describe simulation as measured SUT behavior.

## 5. Environment and execution controls

- host_device:
- os_version:
- cpu_profile:
- memory_bytes:
- storage_bytes:
- network_profile:
- region:
- dependency_versions:
- clock_source:
- clock_sync_uncertainty:
- started_at_utc:
- ended_at_utc:
- duration_monotonic_ns:
- measurement_window_ns:
- resource_budgets:
- concurrency:
- worker_count:
- execution_parameters:
- repetitions:
- sample_size:
- warm_cold_state:

## 6. Measurements (WORKLOAD_MEASUREMENT only)

Record observed values, units, method and raw evidence reference:
- throughput_value:
- throughput_unit:
- latency_observations:
- latency_percentiles:
- quantile_method:
- queue_depth:
- resource_usage:
- failure_records:
- retry_records:
- cancellation_records:
- recovery_observations:
- integrity_results:
- raw_measurement_refs:

For DATASET_GENERATION or SIMULATION, state NOT_APPLICABLE for product workload metrics and explain.

## 7. Provenance, analysis and review

- raw_log_refs:
- raw_output_refs:
- output_refs:
- digest_algorithm:
- digest_list:
- custody_record:
- measurement_method:
- reviewer:
- uncertainty:
- exclusions:
- deviations:
- alternative_explanations:
- limitations:
- evidence_dimension_ids:
- alternatives_compared:
- owner_target_ref:
- decision_ref:
- comparison_status: COMPARABLE / NON_COMPARABLE / PARTIAL

**No topology decision is made by completing this record.**
