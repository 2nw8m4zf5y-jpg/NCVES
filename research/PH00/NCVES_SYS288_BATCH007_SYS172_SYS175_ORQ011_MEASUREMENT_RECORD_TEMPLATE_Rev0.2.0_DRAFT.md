# ORQ-011 Workload Measurement Record Template

**Artifact ID:** NCVES-SYS288-B007-ORQ011-MEASUREMENT-RECORD-TEMPLATE-001  
**Revision:** Rev0.2.0 DRAFT  
**Status:** TEMPLATE / NOT EXECUTED / NON-NORMATIVE  
**Canonical Owner question:** ORQ-011  
**Affected requirement:** NCVES-SYS-172

> Copy this template for each measurement run. Do not fill unknown fields with estimates. Use UNKNOWN, NOT_AVAILABLE or NOT_APPLICABLE with a reason. This template defines no acceptance threshold.

## 1. Record identity and scope

- Local measurement record ID and revision:
- Run status: PLANNED / NOT_EXECUTED / EXECUTED / INVALIDATED / REVIEWED
- Scenario ID/revision and scenario-matrix Git blob SHA:
- Workload evidence plan revision:
- Architecture profile and topology/configuration revision:
- Objective, decision question, scope and exclusions:
- Owner decision/target reference, if any:

## 2. Exact inputs and provenance

- Scenario matrix Git blob SHA:
- Dataset manifest SHA-256:
- Generator specification/implementation revision:
- PRNG algorithm ID/version, seed and serialization version:
- Parameter manifest SHA-256:
- Source fixture catalogue revision:
- Dataset object counts and byte sizes:
- Raw artifact refs and content SHA-256 digests:
- Known omissions and limitations:

## 3. System and environment identity

- Repository, branch, commit SHA:
- Build artifact SHA-256 and runtime version:
- Configuration/policy/schema versions and digest:
- Hardware/device, CPU, memory bytes, storage bytes:
- OS/container/runtime versions:
- Network profile, external dependencies and region:
- Data store/index/cache versions:
- Clock source and synchronization uncertainty:
- If build/runtime is unavailable, record NOT_AVAILABLE; the run cannot be EXECUTED.

## 4. Workload and execution controls

- User/actor/session/subject counts and isolation model:
- Input size/data shape and operation mix:
- Concurrency/worker count and schedule:
- Resource budgets and enforcement source:
- Retry/idempotency/cancellation settings:
- Warm/cold cache state:
- Started/ended UTC timestamps:
- Monotonic duration and measurement window (nanoseconds):
- Repetitions and sample size:
- Fault injection profile and deviations:

## 5. Measurements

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

## 6. Analysis and uncertainty

- Raw observations and calculation method:
- Variance/confidence/uncertainty:
- Outliers and treatment:
- Failed/excluded/invalidated runs with reasons:
- Alternative explanations:
- What the run does NOT establish:

## 7. Evidence and review

- Raw log/artifact locations and SHA-256 digests:
- Git blob/commit SHAs where repository files are cited:
- Custody/read-back record:
- Independent expected-result or measurement review:
- Reviewer and independence disclosure:
- Findings, limitations and review status:

## 8. Decision-use boundary

- ORQ-011 evidence dimensions informed:
- Architecture alternatives compared under equivalent conditions:
- Comparison status: COMPARABLE / NON_COMPARABLE / PARTIAL:
- Synthetic-only, exploratory or representative evidence classification:
- Owner-approved target/trigger reference:
- If none exists: NO APPROVED THRESHOLD; NO ARCHITECTURE PASS/FAIL.

**No topology decision is made by completing this record.**
