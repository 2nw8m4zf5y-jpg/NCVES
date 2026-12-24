# NCVES PH-00 Research Batch 15 — SYS-287 through SYS-289

**Document ID:** NCVES-PH00-RESEARCH-B15-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group15-sys287-sys289-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-287 through NCVES-SYS-289 (3 PH-00 candidate requirements)

## 1. Executive conclusion

This group closes a critical requirements-engineering gap in the PH-00 scope: the system must not approve a requirements baseline until individual requirements are atomic enough to verify, carry the necessary acceptance attributes, and derive from a reviewed stakeholder-needs model and concept of operations (ConOps).

The central distinction is that “atomic” does not mean “one short sentence” or mechanically splitting every conjunction. A requirement should express one principal obligation. A bounded set of inseparable conditions may remain together when they are necessary to define one behavior and share one verification decision. If clauses can independently pass/fail, have different owners, or require different verification methods, they should normally be separated and linked.

Every requirement must be precise, unambiguous, complete, feasible, traceable and verifiable. Terms such as “easy,” “sufficient,” “adequate,” “appropriate” or “where necessary” need explicit criteria or a documented applicability rule. Each requirement record must preserve its rationale, source/stakeholder origin, accountable owner, priority, risk/criticality, applicability, verification method, measurable acceptance criterion, validation method where applicable and change history.

A requirement baseline cannot be derived from a list of statements alone. It needs a reviewed stakeholder-needs model and ConOps that describe actors, goals, operating context, assumptions, external dependencies, normal flows, degraded modes and retirement conditions. NASA guidance describes ConOps as an early operational view that spans normal and off-nominal operation through disposal and helps expose human/system responsibilities, interfaces and operational constraints. Requirements validation then checks whether the documented requirements express stakeholder intent and intended use; it is distinct from verifying whether an implementation meets the requirements.

**Requirement-level preliminary verdicts**
- SYS-287: CONDITIONAL
- SYS-288: CONDITIONAL
- SYS-289: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `PROPOSED`, `DRAFT_INPUT_ONLY` and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §35.1–§35.3.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-287–SYS-289.
- PH-00 scope reconciliation, branch `research/ncves-ph00-scope-reconciliation-20261224`.
- PH-00 candidate mapping: SYS-287–SYS-289 are mapped to PH-00, PH-02, PH-04 and PH-12.

### 2.2 Research questions

- RQ-01: What makes an individual requirement atomic without over-fragmenting inseparable behavior?
- RQ-02: What quality attributes make requirements precise, complete, feasible and verifiable?
- RQ-03: Which attributes must be present in a requirement baseline record?
- RQ-04: What must a stakeholder-needs model contain?
- RQ-05: What must a ConOps contain before a system-level baseline is approved?
- RQ-06: How should stakeholder validation, requirements verification and baseline approval remain distinct?

### 2.3 Research method and sources

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-00, PH-02, PH-04 and PH-12 work-item mappings;
- NASA Software Engineering Handbook SWE-051 Requirements Analysis;
- NASA Software Engineering Handbook SWE-055 Requirements Validation;
- NASA Systems Engineering Handbook §4.1 Stakeholder Expectations Definition;
- NASA Systems Engineering Handbook §4.2 System Design Processes;
- ISO/IEC/IEEE 29148:2018 public preview and scope material.

NASA sources are engineering guidance for NASA projects and require tailoring. ISO/IEC/IEEE 29148 is an international requirements-engineering standard; only public preview/definition material was inspected here, not the full normative text. None of these sources automatically makes a candidate NCVES requirement approved.

### 2.4 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No stakeholder interviews, ConOps workshop, requirements inspection, baseline approval or implementation was performed in this research batch.

## 3. Requirements-engineering model

### 3.1 Atomicity and bounded inseparable obligations

A requirement should express one principal obligation with an identifiable subject and required behavior. Do not equate atomicity with a one-clause grammar rule. Keep multiple clauses together only when they are inseparable parts of one behavior and share the same scope, owner and verification decision.

Split a requirement when:
- clauses can independently pass or fail;
- clauses have different subjects, actors or triggers;
- clauses require different verification methods or acceptance criteria;
- one clause can change without changing the others;
- a failure in one clause should not obscure the status of another.

A compound requirement may remain one item when its clauses jointly define a single necessary behavior, such as a bounded transaction with one invariant. Record the decomposition rationale either way.

### 3.2 Requirement quality

Each requirement should be:
- necessary and aligned to a stakeholder need or higher-level requirement;
- singular or explicitly bounded;
- complete, with conditions and exceptions stated;
- precise and unambiguous;
- feasible within the operating environment and constraints;
- verifiable by at least one identified method;
- traceable to its source and derived children;
- consistent with the rest of the requirement set;
- maintainable without unnecessary coupling.

Avoid unverifiable adjectives and undefined terms. If a qualitative term is necessary, define its measurable or reviewable criterion, context and decision authority.

### 3.3 Requirement baseline attributes

Each baseline record should contain:
- stable requirement ID and exact statement;
- rationale;
- source/stakeholder origin and parent/derived traceability;
- accountable owner;
- priority;
- risk/criticality and rationale;
- applicability and conditions;
- verification method;
- measurable acceptance criterion;
- validation method where applicable;
- change history and current revision;
- lifecycle/status and approval authority.

Unknown or pending attributes must remain explicit. Do not silently substitute defaults or infer an owner, criticality or acceptance criterion.

### 3.4 Stakeholder-needs model

The stakeholder-needs model should identify:
- stakeholder groups and roles;
- goals, needs, constraints and concerns;
- operating context and intended outcomes;
- relative priority and conflicts;
- source/origin of each need;
- assumptions and unresolved questions;
- accountable stakeholder/owner;
- validation method and review evidence;
- links from needs to ConOps scenarios and requirements.

Stakeholder needs are not automatically system requirements. They must be analyzed, reconciled, allocated and validated before being baselined as requirements.

### 3.5 Concept of Operations (ConOps)

Before a system-level requirement baseline is approved, the ConOps should describe:
- actors and responsibilities;
- user/system goals and expected outcomes;
- operating environment and context;
- assumptions and constraints;
- external systems, interfaces and dependencies;
- normal workflows and scenarios;
- alternate, degraded and failure modes;
- human/system decision boundaries;
- maintenance, support and recovery;
- lifecycle stages and retirement/disposal conditions.

The ConOps should include operational scenarios that expose human interaction, external interfaces, state transitions and off-nominal behavior. A happy-path diagram alone is insufficient.

### 3.6 Verification, validation and baseline approval

Keep three questions separate:
- Requirements validation: do these requirements represent the right system and stakeholder intent?
- Requirements verification: are the requirement statements well-formed and testable against their defined criteria?
- Baseline approval: has the authorized owner accepted this exact revision and its unresolved assumptions, risks and conditions?

A reviewed ConOps and stakeholder-needs model are inputs to requirements validation. The baseline approval record should identify exact revision, scope, decision authority, rationale, conditions and effective status.

## 4. Requirement-by-requirement findings

### SYS-287 — Atomic and verifiable requirements

**Declaration:** Every normative requirement MUST express one principal obligation or a clearly bounded set of inseparable obligations, identify its subject and required behavior, and avoid undefined terms, hidden conditions and unverifiable adjectives.

**Evidence:** NASA SWE-051 analyzes requirements for correctness, consistency, clarity, completeness, traceability, feasibility, verifiability and maintainability. It describes clarity as precise, unequivocal and unambiguous, and verifiability as having a feasible technique such as test, demonstration, inspection or analysis. ISO/IEC/IEEE 29148 defines a requirement as a precise and unambiguous expression of need and constraints.

**Analysis:** Atomicity is a verification and change-control property, not merely a sentence-length rule. The requirement should be decomposed when its clauses can be independently satisfied, assigned or changed. However, over-splitting can destroy one behavior's necessary context and create artificial traceability. The criterion should be independent disposition and verification, not punctuation.

**Failure modes:** multiple independent obligations hidden in one statement; vague adjectives; omitted conditions; compound requirement with contradictory clauses; over-fragmented statements that no longer express one complete behavior.

**Proposal:** Apply an atomicity inspection checklist: principal obligation, subject, behavior, conditions, observable outcome, independent pass/fail, owner and verification method. Record why a multi-clause statement remains inseparable.

**Preliminary verdict:** CONDITIONAL. The requirement is well-directed, but the exact decomposition rule and treatment of inseparable obligations need owner-approved criteria.

**Proposed verification:** Review atomic, compound-but-inseparable, and compound-independent examples; verify only the latter are split and all resulting requirements remain traceable.

### SYS-288 — Requirement acceptance attributes

**Declaration:** Every requirement baseline record MUST include rationale, source/stakeholder origin, accountable owner, priority, risk/criticality, applicability, verification method, measurable acceptance criterion, validation method where applicable and change history.

**Evidence:** NASA SWE-051 requires analysis of requirement quality and traceability. NASA SWE-055 requires stakeholder-oriented validation with objective evidence. ISO/IEC/IEEE 29148 public preview defines requirements management as identifying, documenting, maintaining, communicating, tracing and tracking requirements through the lifecycle.

**Analysis:** The attributes make a requirement governable and verifiable. They should be fields in a typed baseline record, not scattered prose that cannot be queried. Priority and risk/criticality are distinct: priority is ordering/importance, while criticality reflects consequence/risk. Applicability needs an explicit basis and cannot be left as an unreviewed assumption.

**Failure modes:** no source or rationale; owner assigned by guess; priority confused with criticality; acceptance criterion qualitative; verification method omitted; validation method absent without reason; change history overwritten.

**Proposal:** Require all listed fields before baseline eligibility. Allow explicit NOT_APPLICABLE only with rationale and authority. Allow UNKNOWN/PENDING only before approval; unresolved mandatory attributes block approval.

**Preliminary verdict:** CONDITIONAL. Required attributes are explicit, but allowed null/unknown states, field definitions, owner assignment and acceptance-readiness rules need definition.

**Proposed verification:** Create complete and incomplete requirement records; verify missing mandatory attributes block baseline approval and NOT_APPLICABLE requires a rationale.

### SYS-289 — Stakeholder needs and operational concept before baseline approval

**Declaration:** Before a system-level requirement baseline is approved, NCVES MUST maintain a reviewed stakeholder-needs model and concept of operations describing actors, goals, operating context, assumptions, external dependencies, normal flows, degraded modes and retirement conditions.

**Evidence:** NASA SEH §4.1 describes ConOps as an early high-level operational view and calls for nominal and off-nominal scenarios across the lifecycle through disposal. NASA SEH §4.2 identifies baselined stakeholder expectations and baselined ConOps as inputs to system requirements work. NASA SWE-055 describes requirements validation as confirming that requirements meet customer/stakeholder needs and intended use.

**Analysis:** Requirements written without a reviewed operational concept risk encoding only the development team's assumptions. The ConOps should expose actors, external dependencies, human/system responsibility, normal and degraded behavior, maintenance and retirement. Stakeholder needs should be validated and traceable to the requirements that satisfy them.

**Failure modes:** only happy path modeled; external dependencies omitted; no retirement conditions; actor roles unclear; requirements have no stakeholder origin; unresolved stakeholder conflicts hidden; ConOps reviewed after baseline approval.

**Proposal:** Make a reviewed stakeholder-needs model and ConOps explicit baseline-entry criteria. Require scenario coverage for normal, alternate, degraded, failure/recovery and retirement conditions, with stakeholder review evidence.

**Preliminary verdict:** CONDITIONAL. The required ConOps content is clear, but stakeholder model schema, review authority, scenario coverage and unresolved-conflict rules need definition.

**Proposed verification:** Present a system with multiple actors, external services, degraded operation and retirement; verify the ConOps and stakeholder-needs model capture all required aspects before baseline approval is enabled.

## 5. Cross-requirement risks and interactions

1. **SYS-287 / SYS-288:** Atomicity and acceptance attributes must be assessed together; splitting a requirement must preserve rationale, owner, source and traceability.
2. **SYS-287 / SYS-289:** Requirement quality must be judged against operational scenarios, not only grammar.
3. **SYS-288 / SYS-289:** Stakeholder origin, rationale, applicability and validation method depend on the needs model and ConOps.
4. **SYS-289 / SYS-023:** Owner approval must bind to a baseline whose stakeholder-needs model and ConOps have been reviewed.
5. **SYS-289 / SYS-120:** Critical requirements cannot be mapped to valid verification criteria until stakeholder needs and operating context are known.
6. **SYS-289 / SYS-134 / SYS-135:** User validation and operational end-to-end testing need representative ConOps scenarios.
7. **SYS-287 / SYS-121:** Critical claims and requirements both need falsifiable, testable statements and discriminating evidence.
8. **SYS-288 / SYS-136:** Acceptance criteria and applicability must be pinned to the exact baseline revision and test context.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Atomicity inspection | SYS-287 | One principal obligation or documented inseparable set | Independent pass/fail clauses remain hidden in one requirement |
| Clarity/verifiability | SYS-287 | Subject, behavior, conditions and observable criterion present | Undefined adjective or hidden condition accepted |
| Attribute completeness | SYS-288 | All mandatory attributes populated and traceable | Missing owner/source/criterion or change history still baseline-eligible |
| Priority/criticality distinction | SYS-288 | Separate fields with rationale | One field copied into the other without analysis |
| Stakeholder-needs traceability | SYS-289 | Stakeholder needs linked to ConOps scenarios and requirements | Requirement has no source or stakeholder origin |
| ConOps scenario coverage | SYS-289 | Normal/degraded/external/retirement scenarios reviewed | Happy path only; retirement/external dependencies absent |
| Baseline-entry gate | SYS-289 | Reviewed needs model and ConOps precede approval | Baseline approved before required reviews |

A complete acceptance plan must add exact requirement examples, review rubrics, stakeholder roles, scenario set, reviewer qualifications and approval records before execution.

## 7. Research limitations and unresolved decisions

- No owner-approved atomicity/decomposition rubric was found.
- No approved requirement-field schema, enum vocabulary or mandatory/optional field policy was found.
- No approved priority scale or risk/criticality scale was found.
- No stakeholder taxonomy, needs-model schema or conflict-resolution authority was frozen.
- No ConOps template or minimum scenario coverage policy was approved.
- No baseline-entry checklist links the reviewed needs model and ConOps to owner acceptance.
- Full ISO/IEC/IEEE 29148 normative text was not inspected; only public preview/definitions were used.
- NASA materials are domain-specific guidance and require tailoring.
- No stakeholder interviews, ConOps workshop, requirements inspection, baseline approval or implementation was performed.

## 8. Decision record

**Decision:** Are SYS-287–SYS-289 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-00/PH-02/PH-04/PH-12 mappings; NASA SWE-051; NASA SWE-055; NASA SEH §4.1 and §4.2; ISO/IEC/IEEE 29148:2018 public preview.

**Assumptions:** NCVES needs a stakeholder-grounded, reviewable requirements baseline before implementation. This follows the contract and candidate requirements, but does not imply that a specific stakeholder model or ConOps has already been accepted.

**Material risks:** non-atomic requirements; vague terms; missing acceptance attributes; untraceable stakeholder needs; incomplete ConOps; hidden assumptions; happy-path-only operation; retirement and degraded modes omitted; baseline approved without adequate validation.

**Counterevidence considered:** Atomicity should not be enforced as a simplistic one-clause/one-sentence rule. Some conditions are inseparable parts of one behavior. Conversely, a long compound requirement may be acceptable if its clauses are jointly necessary and share one verification decision. The correct criterion is independent disposition and verification.

**Alternative:** Establish a requirement quality rubric and structured baseline schema; require a reviewed stakeholder-needs model and ConOps with operational scenarios before baseline approval; then link each requirement to a source need, rationale, owner, acceptance criterion and verification/validation method.

**Conditions to change verdict:** Owner-approved atomicity rubric; requirement record schema; priority/criticality definitions; stakeholder-needs and ConOps templates; scenario coverage criteria; baseline-entry and validation gates; representative review evidence.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary institutional and standards sources

- **S-01 — NASA Software Engineering Handbook SWE-051, Software Requirements Analysis.** https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis  
  Covers correctness, consistency, clarity, completeness, traceability, feasibility, verifiability and maintainability; recommends avoiding vague terms and identifying feasible verification methods.
- **S-02 — NASA Software Engineering Handbook SWE-055, Requirements Validation.** https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695440/SWE-055%2B-%2BRequirements%2BValidation  
  Requirements validation checks that requirements reflect customer/stakeholder needs and intended use.
- **S-03 — NASA Systems Engineering Handbook §4.1, Stakeholder Expectations Definition.** https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/  
  Describes ConOps development and stakeholder expectations, including nominal/off-nominal operation, human interaction, external interfaces and lifecycle through disposal.
- **S-04 — NASA Systems Engineering Handbook §4.2, System Design Processes.** https://www.nasa.gov/reference/4-0-system-design-processes/  
  Identifies baselined stakeholder expectations and ConOps as inputs to system requirements work.
- **S-05 — ISO/IEC/IEEE 29148:2018, Requirements Engineering, public preview.** https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec-ieee%3A29148%3Aed-2%3Av1%3Aen  
  Public definitions describe requirements as precise and unambiguous expressions of need and define requirements engineering, management, traceability and validation.

### Applicability note

NASA guidance is tailored to NASA project classes and lifecycle contexts. ISO/IEC/IEEE 29148 is an international standard, but the full normative text was not inspected. These sources inform the candidate design; they do not approve NCVES requirements or establish owner acceptance.
