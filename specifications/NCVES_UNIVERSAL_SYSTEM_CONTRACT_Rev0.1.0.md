# NCVES Universal System Contract
## Normative Product, Architecture, Research, Evidence, and Assurance Baseline

**Document ID:** NCVES-CON-SYS-001  
**Contract ID:** NCVES-CON-SYS-001  
**Revision:** 0.1.0  
**Document status:** DRAFT / INDEPENDENT REVIEW REQUIRED / OWNER APPROVAL REQUIRED  
**Normative effect:** PROPOSED ONLY; NOT EFFECTIVE UNTIL OWNER APPROVAL  
**Supersedes:** None  
**Governing roadmap:** NCVES-RM-UNIVERSAL-001, Revision 1.0.0  
**Target repository:** 2nw8m4zf5y-jpg/NCVES  
**Prepared:** 2026-12-24  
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

The source roadmap currently contains a malformed status token, `UNKNOWN)`, in its status vocabulary. This contract uses the corrected token `UNKNOWN`. This is recorded as a source-document defect for reconciliation; this contract does not silently rewrite the roadmap.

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
Research Project, Research Session, Source Artifact, Source Revision, Source Location, Source Item, Research Item, Requirement, Question, Assumption, Hypothesis, Finding, Risk, Decision, Roadmap, Phase, Milestone, Work Item, Dependency, Scenario, Evaluation Method, Oracle Binding, Evidence Record, Review, Defect, Change Event, Actor, Role, Extension, and Report.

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

No phase is accepted merely because its documents exist. The following gates translate the roadmap into contract-level proof obligations.

| Gate | Name | Minimum acceptance evidence |
|---|---|---|
| NCVES-GATE-00 | Charter and authority | Approved mission, scope, role model, exclusions, authority matrix, success criteria |
| NCVES-GATE-01 | Source and provenance | Exact source identity, revision pinning, integrity check, read-back, drift test |
| NCVES-GATE-02 | Universal conceptual model | Three distinct synthetic subject families represented without domain-specific core changes |
| NCVES-GATE-03 | Itemization and identity | Complete item accounting, stable IDs, collision/split/merge/round-trip tests |
| NCVES-GATE-04 | Traceability | Bidirectional source-to-requirement-to-finding-to-evidence-to-decision paths |
| NCVES-GATE-05 | Roadmap and state machine | Valid transitions, dependency graph, blocker handling, aggregate reconciliation |
| NCVES-GATE-06 | Evidence foundation | Claim mapping, provenance, transformation history, integrity and freshness tests |
| NCVES-GATE-07 | Method and extension model | Versioned method pack, permission boundary, conformance and failure isolation tests |
| NCVES-GATE-08 | Evaluation and Oracle | Critical claim criteria, expected-result authority, common-mode assessment, negative tests |
| NCVES-GATE-09 | Security and privacy | Threat model, classification, access controls, untrusted-content handling, data lifecycle tests |
| NCVES-GATE-10 | First vertical slice | One end-to-end subject completed with traceable evidence and bounded unresolved work |
| NCVES-GATE-11 | Independent challenge | Reviewer reproduces or challenges selected critical results against exact artifacts |
| NCVES-GATE-12 | Domain pilots | At least three materially different subject families pass core conformance |
| NCVES-GATE-13 | Operational readiness | Backup/restore, migration, monitoring, incident, recovery, and release evidence |
| NCVES-GATE-14 | Owner acceptance | Owner decision against exact revision, known limitations, and residual risk |

Each gate record MUST include: gate ID, scope, entry criteria, evidence package, exact artifact versions, tests performed, results, unresolved defects, residual risks, reviewer status, owner decision, and date.

A gate may be PASSED, FAILED, BLOCKED, WAIVED, or NOT_STARTED. A waiver MUST identify the authorized owner, rationale, risk, expiry/review condition, and compensating control. Waivers MUST NOT be used to hide missing evidence.

---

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
14. preserve unresolved issues without claiming full acceptance.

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

## 24.2 Public reference basis

The following public materials informed selected design principles. They are references, not blanket compliance claims:

1. **NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2.** Used for systems engineering lifecycle, requirements management, bidirectional traceability, technical risk management, configuration management, verification, and validation concepts.  
   https://ntrs.nasa.gov/search.jsp?R=20170001761  
   https://essp.larc.nasa.gov/evi-5/pdf_files/NASA-SP-2016-6105-Rev2.pdf

2. **NASA NPR 7150.2D, NASA Software Engineering Requirements.** NASA's published software engineering requirements; the published directive states its effective period as 2022-03-08 through 2027-03-08 and its applicability to NASA organizations. NCVES borrows lifecycle, requirements, design, verification, validation, and assurance concepts; it is not a NASA project and is not claiming compliance.  
   https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Preface  
   https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4

3. **NASA Software Engineering and Assurance Handbook, Version D.** Used as public implementation guidance associated with NPR 7150.2D.  
   https://swehb.nasa.gov/

4. **NIST AI Risk Management Framework 1.0.** Used for lifecycle risk governance through Govern, Map, Measure, and Manage, with documented measurement and independent review.  
   https://www.nist.gov/itl/ai-risk-management-framework  
   https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

5. **NIST AI 600-1, Generative AI Profile.** Used as a risk reference for generative AI systems and lifecycle trustworthiness.  
   https://doi.org/10.6028/NIST.AI.600-1

6. **NIST SP 800-218, Secure Software Development Framework (SSDF) 1.1.** Used for integrating secure development practices into the software lifecycle.  
   https://csrc.nist.gov/pubs/sp/800/218/final

7. **ISO/IEC 42001:2023, Artificial intelligence management system.** Used as a management-system reference for establishing, maintaining, and continually improving AI governance. The standard itself is not reproduced here and may be subject to licensing.  
   https://www.iso.org/standard/42001

8. **OpenAI, Evaluation best practices.** Used for evaluation-driven development, task-specific evals, early and continuous evaluation, human calibration, dataset quality, and avoidance of generic or vibe-based metrics.  
   https://developers.openai.com/api/docs/guides/evaluation-best-practices

9. **OpenAI, A shared playbook for trustworthy third party evaluations (2026-05-29).** Used for evaluation validity, tested-system/environment/tool/harness/budget documentation, and checks for broken tasks, shortcuts, and contamination.  
   https://openai.com/index/trustworthy-third-party-evaluations-foundations/

10. **Microsoft Security Development Lifecycle.** Used for documented security/privacy requirements, threat modeling, data-flow analysis, and risk mitigation through the development lifecycle.  
    https://learn.microsoft.com/en-us/windows/security/security-foundations/msft-security-dev-lifecycle

11. **W3C PROV-DM: The PROV Data Model.** Used as a domain-agnostic reference for entities, activities, agents, derivations, bundles, and provenance relations.  
    https://www.w3.org/TR/prov-dm/

12. **NASA Software Assurance and Software Safety Standard, NASA-STD-8739.8B.** Identified as a relevant public NASA assurance reference; detailed applicability to NCVES requires separate analysis and does not imply conformity.  
    https://swehb.nasa.gov/

The reference review is bounded to the public pages and documents listed above. It is not a full clause-by-clause standards compliance assessment. Standards text may be copyrighted or licensed; NCVES MUST maintain its own lawful access and use controls.

---

# 25. Open decisions and prohibited assumptions

The following matters remain open until evidence and owner decisions exist:
- final ID syntax and namespace freeze;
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
| Owner | NOT RECORDED | PENDING | 0.1.0 / pending final SHA | PENDING | PENDING |
| Independent Reviewer | NOT RECORDED | PENDING | 0.1.0 / pending final SHA | PENDING | PENDING |
| Research Lead | NOT RECORDED | PENDING | 0.1.0 / pending final SHA | PENDING | PENDING |

---

# Appendix A. Requirement verification matrix rules

A separate machine-readable matrix MUST be maintained for all requirement IDs. At minimum it MUST contain:
- Requirement ID;
- exact normative text;
- priority/risk class;
- rationale;
- source/roadmap trace;
- verification method;
- validation method where applicable;
- test/scenario IDs;
- expected-result authority;
- evidence IDs;
- owner role;
- status;
- waiver or deviation reference;
- last verified revision.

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
- aggregate counts reconcile to raw records.

"Completed" means the declared work scope reached its stated stopping condition. It does not mean every question in the universe has been answered.

# Appendix D. Revision history

| Revision | Date | Description | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial universal system contract derived from NCVES Universal Roadmap Rev1.0.0 and public engineering, AI risk, evaluation, security, and provenance references | DRAFT / INDEPENDENT REVIEW REQUIRED / OWNER APPROVAL REQUIRED |

**End of contract.**


# Appendix E. Provisional contract-to-roadmap traceability crosswalk

This crosswalk connects requirement families to the roadmap phases. It is a first-level mapping, not a substitute for the row-by-row verification matrix required by Appendix A. Before owner approval, every individual requirement ID MUST be assigned an exact roadmap work item, gate, verification procedure, and evidence record in the controlled traceability registry.

| Requirement IDs | Primary roadmap phase(s) | Related roadmap gate(s) | Traceability note |
|---|---|---|---|
| NCVES-SYS-001–018 | PH-00, PH-02, PH-06, PH-08, PH-11 | GATE-00, GATE-02, GATE-05, GATE-08 | Foundational principles, uncertainty, evidence, independence, privacy |
| NCVES-SYS-019–025 | PH-00, PH-11 | GATE-00, GATE-08 | Roles, permissions, reviewer and owner authority |
| NCVES-SYS-026–034 | PH-00, PH-01, PH-09, PH-12 | GATE-00, GATE-01, GATE-07 | Session scope, isolation, pause/recovery, scope change |
| NCVES-SYS-035–048 | PH-01, PH-06, PH-11 | GATE-01, GATE-05 | Source identity, ingestion, fidelity, drift, access and retention |
| NCVES-SYS-049–062 | PH-02, PH-03 | GATE-02, GATE-03 | Domain-neutral model, relations, itemization completeness |
| NCVES-SYS-063–071 | PH-03 | GATE-03 | Stable IDs, sidecar registry, lifecycle relations, bidirectional traceability |
| NCVES-SYS-072–081 | PH-04, PH-05 | GATE-04 | Finite work decomposition, dependencies, prioritization, change impact |
| NCVES-SYS-082–097 | PH-05, PH-10 | GATE-04 | State machine, append-only events, truthful dashboard and reports |
| NCVES-SYS-098–119 | PH-07, PH-08 | GATE-06, GATE-08 | Research methods, AI behavior, eval-driven and adversarial research |
| NCVES-SYS-120–136 | PH-08, PH-12, PH-14 | GATE-07, GATE-08, GATE-10 | Scenarios, Oracles, verification, validation, end-to-end testing |
| NCVES-SYS-137–147 | PH-06 | GATE-05 | Evidence provenance, integrity, freshness, reproducibility |
| NCVES-SYS-148–171 | PH-11 | GATE-09 | Risk, threat modeling, security, privacy, confidentiality, IP |
| NCVES-SYS-172–187 | PH-07, PH-09 | GATE-06, GATE-07 | Modular architecture, interfaces, extension governance |
| NCVES-SYS-188–199 | PH-14 | GATE-10 | Reliability, performance, durability, accessibility, operations |
| NCVES-SYS-200–210 | PH-12, PH-14 | GATE-07, GATE-08, GATE-10 | Verification strategy, exact-SHA evidence, defects, independent verification |
| NCVES-SYS-211–220 | PH-14 | GATE-10 | Configuration, controlled change, release and retirement |
| NCVES-SYS-221–226 | PH-10 | GATE-07 | Reports, exports, scope, source baseline and unresolved work |
| NCVES-SYS-227–233 | PH-14 | GATE-10 | Defect, incident, corrective-action lifecycle |
| NCVES-SYS-234–239 | PH-13 | GATE-09 | Legacy preservation, migration, crosswalk and non-transferable elements |
| NCVES-SYS-240–245 | PH-09, PH-14 | GATE-07, GATE-10 | Technology selection, implementation discipline and exit strategy |

The contract introduces GATE-11 through GATE-14 as additional acceptance controls for independent challenge, domain pilots, operational readiness, and owner acceptance. These extend the roadmap's GATE-00 through GATE-10; they do not replace or weaken the roadmap gates.

