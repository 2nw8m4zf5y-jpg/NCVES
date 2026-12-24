# NCVES PH-00 Research Batch 01 — SYS-001 through SYS-007

**Document ID:** NCVES-RES-PH00-B01-001  
**Revision:** 0.1.0  
**Status:** PRELIMINARY RESEARCH / DRAFT / OWNER AND DOMAIN REVIEW REQUIRED  
**Normative effect:** NONE  
**Research date:** 2026-12-24  
**Target:** NCVES Universal Research Platform  
**Research branch:** `research/ncves-ph00-group01-sys001-sys007-20261224`  
**Research base SHA:** `7472bd4c53aeaf36f95f11e13165027d44414563`  
**Contract input:** `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md`, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`  
**Requirement register input:** `specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`, blob `48ba9c818ce27ba001fef303e790782f726b39fe`  
**Scope:** NCVES-SYS-001 through NCVES-SYS-007 only.

## 1. Executive conclusion

**Research mode:** grouped, not all 38 PH-00 candidates at once. Batch 01 covers the first coherent cluster: evidence discipline, source fidelity, epistemic representation, uncertainty, traceability, bounded work, and truthful completion.

**Preliminary result:** the seven obligations are directionally supported by authoritative public systems-engineering, provenance, and AI-risk guidance. They are not yet sufficiently operationalized to serve as fully testable baseline requirements without additional definitions and acceptance criteria.

The most important design finding is that the seven requirements are related but must not collapse into one generic "evidence" control:
- evidence support (SYS-001);
- original-source preservation and lineage (SYS-002);
- claim/evidence epistemic typing (SYS-003);
- uncertainty representation (SYS-004);
- typed traceability graph (SYS-005);
- finite work planning (SYS-006);
- evidence-gated status transitions (SYS-007).

**Primary risk discovered:** SYS-003 currently places unlike concepts in one flat list. "Fact", "direct observation", "reported claim", "inference", "assumption", "hypothesis", "unknown", and "value judgment" are not mutually exclusive values of one field. They mix claim status, evidence event, source attribution, reasoning mode, missingness, and normative judgment. A multidimensional model is needed.

No contract, register, stakeholder record, acceptance suite, or Owner Decision was modified. Recommendations below are research proposals only.

## 2. Research charter

### Objective

Determine whether SYS-001 through SYS-007 are well-founded, distinct, testable, and sufficiently precise for a universal research platform, using authoritative public primary sources and counterexample-driven analysis.

### Research questions

- RQ-01: What minimum evidence must accompany a material conclusion?
- RQ-02: What does source fidelity require beyond recording a URL or provenance link?
- RQ-03: Are the epistemic categories in SYS-003 mutually exclusive and correctly typed?
- RQ-04: How should uncertainty be represented without inventing precision?
- RQ-05: What relationships must a traceability/provenance model preserve?
- RQ-06: What makes a research task bounded and finitely stoppable?
- RQ-07: What evidence is necessary before a task may be represented as complete?

### Scope and exclusions

Included:
- requirements engineering and traceability;
- data provenance and derivation;
- evidence and test reporting;
- research/work planning and exit criteria;
- uncertainty and AI risk measurement.

Excluded:
- implementation design or code changes;
- approval of the draft contract;
- legal conclusions for any particular jurisdiction;
- claiming NASA/NIST/W3C compliance or certification;
- independent audit and Owner acceptance.

### Source hierarchy

1. Official NASA Systems Engineering Handbook and NASA Software Engineering Handbook pages.
2. W3C Recommendations for provenance.
3. NIST AI Risk Management Framework material for uncertainty, testing, measurement, and documentation.
4. Secondary sources are not used to establish the main findings in this batch.

## 3. Source inventory and evidence ledger

### E-01 — NASA Systems Engineering Handbook, §6.2 Requirements Management

Publisher: National Aeronautics and Space Administration.  
Official page: https://www.nasa.gov/reference/6-2-requirements-management/  
Inspected: requirements-management purpose, definitions of traceability and bidirectional traceability, requirements-management activities, source/parent trace expectations.  
Observed: NASA defines traceability as a discernible association between logical entities such as requirements, system elements, verifications, or tasks. It describes bidirectional traceability between stakeholder expectations, customer requirements, technical requirements, components, design documents, and test plans/procedures. It also says self-derived requirements should be identified as such and concurrence from higher-level sources sought.  
Limit: NASA process guidance is not automatically mandatory for NCVES and does not establish that each NCVES requirement must originate in a stakeholder need.

### E-02 — NASA Software Engineering Handbook, SWE-055 Requirements Validation, Version D

Official page: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695440/SWE-055%2B-%2BRequirements%2BValidation  
Inspected: requirement statement, rationale, validation planning, lifecycle guidance, acceptance criteria, verification/validation distinction.  
Observed: validation is concerned with whether the right product is being built for stakeholder expectations and intended use; verification concerns whether the product is built correctly. The handbook says validation should be planned, documented, and use defined criteria, processes, and techniques. It describes requirements as needing clarity, testability, and measurability.  
Limit: this is NASA software-engineering guidance. Applicability and tailoring for NCVES must be justified rather than assumed.

### E-03 — NASA Software Engineering Handbook, SWE-051 Requirements Analysis, Version D

Official page: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis  
Inspected: requirements analysis and verifiability guidance.  
Observed: requirements should be uniquely identified, traceable, precise, and verifiable; suggested verification techniques include testing, demonstration, inspection, and analysis. Vague adjectives such as "easy", "sufficient", and "adequate" undermine verifiability.  
Limit: examples are software-project guidance, not a universal domain-specific requirements standard.

### E-04 — W3C PROV-DM, W3C Recommendation, 30 April 2013

Official Recommendation: https://www.w3.org/TR/2013/REC-prov-dm-20130430/  
Latest publication: https://www.w3.org/TR/prov-dm/  
Inspected: abstract, entity/activity/agent model, derivation, responsibility, provenance validity.  
Observed: PROV-DM models entities, activities, agents, time, derivations, responsibility, and provenance bundles. It is domain-agnostic and extensible. The specification explicitly warns that provenance descriptions can be nonsensical and points to constraints for checking valid provenance.  
Limit: PROV-DM records provenance relationships; it does not itself guarantee immutable storage, byte preservation, lawful retention, source availability, or truth of the represented claim.

### E-05 — W3C PROV-O, W3C Recommendation, 30 April 2013

Official Recommendation: https://www.w3.org/TR/2013/REC-prov-o-20130430/  
Latest publication: https://www.w3.org/TR/prov-o/  
Inspected: abstract and properties for derivation, generation, use, attribution, and responsibility.  
Observed: PROV-O expresses the PROV data model as an ontology, including derivation and agent attribution, and supports domain-specific specialization.  
Limit: using PROV-O is optional and does not itself establish a complete NCVES evidence schema.

### E-06 — NIST AI Risk Management Framework 1.0, NIST AI 100-1 (2023)

Official publication: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf  
Official online Core: https://airc.nist.gov/airmf-resources/airmf/5-sec-core/  
Inspected: GOVERN/MAP/MEASURE/MANAGE functions, uncertainty and measurement documentation, independent review, lifecycle reassessment.  
Observed: NIST describes risk management as continuous across the AI lifecycle; the MEASURE function uses qualitative, quantitative, or mixed methods, documents uncertainty, reports results, and calls for repeatable TEVV processes. It identifies independent review as a way to improve testing and mitigate internal bias/conflicts.  
Limit: the AI RMF is voluntary guidance for AI risk management, not a general NCVES product specification. It must not be presented as a mandatory compliance standard. NIST's online page also notes a draft SI RMF 2.0 released on 2026-12-09; this research batch relies on the explicitly identified AI RMF 1.0 source, not the draft successor.

### E-07 — NASA Systems Engineering Handbook, §6.1 Technical Planning

Official page: https://www.nasa.gov/reference/6-1-technical-planning/  
Inspected: scope planning, roles, interfaces, assumptions, configuration control, review entrance criteria, planning products.  
Observed: technical planning establishes how work is organized and performed, including roles, responsibilities, resources, schedules, work products, and review plans. NASA says milestone reviews have entrance criteria and should be conducted when those criteria are met; assumptions and constraints affecting analysis should be understood and analysis placed under configuration control.  
Limit: the section is lifecycle planning guidance, not a prescriptive universal template for every research task.

### E-08 — NASA Work Breakdown Structure Handbook, NASA/SP-20210023927, November 2021

Official document: https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf  
Inspected: WBS definition, manageable elements, WBS dictionary, scope descriptions and exclusions.  
Observed: WBS decomposes total work into manageable elements. The WBS dictionary is used to define work content, remove ambiguity and overlap, and describe element interfaces.  
Limit: NASA WBS is project/work management guidance; it does not by itself define NCVES research stopping rules or epistemic completion semantics.

### E-09 — NASA Software Engineering Handbook, SWE-052 Bidirectional Traceability, Version D

Official page: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability  
Inspected: traceability links, orphan elements, hazards, design/code/test relationships, objective evidence.  
Observed: NASA describes bidirectional traceability across applicable software elements and identifies orphan requirements/design/code/test links as matters requiring investigation. Objective evidence should show that traceability was actually confirmed.  
Limit: its exact link matrix is tailored to NASA software classes and must not be copied wholesale into a universal research product.

### E-10 — NASA Software Engineering Handbook, Software Test Report Guidance

Official page: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695672/5.11%2B-%2BSTR%2B-%2BSoftware%2BTest%2BReport  
Inspected: minimum recommended test-report content.  
Observed: a test report records test identifiers, test procedures, results, deficiencies, deviations, environment impact, software versions, configuration/setup, personnel/activities, and rationale for decisions.  
Limit: a report's existence is not proof that its test passed or that the requirement is semantically satisfied.

### E-11 — NASA Technical Assessment, §6.7

Official page: https://www.nasa.gov/reference/6-7-technical-assessment/  
Inspected: technical progress assessment, review outputs, decisions, rationale, assumptions, and lessons learned.  
Observed: technical assessment uses reviews and technical indicators to assess progress and health; outputs include findings, recommendations, technical review reports, decisions, rationale, assumptions, and lessons learned.  
Limit: it does not prescribe NCVES task status names or authorize any particular acceptance authority.

## 4. Findings by requirement

### NCVES-SYS-001 — Evidence before conclusion

**Current declaration:** Every material conclusion MUST be linked to inspected evidence, an explicit method, and a defined scope.  
**Current verification:** traceability audit and negative test with unsupported claims.  
**Preliminary verdict:** RECOMMEND, CONDITIONAL ON OPERATIONAL DEFINITION.

Research:
- NASA requirements management supports tracing requirements to sources, parent expectations, allocated children, design artifacts and verification procedures (E-01).
- NASA SWE-055 distinguishes verification from validation and requires validation against intended use and stakeholder expectations (E-02).
- NIST AI RMF calls for documented measurement methods, uncertainty, results, and repeatable TEVV processes in AI risk work (E-06).
- W3C PROV provides a way to represent the entities, activities and agents involved in producing information (E-04/E-05).

Gap:
"Material conclusion" is undefined. "Inspected evidence" does not specify whether a source locator, a retrieved source, a source excerpt, a test output, or an independently corroborated observation is required. The requirement also does not define the minimum evidence fields or how conflicting evidence is retained.

Candidate refinement:
For every material claim, preserve: claim ID; scope and applicability; claim status; method/version; evidence IDs; exact source identity and locator; observation date; author/agent; result; uncertainty and counterevidence; decision authority; and change history. Define materiality thresholds by consequence and decision impact rather than by arbitrary word count.

Test idea:
Submit a material conclusion with no evidence, with a search-result snippet only, with an inaccessible source, and with contradictory evidence. The system must reject unsupported promotion or preserve the unresolved state.

### NCVES-SYS-002 — Source fidelity

**Current declaration:** Preserve original source content or an authorized immutable reference separately from extracted, normalized, translated, summarized, or interpreted content.  
**Current verification:** byte/content comparison and source read-back.  
**Preliminary verdict:** RECOMMEND, WITH RETENTION AND AUTHORIZATION BOUNDARIES.

Research:
W3C PROV-DM and PROV-O support provenance relationships between source entities, activities, generated entities, and responsible agents (E-04/E-05). NASA requirements management emphasizes current source/owner identity and controlled baselines (E-01). These support source identity and lineage, but neither establishes that a URI or provenance edge preserves the original bytes.

Gap:
The requirement allows an "authorized immutable reference" but does not define when the referenced source is stable, whether it is retrievable, how drift is detected, or what happens when lawful access/retention ends. A hash can detect a content mismatch but cannot reconstruct content that is no longer available. A URL alone is neither immutable nor proof of source authenticity.

Candidate refinement:
Separate:
1. original-source object or authorized immutable source reference;
2. source identity/version and retrieval event;
3. integrity digest and algorithm;
4. extracted representation;
5. each transformation activity and tool/version;
6. derivative-to-source relation;
7. authorization, license, privacy classification, retention and deletion disposition.

Preservation must be subject to approved legal, privacy, confidentiality, copyright and retention rules. "Fidelity" does not authorize unlimited copying or retention.

Test idea:
Change the content behind a stable URL; alter an extracted derivative; revoke source access; remove a source under an approved deletion rule. Verify drift detection, provenance continuity and correct retention/deletion behavior.

### NCVES-SYS-003 — Separation of epistemic classes

**Current declaration:** Facts, direct observations, reported claims, inferences, assumptions, hypotheses, unknowns, and value judgments MUST be represented distinctly.  
**Current verification:** schema inspection and classification conformance tests.  
**Preliminary verdict:** CONDITIONAL; TAXONOMY REQUIRES RESTRUCTURING.

Research:
PROV-DM distinguishes entities, activities, agents, derivations and responsibility, which supports representing where information came from and how it was produced (E-04). NIST AI RMF requires transparent documentation and multidisciplinary consideration of assumptions, risks, and measurement limits (E-06). NASA technical planning explicitly calls attention to biases, assumptions and constraints affecting analysis (E-07).

Critical semantic issue:
The current list mixes different dimensions:
- "direct observation" is an evidence/observation event;
- "reported claim" describes source/attribution;
- "inference" describes a reasoning relationship;
- "assumption" describes a temporarily accepted premise;
- "hypothesis" describes a provisional explanatory claim;
- "unknown" describes an unresolved knowledge state;
- "value judgment" is normative/evaluative;
- "fact" is a status asserted about a claim, not a peer category to the other seven.

These values are not mutually exclusive. One claim may be reported by a source, directly observed in a document, inferred from multiple observations, and remain uncertain. A value judgment may rely on facts but cannot be reduced to them.

Candidate refinement:
Use separate, typed dimensions rather than one flat epistemic enum:
A. claim/evaluation state (unassessed, supported, contradicted, unresolved, accepted under stated authority);
B. source/observation mode (direct observation, reported assertion, measurement, record, testimony, model output);
C. reasoning relation (deduction, inference, analogy, derivation, assumption, hypothesis);
D. normative/value status (descriptive, evaluative, policy judgment);
E. uncertainty state and limitations.
Keep source attribution and evidence provenance independent from the claim's truth status.

Test idea:
Represent a source-reported but contradicted statement; a directly observed record with ambiguous meaning; a hypothesis supported by incomplete observations; and a value judgment relying on disputed facts. Confirm the schema permits simultaneous dimensions without forced single-label classification.

### NCVES-SYS-004 — Explicit uncertainty

**Current declaration:** Missing, ambiguous, conflicting, stale, inaccessible, or insufficient evidence MUST remain visible as uncertainty; plausible generated content must not silently fill gaps.  
**Current verification:** adversarial missing-data and ambiguity tests.  
**Preliminary verdict:** RECOMMEND, WITH EXPLICIT UNCERTAINTY TYPES AND LIFECYCLE.

Research:
NIST AI RMF calls for measurement methods and uncertainty to be documented, and for unmeasurable risks or characteristics to be recorded rather than silently ignored (E-06). NASA guidance requires assumptions and constraints affecting analysis to be understood (E-07). NASA validation guidance requires findings and unresolved questions to be recorded (E-02).

Gap:
The current list describes several distinct failure modes but does not define their state transitions or resolution criteria. "Stale" needs a domain-specific freshness rule; "insufficient" needs an explicit proof obligation; "conflicting" requires retaining both evidence paths and their provenance.

Candidate refinement:
Each uncertainty record should contain: affected claim/object; uncertainty type; reason; evidence IDs; date detected; impact/severity; freshness rule where applicable; resolution condition; responsible role; status; and disposition history. Numeric confidence should be used only when a defensible method and calibration basis exist.

Test idea:
Inject missing, ambiguous, contradictory, stale, inaccessible and underpowered evidence. The platform must preserve the correct uncertainty subtype and prevent unsupported automatic promotion.

### NCVES-SYS-005 — Traceability

**Current declaration:** Every material output MUST be traceable to source items, research work, method versions, evidence, and decision authority.  
**Current verification:** bidirectional traceability audit.  
**Preliminary verdict:** RECOMMEND, WITH TYPED RELATIONS AND SCOPE CONTROL.

Research:
NASA requires bidirectional traceability among stakeholder expectations, requirements, design, tests and procedures, and expects self-derived requirements to be identified as such (E-01). NASA SWE-052 describes orphan elements and the need to examine missing links in both directions (E-09). W3C PROV-DM offers a domain-neutral graph of entities, activities, agents, derivations, time and responsibility (E-04).

Gap:
"Traceable" does not define link semantics. A generic edge could wrongly imply derivation, causation, approval, or verification. W3C PROV explicitly distinguishes use/generation from derivation; merely using an entity in an activity does not always prove that a generated entity was derived from it (E-04). "Every material output" also needs a materiality rule and a boundary to prevent unbounded graph growth.

Candidate refinement:
Define typed relationships such as:
- derived_from;
- quotes_or_extracts_from;
- used_by_activity;
- generated_by_activity;
- supported_by_evidence;
- verifies_requirement;
- validates_need;
- allocated_to_work_item;
- approved_by_authority;
- supersedes/revises;
- contradicts.
Require reverse navigation for relationships where it is meaningful, orphan detection, link rationale, version pinning, and explicit unknown/unmapped states. Do not treat all relationships as bidirectional equivalence.

Test idea:
Create orphan requirements, orphan tests, unsupported output claims, incorrect derivation edges, and cycles. The system must identify invalid/missing relationships without inventing a source.

### NCVES-SYS-006 — Bounded work

**Current declaration:** Every research task MUST have objective, scope, entry conditions, dependencies, completion criteria, evidence requirements and a stopping rule.  
**Current verification:** roadmap schema and incomplete-task tests.  
**Preliminary verdict:** RECOMMEND, WITH FINITE STOP CONDITIONS AND EXPLICIT AUTHORIZATION.

Research:
NASA technical planning defines scope, roles, responsibilities, resources, schedules, work products, review plans and assumptions; it also requires entrance criteria for milestone reviews (E-07). NASA WBS decomposes work into manageable elements and uses a dictionary to make work content, boundaries and exclusions explicit (E-08).

Gap:
The requirement does not specify what happens when a dependency is unavailable, the evidence is inaccessible, the budget/time limit is reached, or repeated attempts do not change the result. A stopping rule must not encourage premature completion; it must distinguish successful exit from a bounded stop with unresolved blockers.

Candidate refinement:
Each work package should have:
- objective and explicit non-goals;
- scope, input baseline and authority;
- entry criteria and prerequisites;
- dependencies and dependency owner;
- finite deliverables;
- acceptance/exit criteria;
- required evidence and evaluator;
- resource/time/iteration bounds where applicable;
- stop conditions for blocked, unsafe, unauthorized, disproportionate or non-progressing work;
- disposition states: completed, failed, blocked, cancelled, deferred, or stopped-with-unknowns.

Test idea:
Exercise a missing dependency, inaccessible primary source, conflicting sources, exhausted time/iteration budget, scope change, and an unsafe/unauthorized action. Verify that the task stops in a truthful non-complete state with a recoverable handoff.

### NCVES-SYS-007 — No false completion

**Current declaration:** A task MUST NOT be marked complete solely because a document, code change, report, or test record exists.  
**Current verification:** status transition negative tests.  
**Preliminary verdict:** RECOMMEND, WITH MULTI-DIMENSIONAL STATUS AND EVIDENCE-GATED TRANSITIONS.

Research:
NASA SWE-055 separates validation of intended use from verification of correct construction and requires planned criteria and methods (E-02). NASA test-report guidance requires actual test identifiers, outcomes, deficiencies, deviations, environment, software versions, setup, personnel and decision rationale (E-10). NASA technical assessment expects measured results, findings, decisions, assumptions and recommendations to be captured (E-11). NIST AI RMF emphasizes repeatable, documented testing, uncertainty and reporting (E-06).

Gap:
The requirement says what must not trigger completion but does not define the positive completion predicate. A document can exist while incomplete; a test report can exist while tests failed; a test can pass while validation is not done; and a task can be completed while the associated requirement remains unverified or unaccepted.

Candidate refinement:
Separate at least:
- work execution state;
- deliverable existence/revision state;
- verification state;
- validation state;
- independent review state;
- owner acceptance state.
A task may become EXECUTED/DELIVERABLE_SUBMITTED only after its work and deliverable criteria are evidenced. It may become VERIFIED only after the defined verification procedure passes against the exact target revision. VALIDATED, INDEPENDENTLY_ACCEPTED and OWNER_ACCEPTED remain separate authority-controlled states. A failed or partial test must never be represented as passed or complete.

Test idea:
Create an artifact without executing the procedure; create a test report with a failing result; execute a test against the wrong revision; omit required evidence; or attempt to self-approve. All completion/acceptance transitions must fail closed.

## 5. Cross-requirement analysis

### 5.1 Distinctions that must remain explicit

| Requirement | Primary object | Core question |
|---|---|---|
| SYS-001 | Claim | Why should this conclusion be believed? |
| SYS-002 | Source artifact | Can the original source or authorized immutable reference be recovered and checked? |
| SYS-003 | Claim/evidence typing | What kind of statement/evidence/reasoning is this? |
| SYS-004 | Uncertainty | What remains unknown, ambiguous, stale, conflicting or insufficient? |
| SYS-005 | Relationship graph | How are sources, work, methods, evidence, outputs and authorities connected? |
| SYS-006 | Work package | What is the bounded work and when must it stop? |
| SYS-007 | State transition | What proof permits a task or result to advance? |

### 5.2 Potential overlap

- SYS-001 and SYS-005 overlap but are not duplicates: SYS-001 is the evidence obligation for a claim; SYS-005 is the graph structure connecting all material artifacts and authorities.
- SYS-002 and SYS-005 overlap but are not duplicates: source fidelity preserves/identifies the source; traceability connects the source to transformations and outputs.
- SYS-004 and SYS-003 overlap but are not duplicates: SYS-003 types statements/evidence; SYS-004 represents missingness and uncertainty affecting them.
- SYS-006 and SYS-007 overlap but are not duplicates: SYS-006 defines a finite plan; SYS-007 governs truthful status progression based on observed results.

### 5.3 Systemic counterexamples

1. A conclusion links to a URL but the page changed: SYS-001 may appear satisfied while SYS-002 is not.
2. A source is preserved, but the analyst mislabels a reported assertion as an established fact: SYS-002 passes while SYS-003 fails.
3. Evidence is trace-linked but contradictory evidence is omitted: SYS-005 appears populated while SYS-004 fails.
4. A task has a deadline but no defined exit evidence: SYS-006 is superficially populated while SYS-007 can still falsely report completion.
5. A test report exists with a failing test: document existence cannot satisfy SYS-007.
6. A task uses an input artifact but claims derivation without a real derivation relationship: provenance graph is semantically false even if every node has an ID.

## 6. Proposed acceptance obligations for later refinement

These are candidate test obligations, not approved tests:

- AC-001: Every material claim has scope, method/version, evidence references, source identity and a current epistemic disposition.
- AC-002: Original-source identity and derivative lineage remain distinguishable; source drift is detectable; retention/deletion authorization is enforced.
- AC-003: Epistemic representation permits independent dimensions and does not force a reported claim, observation, inference, assumption, hypothesis and value judgment into one exclusive field.
- AC-004: Missing, ambiguous, conflicting, stale, inaccessible and insufficient evidence each remain explicitly represented with resolution criteria.
- AC-005: Typed traceability supports forward/reverse queries where applicable and detects orphan, invalid, stale and unsupported links.
- AC-006: Every work package has scope, entry/exit criteria, dependencies, evidence requirements and finite stop dispositions.
- AC-007: No task/result can advance to VERIFIED, VALIDATED, INDEPENDENTLY_ACCEPTED or OWNER_ACCEPTED merely because an artifact exists or a test record was created.

## 7. Decisions and unresolved questions

1. Define "material conclusion" and "material output" with risk- and consequence-sensitive thresholds.
2. Decide whether NCVES will adopt a PROV-DM/PROV-O-aligned internal graph, a simpler typed graph, or a hybrid. Do not assume W3C vocabulary is automatically the right storage schema.
3. Define source-preservation policy by data class, license, lawful access, retention, deletion and backup behavior.
4. Approve an epistemic model that separates claim status, evidence mode, source attribution, reasoning relation and normative/value judgment.
5. Define freshness rules per source type rather than one universal TTL.
6. Define resource/iteration stopping rules and the authorized role for extending them.
7. Define exact status transition guards and the evidence custodian/evaluator.
8. Define the materiality boundary for mandatory traceability to avoid both under-tracing and unbounded graph expansion.

## 8. Verdict

**Primary verdict: CONDITIONAL.**

Retain the seven obligations as a coherent foundation, but do not treat their current wording as a complete, implementation-ready specification. SYS-003 needs a structural semantic correction; SYS-002 needs explicit source lifecycle/authorization constraints; SYS-001/SYS-004/SYS-005/SYS-006/SYS-007 need operational definitions and testable acceptance criteria.

The strongest evidence supports the principles, not every detail of the current NCVES wording. NASA material is authoritative for NASA's own engineering guidance, W3C PROV is an interoperability data model, and NIST AI RMF is voluntary AI risk-management guidance. None automatically binds NCVES or establishes compliance.

### What would change this verdict

- an approved NCVES epistemic model;
- an approved source authorization/retention policy;
- a typed traceability and provenance schema with negative tests;
- measurable materiality and completion predicates;
- demonstrated test procedures and evidence records;
- Owner disposition of normative choices.

## 9. Reproducibility

- Repository: `2nw8m4zf5y-jpg/NCVES`
- Contract input branch: `engineering/ncves-ph00-audit028-remediation-20261224`
- Contract SHA at research intake: `7472bd4c53aeaf36f95f11e13165027d44414563`
- Contract blob: `e6a0bf2f11ac32467db93595202566b9e96cc575`
- Requirement register blob: `48ba9c818ce27ba001fef303e790782f726b39fe`
- Origin worksheet blob: `f65bf6a862276eeeee594095f145db82c3320009`
- Search/open/find operations: official NASA, W3C and NIST sources listed in Section 3.
- Search result snippets were treated as discovery leads; cited substantive claims were based on opened official sources and inspected sections.
- This is a bounded first-pass research report, not an exhaustive standards survey, implementation verification, independent audit, or owner acceptance.

## 10. Next research batch

After this batch is reviewed internally, continue with:

**Batch 02 — SYS-008 through SYS-018:** domain neutrality, controlled specialization, human authority, independent challenge, reproducibility, append-only decision history, least complexity, visible failure, no fabricated independence, reversible evolution, privacy/IP by design.

The next batch will need a different source set: architecture/domain modeling, governance and separation of duties, reproducibility, event sourcing/audit history, resilience/recovery, change/configuration management, security/privacy engineering and software supply-chain/IP constraints.

**End of research batch 01.**
