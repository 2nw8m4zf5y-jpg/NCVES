# ORQ-011 Workload and Quality-Attribute Evidence Acquisition Plan

**Artifact ID:** NCVES-SYS288-B007-ORQ011-WORKLOAD-EVIDENCE-PLAN-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** EVIDENCE PLAN / NOT EXECUTED / OWNER REVIEW  
**Normative effect:** NONE  
**Canonical Owner question:** ORQ-011  
**Affected requirement:** NCVES-SYS-172  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Purpose and decision boundary

Prepare an evidence acquisition plan for ORQ-011 so that the modular-monolith starting preference can be compared against viable distributed or hybrid alternatives using measured workloads, quality attributes, security boundaries, deployment constraints, team-operating assumptions and cost.

This plan does not select topology, approve technology, set numeric SLOs, change SYS-172 from SHOULD to MUST, or create an ODR decision. It defines what evidence is needed before an architecture decision can be justified.

## 2. Source baseline

- System Contract Rev0.3.0 SYS-172: “The initial implementation SHOULD be a modular monolith unless measured requirements justify distribution.” Status DRAFT / OWNER REVIEW REQUIRED.
- Roadmap Rev1.2.0 §7: modular monolith is the starting hypothesis; logical boundaries do not imply deployable services.
- Roadmap Rev1.2.0 §13: technology selection follows data volume/retention, source formats/connectors, offline/online needs, concurrency/isolation, evidence immutability/recovery, device/budget, security/privacy and extension needs.
- Roadmap Rev1.2.0 §29: compare viable alternatives; Owner approves workload-derived targets; no arbitrary SLO is invented.
- Roadmap Rev1.2.0 §30: one active subject per standard session is a conservative initial assumption; multi-subject comparison is separately scoped and requires proof of isolation and user need.
- Work-Package Model Rev0.1.0 §§2–6: explicit work-item objectives, capacity/resource budgets, safe parallelism, isolation, bounded retries, cancellation, interruption and recovery.
- Extension Model Rev0.1.0 §6: first runtime architecture is not selected; modular monolith only if measured requirements support it.
- Owner Review Question Pack Rev0.3.0 ORQ-011: workload profile, quality-attribute priorities, constraints/trade-offs, decision authority, rationale, review date and measurable reconsideration triggers.
- Architecture Decision Input Matrix Rev0.1.0 SYS-172 row: no measured workload baseline or approved architecture decision located.

## 3. Evidence dimensions

The companion CSV defines 11 evidence dimensions:
1. representative workload profiles;
2. data volume, growth and retention;
3. throughput and latency;
4. concurrency and isolation;
5. execution and resource budgets;
6. availability, failure and recovery;
7. security, privacy and trust boundaries;
8. deployment and team autonomy;
9. data locality and consistency;
10. offline/online and device constraints;
11. cost, capacity and operational burden.

Each dimension records candidate measures, sources, collection/provenance requirements, decision use and current UNKNOWN status. These are evidence dimensions, not approved performance targets.

## 4. Measurement protocol

For every measured workload, record:
- workload scenario and user outcome;
- exact dataset/source revision and data classification;
- software/build/runtime identity and configuration;
- environment, hardware/device, network and deployment topology;
- concurrency, worker count, resource budgets and queue state;
- repetitions, warm/cold state, sample size and measurement window;
- latency percentiles, throughput, utilization, failures and recovery observations where applicable;
- measurement method, raw output, digest, provenance and custody;
- uncertainty, exclusions, limitations and reproducibility instructions.

Do not compare results from different environments without recording the difference. Synthetic fixtures may validate measurement mechanics but do not establish production workload distributions.

## 5. Architecture alternatives to compare

At least:
- modular monolith as the initial hypothesis;
- one viable distributed alternative;
- one hybrid alternative where a real boundary or operating constraint supports it.

Compare on the same workload profiles and evidence:
- latency/throughput and resource efficiency;
- data consistency, locality and transaction needs;
- fault isolation and recovery;
- security/privacy and trust boundaries;
- deployment independence and team autonomy;
- operational complexity and observability;
- portability, offline/online constraints and cost;
- reversibility and migration burden.

Do not assume microservices are inherently more scalable, reliable or secure. Do not assume a modular monolith is permanently sufficient.

## 6. Reconsideration triggers

Candidate trigger categories:
- repeated measured failure to meet Owner-approved workload/quality targets in the modular monolith;
- independently justified scaling or fault-isolation boundaries;
- security/trust or data-residency boundary requiring separation;
- data locality/consistency needs not met by the current topology;
- team/deployment autonomy requirements supported by observed operating evidence;
- recovery/availability constraints requiring a distinct failure domain.

No numeric threshold is defined here. The Owner must approve measurable targets, decision authority, review cadence and reconsideration triggers before a topology decision.

## 7. Current evidence status

- Representative workload baseline: NOT ESTABLISHED.
- Measured throughput/latency: NOT COLLECTED.
- Concurrency and isolation evidence: NOT COLLECTED.
- Availability/recovery targets: NOT APPROVED.
- Security/data-locality constraints: INCOMPLETE.
- Team/deployment model: NOT ESTABLISHED.
- Cost/capacity limits: NOT APPROVED.
- Alternatives comparison: NOT EXECUTED.
- ORQ-011: NO DECISION; CANDIDATE ONLY.
- SYS-172: SHOULD preserved; no topology accepted.

## 8. Non-interference

No numeric SLO, threshold, technology, database, deployment model, module boundary, ODR decision, Gate or implementation authorization is created. No change to System Contract, Roadmap or protected branches.

**End of plan.**
