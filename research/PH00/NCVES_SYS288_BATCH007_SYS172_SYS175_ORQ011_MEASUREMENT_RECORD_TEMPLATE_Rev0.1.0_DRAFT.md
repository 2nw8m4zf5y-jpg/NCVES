# ORQ-011 Workload Measurement Record Template

**Artifact ID:** NCVES-SYS288-B007-ORQ011-MEASUREMENT-RECORD-TEMPLATE-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** TEMPLATE / NOT EXECUTED / NON-NORMATIVE  
**Canonical Owner question:** ORQ-011  
**Affected requirement:** NCVES-SYS-172

> Copy this template for each measurement run. Do not fill unknown fields with estimates. Use UNKNOWN, NOT_AVAILABLE or NOT_APPLICABLE with a reason. This template defines no acceptance threshold.

## 1. Record identity and scope

- Measurement record ID: [local ID; no global ID allocation implied]
- Scenario ID and exact scenario revision:
- Workload evidence plan revision:
- Architecture profile: [MODULAR_MONOLITH_BASELINE / DISTRIBUTED_CANDIDATE / HYBRID_CANDIDATE / OTHER]
- Objective and decision question:
- Scope and explicit exclusions:
- Run status: [PLANNED / NOT_EXECUTED / EXECUTED / INVALIDATED / REVIEWED]
- Owner decision reference, if any:

## 2. Exact inputs and provenance

- Scenario matrix path, revision and Git blob SHA:
- Source/dataset manifest path, revision and Git blob SHA:
- Dataset generation method and seed, if synthetic:
- Source artifact IDs/revisions and classification:
- Dataset size/counts and measurement-time snapshot:
- Evidence links and raw-output digests:
- Known omissions or source limitations:

## 3. System and environment identity

- Product/system under test:
- Repository and branch:
- Commit/build/runtime SHA:
- Configuration/policy/schema versions:
- Hardware/device profile:
- OS/container/runtime versions:
- Network profile and external dependencies:
- Deployment topology and region/location:
- Data store/index/cache versions:
- If unavailable, state NOT_AVAILABLE and explain; do not substitute a planned build for an executed build.

## 4. Workload and execution controls

- User/actor profile:
- Session/subject count and isolation model:
- Input size and data shape:
- Operation mix and sequence:
- Concurrency/worker count:
- Resource budgets and enforcement source:
- Retry/idempotency/cancellation settings:
- Warm/cold cache state:
- Run duration and measurement window:
- Repetition count and sample size:
- Fault injection or interruption profile:
- Deviations from the scenario:

## 5. Measurements

Record observed values and units; do not invent targets.

- Throughput:
- Latency distribution (p50/p95/p99 or justified alternative):
- Queue wait/depth:
- CPU utilization:
- Memory peak/working set:
- Storage growth and I/O:
- Network throughput/egress:
- External API/model usage and cost, where applicable:
- Error/failure counts and classes:
- Retry/cancellation behavior:
- Recovery time and replayed/lost work:
- Evidence integrity and projection consistency:
- Session/data isolation observations:
- Operator intervention and manual steps:

## 6. Analysis and uncertainty

- Raw observations:
- Derived metrics and exact calculation method:
- Variance/confidence/uncertainty:
- Outliers and treatment:
- Failed or excluded runs with reasons:
- Reproducibility notes:
- Alternative explanations:
- What the run does NOT establish:

## 7. Evidence and review

- Raw log/artifact locations:
- Content digests:
- Custody/read-back record:
- Independent expected-result or measurement review:
- Reviewer and independence disclosure:
- Findings and limitations:
- Owner decision status:
- Review status: [NOT_REVIEWED / REVIEWED / DISPUTED]

## 8. Decision-use boundary

- Which ORQ-011 evidence dimension does this inform?
- Which architecture alternatives were compared under equivalent conditions?
- Is the evidence representative, synthetic-only or exploratory?
- Does it support a measured constraint or only a hypothesis?
- Is any Owner-approved target/trigger available?
- If not, state: NO APPROVED THRESHOLD; NO ARCHITECTURE PASS/FAIL.

**No topology decision is made by completing this record.**
