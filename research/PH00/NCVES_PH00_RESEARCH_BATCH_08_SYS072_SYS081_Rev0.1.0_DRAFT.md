# NCVES PH-00 Research Batch 08 — SYS-072 through SYS-081

**Document ID:** NCVES-PH00-RESEARCH-B08-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group08-sys072-sys081-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-072 through NCVES-SYS-081 (10 requirements)

## 1. Executive conclusion

This group defines how research is converted into finite, bounded, ordered and measurable work, and how progress remains truthful when work is blocked, deferred, partially complete, retried or affected by a scope change.

The core conclusion is that a work item must be an executable unit of accountable work, not merely a title in a roadmap. Its record must define objective, scope, owner role, dependencies, entry criteria, deliverable, acceptance criteria, evidence requirement and stopping rule. The work-item record should link to the source/research items it addresses and the exact revisions of methods, requirements, scenarios and evidence that govern it.

A work-item dependency graph must be directed and validated. Cycles must be detected, but not every cycle should automatically be treated as a defect without relation-specific semantics. A genuine dependency cycle can make scheduling impossible; an explicitly justified iterative group may be manageable only if its boundary, exit condition and authority are recorded. The current requirement does not define the conditions for such exceptions, so SYS-073 is underspecified.

Prioritization should consider impact, risk, uncertainty, dependency, urgency and cost. These dimensions should be visible rather than hidden in one unexplained score. A numeric score can help sort work, but must not erase hard dependencies, safety/compliance constraints, owner decisions or the rationale behind overrides.

The roadmap must distinguish phases, gates, milestones, tasks and deliverables. A gate is a decision point with entry/exit criteria; a milestone is an observable event; a task is work to be performed; a deliverable is an output. A gate document is not evidence that the gate criteria were met. Gate completion requires a versioned evidence package tied to the exact criteria and baseline.

Stopping rules and retry limits prevent endless loops. Retries must depend on failure class and operation semantics. RFC 9110 distinguishes idempotent from non-idempotent operations and warns against automatically retrying non-idempotent requests without a safe basis. Google SRE guidance illustrates bounded retry budgets and escalation under overload; its numeric examples are context-specific, not universal NCVES settings.

Deferred work must remain visible with reason, owner, impact, review trigger and next review condition. Partial completion must be representable without making the overall session appear complete. A material scope change must trigger an impact analysis across source pins, itemization, requirements, dependencies, tests, evidence and prior decisions before the change is accepted or used as the new basis.

**Requirement-level preliminary verdicts**
- SYS-072: CONDITIONAL
- SYS-073: UNDERSPECIFIED
- SYS-074: CONDITIONAL
- SYS-075: CONDITIONAL
- SYS-076: CONDITIONAL
- SYS-077: CONDITIONAL
- SYS-078: CONDITIONAL
- SYS-079: CONDITIONAL
- SYS-080: CONDITIONAL
- SYS-081: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §8 and §8.1.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-072–SYS-081.
- Research roadmap at Batch 07 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-04 and PH-05 work items.
- PH-00 research batches 01–07, retained in the source branch history.

### 2.2 Research method

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-04 roadmap decomposition, dependency, entry/exit, prioritization and revision-history work items;
- PH-05 state, blocker, risk, owner-decision and append-only status-event work items;
- NASA Systems Engineering Handbook and NASA Work Breakdown Structure Handbook;
- IETF RFC 9110 idempotency semantics and Google SRE retry-budget guidance;
- failure modes involving circular dependencies, false gate completion, unbounded retries, hidden deferrals and stale scope.

External standards and handbooks are design references. NASA guidance is specific to NASA project governance; RFC 9110 applies to HTTP semantics; Google SRE examples are operational guidance, not universal NCVES requirements.

### 2.3 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No executable test or live work scheduler was run in this research batch.

## 3. Work-planning model

### 3.1 Work item as an accountable unit

A work item should have:
- objective and measurable intended outcome;
- scope and explicit non-scope;
- accountable owner role and escalation route;
- dependencies and dependency type;
- entry criteria and readiness evidence;
- deliverable/output contract;
- acceptance criteria and verification method;
- required evidence and its provenance;
- effort/cost/time or other relevant resource bounds;
- risk/uncertainty/impact/urgency dimensions;
- stopping rule, retry policy and escalation condition;
- current status plus append-only status history.

The owner role should be distinct from an individual assignee where organizational policy requires it. Reassignment must not erase accountability history.

### 3.2 Dependency graph

Represent dependencies as directed, typed relations. Distinguish at least:
- finish-to-start;
- start-to-start;
- finish-to-finish;
- prerequisite/evidence dependency;
- decision/approval dependency;
- resource/capacity dependency.

The exact dependency types are proposed and require owner approval. For each edge, record source task, target task, relation type, rationale, creation event and lifecycle state.

A cycle detector should identify strongly connected components and provide a concrete cycle path. The system should classify the cycle using relation semantics:
- invalid scheduling cycle;
- explicitly approved iterative loop with bounded exit criteria;
- non-dependency relation cycle that is not a scheduling defect.

Do not silently remove an edge to make the graph acyclic. The correction must be an authorized change with provenance.

### 3.3 Prioritization

The six named dimensions should be recorded separately:
- impact;
- risk;
- uncertainty;
- dependency;
- urgency;
- cost.

A scoring model may normalize or weight them, but it must publish its formula, scale, data source, owner, version and known limitations. Hard prerequisites and safety/governance gates should not be overridden by a high score. Manual overrides should record actor, reason, effect and approval basis.

### 3.4 Roadmap hierarchy

A candidate hierarchy:
- **Phase:** broad lifecycle segment with purpose and exit conditions.
- **Gate:** formal decision point with criteria and evidence package.
- **Milestone:** observable event or achieved state.
- **Task / Work Item:** bounded action with owner, dependencies and deliverable.
- **Deliverable:** identifiable output artifact/version.

These entities may be linked but must not be collapsed into one generic roadmap row. A phase can contain gates and tasks; a gate may depend on several deliverables; a milestone can be achieved by several work items.

### 3.5 Evidence-based gate completion

A gate evidence package should bind:
- gate ID and exact gate-criteria revision;
- scope and source baseline;
- required work items and their statuses;
- evidence records and exact artifact revisions;
- unresolved questions, blockers, risks and exclusions;
- verification/review records;
- owner decision and decision authority where required;
- package generation time and method/configuration.

The presence of a gate document is not evidence that the package satisfies the criteria. A gate must not be marked complete merely because its report exists or a dashboard displays a green status.

### 3.6 Stopping rules and escalation

Stopping rules should define:
- normal completion condition;
- hard stop conditions;
- resource/time/attempt budgets;
- conditions that require human/domain review;
- conditions that require owner decision;
- conditions that require independent review;
- recovery or escalation destination;
- handling of partial outputs and unresolved items.

A stopping rule should prevent endless retries and also prevent premature termination from being reported as success. The result may be completed, blocked, deferred, failed, or escalated.

### 3.7 Retry policy

Retry behavior should be driven by operation semantics and failure classification:
- transient/retryable;
- permanent/non-retryable;
- authorization/permission failure;
- invalid input/configuration;
- rate limit/overload;
- partial/unknown outcome;
- dependency unavailable;
- deterministic validation failure.

A retry record should include attempt ID, operation/idempotency key, failure class, prior outcome, delay/policy, budget remaining, result and escalation. Do not retry non-idempotent operations automatically unless a reliable idempotency or reconciliation mechanism exists. A retry limit is a control, not a promise that the next attempt will succeed.

### 3.8 Deferred and partially completed work

Deferred work is not completed, cancelled or forgotten. Preserve reason, owner, impact, review trigger, next review condition and date/event. The dashboard should display deferred items separately from completed items.

Partial completion should be represented at work-item and session levels. Completion of one deliverable or subtask must not automatically complete the parent session. Aggregate progress must show remaining, blocked, deferred and unknown work with denominators.

### 3.9 Scope-change impact analysis

A material scope change must identify affected:
- source pins and revisions;
- source itemization and item registries;
- requirements and questions;
- dependencies and work packages;
- scenarios and acceptance criteria;
- tests and test data;
- evidence, findings and prior decisions;
- gate criteria, deliverables and progress denominators.

The impact set should be generated as candidate analysis and reviewed before approval. A scope change should create a new revision/event; it must not rewrite the prior scope or silently preserve completion against obsolete criteria.

## 4. Requirement-by-requirement findings

### SYS-072 — Complete work-item definition

**Declaration:** Every work item must define objective, scope, owner role, dependencies, entry criteria, deliverable, acceptance criteria, evidence requirement and stopping rule.

**Evidence:** NASA technical planning defines the technical effort and work products needed to meet project objectives within cost, schedule and risk constraints. NASA WBS guidance decomposes total work into manageable elements and ties it to deliverables and control. Contract §8.1 and PH-04/PH-05 work items reinforce dependency, acceptance and status controls.

**Analysis:** The required fields make work bounded and assessable. A title plus assignee is not enough. Each field should have a defined schema and explicit unknown/not-applicable handling; otherwise a work item can appear complete while essential planning information is missing.

**Failure modes:** vague objective; scope without exclusions; owner role omitted; dependency listed without direction; deliverable has no acceptance criteria; stopping rule is “continue until done”; evidence requirement is unspecified.

**Proposal:** Use a versioned work-item template with mandatory fields and controlled unknown/N/A values. Link the work item to its addressed research items and downstream deliverables.

**Preliminary verdict:** CONDITIONAL. Required dimensions are named, but schemas, permitted exceptions, and acceptance semantics are not defined.

**Proposed verification:** Create valid and malformed work items; verify missing mandatory fields block READY status and N/A fields require reason/authority.

### SYS-073 — Validated directed dependency graph and cycle handling

**Declaration:** Work-item dependencies must form a validated directed graph; cycles must be detected and resolved or explicitly justified.

**Evidence:** NASA WBS/scheduling guidance models work decomposition and dependencies; NASA SE Handbook describes workflow diagrams as showing activities, dependencies and milestones. PH-04-WI-002 explicitly requires dependency graph and cycle handling.

**Analysis:** Directed edges are needed to determine prerequisite ordering. A dependency cycle may make scheduling impossible, but the requirement allows explicit justification. It does not define which cycle types may be justified, who approves them, or the required exit criteria.

**Failure modes:** cycle goes undetected; scheduler deadlocks; system deletes an edge automatically; all cycles are rejected even when the relation is not a scheduling dependency; an iterative loop has no convergence/exit condition.

**Proposal:** Validate typed dependency edges, detect strongly connected components, classify cycles, and require an approved bounded iteration model for any justified dependency cycle. Preserve the cycle and decision history.

**Preliminary verdict:** UNDERSPECIFIED. Cycle detection is required, but the semantics and authorization criteria for justified cycles are absent.

**Proposed verification:** Create acyclic graph, simple cycle, self-loop, non-dependency cycle and approved iterative cycle; verify classification and scheduling behavior.

### SYS-074 — Prioritization by impact, risk, uncertainty, dependency, urgency and cost

**Declaration:** Prioritization should consider impact, risk, uncertainty, dependency, urgency and cost.

**Evidence:** NASA technical planning establishes scope within cost, schedule and risk constraints; NASA WBS supports work decomposition and planning/control; NASA technical risk management is a separate process.

**Analysis:** The SHOULD wording permits tailoring, but a prioritization decision should still expose the dimensions considered and rationale for omitted dimensions. A single opaque score is not auditable. Dependencies may impose ordering constraints that cannot be overridden by a score.

**Failure modes:** priority equals urgency alone; high-impact blocker ranks below low-cost tasks; cost estimate is missing but treated as zero; score weights are hidden; manual override has no rationale.

**Proposal:** Record each dimension independently, publish the scoring model/version if used, and distinguish priority from dependency eligibility. Preserve manual override reasons.

**Preliminary verdict:** CONDITIONAL. The dimensions are clear, but scales, weights, data sources and override rules are unspecified.

**Proposed verification:** Compare tasks with conflicting impact/risk/cost/dependency profiles; verify transparent scoring and that hard dependencies cannot be bypassed.

### SYS-075 — Distinguish phases, gates, milestones, tasks and deliverables

**Declaration:** The roadmap must distinguish phases, gates, milestones, tasks and deliverables.

**Evidence:** NASA WBS defines product-oriented decomposition of work; NASA SE Handbook describes technical planning outputs including WBS, schedules and technical plans. The roadmap PH-04-WI-001 requires definitions for these entity classes.

**Analysis:** These concepts represent different dimensions. A phase is a lifecycle grouping; a gate is a decision; a milestone is an observable event; a task is work; a deliverable is an output. Conflating them causes false completion and ambiguous ownership.

**Failure modes:** gate treated as a document; task used as a milestone; deliverable has no producing work item; phase status inferred from one task; milestone marked complete because it was planned.

**Proposal:** Define distinct entity types and typed containment/production/decision relations. Each must have its own ID, owner/status semantics and history.

**Preliminary verdict:** CONDITIONAL. The distinction is clear, but entity schemas and relationship rules remain to be approved.

**Proposed verification:** Build a roadmap with nested phases, gates, milestones, tasks and deliverables; verify each retains separate identity and status.

### SYS-076 — Gate completion based on evidence package

**Declaration:** Gate completion must be based on an evidence package, not the existence of a gate document.

**Evidence:** NASA technical assessment and configuration management guidance distinguish technical products, evidence and decisions. PH-04 exit criteria require a finite roadmap with linked items/evidence; PH-05 requires dashboard projections to reconcile to item records.

**Analysis:** A gate document is a container or report. The evidence package must satisfy the exact gate criteria and be tied to the relevant baseline. Missing, stale, contradictory or insufficient evidence must remain visible. Gate acceptance is a decision, not an automatic inference from file existence.

**Failure modes:** empty report marks gate complete; stale evidence passes; unresolved blockers omitted; gate criteria changed after evidence collection; reviewer decision absent.

**Proposal:** Define gate package schema and gate state transitions. Require evidence-to-criterion mapping, exact artifact revisions, unresolved work and explicit decision record.

**Preliminary verdict:** CONDITIONAL. The principle is clear, but evidence package schema, sufficiency rules and decision authority need definition.

**Proposed verification:** Supply a gate document with missing evidence, stale evidence, contradictory evidence and a complete package; only the complete package plus required decision may pass.

### SYS-077 — Bounded work with stopping rules and escalation paths

**Declaration:** Work must be bounded by explicit stopping rules and escalation paths.

**Evidence:** NASA WBS decomposes work into manageable elements; NASA technical planning considers cost, schedule and risk constraints. PH-04-WI-003 defines entry, exit, acceptance and stopping criteria.

**Analysis:** A stopping rule must define when work is complete, when it must stop without success, and when it must escalate. A budget without a terminal outcome can still produce endless retries; a stop condition without escalation can leave work abandoned.

**Failure modes:** open-ended investigation; repeated attempts without budget; blocked work with no owner; resource limit reached but report says complete; escalation path points to an undefined role.

**Proposal:** Include success, failure, budget-exhaustion, uncertainty, safety/governance and escalation conditions in each work-item definition. Preserve partial outputs on stop.

**Preliminary verdict:** CONDITIONAL. Boundedness is required, but stopping-rule categories, budgets and escalation authority are not specified.

**Proposed verification:** Trigger normal completion, budget exhaustion, blocked dependency, unresolved uncertainty and governance escalation; verify truthful terminal statuses and retained evidence.

### SYS-078 — Retry limits, failure classification and recovery/escalation outcome

**Declaration:** Repeated retries must have limits, failure classification and a recovery or escalation outcome.

**Evidence:** RFC 9110 §9.2.2 distinguishes idempotent and non-idempotent operations and warns against automatic retry of non-idempotent requests without a safe basis. Google SRE guidance demonstrates per-request retry budgets and escalation to callers under overload.

**Analysis:** Retry policy must depend on failure class and operation semantics. A retry that duplicates a committed side effect can be worse than a visible failure. Numeric retry limits are context-dependent; Google SRE's example budget is not a universal NCVES setting.

**Failure modes:** retrying permanent errors; infinite retries; retries amplify overload; non-idempotent action repeated after timeout; retry budget exhausted but task remains in progress indefinitely.

**Proposal:** Define retryable failure classes, max attempts/time budget, delay policy, idempotency/reconciliation mechanism, failure terminal state and escalation route. Record every attempt.

**Preliminary verdict:** CONDITIONAL. The required controls are clear, but failure taxonomy, retry budgets and idempotency semantics need definition.

**Proposed verification:** Inject transient, permanent, rate-limit, authorization, validation and unknown-outcome failures; verify retry/stop/escalation decisions and no duplicate side effects.

### SYS-079 — Deferred work metadata and review trigger

**Declaration:** Deferred work must retain reason, owner, impact, review trigger and next review condition.

**Evidence:** NASA technical planning and risk management guidance require tracking changes and replanning; contract §9 distinguishes DEFERRED from FAILED, BLOCKED, UNKNOWN and NOT_APPLICABLE.

**Analysis:** Deferral is a controlled postponement, not completion or cancellation. The record must preserve who deferred it, why, what is affected, what event/date triggers review and what condition allows re-entry.

**Failure modes:** deferred task disappears from active dashboards; no owner; next review date missing; deferral treated as accepted waiver; impact on dependent tasks not propagated.

**Proposal:** Define a deferred-work record and state transition with reason, owner role, impact, trigger, next review condition/date, affected dependencies and reactivation criteria.

**Preliminary verdict:** CONDITIONAL. Required metadata are named, but review cadence, escalation for overdue deferrals and reactivation rules are not defined.

**Proposed verification:** Defer work with complete and incomplete metadata; advance review trigger; verify overdue items remain visible and cannot silently become completed.

### SYS-080 — Partial completion without false session completion

**Declaration:** The system must support partial completion without misrepresenting the overall session as complete.

**Evidence:** Contract §9 separates status dimensions and progress reporting; NASA project control guidance distinguishes actual performance from planned work; PH-05-WI-005 requires dashboard projections to reconcile to item records.

**Analysis:** Work-item completion, deliverable completion, gate completion and session completion are different levels. A percentage alone cannot express blocked, unknown, deferred or not-applicable items. Partial progress must be reportable while session status remains IN_PROGRESS, BLOCKED, AT_RISK or another accurate state.

**Failure modes:** all tasks complete but evidence/review outstanding; session marked complete because 90% threshold met; blocked items omitted from denominator; parent task auto-completes when one child finishes.

**Proposal:** Define aggregation rules by entity type and completion criteria. Display completed, remaining, blocked, deferred, unknown and excluded items separately; do not infer session completion from partial percentages.

**Preliminary verdict:** CONDITIONAL. The intent is clear, but aggregation and parent/child status rules need specification.

**Proposed verification:** Create mixed work states and partial deliverables; verify dashboard and session status remain accurate and cannot reach COMPLETED while required work remains unresolved.

### SYS-081 — Impact analysis for material scope changes

**Declaration:** A material scope change must trigger impact analysis for source pins, itemization, requirements, dependencies, tests, evidence and prior decisions.

**Evidence:** NASA Systems Engineering Handbook §6.2.1.2.4 addresses evaluation and impact analysis of requirement changes; contract §8.1 requires identification of affected downstream objects and reviewer inspection before approval.

**Analysis:** The listed impact domains form a dependency graph. A scope change may invalidate source baselines, itemization, requirement applicability, work dependencies, scenarios/tests, evidence, gate decisions and reports. The impact analysis should be a candidate set with rationale and confidence, then reviewed before the change is approved.

**Failure modes:** source pin changes but itemization remains accepted; requirement change does not trigger test review; old evidence remains current; prior gate decision is not reconsidered; scope change is applied before impact approval.

**Proposal:** Create a versioned change event with before/after scope, rationale, requester, impact set, evidence, reviewer, approval and resulting revalidation/reopen actions. Preserve prior decisions and baseline.

**Preliminary verdict:** CONDITIONAL. The impact domains are explicit, but materiality threshold, impact propagation algorithm and approval rules need definition.

**Proposed verification:** Change one source revision, one requirement, one acceptance criterion and one dependency separately; verify all affected downstream objects are identified and reviewed before the new scope becomes effective.

## 5. Cross-requirement risks and interactions

1. **SYS-072 / SYS-077:** A work item without a stopping rule is not bounded even if it has an owner and deliverable.
2. **SYS-073 / SYS-075:** Dependency cycles must be evaluated using task semantics; roadmap hierarchy is not itself a dependency graph.
3. **SYS-074 / SYS-073:** Priority must not override hard prerequisites.
4. **SYS-076 / SYS-080:** Gate evidence can be complete while the overall session remains partially complete.
5. **SYS-078 / SYS-077:** Retry budget exhaustion must produce a defined stop or escalation outcome.
6. **SYS-078 / SYS-031:** Unknown operation outcomes require reconciliation before non-idempotent retries.
7. **SYS-079 / SYS-080:** Deferred work remains part of visible incomplete progress unless an authorized exclusion rule applies.
8. **SYS-081 / SYS-032:** Scope-change impact analysis must preserve the prior scope and trigger revalidation/reopening as appropriate.
9. **SYS-081 / SYS-076:** A scope change may invalidate a gate evidence package or decision.
10. **SYS-072 / SYS-076:** A gate cannot be proven complete if its required work items lack deliverables or evidence.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Work-item completeness | SYS-072 | All required fields populated with valid evidence | Missing scope/owner/acceptance/stopping rule marked READY |
| Dependency graph | SYS-073 | Valid DAG and approved bounded iteration | Unjustified cycle silently scheduled |
| Prioritization | SYS-074 | Dimensions and rationale visible | Opaque score overrides prerequisite |
| Roadmap entity distinction | SYS-075 | Phase/gate/milestone/task/deliverable remain distinct | Gate document mistaken for task completion |
| Gate evidence package | SYS-076 | Exact criteria matched by evidence package and decision | File existence alone marks gate complete |
| Stop/escalation | SYS-077 | Work stops/escalates at declared condition | Unlimited work or stop without outcome |
| Retry policy | SYS-078 | Retry only eligible failures within budget | Non-idempotent retry duplicates side effect |
| Deferred work | SYS-079 | Deferral has owner/impact/review trigger | Deferred task disappears or never reviewed |
| Partial completion | SYS-080 | Mixed states accurately represented | Partial session marked complete |
| Scope impact | SYS-081 | Downstream impact identified and reviewed | Change bypasses source/evidence/test/decision review |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen work-item schema or owner-role vocabulary was found.
- No approved dependency relation taxonomy or cycle exception authority was found.
- No prioritization scales, weights, score formula or override policy was approved.
- No formal schema for phase/gate/milestone/task/deliverable was frozen.
- No gate evidence-package schema or sufficiency/acceptance policy was approved.
- No standard stop-budget or escalation matrix was found.
- No retry failure taxonomy, per-operation retry budget or idempotency policy was frozen.
- No deferral review cadence or overdue escalation policy was found.
- No parent/child progress aggregation model was approved.
- No material-scope-change threshold or automated impact-analysis oracle was approved.
- NASA and Google SRE sources are context-specific guidance; RFC 9110 is specific to HTTP semantics.
- No code, executable tests or runtime scheduling behavior was inspected in this research-only batch.

## 8. Decision record

**Decision:** Is SYS-072–SYS-081 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-04/PH-05 roadmap work items; NASA Systems Engineering Handbook; NASA Work Breakdown Structure Handbook; IETF RFC 9110; Google SRE retry guidance.

**Assumptions:** NCVES requires finite, dependency-aware work packages with truthful progress and gate decisions. This follows the contract and roadmap intent but does not choose a scheduling engine.

**Material risks:** incomplete work-item definitions; dependency deadlocks; opaque prioritization; roadmap entity conflation; document-driven false gate completion; endless research loops; duplicate side effects from retries; forgotten deferrals; false session completion; unreviewed scope changes.

**Counterevidence considered:** A lightweight task list may be sufficient for a small manual project, but it cannot reliably support the contract's gate evidence, dependency, deferral and scope-change requirements at scale. A single priority score is convenient but hides trade-offs. A fixed retry count is simple but ignores operation semantics and failure class.

**Alternative:** Begin with a typed relational work-item and dependency model, explicit status/event history, bounded retry policy and evidence-linked gate package. Introduce advanced scheduling only when measured need exists.

**Conditions to change verdict:** Owner-approved work-item and dependency schemas; cycle exception policy; transparent prioritization model; gate evidence criteria; stop/retry budgets; deferral policy; progress aggregation rules; scope-change impact criteria; representative conformance tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — NASA Systems Engineering Handbook, §6.1 Technical Planning and §6.2 Requirements Management.** https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf  
  Supports technical planning, work decomposition, schedule/resource/risk constraints, work products and replanning.
- **S-02 — NASA Work Breakdown Structure Handbook (SP-3404).** https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf  
  Defines WBS as product-oriented decomposition of project work into manageable elements for planning and control.
- **S-03 — IETF RFC 9110, HTTP Semantics, §9.2.2.** https://www.rfc-editor.org/rfc/rfc9110.html  
  Defines idempotent request semantics and cautions against automatic retries of non-idempotent operations without a safe basis.
- **S-04 — Google Site Reliability Engineering, Handling Overload.** https://sre.google/sre-book/handling-overload/  
  Provides an operational example of bounded retry budgets and escalation under overload; its specific numbers are not universal.
- **S-05 — NASA Technical Planning reference.** https://www.nasa.gov/reference/6-1-technical-planning/  
  Describes technical planning as establishing how engineering processes and work products are planned and managed.

### Applicability note

NASA planning guidance and Google SRE examples are not automatically binding on NCVES. RFC 9110 retry semantics apply directly to HTTP operations; other NCVES operations need their own idempotency and recovery contracts. All thresholds and policies require owner approval.
