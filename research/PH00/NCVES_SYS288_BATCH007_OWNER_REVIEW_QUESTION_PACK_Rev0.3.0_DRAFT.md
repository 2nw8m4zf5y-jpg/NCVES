# NCVES PH-00 / FND-008 Batch007 — Owner Review Question Pack

**Artifact ID:** NCVES-FND008-B007-OWNER-QUESTION-PACK-001  
**Revision:** Rev0.3.0 DRAFT / OWNER REVIEW MATERIAL / NOT APPROVED  
**Date:** 2026-12-27  
**Scope:** SYS-151–SYS-175  
**Normative effect:** NONE  
**Decision authority:** Owner exclusively. This pack proposes questions only; it creates no decision IDs and does not modify the controlled Owner Decision Register.

## 1. Purpose

This pack consolidates the 21-row Owner Input Dependency Crosswalk and the four SYS-172–SYS-175 architecture decision inputs into fourteen grouped, bounded Owner questions. Grouping reduces duplicate decision requests; it does not merge requirements or imply that one decision must cover every SYS ID.

The pack is not an approval form and does not presume answers. The Owner may:
- answer a question and identify an authoritative policy/source revision;
- direct that an existing ODR question be extended through a controlled successor;
- require a distinct decision record;
- defer the decision and retain the affected requirements as UNKNOWN / PENDING.

No candidate ODR relationship below is a direct mapping or accepted decision.

## 2. Current governance baseline

- Controlled Owner Decision Register Rev0.1.0: 15 rows, all PENDING_OWNER_DECISION; blob `62b984a8d950c4e67fbe8ae4ff39af6be4614fda`.
- Owner Decision Reconciliation Rev0.2.0: 19 rows, including four proposal/successor candidates; none has recorded Owner disposition; blob `ff69069ec67f8850df6bf90cbdee3ef09c22923e`.
- Direct ODR `affected_requirements` references to SYS-151–SYS-171: 0/21; direct references to SYS-172–SYS-175: 0/4.
- Architecture Decision Input Matrix Rev0.1.0: four SYS-172–SYS-175 decision questions; all `NO SCOPED OWNER DECISION; PENDING`.
- Companion crosswalk: `research/PH00/NCVES_SYS288_BATCH007_OWNER_REVIEW_QUESTION_CROSSWALK_Rev0.1.0_DRAFT.csv`; 10 grouped questions covering all 21 SYS IDs.

## 3. Proposed Owner questions

### ORQ-001 — Risk acceptance and incident lifecycle
**Affected:** SYS-151, SYS-152, SYS-162  
**Candidate ODR topics:** ODR-009 (risk acceptance), ODR-014 (session interruption/recovery), adjacency only.

What risk classes, severity thresholds, affected-scope rules and residual-risk acceptance authority should govern high-impact release/acceptance decisions? Separately, what incident taxonomy, escalation, containment, evidence-preservation, notification, recovery and corrective-action lifecycle is required?

**Decision outputs needed:** risk taxonomy/thresholds; authority/delegation; incident record lifecycle; escalation and notification rules; review/expiry; accepted exceptions. ODR-014 is not an incident-response decision.

### ORQ-002 — Threat model, sensitive-data intake and classification
**Affected:** SYS-153, SYS-154, SYS-163  
**Candidate ODR topics:** ODR-005, ODR-006, ODR-007, ODR-009; adjacency only.

What system boundary, assets, actors, identities, data flows, connectors, parsers and entry points are in scope? What classification taxonomy and mixed-content rules apply, and what sensitive-data trigger/approval must occur before processing?

**Decision outputs needed:** approved scope/inventory; classification taxonomy; pre-processing gate and fail-closed behavior; exclusions; human review authority; residual-risk path.

### ORQ-003 — Identity, least privilege and session authorization
**Affected:** SYS-155, SYS-157  
**Candidate ODR topics:** ODR-004, ODR-006, ODR-015; adjacency only.

What identity classes, roles, operations, objects, contexts, privileged actions, service identities and delegation rules are authorized? What default behavior applies to missing, ambiguous, expired or revoked permissions, and what session expiry/revocation bounds and test denominator are required?

**Decision outputs needed:** role/action/object/context matrix; privileged-operation catalogue; service identity rules; session lifecycle; positive/negative test coverage; expiry/revocation policy.

### ORQ-004 — Secret handling and evidence integrity/trust
**Affected:** SYS-156, SYS-158  
**Candidate ODR topics:** ODR-005, ODR-006, ODR-014; adjacency only.

Which secret classes and artifact surfaces are in scope, what detection/redaction/rotation/exception rules apply, and what trust model governs evidence immutability, digest baselines, custody, status invalidation and recovery?

**Decision outputs needed:** secret taxonomy and surface inventory; exception authority/expiry; evidence integrity model; trusted baseline/custody; invalidation/recovery policy.

### ORQ-005 — Untrusted external content, supply-chain inventory and approved services
**Affected:** SYS-159, SYS-160, SYS-165  
**Candidate ODR topics:** ODR-005, ODR-006, ODR-013; adjacency only.

Which external documents, pages, tool outputs, models and connectors are untrusted? What embedded-instruction isolation and action-scope rules apply? Which dependencies, extensions, parsers and connectors must be inventoried? Which providers/services/destinations are approved for which data classes and purposes?

**Decision outputs needed:** external-content trust policy; action authorization boundary; inventory/SBOM scope; vulnerability freshness; approved service registry; egress rules.

### ORQ-006 — Risk-proportionate security testing
**Affected:** SYS-161  
**Candidate ODR topics:** ODR-006, ODR-009; adjacency only.

Which components and entry points are critical, what security test classes and depth are required by risk tier, which exclusions are permitted, who independently reviews coverage, and what changes trigger retesting?

**Decision outputs needed:** risk tiers; required test classes; coverage denominator; exclusion/waiver authority; retest triggers; independent reviewer role.

### ORQ-007 — Public disclosure and publication authorization
**Affected:** SYS-164  
**Candidate ODR topic:** ODR-005; adjacency only.

Who may authorize public disclosure, which exact artifact/tree/revision and external assets must be bound to approval, what destinations are allowed, and how is the final publication compared with the approved set?

**Decision outputs needed:** disclosure authority; exact artifact-set identity; destination/scope; approval expiry/conditions; pre-publication evidence.

### ORQ-008 — Purpose limitation, retention and deletion propagation
**Affected:** SYS-166, SYS-167, SYS-168  
**Candidate ODR topics:** ODR-005, ODR-007, ODR-008; adjacency only.

What research purposes and field-level necessity rules apply? What retention triggers, periods and disposal actions govern each object class? How must deletion propagate across replicas, caches, exports, backups and processors, including legal holds and restore suppression?

**Decision outputs needed:** purpose/necessity matrix; retention schedule; deletion propagation model; legal-hold authority; processor/copy evidence; limitations disclosure.

### ORQ-009 — Provenance, intellectual property and license compatibility
**Affected:** SYS-169, SYS-170  
**Candidate ODR topics:** ODR-005, ODR-006, ODR-013; adjacency only.

What provenance records are required for sources, datasets, dependencies, derivatives and generated artifacts? What license/rights evidence and distribution/linking model must be reviewed before use, bundling or redistribution?

**Decision outputs needed:** provenance schema; rights/license evidence; attribution/notices; distribution model; qualified legal/IP review authority; unresolved-rights handling.

### ORQ-010 — Data residency, processors and cross-border transfer
**Affected:** SYS-171  
**Candidate ODR topics:** ODR-006, ODR-013; adjacency only.

What deployment locations, support/backup/telemetry access, processor/subprocessor chain and transfer routes are in scope, and which qualified legal/privacy review determines applicable residency and cross-border obligations?

**Decision outputs needed:** deployment/data-flow facts; jurisdiction/transfer assessment; processor register; contract review authority; retention/access constraints.

### ORQ-011 — Architecture topology and workload decision
**Affected:** SYS-172  
**Candidate ODR topic:** ODR-PH00-011 (product success measures), adjacency only; no direct architecture decision exists.

What representative NCVES workloads, service objectives, security boundaries, deployment constraints, team-operating assumptions and cost limits must be used to compare the modular-monolith starting preference with viable distributed or hybrid alternatives? Who is authorized to approve the architecture decision, and what measurable evidence should trigger reconsideration?

**Decision outputs needed:** workload profile; quality-attribute priorities; constraints and trade-offs; decision authority; rationale; review date; measurable reconsideration triggers. Preserve SYS-172's SHOULD wording; do not convert it to MUST or select topology without evidence.

### ORQ-012 — Logical-module population and hierarchy
**Affected:** SYS-173  
**Candidate ODR topic:** none identified; ODR-PH00-011 is not a module-population decision.

Should the 13 modules named in Roadmap §7 be treated as the top-level logical modules, with the five additional Contract §14.1 entries classified as subordinate or cross-cutting responsibilities, or should another explicit hierarchy be adopted? The five entries are Capability Registry; Executable Function Registry; Function Dispatcher and Bounded Execution Runtime; Work-Package Scheduler and Invocation Ledger; Operational Monitoring and Recovery Control. The current drafts do not establish their parent/child classification.

**Decision outputs needed:** approved module population and hierarchy; stable module identity approach; parent/child or cross-cutting classification; accountable authority; explicit exceptions. No module ID or hierarchy is assigned by this pack.

### ORQ-013 — Generic module-to-module contracts
**Affected:** SYS-174  
**Candidate ODR topic:** none identified.

What minimum contract must every in-scope module edge declare and enforce? How should interface versions, compatibility, deprecation/migration, authorization/data scope, timeout/retry/idempotency, failure behavior and observability be handled? What negative controls must prevent access to undocumented internal state?

**Decision outputs needed:** complete edge inventory; generic contract schema; version/compatibility policy; enforcement and negative-test expectations; exception authority. Specialized adapter, extension and executable-function contracts must not be presumed to cover all core module edges.

### ORQ-014 — Authoritative data ownership and transaction semantics
**Affected:** SYS-175  
**Candidate ODR topic:** none identified.

How should authoritative aggregates/entities/fields be mapped to logical modules, and what commands or roles may write them? What transaction, consistency, concurrency, idempotency, conflict, retry, compensation, replay and reconciliation semantics are required to prevent competing sources of truth?

**Decision outputs needed:** aggregate/entity/field-to-module authority map; write permissions; transaction and consistency boundaries; concurrency/version rules; conflict adjudication and reconciliation. Multiple handlers may remain permissible where one authoritative source of truth and explicit transaction/conflict semantics are preserved; no single-code-writer rule is presumed.

## 4. Decision record requirements

For every Owner answer that is intended to become authoritative, the controlled record should identify, through the approved governance process:
1. exact decision question and affected SYS IDs;
2. decision outcome and rationale;
3. accountable authority and any delegated roles;
4. source policy/contract revision and effective date;
5. scope, exclusions and assumptions;
6. thresholds, taxonomies or enumerated values where applicable;
7. evidence supporting the decision;
8. review date, expiry or change trigger;
9. consequences for acceptance criteria, Oracle expected results, fixtures and test coverage.

If the Owner defers or declines a decision, the affected fields remain UNKNOWN / PENDING. No default threshold, legal jurisdiction, data class, provider, retention period or role policy is inferred.

## 5. Governance safeguards

- This pack does not create ODR-016–ODR-025 or any other decision ID.
- Candidate ODR references are topic adjacency only.
- No existing ODR `affected_requirements` field is changed.
- No SYS requirement, acceptance criterion, WI, gate, phase, owner or risk field is changed.
- No Oracle registry instance or test case is created from this pack.
- The pack does not authorize implementation, test execution, PH-01, Batch008/009, merge or release.
- The Owner retains exclusive authority to accept, reject, defer, split, merge or redirect the questions.

## 6. Status

- Owner questions prepared: 14 grouped questions.
- SYS coverage: 25/25.
- Direct controlled ODR links: 0/25.
- Candidate adjacent ODR links: non-normative only.
- Owner decisions: NOT RECORDED.
- Pack status: DRAFT / NOT APPROVED.
- Normative effect: NONE.

**Supersedes for current navigation:** Rev0.1.0 (immutable historical snapshot).  
**Supersedes for current navigation:** Rev0.2.0 (immutable historical snapshot).  
**End of Rev0.3.0 DRAFT.**


## 7. Session052 correction — companion crosswalk revision

Rev0.2.0 correctly introduced ORQ-011 through ORQ-014 but retained a stale pointer to the 10-question Rev0.1.0 companion crosswalk. This successor points to crosswalk Rev0.2.0, which contains all 14 grouped questions and covers SYS-151–SYS-175. No question disposition, Owner decision or normative state changes.
