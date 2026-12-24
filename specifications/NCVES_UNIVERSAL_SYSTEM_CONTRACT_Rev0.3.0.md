# NCVES Universal System Contract
## Normative Product, Architecture, Research, Evidence, and Assurance Baseline

**Document ID:** NCVES-CON-SYS-001  
**Contract ID:** NCVES-CON-SYS-001  
**Revision:** 0.3.0  
**Document status:** DRAFT / ENGINEERING SUCCESSOR PROPOSED / INDEPENDENT REVIEW REQUIRED / OWNER APPROVAL REQUIRED  
**Normative effect:** PROPOSED ONLY; NOT EFFECTIVE UNTIL OWNER APPROVAL  
**Supersedes:** Rev0.2.0 (immutable historical draft; not an approved baseline); Rev0.1.0 remains immutable historical input  
**Roadmap alignment target:** NCVES-RM-UNIVERSAL-001, Revision 1.2.0 (DRAFT / OWNER REVIEW REQUIRED / NORMATIVE EFFECT NONE)  
**Roadmap repository:** 2nw8m4zf5y-jpg/Documents  
**Roadmap branch:** docs/ncves-universal-roadmap-rev1.2.0-20261224  
**Roadmap commit:** 4ad2fb9d7e1e7cc57a27bf7851fbb30c4ebdc80d  
**Roadmap blob:** dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7  
**Target repository:** 2nw8m4zf5y-jpg/NCVES  
**Prepared:** 2026-12-24  
**Requirement inventory:** 310 unique system requirements (245 preserved declarations + 41 Rev0.2.0 additions + 24 Rev0.3.0 additions)  
**Traceability companion:** specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv (provisional row-level candidate matrix)  
**Document language:** English (canonical technical text); translations, if any, are informative unless separately approved.

---

# Document control and interpretation

## DC-01. Purpose

This contract defines the proposed system-level obligations, architecture constraints, research lifecycle, evidence rules, assurance controls, acceptance conditions, and governance boundaries for the NCVES Universal Research Platform.

It is the proposed top-level product and system contract for NCVES. It is not a contract being researched by NCVES, not a domain-specific legal contract, not an implementation design, and not an authorization to begin unrestricted implementation.

The contract converts the universal roadmap into testable obligations. Lower-level specifications may refine these obligations but MUST NOT weaken, contradict, or silently reinterpret them.

## DC-02. Status and authority

1. This revision is a draft. It has no normative force until the owner records explicit approval against an immutable revision and SHA.
2. Independent review MUST occur before approval. The reviewer MUST be able to challenge requirements, evidence, architecture assumptions, and acceptance criteria.
3. Review, approval, implementation authorization, verification, validation, independent acceptance, and owner acceptance are separate events.
4. A commit, green CI run, generated report, or assistant statement does not approve this contract.
5. No person, model, plugin, agent, or subsystem may claim authority not explicitly granted by the owner and recorded in the governance registry.
6. This contract does not claim certification or compliance with NASA, NIST, ISO, IEC, IEEE, or any other external framework. It adapts selected publicly documented practices. Any future conformity claim requires a separate scope, versioned compliance matrix, evidence, and competent assessment.

## DC-03. Normative language

The terms **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** are to be interpreted as follows:

- MUST / MUST NOT: mandatory requirement.
- SHOULD / SHOULD NOT: strong recommendation; deviation requires documented rationale and risk acceptance by the authorized owner.
- MAY: permitted option.

A requirement is not satisfied by prose describing an intention. It requires the evidence specified by its verification method.

## DC-04. Requirement identity and status

Every requirement in this contract has a stable identifier of the form `NCVES-SYS-NNN`. IDs MUST NOT be reused. A requirement split, merge, replacement, or retirement MUST be represented by explicit relations and a change record. Text edits alone MUST NOT erase requirement history.

Each requirement has:
- identifier;
- normative statement;
- rationale;
- verification method;
- required evidence;
- applicability;
- status;
- source/roadmap trace;
- change history.

Requirement statuses are: PROPOSED, APPROVED, IMPLEMENTED, VERIFIED, VALIDATED, INDEPENDENTLY_ACCEPTED, OWNER_ACCEPTED, REJECTED, DEFERRED, NOT_APPLICABLE, SUPERSEDED, BLOCKED, and UNKNOWN. Status dimensions MUST remain distinct. A requirement MUST NOT be marked VERIFIED merely because code or documentation exists.

## DC-05. Relationship to the roadmap

The roadmap defines sequencing and work decomposition. This contract defines system obligations. Neither document silently amends the other.

If the roadmap and this contract conflict:
1. freeze the affected decision;
2. record a contradiction with both exact source locations and revisions;
3. assess impact on requirements, architecture, evidence, tests, and roadmap work items;
4. obtain owner direction;
5. resolve through a controlled revision;
6. preserve the prior state and rationale.

The historical Rev1.0.0 roadmap contained the malformed token `UNKNOWN)`. The Rev1.2.0 successor corrects the token to `UNKNOWN` in its controlled lifecycle addendum. Rev1.2.0 remains a non-normative draft; this contract records the correction as lineage evidence and does not imply roadmap approval.

## DC-06. Applicability

This contract applies to the NCVES platform, its core services, data model, research sessions, extension interfaces, evidence records, reporting, security controls, and lifecycle governance.

It does not impose one domain's substantive rules on every research subject. Domain-specific legal, scientific, engineering, regulatory, or operational rules MUST be supplied through reviewed method packs and explicit subject scope.

---

# 1. Mission, problem, and system boundary

## 1.1 Mission

NCVES SHALL provide a traceable, reproducible, extensible, and evidence-governed workflow for researching one explicitly scoped subject at a time, decomposing its sources into stable research units, planning finite work, assessing claims, preserving evidence, exposing uncertainty, and reporting what is complete and what remains.

## 1.2 Problem statement

NCVES exists to reduce research work that is slow, fragmented, repetitive, difficult to reproduce, weakly traceable, and unclear about completion. The system must replace unstructured activity reporting with explicit source identity, item identity, work decomposition, state transitions, evidence obligations, review boundaries, and measurable exit criteria.

## 1.3 System outcomes

The platform MUST enable an authorized user to determine:
- what subject is being researched and why;
- which exact sources and revisions define the scope;
- what source items were identified, omitted, or could not be extracted;
- which stable IDs represent those items;
- what requirements, questions, findings, decisions, and risks are associated with them;
- what work is complete, incomplete, blocked, disputed, stale, unverified, or accepted;
- what evidence supports or challenges each material claim;
- which judgments are automated, human-reviewed, or independently assessed;
- what assumptions and uncertainties remain;
- whether another qualified reviewer can reproduce the material result;
- what the next justified action is.

## 1.4 System boundary

NCVES includes:
- project and session management;
- source and revision registration;
- document ingestion and extraction adapters;
- source itemization and requirement analysis;
- stable identity and traceability;
- roadmap planning and dependency management;
- research methods and controlled orchestration;
- scenario, evaluation, and Oracle management;
- evidence and provenance management;
- review, decision, and acceptance boundaries;
- dashboards, reports, exports, and audit history;
- security, privacy, retention, recovery, and extension controls.

External sources, AI models, tools, human experts, legal authorities, customer systems, repositories, and storage providers are external dependencies. NCVES MUST record the identity and limitations of relevant dependencies.

## 1.5 Explicit non-goals

NCVES MUST NOT:
- silently amend original source documents;
- represent an AI-generated interpretation as an authoritative source statement;
- claim legal, regulatory, scientific, medical, financial, or engineering authority it does not possess;
- replace a qualified professional or authorized decision-maker where such review is required;
- guarantee that all possible interpretations, risks, or scenarios have been discovered;
- prescribe a predetermined number of executable functions;
- claim NASA, Microsoft, NIST, ISO/IEC, IEEE, W3C or OpenAI endorsement, certification, affiliation or access to non-public internal methods;
- equate extraction, execution, test pass, semantic correctness, independent review, and owner acceptance;
- treat a generated report as proof that the underlying work occurred;
- treat a model's confidence, fluency, or consensus as evidence;
- claim that a separate chat, plugin, model call, or role label establishes organizational or cryptographic independence.

---

# 2. System principles and design constraints

**NCVES-SYS-001 — Evidence before conclusion.** Every material conclusion MUST be linked to inspected evidence, an explicit method, and a defined scope.  
Rationale: prevents unsupported assertions from becoming system facts.  
Verification: traceability audit and negative test with unsupported claims.  
Evidence: claim-to-evidence matrix, audit result.

**NCVES-SYS-002 — Source fidelity.** The system MUST preserve original source content or an authorized immutable reference to it separately from extracted, normalized, translated, summarized, or interpreted content.  
Verification: byte/content comparison and source read-back.

**NCVES-SYS-003 — Separation of epistemic classes.** Facts, direct observations, reported claims, inferences, assumptions, hypotheses, unknowns, and value judgments MUST be represented distinctly.  
Verification: schema inspection and classification conformance tests.

**NCVES-SYS-004 — Explicit uncertainty.** Missing, ambiguous, conflicting, stale, inaccessible, or insufficient evidence MUST remain visible as uncertainty; the system MUST NOT silently fill gaps with plausible generated content.  
Verification: adversarial missing-data and ambiguity tests.

**NCVES-SYS-005 — Traceability.** Every material output MUST be traceable to its source items, research work, method versions, evidence, and decision authority.  
Verification: bidirectional traceability audit.

**NCVES-SYS-006 — Bounded work.** Every research task MUST have an objective, scope, entry conditions, dependencies, completion criteria, evidence requirements, and a stopping rule.  
Verification: roadmap schema and incomplete-task tests.

**NCVES-SYS-007 — No false completion.** A task MUST NOT be marked complete solely because a document, code change, report, or test record exists.  
Verification: status transition negative tests.

**NCVES-SYS-008 — Domain neutrality.** The universal core MUST NOT encode NCGS, NAGAPLAS, or any single legal or technical domain as a mandatory ontology.  
Verification: model validation against at least three materially different subject families.

**NCVES-SYS-009 — Controlled specialization.** Domain-specific rules MUST be provided through versioned, permissioned, conformance-tested method packs.  
Verification: extension conformance tests.

**NCVES-SYS-010 — Human authority.** Owner-controlled decisions and professional judgments MUST remain with authorized humans unless an explicitly approved governance model defines otherwise.  
Verification: authorization and role-boundary tests.

**NCVES-SYS-011 — Independent challenge.** Critical conclusions and high-risk system claims MUST be open to challenge by a reviewer who did not produce the claim and whose independence limitations are recorded.  
Verification: reviewer access and common-mode assessment.

**NCVES-SYS-012 — Reproducibility.** The system SHOULD preserve enough information to reproduce material research steps, subject to lawful access, privacy, confidentiality, and retention constraints.  
Verification: clean-environment replay exercise.

**NCVES-SYS-013 — Append-only decision history.** Material status, source, evidence, requirement, and decision changes MUST create attributable history events. Corrections MUST NOT silently erase prior states.  
Verification: event-history and tamper tests.

**NCVES-SYS-014 — Least complexity.** The architecture MUST use the simplest structure that satisfies verified needs. Distributed services, autonomous agents, and complex orchestration MUST NOT be introduced without measurable justification.  
Verification: architecture decision record and complexity review.

**NCVES-SYS-015 — Fail visibly.** A failed, interrupted, partially completed, or unavailable operation MUST produce an explicit state and recovery information.  
Verification: fault-injection tests.

**NCVES-SYS-016 — No fabricated independence.** Independence MUST be evaluated through actual separation of authorship, logic, data, execution, credentials, custody, and review authority where relevant.  
Verification: common-mode analysis.

**NCVES-SYS-017 — Reversible evolution.** Schema, interface, and method changes MUST be versioned and have migration, compatibility, and rollback strategies proportionate to impact.  
Verification: migration and compatibility tests.

**NCVES-SYS-018 — Privacy and IP by design.** Collection, processing, storage, export, and deletion MUST be constrained by data classification, permissions, lawful basis where applicable, and license/IP restrictions.  
Verification: data-flow and access-control tests.

---

# 3. Users, roles, and authority

## 3.1 Roles

The system MUST support logically distinct capabilities for:
- **Owner / Sponsor:** defines objectives, approves normative baselines, authorizes scope and resources, and accepts outcomes.
- **Research Lead:** defines session scope, plans work, and coordinates methods.
- **Research Operator / Agent:** performs authorized source analysis, extraction, and execution.
- **Domain Expert:** reviews domain-specific interpretations within declared competence.
- **Independent Reviewer / Auditor:** challenges evidence, methods, assumptions, and results; read-only by default.
- **Security / Privacy Officer:** reviews relevant data handling, threat, access, and incident controls.
- **System Administrator:** operates platform infrastructure without automatically receiving authority to approve research conclusions.
- **Extension Maintainer:** develops and maintains method packs under extension governance.

One person may hold more than one role in a small project, but the system MUST record role combinations and resulting independence limitations. Separation of duties MUST be enforced for high-risk approvals where feasible.

**NCVES-SYS-019.** Every privileged action MUST be attributable to a stable actor identity, role, time, target object, and authorization context.  
**NCVES-SYS-020.** Read, create, modify, approve, reject, export, delete, and administer permissions MUST be separately expressible.  
**NCVES-SYS-021.** The research executor MUST NOT grant itself independent acceptance or owner acceptance.  
**NCVES-SYS-022.** The auditor MUST be able to inspect relevant evidence and challenge conclusions without modifying the audited baseline.  
**NCVES-SYS-023.** The owner MUST be able to approve, reject, defer, or return a proposed baseline with a recorded rationale.  
**NCVES-SYS-024.** Role changes and delegation MUST be logged and bounded by scope and duration where practical.  
**NCVES-SYS-025.** Conflicts of interest, shared authorship, shared credentials, and other independence limitations MUST be disclosed in the review record.

## 3.2 Authority ladder

The following states MUST remain separate:
1. Drafted: an artifact has been prepared.
2. Submitted: an artifact has been formally presented for review.
3. Reviewed: a reviewer has inspected it.
4. Tested: a specified procedure was executed.
5. Verified: a defined claim was checked against identified evidence.
6. Validated: the system or product was assessed against intended use and stakeholder needs.
7. Independently accepted: an authorized independent reviewer issued a supported acceptance verdict under the defined independence model.
8. Owner accepted: the owner explicitly accepted the identified revision.
9. Released: a separate release authority authorized operational use.

No state automatically implies the next.

---

# 4. Research subject and session model

**NCVES-SYS-026.** NCVES MUST support multiple projects and queued subjects while maintaining one active subject per standard research session.  
**NCVES-SYS-027.** A session MUST pin its scope, source baseline, method-pack versions, configuration, actors, and start event.  
**NCVES-SYS-028.** Cross-subject comparison MUST be declared as a separate session with explicit source sets, comparison questions, and traceability.  
**NCVES-SYS-029.** Subject-specific findings MUST NOT be silently reused as facts in another session. Reuse MUST be marked as a cited prior finding and revalidated for applicability.  
**NCVES-SYS-030.** A session MUST have an explicit start condition, pause/resume behavior, completion condition, cancellation behavior, and archival state.  
**NCVES-SYS-031.** Session interruption MUST preserve completed evidence and identify incomplete or uncertain operations.  
**NCVES-SYS-032.** A session MUST support scope changes only through a recorded change event and impact assessment.  
**NCVES-SYS-033.** The system MUST prevent a session from appearing complete while required in-scope items remain unaccounted for.  
**NCVES-SYS-034.** The user MUST be able to declare exclusions, and each exclusion MUST have a reason, authority, and visible effect on coverage reporting.

## 4.1 Supported subject families

The core model MUST be capable of representing:
- legal and commercial contracts;
- standards and regulatory instruments;
- software and system specifications;
- architecture and interface agreements;
- product and service requirements;
- policies and procedures;
- technical protocols;
- project and engineering roadmaps;
- research plans and evaluation frameworks;
- other approved document-centered research subjects.

A family classification MUST NOT imply that the core itself understands the subject's legal or technical meaning.

---

# 5. Source management, acquisition, and fidelity

**NCVES-SYS-035.** Every source artifact MUST have a unique record and source type.  
**NCVES-SYS-036.** Every source revision MUST be identified by the strongest available immutable reference: version, commit, document revision, timestamp, content digest, or equivalent.  
**NCVES-SYS-037.** Source identity MUST distinguish publisher, author where known, custodian, location, retrieval time, and authority class.  
**NCVES-SYS-038.** The system MUST record whether source content was directly retrieved, supplied by a user, imported from a connector, or reconstructed.  
**NCVES-SYS-039.** Search snippets and summaries MUST NOT be treated as equivalent to inspected primary source content.  
**NCVES-SYS-040.** Source acquisition failures, access denials, broken links, missing pages, OCR limitations, and partial retrieval MUST be recorded.  
**NCVES-SYS-041.** The system MUST support source fingerprints and integrity checks for stored content. A hash proves byte identity relative to a known digest, not source authenticity or legal authorship.  
**NCVES-SYS-042.** The system MUST detect or explicitly request review when a source changes after research begins.  
**NCVES-SYS-043.** Evidence tied to a superseded source revision MUST be marked stale or scope-limited; it MUST NOT silently support claims about the new revision.  
**NCVES-SYS-044.** Original documents MUST remain unchanged unless an authorized source-edit workflow is explicitly invoked.  
**NCVES-SYS-045.** Extracted text, OCR output, translation, normalization, and summaries MUST retain links to exact source locations and transformation metadata.  
**NCVES-SYS-046.** Ingestion adapters MUST expose extraction coverage, warnings, unsupported content, and confidence/quality indicators without representing those indicators as proof of semantic correctness.  
**NCVES-SYS-047.** Tables, diagrams, footnotes, appendices, images, formulas, and embedded files MUST be accounted for where material to the declared scope.  
**NCVES-SYS-048.** Source access and retention MUST respect permissions, terms, confidentiality, applicable law, and license restrictions.

## 5.1 Source authority classification

Each source MUST be classified in context, for example:
- normative primary authority;
- original artifact or record;
- official implementation/vendor documentation;
- peer-reviewed or original research;
- independent expert analysis;
- secondary reporting or commentary;
- search lead or uninspected reference.

The hierarchy is claim-dependent. A vendor document may be authoritative about its own API behavior but not independent validation of its safety. A contract may be authoritative about its wording but not prove performance.

---

# 6. Universal data model and itemization

## 6.1 Required conceptual entities

The logical data model MUST distinguish at least:
Research Project, Research Session, Source Artifact, Source Revision, Source Location, Source Item, Research Item, Requirement, User Capability, Executable Function, Function Revision, Function Invocation, Function Dependency, Work Package Activation, Runtime Budget, Question, Assumption, Hypothesis, Finding, Risk, Decision, Roadmap, Phase, Milestone, Work Item, Dependency, Scenario, Evaluation Method, Oracle Binding, Evidence Record, Review, Defect, Change Event, Operational Event, Actor, Role, Extension, and Report.

**NCVES-SYS-049.** The model MUST distinguish a source statement from its interpretation and from a requirement derived from it.  
**NCVES-SYS-050.** The model MUST distinguish a research item from a roadmap work item.  
**NCVES-SYS-051.** The model MUST support parent-child, references, conflicts-with, depends-on, derives-from, supersedes, duplicates, split-from, merged-from, and supports/challenges relations.  
**NCVES-SYS-052.** Every relation MUST have a type, endpoints, provenance, creation event, and lifecycle status.  
**NCVES-SYS-053.** The model MUST allow unresolved or disputed interpretations to coexist without forcing premature resolution.  
**NCVES-SYS-054.** The model MUST support applicability scope, jurisdiction or operating context where relevant, effective dates, and conditions.  
**NCVES-SYS-055.** The model MUST preserve original language and distinguish translation from source text.  
**NCVES-SYS-056.** The model MUST support one-to-many and many-to-one mappings when source items are split, combined, or interpreted across boundaries.

## 6.2 Itemization completeness

**NCVES-SYS-057.** Every in-scope addressable source unit MUST be either itemized or explicitly recorded as unitemized with a reason.  
**NCVES-SYS-058.** The itemization process MUST report counts by source section, item type, extraction status, and exclusion reason.  
**NCVES-SYS-059.** Duplicate detection MUST not automatically delete items; candidate duplicates require traceable resolution.  
**NCVES-SYS-060.** Itemization MUST be repeatable against the same pinned source and method version, with differences reported.  
**NCVES-SYS-061.** The system MUST provide a completeness reconciliation between source structure and item registry.  
**NCVES-SYS-062.** No item may be omitted from completion denominators without a visible, authorized exclusion rule.

---

# 7. Identity, namespaces, and traceability

## 7.1 ID principles

IDs MUST be unique within their declared namespace, stable, non-reusable, collision-checked, and resolvable. IDs MUST not encode mutable status or mutable titles. Human-readable numbering alone is insufficient.

The proposed namespace families are:
- RS: research session;
- CAP: user/system capability;
- FN: executable function;
- FREV: immutable function revision;
- INV: function invocation;
- RUN: bounded execution run;
- WPA: work-package activation;
- SRC: source artifact;
- REV: source revision;
- LOC: source location;
- ITEM: source-derived item;
- REQ: requirement;
- Q: research question;
- ASM: assumption;
- HYP: hypothesis;
- FND: finding;
- RSK: risk;
- DEC: decision;
- RM / PH / WI: roadmap, phase, work item;
- SCN: scenario;
- EVAL: evaluation;
- ORC: Oracle binding;
- EVD: evidence;
- REVW: review;
- DEF: defect;
- CHG: change event;
- EXT: extension;
- RPT: report.

These namespaces are proposed and MUST be validated for collision, readability, import/export, storage, and migration before being frozen in a separate ID Standard.

**NCVES-SYS-063.** Every source-derived item and roadmap work item MUST receive a stable NCVES ID.  
**NCVES-SYS-064.** Original source identifiers MUST be preserved as metadata and MUST NOT be replaced by NCVES IDs.  
**NCVES-SYS-065.** If the source has no reliable identifier, NCVES MUST use an overlay registry or sidecar mapping.  
**NCVES-SYS-066.** An ID MUST resolve to its object, source revision, location, type, status, and relation history.  
**NCVES-SYS-067.** ID assignment MUST be deterministic where feasible and collision-safe under concurrent or repeated ingestion.  
**NCVES-SYS-068.** Split, merge, supersession, and duplicate resolution MUST preserve predecessor/successor links.  
**NCVES-SYS-069.** Export and re-import MUST preserve stable IDs or provide an explicit, verifiable crosswalk.  
**NCVES-SYS-070.** Traceability MUST be bidirectional from source to requirement, question, finding, work item, scenario, evidence, review, and decision as applicable.  
**NCVES-SYS-071.** Broken, orphaned, cyclic, and ambiguous traceability links MUST be detected and reported.

---

# 8. Research lifecycle and work planning

The system lifecycle MUST align with the following controlled sequence. A project may tailor the sequence only through a recorded rationale and risk assessment.

1. Mission and research charter.
2. Source baseline and provenance.
3. Domain-neutral model and subject taxonomy.
4. Itemization and stable identity.
5. Requirements, questions, assumptions, and hypotheses.
6. Research roadmap and dependency graph.
7. Evidence plan and method selection.
8. Research execution and observation capture.
9. Evaluation, Oracle, and semantic assessment.
10. Human/domain review where required.
11. Independent challenge for critical claims.
12. Decision and owner acceptance.
13. Report, archive, and reproducibility package.
14. Monitoring, source change, and controlled reopening.

**NCVES-SYS-072.** Every work item MUST define objective, scope, owner role, dependencies, entry criteria, deliverable, acceptance criteria, evidence requirement, and stopping rule.  
**NCVES-SYS-073.** Work-item dependencies MUST form a validated directed graph; cycles MUST be detected and resolved or explicitly justified.  
**NCVES-SYS-074.** Prioritization SHOULD consider impact, risk, uncertainty, dependency, urgency, and cost.  
**NCVES-SYS-075.** The roadmap MUST distinguish phases, gates, milestones, tasks, and deliverables.  
**NCVES-SYS-076.** Gate completion MUST be based on an evidence package, not the existence of a gate document.  
**NCVES-SYS-077.** Work MUST be bounded by explicit stopping rules and escalation paths.  
**NCVES-SYS-078.** Repeated retries MUST have limits, failure classification, and a recovery or escalation outcome.  
**NCVES-SYS-079.** Deferred work MUST retain reason, owner, impact, review trigger, and next review condition.  
**NCVES-SYS-080.** The system MUST support partial completion without misrepresenting the overall session as complete.  
**NCVES-SYS-081.** A material scope change MUST trigger impact analysis for source pins, itemization, requirements, dependencies, tests, evidence, and prior decisions.

## 8.1 Dependency and change control

Changes to a requirement, source baseline, method, Oracle, scenario, or acceptance criterion MUST identify affected downstream objects. The system SHOULD compute impact candidates and MUST allow a reviewer to inspect the proposed impact set before approval.

---

# 9. Status model, state machine, and progress reporting

## 9.1 Required statuses

The platform MUST support at least:
NOT_STARTED, IN_PROGRESS, BLOCKED, AT_RISK, READY_FOR_REVIEW, REVIEWED, VERIFIED, VALIDATED, ACCEPTED, REJECTED, DEFERRED, NOT_APPLICABLE, SUPERSEDED, UNKNOWN, and FAILED.

These are not interchangeable. FAILED describes a failed operation or criterion; UNKNOWN describes an unresolved epistemic state; BLOCKED describes an inability to proceed; NOT_APPLICABLE requires an explicit rationale and authority.

**NCVES-SYS-082.** Status transitions MUST be defined by a versioned state machine.  
**NCVES-SYS-083.** Every transition MUST record actor, timestamp, prior state, new state, reason, evidence, and applicable rule.  
**NCVES-SYS-084.** Invalid transitions MUST be rejected and logged.  
**NCVES-SYS-085.** Status dimensions MUST be tracked separately for source acquisition, extraction, semantic research, requirement clarification, scenario design, execution, Oracle, evidence, review, and owner decision.  
**NCVES-SYS-086.** A source item MUST NOT inherit a VERIFIED or ACCEPTED state merely because a related work item passed.  
**NCVES-SYS-087.** A task MUST NOT transition to VERIFIED without a defined claim, verification method, and evidence.  
**NCVES-SYS-088.** A task MUST NOT transition to INDEPENDENTLY_ACCEPTED without a reviewer record and declared independence assessment.  
**NCVES-SYS-089.** Owner acceptance MUST require an explicit owner action against an exact revision.  
**NCVES-SYS-090.** Status history MUST be append-only or equivalently tamper-evident and recoverable.

## 9.2 Progress and dashboard

**NCVES-SYS-091.** Every aggregate MUST expose its numerator, denominator, inclusion/exclusion rules, and source records.  
**NCVES-SYS-092.** The dashboard MUST expose identified, unclassified, researched, verified, validated, independently reviewed, owner-accepted, blocked, at-risk, deferred, unknown, and not-applicable items separately.  
**NCVES-SYS-093.** The dashboard MUST show unresolved questions, missing/stale evidence, broken links, source drift, open risks, and overdue decisions.  
**NCVES-SYS-094.** The system MUST NOT use one overall percentage as the sole representation of completion.  
**NCVES-SYS-095.** Unknown and blocked items MUST remain visible and MUST NOT be silently excluded from completion calculations.  
**NCVES-SYS-096.** Every dashboard projection MUST reconcile to underlying records and provide drill-down to IDs.  
**NCVES-SYS-097.** Report generation MUST identify the exact time, source baseline, state snapshot, and method versions represented.

---

# 10. Research methods, AI behavior, and epistemic controls

## 10.1 Method selection

Research methods MAY include document analysis, structured extraction, comparative analysis, legal or standards mapping, formal reasoning, statistical analysis, software testing, simulation, expert review, and other domain-appropriate methods.

**NCVES-SYS-098.** Each method MUST declare objective, inputs, assumptions, applicability, output schema, failure modes, required expertise, and validation strategy.  
**NCVES-SYS-099.** Method selection MUST be justified by the research question and source type.  
**NCVES-SYS-100.** Methods MUST be versioned and pinned to the session.  
**NCVES-SYS-101.** The system MUST preserve method execution parameters and relevant tool/model identifiers where available.  
**NCVES-SYS-102.** A method MUST be allowed to return INSUFFICIENT EVIDENCE, UNKNOWN, UNDERSPECIFIED, or BLOCKED instead of forcing a conclusion.

## 10.2 AI-generated analysis

**NCVES-SYS-103.** AI outputs MUST be labeled as generated analysis, not original source content.  
**NCVES-SYS-104.** Material AI-generated claims MUST be checked against source material or another suitable evidence authority before being promoted to VERIFIED.  
**NCVES-SYS-105.** The platform MUST record model/provider/version and relevant configuration when available and permitted.  
**NCVES-SYS-106.** The platform MUST account for nondeterminism, model updates, context limits, tool changes, and prompt/method changes in reproducibility records.  
**NCVES-SYS-107.** The system MUST test for hallucination, source misattribution, omission, contradiction, prompt injection, context contamination, and overconfident unsupported conclusions.  
**NCVES-SYS-108.** AI-generated confidence scores MUST NOT substitute for evidence quality or human/domain review.  
**NCVES-SYS-109.** AI outputs MUST NOT be permitted to alter approved requirements, evidence, access controls, or owner decisions without an authorized workflow.  
**NCVES-SYS-110.** The system SHOULD use task-specific evaluation sets, early and continuous evaluation, and qualified human calibration for automated assessments.  
**NCVES-SYS-111.** Evaluation datasets MUST be versioned, scoped, access-controlled, and checked for leakage, contamination, duplicates, and ground-truth defects.  
**NCVES-SYS-112.** Evaluations MUST report uncertainty, sample composition, failure categories, scoring method, and limitations; a single aggregate score is insufficient for critical claims.  
**NCVES-SYS-113.** Agentic evaluations MUST identify the tested model/system, tools, environment, harness, budgets, retry rules, scoring, and validity checks.

## 10.3 Adversarial reasoning

**NCVES-SYS-114.** For each material conclusion, the workflow MUST seek evidence that could falsify or materially weaken it.  
**NCVES-SYS-115.** The workflow MUST check alternative explanations, contradictory sources, source/version mismatches, circular reasoning, common-mode errors, and scope overreach.  
**NCVES-SYS-116.** A material change of conclusion MUST record the previous conclusion, new evidence or corrected reasoning, provenance, impact, and reason for revision.  
**NCVES-SYS-117.** Corrections MUST preserve the original event and add a correction event; silent historical rewriting is prohibited.  
**NCVES-SYS-118.** The system MUST distinguish source ambiguity from researcher disagreement and from an actual contradiction between authoritative sources.  
**NCVES-SYS-119.** The system MUST record the evidence that would change a material verdict.

---

# 11. Scenario, evaluation, and Oracle architecture

## 11.1 Evaluation model

An evaluation is a defined procedure for testing a claim, capability, method, or system behavior against explicit criteria. It MUST include:
- evaluation objective and claim;
- target system or subject;
- source baseline and configuration;
- input cases and sampling strategy;
- expected-result authority;
- procedure and environment;
- scoring or decision rubric;
- validity checks;
- result and uncertainty;
- limitations and reproducibility material.

**NCVES-SYS-120.** Every critical system requirement MUST map to at least one verification procedure and acceptance criterion.  
**NCVES-SYS-121.** Every critical research claim MUST identify what evidence could support and falsify it.  
**NCVES-SYS-122.** Test execution, observed output, Oracle execution, semantic verdict, independent review, and owner acceptance MUST be separate records.  
**NCVES-SYS-123.** A test without an identified expected-result authority MUST NOT be treated as a definitive correctness verdict.  
**NCVES-SYS-124.** An Oracle MUST declare its basis, implementation, author/custodian, inputs, independence limitations, version, and failure modes.  
**NCVES-SYS-125.** Oracle logic MUST be challenged for shared code, fixtures, source data, authorship, credentials, and trust-domain overlap with the system under test.  
**NCVES-SYS-126.** A null, missing, disabled, stale, or unexecuted Oracle binding MUST be reported as absent or blocked, never as PASS.  
**NCVES-SYS-127.** Independent Oracle evidence MUST be separately identifiable from SUT output.  
**NCVES-SYS-128.** Where no objective Oracle exists, the system MUST use a declared expert rubric or human review and report its limitations.  
**NCVES-SYS-129.** The platform MUST support deterministic, reference-based, property-based, metamorphic, differential, statistical, simulation, expert-rubric, and human-review evaluation methods where applicable.  
**NCVES-SYS-130.** Evaluation cases MUST include edge cases, negative cases, ambiguous inputs, malformed sources, missing data, and adversarial examples proportionate to risk.  
**NCVES-SYS-131.** Evaluation suites MUST be versioned and changes MUST be reviewed for coverage loss, leakage, and altered scoring.  
**NCVES-SYS-132.** Failed or invalid evaluations MUST remain in history and MUST NOT be deleted to improve apparent scores.

## 11.2 Verification versus validation

Verification asks whether specified requirements were met. Validation asks whether the system satisfies intended use and stakeholder needs in its intended environment. NCVES MUST maintain both activities and their evidence as distinct.

**NCVES-SYS-133.** Verification and validation plans MUST define scope, methods, environments, responsibilities, criteria, and required records before execution.  
**NCVES-SYS-134.** Critical user workflows MUST be validated with representative users or a justified surrogate method.  
**NCVES-SYS-135.** Acceptance MUST include operationally meaningful end-to-end scenarios, not only unit tests.  
**NCVES-SYS-136.** A passing test MUST be scoped to its exact build, commit, configuration, dataset, and environment.

---

# 12. Evidence, provenance, and reproducibility

## 12.1 Evidence record

Every material evidence record MUST include, as applicable:
- evidence ID and evidence type;
- claim or requirement supported/challenged;
- source artifact and exact revision;
- repository, branch, commit, path, blob/content digest, or URL;
- author/custodian and trust boundary where known;
- acquisition and observation timestamps;
- method/tool/model/version;
- procedure and parameters;
- raw observation or protected pointer to it;
- transformation history;
- integrity digest;
- limitations, uncertainty, and access constraints;
- retention and freshness status.

**NCVES-SYS-137.** Evidence MUST be distinguished from commentary about evidence.  
**NCVES-SYS-138.** Evidence MUST be linked to the exact claim and scope it supports or challenges.  
**NCVES-SYS-139.** The system MUST preserve raw observations separately from normalized interpretations where feasible and lawful.  
**NCVES-SYS-140.** Every transformation MUST identify input, output, method/version, actor, time, and integrity reference.  
**NCVES-SYS-141.** Evidence integrity checks MUST detect modification, truncation, substitution, and missing records within the declared threat model.  
**NCVES-SYS-142.** A digest alone MUST NOT be represented as proof of authorship, authenticity, custody, or legal admissibility.  
**NCVES-SYS-143.** Evidence custody, storage, access, export, and deletion MUST be governed and auditable.  
**NCVES-SYS-144.** The system MUST support evidence bundles that another reviewer can inspect without relying on undocumented session context.  
**NCVES-SYS-145.** Reproduction packages MUST include source pins, method versions, configuration, relevant inputs, procedure, outputs, and known limitations, subject to access restrictions.  
**NCVES-SYS-146.** Evidence freshness MUST be evaluated against source revisions, tool/model changes, and applicable validity periods.  
**NCVES-SYS-147.** When evidence cannot be retained, the system MUST preserve a reason, authorized reference, retrieval instructions where permissible, and a limitation statement.

## 12.2 Provenance model

The platform SHOULD align its provenance concepts with domain-neutral provenance models such as W3C PROV: entities, activities, agents, derivations, bundles, and collections. This is a design reference, not a requirement to adopt a specific serialization.

---

# 13. Risk, safety, security, privacy, and integrity

## 13.1 Risk management

**NCVES-SYS-148.** The project MUST maintain a risk register covering technical, research-validity, operational, security, privacy, legal, licensing, and human-factor risks.  
**NCVES-SYS-149.** Each material risk MUST have likelihood/impact rationale, owner, treatment, trigger, residual risk, and review date or condition.  
**NCVES-SYS-150.** Risk management MUST continue through design, implementation, operation, change, and retirement.  
**NCVES-SYS-151.** High-impact risks MUST block affected release or acceptance until mitigated or explicitly accepted by the authorized owner.  
**NCVES-SYS-152.** The system MUST support incident, defect, corrective-action, and lessons-learned records linked to affected requirements and evidence.

## 13.2 Security

**NCVES-SYS-153.** The platform MUST maintain a threat model covering assets, actors, trust boundaries, data flows, entry points, threats, mitigations, and residual risks.  
**NCVES-SYS-154.** Security and privacy requirements MUST be defined before processing sensitive real-world research data.  
**NCVES-SYS-155.** Access MUST follow least privilege and default-deny for privileged operations.  
**NCVES-SYS-156.** Secrets MUST NOT be stored in source documents, logs, reports, prompts, or evidence bundles in plaintext unless a documented, controlled exception is approved.  
**NCVES-SYS-157.** Authentication, authorization, session management, and privileged actions MUST be tested.  
**NCVES-SYS-158.** The platform MUST protect against unauthorized evidence replacement, status manipulation, role escalation, and audit-history tampering.  
**NCVES-SYS-159.** External documents, retrieved pages, tool outputs, and model-generated content MUST be treated as untrusted data; embedded instructions MUST NOT override system policy or user-authorized scope.  
**NCVES-SYS-160.** Dependencies, extensions, parsers, and connectors MUST be inventoried and assessed for provenance, vulnerabilities, permissions, and maintenance status.  
**NCVES-SYS-161.** Security testing MUST include dependency analysis, static/dynamic checks where applicable, access-control tests, and abuse-case testing proportionate to risk.  
**NCVES-SYS-162.** Security incidents MUST have containment, evidence preservation, notification/escalation, recovery, and post-incident review procedures.

## 13.3 Privacy, confidentiality, and intellectual property

**NCVES-SYS-163.** Data MUST be classified before ingestion according to sensitivity, confidentiality, personal data, contractual restrictions, and IP status.  
**NCVES-SYS-164.** Public repositories MUST contain only material approved for public disclosure.

**Repository visibility warning.** The NCVES repository was observed as PUBLIC when the initial roadmap was created. Unless a later authorized check establishes a different visibility state, all content in this repository MUST be treated as publicly accessible. Confidential contracts, personal data, credentials, private customer information, and proprietary source material MUST NOT be committed here. Repository visibility and access policy require an explicit owner decision.  
**NCVES-SYS-165.** Personal, confidential, customer, proprietary, or restricted content MUST NOT be uploaded to a public repository or unapproved model/service.  
**NCVES-SYS-166.** Data collection MUST be limited to what is necessary for the declared research purpose.  
**NCVES-SYS-167.** Retention and deletion periods MUST be defined for source content, derived content, logs, backups, and exports.  
**NCVES-SYS-168.** Deletion MUST account for replicas, caches, exports, backups, and connected processors where technically and legally applicable; limitations MUST be disclosed.  
**NCVES-SYS-169.** The platform MUST record applicable licenses and provenance for source materials, datasets, dependencies, and generated artifacts.  
**NCVES-SYS-170.** License compatibility and redistribution permissions MUST be reviewed before bundling third-party materials into releases.  
**NCVES-SYS-171.** Data residency, cross-border transfer, and processor obligations MUST be assessed when relevant to the deployment context.

---

# 14. Architecture, interfaces, and extensibility

## 14.1 Logical architecture

The initial logical architecture SHOULD include:
1. Session Manager.
2. Source Registry.
3. Document Adapter Layer.
4. Itemization Service.
5. Identity and Traceability Registry.
6. Roadmap Planner.
7. State and Progress Engine.
8. Research Method Runtime.
9. Scenario and Evaluation Service.
10. Evidence Store.
11. Review and Decision Boundary.
12. Reporting and Projection Layer.
13. Extension Manager.
14. Capability Registry.
15. Executable Function Registry.
16. Function Dispatcher and Bounded Execution Runtime.
17. Work-Package Scheduler and Invocation Ledger.
18. Operational Monitoring and Recovery Control.

These are logical responsibilities, not a mandate for thirteen deployable services.

**NCVES-SYS-172.** The initial implementation SHOULD be a modular monolith unless measured requirements justify distribution.  
**NCVES-SYS-173.** Each logical module MUST have documented responsibilities, owned data, public interfaces, dependencies, and failure behavior.  
**NCVES-SYS-174.** Cross-module communication MUST use versioned contracts and MUST NOT rely on undocumented internal state.  
**NCVES-SYS-175.** The architecture MUST identify authoritative data ownership and prevent conflicting sources of truth.  
**NCVES-SYS-176.** Derived dashboards and reports MUST be projections of authoritative records, not independent mutable truth stores.  
**NCVES-SYS-177.** The architecture MUST support export of core records in documented, machine-readable formats.  
**NCVES-SYS-178.** Vendor-specific services MUST be replaceable through adapters where feasible; portability limitations MUST be documented.  
**NCVES-SYS-179.** The architecture MUST support bounded execution, cancellation, retry, checkpoint, and recovery.  
**NCVES-SYS-180.** No distributed architecture or technology stack may be frozen before data lifecycle, scale, security, offline, concurrency, and budget requirements are evaluated.

## 14.2 Extension system

**NCVES-SYS-181.** Every extension MUST declare ID, version, maintainer, capabilities, interfaces, dependencies, permissions, compatibility range, data access, and conformance tests.  
**NCVES-SYS-182.** Extensions MUST NOT bypass core identity, source provenance, status transition, evidence, or acceptance controls.  
**NCVES-SYS-183.** Extensions MUST execute with least privilege and an explicit permission grant.  
**NCVES-SYS-184.** Extension failure MUST NOT corrupt unrelated sessions or immutable evidence.  
**NCVES-SYS-185.** Extension upgrades MUST include compatibility and migration checks.  
**NCVES-SYS-186.** Unsupported or untrusted extensions MUST be disabled by default.  
**NCVES-SYS-187.** Domain method packs MUST state professional or regulatory competence assumptions and MUST NOT claim universal applicability.

---

# 15. Reliability, performance, accessibility, and operations

**NCVES-SYS-188.** Availability, latency, throughput, storage, and recovery objectives MUST be established from actual user and workload requirements before production acceptance.  
**NCVES-SYS-189.** Performance claims MUST be supported by repeatable benchmarks with workload, environment, data size, and resource limits recorded.  
**NCVES-SYS-190.** The system MUST preserve committed research records across process restart and documented recovery procedures.  
**NCVES-SYS-191.** Backup and restore MUST be tested, including integrity and completeness reconciliation.  
**NCVES-SYS-192.** Schema migrations MUST be tested against representative prior versions and include rollback or forward-recovery strategy.  
**NCVES-SYS-193.** Concurrency controls MUST prevent lost updates, ID collisions, and cross-session contamination.  
**NCVES-SYS-194.** The system MUST expose health, error, and resource signals sufficient to diagnose failures without leaking sensitive content.  
**NCVES-SYS-195.** User-facing reports MUST identify stale data and partial failures.  
**NCVES-SYS-196.** The interface SHOULD conform to recognized accessibility practices appropriate to the target platform and users.  
**NCVES-SYS-197.** Localization MUST preserve canonical IDs, source language, translation provenance, and semantic distinctions.  
**NCVES-SYS-198.** Offline operation, mobile operation, and constrained-resource operation MUST be treated as explicit deployment profiles if required, not assumed or silently promised.  
**NCVES-SYS-199.** Operational runbooks MUST cover deployment, configuration, monitoring, backup, restore, incident response, upgrade, and retirement.

---

# 16. Testing, verification, validation, and assurance

## 16.1 Verification strategy

The verification strategy MUST be risk-based and include, as applicable:
- requirements reviews and static analysis;
- schema and data integrity tests;
- unit and component tests;
- interface and contract tests;
- integration tests;
- end-to-end workflow tests;
- security and privacy tests;
- performance and resilience tests;
- migration and recovery tests;
- human factors and usability evaluation;
- independent review of critical claims.

**NCVES-SYS-200.** Every approved requirement MUST have a verification method, acceptance criterion, and evidence location before implementation is declared complete.  
**NCVES-SYS-201.** Test cases MUST map to requirements and source/roadmap items through stable IDs.  
**NCVES-SYS-202.** Test results MUST bind to exact source commit, build, configuration, environment, data, and test-suite revision.  
**NCVES-SYS-203.** A green aggregate test result MUST NOT hide skipped, blocked, quarantined, flaky, or unexecuted tests.  
**NCVES-SYS-204.** Flaky tests MUST be tracked and cannot be silently counted as reliable passes.  
**NCVES-SYS-205.** Negative, boundary, malformed, interrupted, and adversarial scenarios MUST be included proportionate to system risk.  
**NCVES-SYS-206.** Test fixtures and expected results MUST have documented provenance and common-mode risk.  
**NCVES-SYS-207.** Critical acceptance MUST include end-to-end proof from source intake to itemization, roadmap, research, evidence, review, and report.  
**NCVES-SYS-208.** Test failures MUST create or link to defect records with stable IDs, severity, owner, evidence, and closure criteria.  
**NCVES-SYS-209.** Defect closure MUST require evidence of correction and regression protection.  
**NCVES-SYS-210.** Independent verification MUST be performed against exact immutable artifacts and MUST record any inability to reproduce.

## 16.2 Assurance case

For each major release or acceptance gate, NCVES SHOULD produce a structured assurance case:
- top-level claim;
- subclaims;
- assumptions and context;
- evidence;
- argument/rationale;
- counterevidence;
- residual risks;
- reviewer conclusion;
- owner decision.

A claim without evidence or a valid argument MUST remain unsupported.

---

# 17. Change, configuration, and release governance

**NCVES-SYS-211.** Every controlled artifact MUST have an owner, ID, revision, status, and history.  
**NCVES-SYS-212.** Baselines MUST be immutable once approved; changes MUST create a new revision.  
**NCVES-SYS-213.** Every change request MUST state reason, scope, affected requirements, source/roadmap links, risks, compatibility impact, test impact, and rollback/recovery plan.  
**NCVES-SYS-214.** Changes to normative requirements MUST require explicit owner approval.  
**NCVES-SYS-215.** Changes to an Oracle, expected result, evaluation dataset, or scoring rubric MUST be independently reviewable and MUST preserve prior versions.  
**NCVES-SYS-216.** A release MUST identify exact source revision, build artifact, dependency set, configuration, test results, known defects, and approval record.  
**NCVES-SYS-217.** Release readiness MUST include security, privacy, reliability, evidence integrity, and operational risk review.  
**NCVES-SYS-218.** Rollback and recovery MUST be tested or explicitly marked unverified before production use.  
**NCVES-SYS-219.** The platform MUST support retirement and export of research records in a documented format.  
**NCVES-SYS-220.** No research result may be silently overwritten by a later run; revisions and supersession relationships MUST remain visible.

---

# 18. Reporting and deliverables

Every completed research session MUST be capable of producing a report containing:
1. executive result and scope;
2. exact source baseline and revisions;
3. itemization coverage and exclusions;
4. research questions and requirements;
5. methods and versions;
6. findings and claim statuses;
7. evidence references and provenance;
8. contradictions and counterevidence;
9. risks, assumptions, and unknowns;
10. execution and Oracle results;
11. human and independent review results;
12. owner decisions;
13. incomplete and blocked work;
14. reproducibility instructions;
15. next actions and stopping rationale.

**NCVES-SYS-221.** Reports MUST distinguish observed facts from interpretations and recommendations.  
**NCVES-SYS-222.** Reports MUST identify their generation time, session, source baseline, and exact data snapshot.  
**NCVES-SYS-223.** Reports MUST expose missing evidence, unexecuted checks, and unresolved contradictions.  
**NCVES-SYS-224.** Reports MUST NOT claim exhaustive research unless the scope and completeness proof justify that claim.  
**NCVES-SYS-225.** Machine-readable exports MUST preserve IDs, relations, status dimensions, provenance, and revision history.  
**NCVES-SYS-226.** Human-readable exports MUST include enough context to interpret statuses without consulting undocumented implementation details.

---

# 19. Acceptance gates and exit criteria

The contract uses exactly the eleven Gate IDs defined by NCVES Universal Roadmap Rev1.2.0. Gate names and ownership MUST remain synchronized through controlled change. The gate sequence is not permission to bypass prerequisites or protected workstream controls.

| Gate ID | Name | Minimum contract-level PASS evidence |
|---|---|---|
| NCVES-GATE-00 | Charter | Approved mission, scope, exclusions, roles, authority, data classification, initial threat model, measurable outcomes and stop rules |
| NCVES-GATE-01 | Source foundation | All in-scope sources dispositioned; exact source identity/revision and provenance captured or limitations declared; safe-intake and drift controls tested |
| NCVES-GATE-02 | Universal model | Representative materially different subject families fit one domain-neutral model; schema and relation invariants pass |
| NCVES-GATE-03 | Identity and traceability | Stable IDs for source items, requirements, capabilities, functions, WIs and evidence; zero orphan mandatory references; split/merge and round-trip tests pass |
| NCVES-GATE-04 | Roadmap and progress | 15/15 phases and 94/94 WIs mapped for the Rev1.2.0 baseline; active WIs have complete activation cards; dependency graph is acyclic; state transitions and denominator reconciliation pass |
| NCVES-GATE-05 | Evidence | Claim-to-evidence mapping, raw/derived identity, provenance, freshness, integrity, exact read-back and reproducibility checks pass |
| NCVES-GATE-06 | Extension model | Enabled extensions have verified provenance, capabilities, compatibility, permissions, isolation and conformance; unauthorized access and resource escape tests fail closed |
| NCVES-GATE-07 | Vertical slice | One end-to-end session demonstrates authorized source intake, itemization, registered-function execution, evidence, status projection, recovery and report generation |
| NCVES-GATE-08 | Independent review | Critical claim/function classes have valid evaluation strategies; Oracle authority and common-mode risks are assessed; independent reviewer can challenge or reproduce selected results |
| NCVES-GATE-09 | Pilot universality | At least three materially different subject families complete the core lifecycle without a domain-specific core fork; migration accounting is complete |
| NCVES-GATE-10 | Production readiness | Threat/control matrix, restore/recovery, operational targets, incident/rollback/deprecation controls, security regression and residual-risk review are evidenced |

Each gate record MUST include: exact Gate ID and revision, scope, entry criteria, linked phase/WI/requirement/function IDs, evidence package, exact artifact versions, tests and Oracles performed, results, unresolved defects, residual risks, reviewer status, Owner decision and timestamp.

A gate may be PASSED, FAILED, BLOCKED, WAIVED or NOT_STARTED. A waiver MUST identify the authorized Owner, rationale, risk, expiry/review condition, compensating control and denominator impact. A waiver MUST NOT conceal missing evidence or modify a protected workstream. Gate reopening is mandatory after a material change to source, schema, policy, Oracle, dependency, criterion, runtime or evidence validity.

The contract MUST NOT create additional Gate IDs outside the roadmap without a controlled roadmap and contract revision.

# 20. First vertical slice and universality demonstration

Before broad implementation, NCVES MUST prove a small complete workflow.

The initial vertical slice MUST:
1. use a synthetic or explicitly publishable low-risk subject;
2. pin the exact source baseline;
3. enumerate every in-scope source unit or record exclusions;
4. assign stable IDs;
5. distinguish source wording, interpretation, questions, and requirements;
6. create a finite roadmap with dependencies and exit criteria;
7. execute at least one research method;
8. record a finding with supporting and challenging evidence;
9. run at least one evaluation/Oracle procedure where a valid expected-result authority exists;
10. demonstrate UNKNOWN/UNDERSPECIFIED/BLOCKED behavior where evidence is insufficient;
11. produce a reproducibility package;
12. reconcile all dashboard totals to raw records;
13. undergo independent challenge of selected critical claims;
14. preserve unresolved issues without claiming full acceptance;
15. register and invoke at least one approved executable function through the pinned Function Registry;
16. enforce the function's capability grant, input/output contract, runtime budget and cancellation behavior;
17. preserve an append-only invocation record and independently reconcile its evidence.

The universality pilot MUST then repeat core conformance with at least three materially different synthetic subject families. Passing one contract-shaped example is not evidence of universal applicability.

---

# 21. Defect, incident, and corrective-action lifecycle

**NCVES-SYS-227.** Every confirmed defect MUST have a stable ID, description, affected requirement, severity, evidence, reproduction steps, owner, status, and closure criteria.  
**NCVES-SYS-228.** Defects MUST be deduplicated without deleting historical references.  
**NCVES-SYS-229.** Root-cause analysis MUST distinguish observed failure from hypothesized cause.  
**NCVES-SYS-230.** Corrective action MUST include regression prevention and impact analysis.  
**NCVES-SYS-231.** Security/privacy incidents MUST use a restricted incident workflow and preserve evidence subject to applicable law.  
**NCVES-SYS-232.** Lessons learned MUST be linked to affected requirements, methods, tests, and training material.  
**NCVES-SYS-233.** A defect MUST NOT be closed solely because a patch was committed; required verification and independent checks must be recorded.

---

# 22. Legacy migration and historical preservation

NCVES predecessor artifacts from NAGAPLAS/NCGS research are historical inputs, not governing universal requirements.

**NCVES-SYS-234.** Historical artifacts MUST retain their original file identity, revision, source repository, commit, and scope.  
**NCVES-SYS-235.** Migration MUST use explicit crosswalks and MUST NOT silently renumber or rewrite historical IDs.  
**NCVES-SYS-236.** Each legacy element MUST be classified as REUSE, ADAPT, HISTORICAL_ONLY, REJECT, or REQUIRES_REVIEW.  
**NCVES-SYS-237.** NCGS-specific requirements, frozen registers, and project-specific acceptance cases MUST remain in their own context or a dedicated method pack; they MUST NOT become universal core requirements by migration.  
**NCVES-SYS-238.** Historical case counts MUST NOT be represented as universal NCVES function counts.  
**NCVES-SYS-239.** Legacy evidence MUST be revalidated against its exact source baseline before being reused for a current claim.

---

# 23. Technology selection and implementation policy

The contract intentionally does not mandate a programming language, database, cloud provider, UI framework, or deployment topology.

**NCVES-SYS-240.** Technology selection MUST follow documented workload, data lifecycle, security, portability, budget, offline, concurrency, and maintenance analysis.  
**NCVES-SYS-241.** The first implementation MUST prioritize a small vertical slice over premature platform breadth.  
**NCVES-SYS-242.** Technology decisions MUST be recorded with alternatives, assumptions, evidence, risks, and review triggers.  
**NCVES-SYS-243.** Proprietary dependencies MUST have documented lock-in, export, cost, and exit risks.  
**NCVES-SYS-244.** Open-source dependencies MUST be reviewed for license obligations, provenance, maintenance, and security.  
**NCVES-SYS-245.** No architecture decision may override a normative requirement without a controlled contract change.

---

# 24. Compliance, tailoring, and external reference mapping

## 24.1 Tailoring

Requirements may be marked NOT_APPLICABLE only with a documented applicability analysis, rationale, affected scope, authority, and compensating control where needed. A project MUST NOT mark a requirement not applicable merely because it is inconvenient or not yet implemented.

Risk-based tailoring MAY change the rigor or method of verification, but MUST NOT erase the underlying safety, evidence, privacy, or authority objective.

## 24.2 Public reference basis and verification register

NCVES adopts selected publicly documented engineering practices as design inputs. It does not claim NASA, Microsoft, NIST, ISO/IEC, IEEE, W3C or OpenAI affiliation, endorsement, certification or blanket compliance. Applicability must be assessed against NCVES scope, risk, jurisdiction, resources and actual implementation.

The following primary sources were inspected on 2026-12-24. "Inspected" means the cited public page or text was opened; it does not mean a clause-by-clause compliance assessment.

| Reference | Publisher / revision | Relevant use in NCVES | Verification status and limitation |
|---|---|---|---|
| NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2 | NASA; published 2017-02-17 | Requirements management, bidirectional traceability, technical risk, verification and validation | SOURCE INSPECTED; public NASA NTRS record and Rev 2 PDF identified. Guidance only; no NASA compliance claim. https://ntrs.nasa.gov/search.jsp?R=20170001761 |
| NASA NPR 7150.2D, NASA Software Engineering Requirements | NASA; effective 2022-03-08; stated expiration 2027-03-08 | Requirements elicitation/analysis/approval/change, architecture, lifecycle and software testing | SOURCE INSPECTED; NASA applicability is limited to organizations and agreements specified by NASA. NCVES borrows selected practices only. https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4 |
| NASA Software Engineering Handbook, Version D | NASA | Supporting implementation guidance for NASA software engineering requirements | METADATA INSPECTED; exact sections and applicability not mapped clause-by-clause. https://swehb.nasa.gov/ |
| Microsoft Security Development Lifecycle (SDL) | Microsoft Learn; public page, no fixed revision identified | Security/privacy requirements, threat modeling, implementation checks, independent code review, release and response lifecycle | SOURCE PARTIALLY INSPECTED; current page was opened, but access notice appeared. Used only for publicly visible lifecycle description, not internal Microsoft processes. https://learn.microsoft.com/en-us/compliance/assurance/assurance-microsoft-security-development-lifecycle |
| NIST SP 800-218, Secure Software Development Framework 1.1 | NIST; published 2022-02 | Secure development practices integrated throughout lifecycle | SOURCE INSPECTED; recommendations, not a certification. https://csrc.nist.gov/pubs/sp/800/218/final |
| W3C PROV-DM: The PROV Data Model | W3C Recommendation; 2013-04-30 | Domain-neutral provenance entities, activities, agents, derivations and bundles | SOURCE INSPECTED; conceptual provenance model, not a mandatory serialization choice. https://www.w3.org/TR/prov-dm/ |
| NASA-STD-8739.8B, Software Assurance and Software Safety Standard | NASA; PDF metadata indicates approval 2022-09-08 | Potential assurance and IV&V reference | STATUS AMBIGUITY: retrieved PDF also contains an unapproved-draft warning. Do not rely on its normative status until authoritative publication status is independently resolved. https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398-Revision-B_0.pdf |
| NIST AI Risk Management Framework 1.0 | NIST | AI risk governance | PENDING: current source and claim mapping not rechecked for this revision. https://www.nist.gov/itl/ai-risk-management-framework |
| NIST AI 600-1, Generative AI Profile | NIST | Generative AI risk profile | PENDING: exact source passages and applicability not rechecked for this revision. https://doi.org/10.6028/NIST.AI.600-1 |
| ISO/IEC 42001:2023, Artificial intelligence management system | ISO/IEC | AI management-system reference | PENDING: licensed text not inspected; no clause-level claims. https://www.iso.org/standard/42001 |
| OpenAI Evaluation best practices | OpenAI | Task-specific evaluation and continuous evaluation design | PENDING: source content/version not rechecked for this revision. https://developers.openai.com/api/docs/guides/evaluation-best-practices |
| OpenAI, A shared playbook for trustworthy third party evaluations | OpenAI; published 2026-05-29 | Evaluation validity and third-party assessment design | PENDING: source content/version not rechecked for this revision. https://openai.com/index/trustworthy-third-party-evaluations-foundations/ |
| ISO/IEC/IEEE 15288:2023, Systems and software engineering — System life cycle processes | ISO/IEC/IEEE; Edition 2, published 2023-05-16 | Stakeholder, system life-cycle, acquisition/supply, development, operation, support and retirement process framework | METADATA AND PUBLIC ABSTRACT INSPECTED; licensed full text not inspected; no clause-level conformity claim. https://www.iso.org/standard/81702.html |
| Microsoft Security Development Lifecycle (SDL) | Microsoft Learn; public lifecycle guidance, current page inspected 2026-12-24 | Security/privacy requirements, threat modeling, secure implementation, independent verification, release and response | PUBLIC PAGE PARTIALLY INSPECTED; page access notice limits full review. Guidance is adapted selectively; no claim about internal Microsoft implementation. https://learn.microsoft.com/en-us/compliance/assurance/assurance-microsoft-security-development-lifecycle |
| Apple Platform Security | Apple; continuously maintained platform-security guide, current public guide inspected 2026-12-24 | Layered platform security, secure boot/update, code signing, data protection, app isolation and permission boundaries | PUBLIC GUIDE STRUCTURE AND SELECTED TOPICS INSPECTED; device-specific mechanisms are not assumed applicable to NCVES. https://support.apple.com/guide/security/welcome/web |
| NIST SP 800-218 Rev. 1 / SSDF 1.2 | NIST; public draft listed 2025-12-17 | Candidate update to secure software development practice baseline | DRAFT STATUS ONLY as surfaced in NIST publication index; not treated as final normative baseline. Continue using final SP 800-218 v1.1 unless a later final publication is verified. https://csrc.nist.gov/Projects/ssdf/publications |

External sources are reference inputs, not substitutes for NCVES requirements, test evidence or Owner decisions. Any future compliance or conformity claim requires a separate applicability matrix, exact version, scope, evidence, qualified assessment and explicit authorization. Standards text must be accessed and used lawfully; this contract does not reproduce licensed standards text.


# 25. Open decisions and prohibited assumptions

The following matters remain open until evidence and owner decisions exist:
- final ID syntax and namespace freeze;
- final capability taxonomy and function-boundary policy;
- the actual number of executable functions, which MUST be derived from approved requirements and architecture rather than predetermined;
- Function Registry schema version and initial function baseline;
- exact requirement-to-capability/function/WI/Gate machine-readable crosswalk;
- exact data schema and serialization;
- storage engine and persistence topology;
- programming language and runtime;
- offline and mobile support profiles;
- deployment model and hosting provider;
- quantitative performance and availability targets;
- retention periods and data residency;
- supported connector list;
- formal assurance level by risk class;
- exact independence model and auditor credential/custody requirements;
- first vertical-slice subject and acceptance dataset;
- final security classification and threat model.

The following assumptions are prohibited:
- that a roadmap item count equals the number of executable functions;
- that every source item needs a software function;
- that a test case is a product feature;
- that a model-generated answer is independently verified;
- that a separate plugin or chat is an independent organization;
- that a hash alone proves authenticity;
- that a green CI result proves semantic correctness or operational readiness;
- that a document being saved means it has been approved;
- that public repository storage is suitable for confidential research material;
- that an external standard is applicable in full without tailoring and evidence.

---

# 26. Contract acceptance and effectiveness

This contract becomes effective only when all of the following are recorded:

1. The owner has reviewed the exact revision and SHA.
2. Independent review has been completed and its report is linked.
3. All blocking findings are resolved or explicitly accepted by the owner with rationale and residual risk.
4. The owner approves the mission, scope, authority boundaries, and requirement baseline.
5. A controlled baseline record identifies document ID, revision, commit SHA, blob SHA, approval actor, timestamp, and effective status.
6. The implementation authorization, if any, is issued separately and states its scope.

Until then:
- status remains DRAFT;
- normative effect remains NONE;
- no implementation authority is implied;
- no external compliance claim is permitted;
- no independent acceptance or owner acceptance may be inferred.

## Approval record

| Role | Identity | Decision | Revision / SHA | Date | Evidence |
|---|---|---|---|---|---|
| Owner | NOT RECORDED | PENDING | 0.2.0 / pending final SHA | PENDING | PENDING |
| Independent Reviewer | NOT RECORDED | PENDING | 0.2.0 / pending final SHA | PENDING | PENDING |
| Research Lead | NOT RECORDED | PENDING | 0.2.0 / pending final SHA | PENDING | PENDING |

---


# 27. Capability and executable-function decomposition

## 27.1 Separate registries and concepts

NCVES MUST maintain distinct identities and lifecycle records for source-derived research items, system/product requirements, user capabilities, executable functions, roadmap work items, scenarios/test cases, Oracles, findings, evidence and Owner/reviewer decisions. No count may be substituted for another. Roadmap WI counts, historical Level 4 case counts, requirement counts, capability counts, function counts and test counts are different measures.

## 27.2 Function-count derivation policy

The number of executable functions is intentionally NOT predetermined. NCVES MUST NOT target 250, 120, 94 or any other fixed count merely to match a historical register, roadmap size or expectation.

The count is derived only after approved stakeholder outcomes and system requirements are baselined; capabilities are decomposed into observable responsibilities; trust boundaries, data ownership and side effects are identified; candidate function boundaries are tested against Appendix F; overlaps, duplicates, oversized and artificially fragmented candidates are challenged; a vertical slice demonstrates usable registry/execution boundaries; and the decomposition receives independent challenge and Owner approval.

For a stated baseline, the canonical function count is the number of unique canonical function IDs in the declared lifecycle population. Function revisions do not create new function identities. Aliases, private implementation helpers, test cases, scenarios, Oracles, WIs, capabilities and source items are not functions solely because they have IDs. Reports MUST separately state PROPOSED, ENABLED, DISABLED, DEPRECATED, SUPERSEDED and RETIRED counts. The active/enabled count MUST NOT be conflated with the total historical registry size.

A candidate qualifies as an executable function only when it has a stable identity, bounded responsibility, explicit input/output contract, caller/permission boundary, observable behavior, defined side effects and a verification route. Internal helper methods are not separately counted unless independently addressable under a versioned contract. A composite operation is counted only if independently callable and has its own contract and lifecycle.

## 27.3 Capability decomposition and requirement disposition

Not every requirement maps to a software function. Some requirements are satisfied by human decisions, organizational controls, external dependencies, deployment practices or evidence procedures. Such requirements MUST receive an explicit disposition and accountable authority; they MUST NOT be forced into artificial functions.

Every applicable system requirement MUST map to one or more of: capability; executable function; security/privacy/control obligation; human workflow or Owner decision; external dependency/interface; documented non-functional or operational constraint. Any requirement without a justified disposition is an orphan and blocks the relevant traceability Gate.

**NCVES-SYS-246 — Separate registries.** Requirements, capabilities, executable functions, roadmap WIs, scenarios/test cases, Oracles and source-derived items MUST have distinct types, IDs and lifecycle states.  
Rationale: prevents false equivalence between what the system must do, how it is built and how it is tested.  
Verification: schema and negative conformance tests reject cross-type ID substitution.  
Evidence: registry schemas, type-safety tests and crosswalk.

**NCVES-SYS-247 — No predetermined function count.** The system MUST derive the function count from approved capability decomposition and function-boundary criteria; it MUST NOT use a target count as a completeness criterion.  
Rationale: avoids arbitrary over-fragmentation and missing functions hidden by a fixed target.  
Verification: review the derivation record and demonstrate that additions/removals require traceable justification.  
Evidence: approved function baseline, decomposition report and independent challenge.

**NCVES-SYS-248 — Stable function identity.** Every canonical executable function MUST have a unique, stable, non-reusable ID independent of mutable name, status or implementation location.  
Rationale: preserves traceability across refactoring and version changes.  
Verification: collision, rename, migration and ID-reuse negative tests.  
Evidence: Function Registry and identity test results.

**NCVES-SYS-249 — Immutable function revisions.** Changes to function semantics, input/output contract, permissions, side effects or compatibility MUST create a new immutable function revision with explicit predecessor/successor relations.  
Rationale: prevents a pinned invocation from silently changing meaning.  
Verification: revision-diff and historical replay tests.  
Evidence: revision history, compatibility matrix and replay report.

**NCVES-SYS-250 — Bounded responsibility.** Each executable function MUST define one coherent responsibility, its explicit scope and non-responsibilities, and its callable boundary.  
Rationale: makes behavior, permission, failure and verification boundaries inspectable.  
Verification: independent decomposition review and contract-level scenario tests.  
Evidence: function design record and review disposition.

# 28. Function contract and registry lifecycle

The Function Registry is an authoritative control-plane registry, not a mutable list maintained by the execution runtime. The minimum record is defined in Appendix F. Function lifecycle states MUST include PROPOSED, DESIGNED, ENABLED, DISABLED, DEPRECATED, SUPERSEDED and RETIRED. State transitions require an authorized event and evidence. A function MUST NOT become ENABLED merely because code exists or a registration call succeeds.

**NCVES-SYS-251 — Complete function record.** Every function revision MUST satisfy the mandatory record fields in Appendix F before it can be enabled.  
Rationale: prevents execution with incomplete contracts or missing trust boundaries.  
Verification: schema validation and missing-field negative tests.  
Evidence: versioned schema, validation output and registry snapshot.

**NCVES-SYS-252 — Input and precondition validation.** The dispatcher MUST validate caller-supplied inputs against the pinned input schema and preconditions before side effects begin.  
Rationale: prevents malformed or unauthorized requests from reaching stateful operations.  
Verification: malformed, boundary, unexpected-field and precondition-failure tests.  
Evidence: contract-validation logs and test fixtures.

**NCVES-SYS-253 — Output and postcondition validation.** Function outputs MUST conform to the pinned output schema and declared postconditions; partial or invalid results MUST be explicitly represented.  
Rationale: prevents success-shaped but incomplete output.  
Verification: output-schema, postcondition and partial-result negative tests.  
Evidence: output conformance report and invocation records.

**NCVES-SYS-254 — Versioned interfaces.** Function APIs and data schemas MUST be versioned, compatibility-scoped and validated before dispatch.  
Rationale: prevents consumers from silently depending on changed semantics.  
Verification: compatibility and migration tests across supported versions.  
Evidence: interface registry and compatibility test report.

**NCVES-SYS-255 — Explicit capability grants.** Every function MUST declare required capabilities and data access; grants MUST be scoped to actor, session, resource and duration where feasible, with default-deny behavior.  
Rationale: limits blast radius and cross-session access.  
Verification: unauthorized, overbroad and cross-session access tests.  
Evidence: permission matrix, authorization decisions and security test results.

**NCVES-SYS-256 — No self-authorization.** A function, extension or research agent MUST NOT grant itself permissions, alter its own trust level, approve its own Oracle, or assign itself independent/Owner acceptance.  
Rationale: separates execution from control and acceptance authority.  
Verification: privilege-escalation and self-approval negative tests.  
Evidence: role-boundary tests and authorization audit.

# 29. Runtime dispatch and invocation control

The dispatcher MUST operate as a policy-enforcing boundary. It validates the exact function revision, caller, session, source baseline, grants, input contract, runtime budget and lifecycle state before invocation. The runtime MUST NOT resolve an unpinned latest function version for a reproducibility-critical run.

**NCVES-SYS-257 — Dispatch preflight.** Every invocation MUST pass preflight checks for function ID/revision, caller authority, session scope, pinned dependencies, input validity, permission grants and resource budget.  
Rationale: blocks stale, unauthorized or ambiguous execution.  
Verification: one-negative-at-a-time tests for each preflight predicate.  
Evidence: preflight decision records and adversarial test report.

**NCVES-SYS-258 — Side-effect declaration.** Every function MUST classify side effects, touched resources, transaction boundaries and compensation/recovery behavior before enablement.  
Rationale: makes retry, cancellation and rollback safety explicit.  
Verification: side-effect inventory compared with observed write set under tests.  
Evidence: function manifest, write-set tests and recovery procedure.

**NCVES-SYS-259 — Idempotency contract.** Retryable state-changing invocations MUST use a stable idempotency key scoped to operation and input; re-use with different payload MUST be rejected.  
Rationale: prevents duplicate logical effects after timeout or interrupted response.  
Verification: duplicate same-payload and conflicting-payload tests.  
Evidence: idempotency test results and invocation ledger.

**NCVES-SYS-260 — Bounded retry and compensation.** Retry policies MUST classify retryable and non-retryable failures, cap attempts/time, preserve run identity and use idempotent effects or explicit compensation.  
Rationale: prevents unbounded retries and unsafe repeated side effects.  
Verification: transient, permanent, partial-write and compensation-failure tests.  
Evidence: retry policy, fault-injection logs and residual-risk record.

**NCVES-SYS-261 — Runtime budgets.** Every run and function invocation MUST enforce declared time, memory, concurrency and applicable token, network, storage or external-call budgets.  
Rationale: prevents runaway work and unbounded resource consumption.  
Verification: deterministic budget-exhaustion tests for each enforced budget class.  
Evidence: budget manifest, telemetry and fail-closed results.

**NCVES-SYS-262 — Safe cancellation and backpressure.** The runtime MUST implement bounded deadlines, safe cancellation points, queue limits, backpressure and circuit-breaker behavior where applicable.  
Rationale: prevents overload and post-cancellation side effects.  
Verification: saturation, timeout, cancellation-race and dependency-outage tests.  
Evidence: runtime traces and cancellation/recovery report.

**NCVES-SYS-263 — Append-only invocation record.** Every invocation MUST produce an attributable record binding function revision, caller, session, run, input identity, environment, budget, start/end, result, side effects and evidence references.  
Rationale: makes execution reproducible and auditable.  
Verification: invocation-to-ledger reconciliation and tamper/missing-record tests.  
Evidence: invocation ledger and reconciliation report.

**NCVES-SYS-264 — Fail-closed execution.** Missing registry entries, stale or incompatible revisions, invalid grants, unresolved mandatory preconditions or unavailable required evidence MUST block execution rather than fall back silently.  
Rationale: prevents execution against guessed or weakened policy.  
Verification: negative tests for each missing or invalid dependency.  
Evidence: fail-closed test report and blocked invocation records.

**NCVES-SYS-265 — Function dependency integrity.** Function dependencies MUST be typed, version-pinned and cycle-checked; dispatch order MUST respect hard prerequisites and reject unresolved dependency cycles.  
Rationale: prevents hidden execution ordering assumptions.  
Verification: graph reconstruction, cycle injection and dependency-drift tests.  
Evidence: dependency graph and scheduler test report.

# 30. Function verification, Oracle coverage and acceptance

Function count is not a quality metric. Coverage MUST be calculated against approved requirements, capabilities, risk classes and critical function obligations, with explicit denominators and exclusions.

**NCVES-SYS-266 — Function verification strategy.** Every ENABLED function MUST have a verification strategy covering applicable positive, negative, boundary, malformed, interruption and authorization cases.  
Rationale: tests the actual function contract and its failure boundaries.  
Verification: registry-to-test coverage audit and required-case execution.  
Evidence: function/test crosswalk and exact-run results.

**NCVES-SYS-267 — Critical function Oracle route.** Every critical function MUST have a justified independent Oracle or qualified human adjudication route, including expected-result authority and common-mode assessment.  
Rationale: avoids treating SUT self-report as correctness evidence.  
Verification: independent review of Oracle basis and negative tests for missing/conflicted Oracle.  
Evidence: Oracle Registry, independence matrix and adjudication report.

**NCVES-SYS-268 — Risk-weighted coverage.** Coverage reports MUST distinguish requirement, capability, function, scenario, Oracle and evidence coverage; critical uncovered items MUST remain visible and block the applicable Gate.  
Rationale: avoids misleading aggregate percentages and raw-count completion claims.  
Verification: denominator reconstruction and deliberate uncovered-critical-item tests.  
Evidence: coverage report with numerator, denominator, rule and drill-down IDs.

**NCVES-SYS-269 — Traceability completeness.** Every ENABLED function MUST trace to an approved capability and applicable requirement or explicit system-enabler/control obligation; every capability and requirement MUST have a disposition.  
Rationale: detects orphan functions and requirements that were never realized.  
Verification: bidirectional graph audit with zero unexplained mandatory orphans.  
Evidence: traceability registry, orphan report and approved dispositions.

**NCVES-SYS-270 — Controlled function lifecycle.** Function enablement, disablement, deprecation, supersession and retirement MUST be append-only, authorized and linked to compatibility, migration and retest decisions.  
Rationale: preserves historical meaning and prevents silent behavior removal.  
Verification: lifecycle transition and historical reference tests.  
Evidence: lifecycle event ledger and migration crosswalk.

# 31. Work-package activation and scheduling

A roadmap WI is not executable merely because it appears in a plan. The scheduler MUST activate only finite work packages with complete prerequisites, authority, inputs, resource budgets, verification and evidence plans.

**NCVES-SYS-271 — WI activation contract.** A WI MUST remain PLANNED until its activation record contains objective, scope, exclusions, pinned inputs, dependencies, accountable role, deliverables, entry/exit criteria, tests/Oracle, evidence/read-back plan, budget and stop/recovery rules.  
Rationale: prevents undocumented work and unbounded execution.  
Verification: missing-field and unauthorized-activation tests.  
Evidence: activation schema and activation audit.

**NCVES-SYS-272 — Dependency classes.** The scheduler MUST distinguish hard prerequisites, ordering constraints, integration dependencies, verification dependencies and optional relationships.  
Rationale: a simple topological sort does not capture all scheduling constraints.  
Verification: dependency-class fixtures and expected eligibility calculation.  
Evidence: scheduler model and dependency tests.

**NCVES-SYS-273 — Safe parallelism.** Parallel work MUST be allowed only when pinned inputs are stable, write sets do not conflict, resource budgets are respected and authority boundaries are preserved.  
Rationale: prevents race conditions and cross-work-package contamination.  
Verification: conflicting-write, shared-resource and independent-run concurrency tests.  
Evidence: write-set declarations, concurrency logs and isolation report.

**NCVES-SYS-274 — Capacity and critical path.** The scheduler MUST expose the critical path, blocked dependency chain, resource saturation, work-in-progress limits and next eligible finite package.  
Rationale: supports evidence-based prioritization instead of activity maximization.  
Verification: independently reconstruct scheduler outputs from the declared graph and capacity inputs.  
Evidence: schedule snapshot, capacity model and oracle comparison.

**NCVES-SYS-275 — Stop conditions.** Runs MUST stop or block on missing authority, source drift, untrusted input, missing mandatory Oracle, budget exhaustion, repeated non-progress, integrity failure, conflicting result or unrecoverable persistence error.  
Rationale: prevents unsafe continuation and false completion.  
Verification: one fault-injection test per stop condition.  
Evidence: stop-condition matrix and run terminal records.

# 32. Persistence, recovery and change impact

**NCVES-SYS-276 — Pinned run identity.** Every run MUST bind exact roadmap/WI/function revisions, source baseline, configuration, actors, environment, input manifest, budget and execution identity.  
Rationale: makes replay and evidence attribution specific to one execution context.  
Verification: replay rejects any mismatched pin or run identity.  
Evidence: run manifest and replay rejection tests.

**NCVES-SYS-277 — Checkpoint and recovery.** Checkpoints MUST identify durable completed work, pending work, source/schema/policy versions and recovery preconditions; stale or incompatible checkpoints MUST be rejected.  
Rationale: prevents resuming from an invalid or partial state.  
Verification: crash/restart, stale-checkpoint and partial-write fault injection.  
Evidence: recovery logs, checkpoint manifest and reconciliation report.

**NCVES-SYS-278 — Durable event and projection integrity.** Material registry changes, activations, invocations, evidence writes and decisions MUST have durable ordered events; derived projections MUST be rebuildable or reconciled against authoritative ledgers.  
Rationale: prevents dashboards or reports becoming independent mutable truth.  
Verification: event replay, projection rebuild and missing/reordered event tests.  
Evidence: event ledger and projection reconciliation.

**NCVES-SYS-279 — Change-triggered invalidation.** Changes to source, function contract, schema, parser, method, model, prompt, Oracle, fixture, evaluator, runtime or policy MUST trigger an impact assessment and targeted evidence invalidation/retest where affected.  
Rationale: prevents stale evidence from silently supporting a changed system.  
Verification: controlled change scenarios with expected invalidation sets.  
Evidence: impact analysis, invalidation events and retest records.

# 33. Continuous operations and service reliability

**NCVES-SYS-280 — Operational observability.** The platform MUST expose health, integrity, queue, budget, latency, failure and recovery signals sufficient to diagnose operations without exposing protected source content or secrets.  
Rationale: enables safe operation and incident diagnosis.  
Verification: observability coverage and sensitive-data leakage tests.  
Evidence: telemetry specification, dashboards and redaction tests.

**NCVES-SYS-281 — Incident lifecycle.** Operational and security incidents MUST have severity, containment, evidence preservation, notification authority, recovery, post-incident review and linked corrective actions.  
Rationale: makes incident response controlled and learnable.  
Verification: tabletop and technical incident exercises.  
Evidence: incident runbook and exercise report.

**NCVES-SYS-282 — Controlled patching.** Runtime, dependencies, models, prompts, schemas and extensions MUST be updated through pinned versions, impact assessment, regression and rollback/recovery decisions.  
Rationale: prevents unreviewed updates from changing research outcomes.  
Verification: update/rollback and version-drift tests.  
Evidence: change records, dependency inventory and regression reports.

**NCVES-SYS-283 — Compatibility and deprecation.** Function, API, schema and extension deprecation MUST define notice, replacement, compatibility window, migration, retained history and removal authority.  
Rationale: prevents breaking consumers and losing historical interpretability.  
Verification: compatibility and migration tests across supported versions.  
Evidence: deprecation policy and migration test report.

**NCVES-SYS-284 — Backup and restore.** Backup and restore MUST be exercised for authoritative registries, event ledgers, invocation records and evidence metadata; restored state MUST reconcile to declared recovery objectives.  
Rationale: a backup that has never been restored is not verified recovery.  
Verification: restore drill with integrity, completeness and recovery-time measurements.  
Evidence: backup manifest, restore log and reconciliation report.

**NCVES-SYS-285 — Workload-derived service targets.** Availability, latency, throughput, storage, concurrency and recovery targets MUST be based on approved workload characterization and user needs, not arbitrary values or marketing claims.  
Rationale: prevents premature SLOs detached from actual use.  
Verification: workload study, repeatable benchmark and Owner review of proposed targets.  
Evidence: workload model, benchmark report and approved target record.

# 34. Protected workstream non-interference

**NCVES-SYS-286 — Level 4 non-interference.** The Universal System Contract, its function registry, pilots and Gates MUST NOT reset, renumber, filter, delete, re-baseline, waive, close or satisfy any obligation in the separately governed NCVES Level 4 250-case register. Any crosswalk MUST be separate, append-only and explicitly Owner-approved under the Level 4 authority.  
Rationale: prevents a universal design activity from altering a protected active workstream.  
Verification: exact before/after comparison of protected artifacts and negative mutation tests.  
Evidence: protected-artifact manifests, diff report and Owner authorization for any separately approved crosswalk.




# 35. Requirements engineering, stakeholder validation, and architecture control

**NCVES-SYS-287 — Atomic and verifiable requirements.** Every normative requirement MUST express one principal obligation or a clearly bounded set of inseparable obligations, identify its subject and required behavior, and avoid undefined terms, hidden conditions, and unverifiable adjectives.  
Rationale: prevents ambiguous requirements from producing false traceability and acceptance.  
Verification: independent requirement-quality review using atomicity, clarity, necessity, consistency, feasibility and verifiability checks.  
Evidence: reviewed requirement record, defect log and approved exception rationale.

**NCVES-SYS-288 — Requirement acceptance attributes.** Every requirement baseline record MUST include rationale, source/stakeholder origin, accountable owner, priority, risk/criticality, applicability, verification method, measurable acceptance criterion, validation method where applicable, and change history.  
Rationale: gives each requirement enough context to be implemented, tested and governed.  
Verification: schema validation and negative tests for missing mandatory attributes.  
Evidence: machine-readable requirement registry and validation report.

**NCVES-SYS-289 — Stakeholder needs and operational concept.** Before a system-level requirement baseline is approved, NCVES MUST maintain a reviewed stakeholder-needs model and concept of operations describing actors, goals, operating context, assumptions, external dependencies, normal flows, degraded modes and retirement conditions.  
Rationale: requirements detached from actual use can be internally consistent yet solve the wrong problem.  
Verification: stakeholder review, scenario walkthrough and bidirectional mapping from needs to requirements and validation scenarios.  
Evidence: stakeholder register, ConOps revision, review decisions and traceability report.

**NCVES-SYS-290 — Architecture decision records.** Every material architecture decision MUST have an immutable decision record stating context, constraints, options considered, evaluation criteria, consequences, rejected alternatives, evidence, approval authority and reconsideration triggers.  
Rationale: preserves why the architecture exists and prevents undocumented reversal or cargo-cult design.  
Verification: architecture audit confirms each material boundary/interface decision has a linked approved or proposed ADR and no unresolved decision is represented as settled.  
Evidence: ADR registry, decision links, review record and change-impact report.

# 36. Interface, supply-chain, and build assurance

**NCVES-SYS-291 — Interface contract control.** Every internal or external interface MUST define an accountable provider and consumer, purpose, schema/protocol revision, authentication and authorization expectations, error semantics, timeout and retry behavior, compatibility policy, data classification and change-notification path.  
Rationale: integration defects often occur at boundaries that neither component owns completely.  
Verification: interface contract tests, compatibility tests and negative tests for unauthorized or malformed calls.  
Evidence: interface registry, schema versions, test results and ownership record.

**NCVES-SYS-292 — Threat-model coverage.** Every production-relevant trust boundary and material data flow MUST be represented in a versioned threat model identifying assets, actors, entry points, trust transitions, abuse cases, mitigations, residual risks and owners. Material architecture or threat changes MUST trigger reassessment before release.  
Rationale: security controls cannot be evaluated against an incomplete system boundary.  
Verification: independent threat-model review and coverage comparison against deployed architecture, interfaces and data-flow inventory.  
Evidence: data-flow diagrams, threat register, mitigation links and review report.

**NCVES-SYS-293 — Software component inventory.** Every releasable software artifact MUST have a machine-readable component inventory identifying direct and transitive dependencies, versions, provenance, licenses and known vulnerability status at the release baseline.  
Rationale: enables supply-chain risk, licensing and vulnerability impact analysis.  
Verification: inventory generation, completeness checks against build inputs and vulnerability/license scanning with documented exceptions.  
Evidence: versioned SBOM or equivalent inventory, scanner outputs and exception approvals.

**NCVES-SYS-294 — Build and artifact provenance.** Every release candidate MUST bind source revision, build workflow and toolchain identity, dependency inventory, build parameters, artifact digest and signing/attestation status. Where reproducible builds are technically feasible, the project MUST define and test the reproducibility method; where not feasible, it MUST document the limitation and compensating controls.  
Rationale: a source commit alone does not establish which binary was produced or whether it was altered.  
Verification: independent artifact-to-source provenance check, signature/attestation validation and reproducibility comparison where applicable.  
Evidence: build provenance statement, artifact hashes, signature verification and build logs.

**NCVES-SYS-295 — Secrets and cryptographic-key lifecycle.** Secrets and cryptographic keys MUST be generated, stored, accessed, rotated, revoked, backed up and destroyed through controlled lifecycle procedures; secret values MUST NOT be written to ordinary logs, reports, source control or research evidence.  
Rationale: credential exposure and unmanaged keys can invalidate otherwise sound access controls and evidence integrity.  
Verification: secret-scanning, access-policy tests, rotation/revocation drills and log-redaction tests.  
Evidence: key-management policy, access audit, scan results and drill records without exposing secret material.

# 37. Data governance and connector containment

**NCVES-SYS-296 — Data minimization and purpose limitation.** NCVES MUST collect, transmit, retain and expose only data necessary for an explicitly recorded research or operational purpose, with data classification and permitted-use constraints applied at each boundary.  
Rationale: limits privacy, confidentiality, legal and breach impact.  
Verification: data-flow review and tests showing unnecessary fields are excluded or redacted.  
Evidence: data inventory, purpose records, minimization tests and approved exceptions.

**NCVES-SYS-297 — Retention and deletion semantics.** Each data class MUST define retention triggers, retention duration or decision rule, legal-hold behavior, backup treatment, deletion authority and verifiable deletion evidence where technically and legally possible. Deletion claims MUST disclose residual copies and immutable-retention constraints.  
Rationale: a delete request is not complete if replicas, exports, backups or evidence bundles are silently ignored.  
Verification: retention-policy tests, deletion workflow tests and restore-after-deletion checks within the approved retention model.  
Evidence: retention schedule, deletion event, affected-store inventory and residual-copy report.

**NCVES-SYS-298 — Connector isolation and egress control.** External source connectors and untrusted parsers MUST execute within least-privilege boundaries with explicit network-egress, filesystem, credential and resource policies; untrusted source content MUST NOT acquire execution authority merely by being ingested.  
Rationale: source documents and connector responses are data, not trusted instructions or privileged code.  
Verification: sandbox boundary tests, unauthorized-egress tests, malicious-content fixtures and resource-exhaustion tests.  
Evidence: connector permission manifests, network policy, isolation test results and security review.

# 38. AI and research-evaluation integrity

**NCVES-SYS-299 — Model and evaluation-data provenance.** Every material AI-assisted evaluation MUST identify the model/provider/version where available, relevant configuration, prompt/method revision, input dataset or source baseline, evaluation-set revision, tool versions and known limitations, subject to lawful disclosure constraints.  
Rationale: model identity alone is insufficient to reproduce or interpret an AI-assisted result.  
Verification: evaluation-manifest completeness checks and replay/variance analysis where reproducibility is possible.  
Evidence: pinned evaluation manifest, source references, model/provider metadata and limitation record.

**NCVES-SYS-300 — Instruction/data separation.** The platform MUST treat retrieved documents, webpages, attachments, tool outputs and other research inputs as untrusted data unless explicitly authenticated and authorized; embedded instructions MUST NOT override system policy, caller authority, approved workflow or tool permissions.  
Rationale: research sources may contain hostile or misleading instructions that attempt to redirect the platform.  
Verification: prompt-injection and tool-boundary tests using benign adversarial fixtures, including indirect instructions in retrieved content.  
Evidence: test corpus provenance, execution traces, blocked-action records and remediation report.

**NCVES-SYS-301 — Evaluation-set integrity.** Evaluation datasets and expected-result sets MUST have controlled provenance, versioning, access boundaries, contamination/leakage controls and change review; training, tuning and acceptance datasets MUST be distinguished where applicable.  
Rationale: leaked or repeatedly tuned-on evaluation cases can create misleading performance claims.  
Verification: dataset lineage audit, access review, duplicate/overlap analysis and held-out evaluation checks.  
Evidence: dataset manifests, access logs, split definitions and evaluation report.

**NCVES-SYS-302 — Model and provider change control.** A model, provider, embedding, prompt, tool, retrieval or inference-configuration change that may affect material output MUST trigger documented impact analysis and targeted regression evaluation before affected results are treated as current.  
Rationale: externally changed services can invalidate evidence without any local source-code change.  
Verification: controlled version-change exercise demonstrates affected evidence is identified, invalidated or revalidated, and unaffected evidence remains justified.  
Evidence: change event, dependency map, regression results and evidence-status transitions.

**NCVES-SYS-303 — Oracle independence and blinded challenge.** For critical evaluations, the expected-result authority MUST be established independently of the evaluated output where feasible; the evaluation plan MUST document shared data, models, prompts, authors, tools and assumptions that could create common-mode error. Blind or held-out challenge MUST be used where it materially reduces evaluator bias and is feasible.  
Rationale: two nominally separate evaluators can agree because they share the same underlying error.  
Verification: independence challenge, provenance comparison and blind/held-out test where applicable; any infeasible independence control requires a documented limitation and qualified human route.  
Evidence: Oracle provenance record, common-mode matrix, challenge results and adjudication.

# 39. Safety, risk, and operational resilience

**NCVES-SYS-304 — Consequence and hazard analysis.** Functions or outputs that may materially affect safety, legal rights, financial interests, privacy, security or other high-consequence decisions MUST undergo proportionate hazard/consequence analysis before enablement, including foreseeable misuse, failure effects, mitigations and human escalation.  
Rationale: a general research platform can influence consequential decisions even when it does not directly execute them.  
Verification: risk-tier review, misuse scenario tests and confirmation that high-consequence outputs expose limitations and required human review.  
Evidence: hazard/consequence register, mitigation verification and approval record.

**NCVES-SYS-305 — Time-bounded risk acceptance.** Residual risks above the routine acceptance threshold MUST be accepted by an explicitly authorized human role, with scope, rationale, compensating controls, expiry/review date and monitoring trigger. The system MUST NOT self-accept its own residual risk.  
Rationale: unowned or indefinite risk acceptance becomes an invisible permanent exception.  
Verification: negative authorization tests and expiry/review workflow tests.  
Evidence: attributable risk decision, expiry event and monitoring record.

**NCVES-SYS-306 — Resilience and fault-injection verification.** Critical persistence, scheduling, invocation, evidence and recovery paths MUST be tested under representative interruption, partial-write, duplicate-delivery, dependency outage, resource exhaustion and restore scenarios.  
Rationale: nominal-path tests do not establish safe recovery from partial failure.  
Verification: controlled fault-injection and restore exercises with explicit expected invariants and reconciliation checks.  
Evidence: test plan, fault-injection logs, before/after state manifests and recovery verdict.

**NCVES-SYS-307 — Workload-derived service objectives.** Each production service MUST define applicable service-level indicators and objectives for availability, latency, throughput, queue age, failure rate and recovery, based on approved workload characterization; error budgets and escalation actions MUST be defined where an SLO is adopted.  
Rationale: operational readiness requires measurable service behavior rather than generic claims of scalability or reliability.  
Verification: repeatable workload benchmarks, telemetry validation and SLO calculation from declared denominators and observation windows.  
Evidence: workload model, SLI/SLO definitions, benchmark report and error-budget policy.

**NCVES-SYS-308 — Vulnerability intake and coordinated response.** The platform owner MUST maintain a vulnerability intake and response process defining reporting channel, triage authority, severity assessment, containment, remediation, disclosure coordination and closure evidence, with timelines proportionate to risk and applicable obligations.  
Rationale: secure development is incomplete without a path for handling vulnerabilities discovered after release.  
Verification: tabletop incident exercise and sample vulnerability lifecycle walkthrough.  
Evidence: response policy, exercise report, tracked corrective action and disclosure decision.

# 40. Human factors and legal applicability

**NCVES-SYS-309 — Human factors and accessibility validation.** Critical user workflows MUST be evaluated for usability, accessibility, error prevention, understandable uncertainty, recovery from mistakes and clear separation between automated findings and human decisions. Applicable accessibility targets MUST be selected and tested for the intended platforms and users.  
Rationale: a technically correct result can still cause harm if users misunderstand status, uncertainty or authority.  
Verification: representative user-task testing, accessibility checks and review of error/uncertainty comprehension.  
Evidence: test protocol, findings, accessibility results and corrective-action record.

**NCVES-SYS-310 — Jurisdiction and regulatory applicability.** Before production use with personal, confidential, regulated or cross-border data, the owner MUST approve a jurisdiction- and use-specific applicability assessment covering relevant privacy, security, records, intellectual-property, retention, transfer and sector obligations. Unknown legal applicability MUST remain a release blocker for the affected use.  
Rationale: a universal platform cannot assume one jurisdiction or one data regime applies to every research subject.  
Verification: qualified legal/privacy review of the declared use, data flows, locations, processors and retention model.  
Evidence: applicability register, reviewer decision, transfer/data-processing records and approved restrictions.


# Appendix A. Requirement verification matrix rules

A separate machine-readable matrix MUST be maintained for all requirement IDs. At minimum it MUST contain:
- Requirement ID and immutable revision;
- exact normative text and rationale;
- priority, risk class and applicability;
- source and stakeholder origin;
- capability/function/WI/Gate traceability or explicit non-function disposition;
- verification method and measurable acceptance criterion;
- validation method where applicable;
- test/scenario IDs and expected-result authority;
- Oracle binding and independence assessment where applicable;
- evidence IDs and exact artifact/source pins;
- accountable owner role and approving authority;
- lifecycle status, waiver/deviation reference and change history;
- last verified revision and next review trigger.

A requirement with no verification method is UNDERSPECIFIED. A requirement with a method but no execution record is NOT TESTED. A test that ran but failed is FAILED. A passing test without valid expected-result authority is OBSERVED, not VERIFIED. A verified requirement is not automatically validated or accepted.

# Appendix B. Minimum evidence package for a critical claim

A critical claim package SHOULD contain:
1. claim ID and exact wording;
2. claim scope and applicable source baseline;
3. evidence required to support it;
4. evidence that could falsify it;
5. inspected primary sources and exact locations;
6. method and version;
7. raw observations;
8. inference chain and assumptions;
9. independent corroboration or explicit lack thereof;
10. common-mode and conflict-of-interest assessment;
11. uncertainty and residual risk;
12. reviewer verdict and owner decision where applicable.
13. exact function/capability/WI revisions and invocation IDs where relevant;
14. runtime configuration, resource budget and execution environment;
15. function-to-scenario-to-Oracle binding and common-mode limitations;
16. read-back identity for the evidence package.

# Appendix C. Minimum session completion package

A session may be reported as COMPLETED only if:
- source baseline is pinned;
- in-scope source units are itemized or explicitly accounted for;
- every research item has a terminal or explicitly unresolved state;
- roadmap work items have evidence-backed closure or visible deferral/blocking;
- material claims have evidence mappings;
- missing Oracle and unexecuted checks remain visible;
- contradictions and unknowns are reported;
- required human/domain reviews are recorded;
- independent review is recorded where required by risk;
- owner decisions are recorded where required;
- report and reproducibility package are generated;
- aggregate counts reconcile to raw records;
- capability and function registry counts reconcile to immutable registry records;
- enabled functions have valid contracts, permissions and verification routes;
- critical function coverage and unresolved critical gaps are reported;
- protected Level 4 records remain unchanged unless a separate Owner-approved crosswalk exists.

"Completed" means the declared work scope reached its stated stopping condition. It does not mean every question in the universe has been answered.

# Appendix D. Revision history

| Revision | Date | Description | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial universal system contract derived from NCVES Universal Roadmap Rev1.0.0 and public engineering, AI risk, evaluation, security, and provenance references | Historical draft; immutable predecessor |
| 0.2.0 | 2026-12-24 | Aligns with NCVES Universal Roadmap Rev1.2.0; adds capability/function architecture, bounded execution, function-level assurance, scheduler, operations, Level 4 non-interference and eleven-gate alignment | DRAFT / INDEPENDENT REVIEW REQUIRED / OWNER APPROVAL REQUIRED |
| 0.3.0 | 2026-12-24 | Adds requirement-quality controls, stakeholder/architecture governance, interface and supply-chain assurance, connector/data governance, AI evaluation integrity, consequence/risk controls, resilience, SLOs, vulnerability response, human/legal applicability and a 310-row provisional traceability companion | DRAFT / INDEPENDENT REVIEW REQUIRED / OWNER APPROVAL REQUIRED |

# Appendix E. Provisional contract-to-roadmap traceability crosswalk

This crosswalk aligns requirement families to the current proposed roadmap target, NCVES Universal Roadmap Rev1.2.0 (DRAFT; blob SHA dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7). It is a family-level planning map, not the required row-by-row machine-readable verification matrix. The exact requirement-to-WI mapping MUST be completed and independently checked before contract approval and before the relevant implementation work is activated.

| Requirement IDs | Primary roadmap phase(s) | Related Gate(s) | Traceability note |
|---|---|---|---|
| NCVES-SYS-001–018 | PH-00, PH-02, PH-06, PH-08, PH-11 | NCVES-GATE-00, 02, 05, 08, 10 | Evidence, uncertainty, independence, privacy and system principles |
| NCVES-SYS-019–025 | PH-00, PH-11 | NCVES-GATE-00, 10 | Roles, permissions, reviewer and Owner authority |
| NCVES-SYS-026–034 | PH-00, PH-01, PH-09, PH-12 | NCVES-GATE-00, 01, 07 | Session scope, isolation, pause/recovery and scope change |
| NCVES-SYS-035–048 | PH-01, PH-06, PH-11 | NCVES-GATE-01, 05, 10 | Source identity, ingestion, fidelity, drift and retention |
| NCVES-SYS-049–062 | PH-02, PH-03 | NCVES-GATE-02, 03 | Domain-neutral model, relations and itemization completeness |
| NCVES-SYS-063–071 | PH-03 | NCVES-GATE-03 | Stable IDs, sidecar registry, lifecycle relations and traceability |
| NCVES-SYS-072–081 | PH-04, PH-05 | NCVES-GATE-04 | Finite work decomposition, dependencies, prioritization and change impact |
| NCVES-SYS-082–097 | PH-05, PH-10 | NCVES-GATE-04, 07 | State machine, append-only events, truthful dashboard and reports |
| NCVES-SYS-098–119 | PH-07, PH-08 | NCVES-GATE-06, 08 | Research methods, AI behavior, evaluations and adversarial research |
| NCVES-SYS-120–136 | PH-08, PH-12, PH-14 | NCVES-GATE-07, 08, 10 | Scenarios, Oracles, verification, validation and end-to-end testing |
| NCVES-SYS-137–147 | PH-06 | NCVES-GATE-05 | Evidence provenance, integrity, freshness and reproducibility |
| NCVES-SYS-148–171 | PH-11 | NCVES-GATE-10 | Risk, threat modeling, security, privacy, confidentiality and IP |
| NCVES-SYS-172–187 | PH-07, PH-09 | NCVES-GATE-06, 07 | Modular architecture, interfaces and extension governance |
| NCVES-SYS-188–199 | PH-14 | NCVES-GATE-10 | Reliability, performance, durability, accessibility and operations |
| NCVES-SYS-200–210 | PH-12, PH-14 | NCVES-GATE-07, 08, 10 | Verification strategy, exact-SHA evidence, defects and independent verification |
| NCVES-SYS-211–220 | PH-14 | NCVES-GATE-10 | Configuration, controlled change, release and retirement |
| NCVES-SYS-221–226 | PH-10 | NCVES-GATE-07 | Reports, exports, scope, source baseline and unresolved work |
| NCVES-SYS-227–233 | PH-14 | NCVES-GATE-10 | Defect, incident and corrective-action lifecycle |
| NCVES-SYS-234–239 | PH-13 | NCVES-GATE-09 | Legacy preservation, migration, crosswalk and non-transferable elements |
| NCVES-SYS-240–245 | PH-09, PH-14 | NCVES-GATE-07, 10 | Technology selection and implementation discipline |
| NCVES-SYS-246–250 | PH-03 | NCVES-GATE-03 | Capability/function taxonomy, IDs and decomposition policy |
| NCVES-SYS-251–256 | PH-03, PH-09, PH-11 | NCVES-GATE-03, 07, 10 | Function records, contracts and authorization boundaries |
| NCVES-SYS-257–265 | PH-09 | NCVES-GATE-07 | Dispatch preflight, side effects, budgets, invocation and dependencies |
| NCVES-SYS-266–270 | PH-08, PH-09, PH-12 | NCVES-GATE-07, 08 | Function verification, Oracle coverage and registry lifecycle |
| NCVES-SYS-271–275 | PH-04, PH-05, PH-09 | NCVES-GATE-04, 07 | Work-package activation, scheduling, capacity and stop rules |
| NCVES-SYS-276–279 | PH-06, PH-09 | NCVES-GATE-05, 07 | Run identity, checkpoint, durable events and invalidation |
| NCVES-SYS-280–285 | PH-11, PH-14 | NCVES-GATE-10 | Observability, incidents, patching, compatibility, restore and workload targets |
| NCVES-SYS-286 | PH-00, PH-11, PH-14 | NCVES-GATE-00, 10 | Non-interference with protected Level 4 obligations |

The Rev1.2.0 roadmap contains exactly eleven Gate IDs, NCVES-GATE-00 through NCVES-GATE-10. This contract does not introduce additional Gate IDs. Its family-level mapping does not claim that every individual requirement has already been assigned an exact WI. That row-level mapping remains a required controlled deliverable.



## Appendix F. Mandatory executable-function registry record

Every canonical function revision MUST provide the following fields before ENABLED status. A field may be NOT_APPLICABLE only with a reason and approving authority; mandatory fields cannot be silently omitted.

| Field | Required content |
|---|---|
| Identity | Function ID, immutable revision, name, lifecycle state, creation/change event |
| Ownership | Accountable role, maintainer, approving authority and escalation path |
| Purpose | Single responsibility, user/system outcome, scope and non-responsibilities |
| Traceability | Requirement IDs, capability IDs, WI IDs, system-enabler/control disposition |
| Contract | Input/output schema IDs and versions, preconditions, postconditions, error schema |
| Execution | Invocation type, caller identity, session scope, dependencies and ordering constraints |
| Authorization | Required capabilities, resource/data scope, default-deny policy and trust boundary |
| Data | Data classification, read/write set, source-of-truth ownership and retention constraints |
| Side effects | Side-effect class, transaction boundary, idempotency scope, compensation/recovery |
| Runtime bounds | Deadline, time/memory/concurrency/token/network/storage budgets as applicable |
| Failure behavior | Error taxonomy, retry class, cancellation points, fail-closed conditions and recovery |
| Audit | Invocation event schema, correlation/run IDs, timestamps, result and evidence references |
| Verification | Test/scenario IDs, expected-result authority, Oracle binding or qualified human route |
| Independence | Oracle author/custodian, shared dependencies, common-mode risks and limitations |
| Compatibility | Supported API/schema versions, migration, deprecation and supersession links |
| Security | Threat references, extension trust requirements, secrets/data access and residual risk |
| Evidence | Exact code/build/runtime/configuration identity, evidence manifest and read-back status |

A function may be registered as PROPOSED or DESIGNED with incomplete implementation evidence, but it MUST NOT be ENABLED for execution until all applicable mandatory fields, permissions, tests and acceptance conditions are satisfied.

## Appendix G. Traceability graph invariants

The traceability graph MUST support typed, versioned edges including derives-from, realizes, implements, invokes, depends-on, verified-by, validated-by, evaluated-by, supports, refutes, supersedes, splits-from, merges-from and governed-by.

At minimum:
- every approved applicable requirement has a recorded disposition;
- every capability has one or more requirement links or an approved system-level rationale;
- every enabled function realizes a capability and traces to a requirement or approved system-enabler/control obligation;
- every active WI traces to the requirements/capabilities/functions it creates or changes;
- every critical function has a scenario and Oracle/human route;
- every evaluation result pins its expected-result authority and exact target revision;
- every material claim has evidence or remains UNKNOWN/BLOCKED/UNDERSPECIFIED;
- no mandatory edge may point to a missing, superseded-without-successor, or unauthorized object;
- every aggregate can be reconstructed from raw records and a declared snapshot.

A many-to-many relation is permitted where justified. The system MUST NOT impose a false one-to-one mapping between requirement, capability, function, WI, test case and Oracle.

## Appendix H. Function and capability measurement rules

Reports MUST state the baseline, timestamp/event watermark, lifecycle population, numerator, denominator, inclusion/exclusion rules and drill-down IDs.

Required separate measures include:
1. approved requirement disposition coverage;
2. capability-to-requirement coverage;
3. capability realization coverage;
4. enabled-function contract completeness;
5. enabled-function verification coverage;
6. critical-function Oracle/human-route coverage;
7. unresolved critical function count;
8. orphan requirement/capability/function/WI count;
9. function lifecycle counts by state;
10. function invocation success/failure/blocked/cancelled counts by pinned revision.

The canonical function count is not a completion percentage and MUST NOT be used alone as a quality, readiness or universality metric. Version counts, invocation counts and unique function-ID counts MUST be reported separately. NOT_APPLICABLE exclusions require explicit rationale and authority; UNKNOWN, BLOCKED and DISPUTED remain visible.




## Appendix I. Row-level traceability companion and approval rules

The machine-readable companion is:
\`specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv\`

It contains one row per requirement ID and preserves the exact normative declaration line. It supplies provisional phase, WI and Gate candidate links derived from the section-level crosswalk and the current proposed Roadmap Rev1.2.0. These are candidate mappings, not approved implementation assignments.

The companion MUST distinguish:
- \`PROPOSED_CANDIDATE\`: engineering-generated candidate mapping awaiting semantic review;
- \`REVIEWED\`: a named reviewer inspected the exact requirement and candidate links;
- \`APPROVED\`: authorized Owner-approved mapping tied to exact contract and roadmap revisions;
- \`DISPUTED\`: competing mappings or unresolved scope;
- \`NOT_APPLICABLE\`: explicit disposition with rationale and approving authority;
- \`UNMAPPED\`: no justified candidate mapping exists.

A candidate WI is not proof that the WI fully satisfies a requirement. Reviewers MUST inspect the full WI objective, deliverable, dependencies, tests, Oracle route, evidence requirements and exit criteria. A requirement may map to multiple WIs, and a WI may serve multiple requirements. No one-to-one relationship is presumed.

The matrix MUST be regenerated or impact-reviewed when either the contract or roadmap changes. Each accepted snapshot MUST pin both exact Git blob/commit identities and preserve the prior matrix as historical data. A changed requirement statement MUST create a new controlled requirement revision or supersession record; the original requirement ID MUST NOT be silently reused for materially changed semantics.

## Appendix J. Minimum assurance case structure

For each Gate and each high-consequence claim, the assurance package SHOULD use an explicit claim-argument-evidence structure:
1. claim and bounded scope;
2. context, assumptions and definitions;
3. argument linking evidence to the claim;
4. evidence items with exact identity, provenance, freshness and limitations;
5. defeaters, counterexamples and unresolved objections;
6. risk and residual uncertainty;
7. reviewer identity, independence boundary and authority;
8. decision, expiry/review trigger and change impact.

A confidence score, volume of evidence, green dashboard or agreement between models MUST NOT substitute for a valid argument and suitable evidence.

## Appendix K. Controlled external-reference applicability

External references MUST be recorded with publisher, exact title, revision/date, official URL, access date, inspected scope, intended NCVES use, applicable clauses/topics, licensing/access limitations, status and owner of follow-up. Status values MUST distinguish at least \`METADATA_INSPECTED\`, \`PUBLIC_TEXT_PARTIALLY_INSPECTED\`, \`PUBLIC_TEXT_INSPECTED\`, \`LICENSED_TEXT_NOT_INSPECTED\`, \`DRAFT_ONLY\`, \`SUPERSEDED\`, \`STATUS_UNRESOLVED\` and \`NOT_APPLICABLE\`.

A source being listed does not establish conformance. A source's marketing description does not establish its normative requirements. Any conformity claim requires a separate scoped assessment with exact evidence and qualified review.


**End of contract.**
