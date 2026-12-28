# ORQ-011 Workload Measurement Record Template

**Artifact ID:** NCVES-SYS288-B007-ORQ011-MEASUREMENT-RECORD-TEMPLATE-001  
**Revision:** Rev0.4.0 DRAFT  
**Status:** TEMPLATE / NOT EXECUTED / NON-NORMATIVE  
**Canonical Owner question:** ORQ-011  
**Affected requirement:** NCVES-SYS-172

> Copy this template for each run. Do not estimate unknown values. Use UNKNOWN, NOT_AVAILABLE or NOT_APPLICABLE with a reason. This template defines no acceptance threshold.

## 1. Run identity and state

- Local run ID and revision:
- Manifest schema revision:
- Run kind: DATASET_GENERATION / WORKLOAD_MEASUREMENT / SIMULATION
- Execution status: PLANNED / NOT_EXECUTED / EXECUTED / INVALIDATED
- Review status: NOT_REVIEWED / REVIEWED / DISPUTED
- Scenario ID/revision and scenario-matrix Git blob SHA:
- Profile ID/revision and parameter manifest SHA-256:
- Objective, decision question, scope and exclusions:

## 2. Dataset and generator identity

- Input fixture catalogue revision:
- Input dataset manifest SHA-256:
- Output dataset manifest SHA-256:
- generator_spec_revision:
- generator_implementation_revision:
- prng_algorithm_id and prng_version:
- seed and serialization_version:
- Dataset object counts and byte sizes:
- Synthetic-only classification and content digest set:

## 3. System identity (WORKLOAD_MEASUREMENT only)

- sut_repository, sut_branch, sut_commit_sha:
- build_artifact_sha256 and runtime_version:
- Architecture profile/topology/configuration revision:
- Configuration/policy/schema digest:
- If SUT build/runtime is unavailable, status cannot be EXECUTED.

## 4. Simulator identity (SIMULATION only)

- simulator_id and simulator_implementation_revision:
- model_revision and model_parameter_manifest_sha256:
- Simulation-only label:
- Output artifacts and SHA-256 digests:
- Do not describe simulation as measured SUT behavior.

## 5. Environment and execution controls

- Host/device, OS, CPU, memory bytes, storage bytes:
- Network profile, region and dependencies:
- Clock source and synchronization uncertainty:
- Started/ended UTC timestamps:
- Monotonic duration and measurement window (nanoseconds):
- User/actor/session/subject counts and isolation model:
- Concurrency/worker count and schedule:
- Resource budgets and enforcement source:
- Retry/idempotency/cancellation settings:
- Warm/cold state, repetitions and sample size:
- Fault injection profile and deviations:

## 6. Measurements (WORKLOAD_MEASUREMENT only)

Record observed values, units, method and raw evidence reference:
- Throughput:
- Latency distribution (p50/p95/p99 or justified alternative):
- Quantile method and sample size:
- Queue wait/depth:
- CPU, memory, storage and network:
- External API/model usage and cost, where applicable:
- Error/failure classes, retries and cancellations:
- Recovery time and replayed/lost work:
- Evidence integrity, projection consistency and isolation:
- Operator intervention/manual steps:

For DATASET_GENERATION or SIMULATION, state NOT_APPLICABLE for product workload metrics and explain.

## 7. Evidence and analysis

- Raw log/artifact references and SHA-256 digests:
- Git blob/commit SHAs for repository artifacts:
- Derived metrics and calculation method:
- Variance/uncertainty and outlier handling:
- Failed/excluded/invalidated runs with reasons:
- Custody/read-back record:
- Reviewer, independence disclosure, findings and limitations:

## 8. Decision-use boundary

- ORQ-011 evidence dimensions informed:
- Architecture alternatives compared under equivalent conditions:
- Comparison status: COMPARABLE / NON_COMPARABLE / PARTIAL:
- Evidence class: SYNTHETIC_ONLY / SIMULATION_ONLY / OBSERVED / MEASURED:
- Owner-approved target/trigger reference:
- If none exists: NO APPROVED THRESHOLD; NO ARCHITECTURE PASS/FAIL.

**No topology decision is made by completing this record.**
