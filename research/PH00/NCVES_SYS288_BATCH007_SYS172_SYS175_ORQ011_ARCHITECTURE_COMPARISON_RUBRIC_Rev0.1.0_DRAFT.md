# ORQ-011 Architecture Comparison Rubric

**Artifact ID:** NCVES-SYS288-B007-ORQ011-COMPARISON-RUBRIC-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** ENGINEERING DESIGN / NOT ACCEPTED / NON-NORMATIVE  
**Canonical Owner question:** ORQ-011  
**Affected requirement:** NCVES-SYS-172

## 1. Purpose

Provide a repeatable, evidence-led comparison of:
- modular monolith (initial hypothesis);
- distributed architecture (candidate alternative);
- hybrid architecture (candidate alternative).

The rubric does not select a winner, assign weights, define numeric SLOs or authorize implementation.

## 2. Comparability preconditions

A comparison is valid only when:
1. the same workload scenario and dataset revision are used;
2. input mix, concurrency, resource budgets and run duration are equivalent or explicitly normalized;
3. hardware, runtime, network and storage differences are recorded;
4. each result is bound to an exact build/configuration;
5. repetitions and uncertainty are reported;
6. failed/invalid runs are preserved;
7. evidence is independently reviewable;
8. synthetic results are not presented as production distributions.

If these conditions are not met, classify the comparison as NON_COMPARABLE or PARTIAL, not PASS.

## 3. Non-weighted comparison dimensions

For each architecture profile, record evidence and limitations for:

| Dimension | Questions |
|---|---|
| Performance | Throughput, latency distribution, queueing and tail behavior under the same workload |
| Resource efficiency | CPU, memory, storage, network and external-service cost |
| Data locality and consistency | Cross-boundary reads/writes, transaction scope, ordering, projection and reconciliation |
| Concurrency and isolation | Session isolation, contention, cancellation, safe parallelism and recovery |
| Fault isolation | Failure blast radius, independent restart/recovery and evidence durability |
| Security and privacy | Trust boundaries, data residency, least privilege and secret/data exposure |
| Deployment autonomy | Independent release/scaling needs and operational coordination |
| Offline and portability | Connectivity tolerance, device constraints, export/import and vendor dependence |
| Operations | Observability, incident response, backup/restore and staffing burden |
| Complexity and reversibility | Number of moving parts, coupling, migration cost and ability to return to a simpler design |

Do not assign numeric weights or aggregate scores unless the Owner approves priorities and a scoring method.

## 4. Evidence classification

For every dimension, classify:
- MEASURED: exact run, source and environment are pinned;
- OBSERVED: a reproducible observation exists but measurement controls are incomplete;
- INFERRED: conclusion follows from explicit assumptions, not measurement;
- UNKNOWN: evidence is absent or ambiguous;
- NOT_APPLICABLE: reason is recorded and accepted for the comparison scope.

Keep synthetic-only results visibly distinct from representative or production evidence.

## 5. Reconsideration triggers

Candidate trigger categories include:
- repeated failure to meet Owner-approved workload/quality targets;
- independently justified scaling or fault-isolation boundaries;
- security/trust or data-residency separation;
- data locality/consistency constraints;
- deployment/team autonomy supported by evidence;
- recovery/availability needs that cannot be met by the simpler profile.

No numeric trigger is defined. Each trigger needs an Owner-approved measure, threshold, measurement window, decision authority and review date.

## 6. Decision record requirements

A future architecture decision should include:
- selected profile and rejected alternatives;
- exact evidence set and build/configuration pins;
- assumptions and uncertainty;
- trade-offs and reversibility;
- approved quality-attribute priorities and thresholds;
- security/privacy assessment;
- migration and rollback plan;
- authorized decision-maker, rationale and review date;
- explicit reconsideration triggers.

SYS-172's SHOULD wording remains unchanged until an authorized contract revision changes it.

## 7. Current status

- Modular monolith: starting hypothesis only; not accepted as final topology.
- Distributed/hybrid: alternatives not yet measured.
- Workload baseline: NOT ESTABLISHED.
- Numeric SLOs and weights: NOT APPROVED.
- ORQ-011: NO DECISION / CANDIDATE ONLY.
- No architecture decision, ODR or implementation authorization created.

**End of rubric.**
