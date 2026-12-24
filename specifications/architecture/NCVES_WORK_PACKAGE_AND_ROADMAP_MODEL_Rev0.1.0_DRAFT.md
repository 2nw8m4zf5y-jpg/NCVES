# NCVES Roadmap and Work-Package Model

**Document ID:** NCVES-STD-WP-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Purpose

Define how NCVES converts research intent into finite, dependency-aware work packages. Roadmap, phase, gate, milestone, work item, activation, run and deliverable are distinct objects.

## 2. Work-item contract

Every WorkItem must contain:
- stable roadmap-qualified ID and revision;
- objective and bounded scope;
- accountable role and permitted executor;
- prerequisites and dependency edges;
- entry criteria and required inputs;
- deliverable definition;
- acceptance criteria and verification method;
- evidence required for closure;
- stopping rule, retry limit and escalation path;
- risk/uncertainty/impact and priority rationale;
- state history, blocker and recovery path;
- source contract and roadmap revisions.

An item without a measurable exit criterion is not ready for activation.

## 3. Dependency graph

Dependencies form a directed graph. The validator must:
- verify all endpoints exist;
- reject self-dependencies;
- detect cycles;
- distinguish hard prerequisites from advisory relations;
- calculate critical path only from declared duration/capacity data;
- preserve dependency changes as events;
- report blocked descendants when a prerequisite fails.

No scheduling estimate is invented where effort data is absent.

## 4. Work-package activation

Activation creates an immutable WorkPackageActivation record binding:
- selected work item IDs and exact revisions;
- source baseline and requirement baseline;
- dependencies and dependency graph revision;
- assigned roles and capability grants;
- concurrency and resource budgets;
- deadlines, retry and cancellation policy;
- stop conditions and escalation owner;
- expected outputs and evidence requirements.

A plan is not an activation. A scheduled item is not an executed item. A completed work item is not independently accepted.

## 5. Safe parallelism and capacity

Parallel execution is permitted only where:
- dependencies are satisfied;
- workspaces/data are isolated;
- write conflicts are prevented or resolved;
- resource and rate budgets are explicit;
- evidence and event ordering remain attributable;
- cancellation and recovery are defined.

Default to sequential execution when isolation is unknown. A scheduler must not exceed owner-approved capacity limits.

## 6. Retry, interruption and closure

Retries are bounded by error class and idempotency. Same idempotency key/same payload may reference the prior logical operation; same key/different payload is rejected. Interrupted tasks retain completed durable evidence and mark incomplete steps. Closure requires every exit criterion to have an evidence reference or an authorized NOT_APPLICABLE disposition.

## 7. Prioritization

Priority may consider impact, risk, uncertainty, dependencies, urgency, effort and cost. The score and weights must be versioned and explainable. The system must not hide critical low-probability hazards behind a simple weighted average.

## 8. Requirement and roadmap trace

Primary requirements: NCVES-SYS-072–081 and NCVES-SYS-271–285.  
Primary work items: PH-04-WI-001 through PH-04-WI-006.  
Related gates: NCVES-GATE-04 and NCVES-GATE-07.

**Status:** DRAFT / NOT EXECUTED / OWNER REVIEW REQUIRED.