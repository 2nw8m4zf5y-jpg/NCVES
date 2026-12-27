# NCVES Universal Research Platform
# Roadmap v1.0.0 — Foundation Before Engine

**Document ID:** NCVES-RM-UNIVERSAL-001  
**Roadmap ID:** NCVES-RM-UNIVERSAL-001  
**Revision:** 1.0.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Owner acceptance:** NOT RECORDED  
**Independent review:** NOT PERFORMED  
**Target repository:** `2nw8m4zf5y-jpg/NCVES`  
**Date:** 2026-12-24  
**Predecessor lineage:** NAGAPLAS NCVES Contract Roadmap Rev0.1, Rev0.2, Rev0.3 (historical inputs; not governing documents)

---

## 0. Executive decision

NCVES is to be designed as a **universal, extensible research platform**. It is not a NCGS implementation, a NAGAPLAS-only tool, a contract approval authority, or merely a test runner.

NCVES accepts one explicitly selected research subject at a time. A subject may be a contract, standard, specification, policy, architecture document, product requirement set, service agreement, technical protocol, roadmap, or a related collection explicitly defined as one research scope.

For each research session, NCVES must:
1. establish exactly what source and revision are being studied;
2. decompose it into traceable, individually identified items;
3. distinguish source statements from interpretations, questions, assumptions, findings, and decisions;
4. define what work is required to research each item;
5. assign stable IDs to both source-derived items and roadmap work items;
6. show what is complete, incomplete, blocked, disputed, unverified, or accepted;
7. preserve evidence and the reasoning trail needed to reproduce conclusions;
8. produce a finite, reviewable result and a clear list of remaining work.

The original problem NCVES exists to solve is operational inefficiency: contract research was slow, fragmented, repetitive, difficult to track, and unclear about what had actually been completed. NCVES must turn this into a structured, measurable, evidence-backed workflow.

**Foundational decision:** do not begin by implementing a large execution engine. First establish the system charter, domain-neutral data model, identifier rules, lifecycle/status model, traceability model, evidence model, and acceptance tests. The engine is built only after these foundations are internally consistent and validated.

This roadmap applies publicly described engineering and evaluation practices. It does not claim access to confidential internal methods of OpenAI, Microsoft, Apple, or any other organization.

## 1. Mission, problem statement, and intended outcome

### 1.1 Mission

Build a reliable research system that can take one contract or roadmap, organize its contents into uniquely identifiable research units, determine and execute the work needed to understand and verify those units, and report progress and results without hiding uncertainty or unfinished work.

### 1.2 Problem being solved

The system is required because prior research workflows suffered from:
- long and unpredictable completion time;
- repeated manual reading and re-reading;
- inconsistent decomposition of documents;
- missing or unstable identifiers;
- unclear links between source clauses, findings, tests, and roadmap tasks;
- reports that described activity without proving the underlying work;
- difficulty distinguishing source capture from semantic analysis, execution, verification, audit, and acceptance;
- weak visibility into blockers, dependencies, and remaining work;
- duplicated effort and loss of context between sessions;
- limited ability to add new research methods without redesigning the whole system.

### 1.3 Success outcome

For any supported research subject, a user must be able to answer:
- What exact document/revision is being researched?
- How many source items were identified?
- What are their stable IDs?
- What does each item require?
- Which items have been researched, verified, disputed, or left unresolved?
- What work remains, why, and what blocks it?
- Which conclusions are supported by evidence?
- Which conclusions require a domain expert or owner decision?
- Can another reviewer reproduce the work from retained evidence?
- What is the next highest-value action?

NCVES must not reduce this to one misleading completion percentage. It must expose item-level status and evidence-backed aggregates.

## 2. Scope and neutrality

### 2.1 Supported research subject families

The core data model must not assume one legal or technical domain. Initial subject families may include:
- legal and commercial contracts;
- standards and regulatory texts;
- software and system specifications;
- architecture and interface contracts;
- product and service requirements;
- policies, procedures, and governance documents;
- technical protocols and interoperability agreements;
- project and engineering roadmaps;
- research plans and acceptance frameworks.

A subject family is a classification or method pack, not a hard-coded core branch. New families must be addable through versioned extensions.

### 2.2 Explicit exclusions

NCVES does not:
- provide a substitute for qualified legal, regulatory, engineering, medical, financial, or other professional advice;
- make owner-controlled approvals or contractual decisions;
- silently amend source documents;
- infer that a clause is legally binding or applicable without sufficient context and qualified review;
- equate a generated summary with a verified interpretation;
- equate source extraction with semantic research;
- equate test execution with correctness;
- equate an independent-looking report with proven independence;
- claim that all possible interpretations or scenarios have been exhausted.

### 2.3 One-contract-at-a-time operating rule

The initial product workflow is **one active research subject per session**.

- Multiple subjects may exist in a queue.
- Only one subject is the active focus of a standard research session.
- A session pins its source files, versions, scope, assumptions, and research configuration.
- Findings from one subject must not be copied into another as established facts.
- Cross-contract comparison is a separate, explicitly declared research task with its own scope, IDs, evidence, and acceptance criteria.
- Shared reusable methods may be reused, but subject-specific conclusions may not be silently transferred.

This rule is intended to reduce context contamination and make each research run auditable. Parallel or batch research may be considered later, after single-session isolation is proven.

## 3. Core conceptual model

Before implementation, NCVES must define and validate the following entities and their relationships.

| Entity | Meaning |
|---|---|
| Research Project | Long-lived container for a user, organization, or program |
| Research Session | Bounded investigation of one selected subject and source baseline |
| Source Artifact | Original file, document, URL, repository object, or authoritative record |
| Source Revision | Exact version, revision, commit, timestamp, or content digest |
| Source Item | A clause, section, paragraph, table row, requirement, roadmap point, or other addressable source unit |
| Research Item | A source item plus its NCVES analysis identity and status |
| Requirement | A statement of obligation, constraint, expectation, permission, or acceptance condition extracted or referenced from a source |
| Question | A finite uncertainty that requires evidence or a decision |
| Finding | A supported observation or conclusion, with scope and evidence |
| Roadmap | A planned sequence of research or delivery work |
| Roadmap Work Item | A uniquely identified task with dependencies and exit criteria |
| Scenario | A reproducible procedure or case used to examine a claim or behavior |
| Oracle / Evaluation Method | An independently justified method for judging an observation against a stated criterion |
| Evidence Record | A provenance-bound record supporting or challenging a claim |
| Decision | An authorized choice with rationale, scope, authority, and history |
| Extension / Method Pack | A versioned module adding domain-specific parsers, taxonomies, methods, or validators |

The system must keep these entities distinct. A source clause is not a roadmap task. A roadmap task is not a requirement. A finding is not automatically a decision. A test is not an Oracle. An evidence record does not automatically prove the claim attached to it.

## 4. Stable identity and ID architecture

### 4.1 General rules

1. Every addressable source-derived item and every roadmap work item receives a stable ID.
2. IDs are immutable after publication and are never reused.
3. Changing wording does not silently change identity. Identity changes require an explicit supersession or split/merge relation.
4. Original source identifiers are preserved as source metadata.
5. If the source has no reliable IDs, NCVES assigns IDs in a separate overlay/registry; the source document remains unchanged.
6. IDs must be unique within a declared namespace and collision-checked.
7. Every ID resolves to a record containing its source, revision, location, type, status, and relationship history.
8. Human-readable numbering in a report is not a substitute for a stable machine-readable ID.

### 4.2 Proposed ID namespaces

These are proposed namespaces for design validation, not yet frozen implementation contracts:

- `RS-<project>-<sequence>` — research session.
- `SRC-<session>-<sequence>` — source artifact.
- `REV-<source>-<sequence>` — source revision.
- `ITEM-<session>-<sequence>` — source-derived item.
- `REQ-<session>-<sequence>` — requirement record.
- `Q-<session>-<sequence>` — research question.
- `FND-<session>-<sequence>` — finding.
- `DEC-<session>-<sequence>` — decision.
- `EVD-<session>-<sequence>` — evidence record.
- `SCN-<session>-<sequence>` — scenario.
- `ORC-<session>-<sequence>` — Oracle/evaluation method binding.
- `RM-<roadmap>-PH-<phase>-WI-<sequence>` — roadmap work item.
- `EXT-<family>-<name>-<version>` — extension or method pack.
- `DEF-<project>-<sequence>` — defect or system issue.

The final format must be selected only after collision, readability, storage, import/export, and long-term migration tests.

### 4.3 Contract and roadmap itemization

For a contract or roadmap, every addressable item must have:
- stable NCVES ID;
- original source ID, if any;
- exact source revision and location;
- item type;
- verbatim source excerpt or secure reference to it;
- normalized interpretation, clearly separated from source wording;
- parent/child and related-item links;
- applicability and scope;
- owner or responsible reviewer, where known;
- research status;
- evidence links;
- unresolved questions and decisions;
- change/supersession history.

Roadmap work items additionally require:
- objective and deliverable;
- entry criteria;
- dependencies;
- responsible role;
- acceptance criteria;
- evidence required for closure;
- estimated effort or size only when defensible;
- status and last-updated event;
- blocker and recovery path, where applicable.

NCVES must not inject generated IDs into a source contract as if they were authored or approved by its parties. Use a sidecar registry, overlay, or traceability map unless the document owner explicitly authorizes a controlled source edit.

## 5. Status, indicators, and truthful progress

### 5.1 Required status vocabulary

At minimum, the platform must distinguish:
- `NOT_STARTED`
- `IN_PROGRESS`
- `BLOCKED`
- `AT_RISK`
- `READY_FOR_REVIEW`
- `REVIEWED`
- `VERIFIED`
- `ACCEPTED`
- `REJECTED`
- `DEFERRED`
- `NOT_APPLICABLE`
- `SUPERSEDED`
- `UNKNOWN)

The exact transition rules must be defined in a state machine. Statuses cannot be promoted merely because a file was created or a task was mentioned in a report.

### 5.2 Separate status dimensions

A single status field is insufficient. NCVES must track separate dimensions, for example:
- source acquisition status;
- extraction/itemization status;
- semantic research status;
- requirement clarification status;
- scenario design status;
- execution status;
- Oracle/evaluation status;
- evidence integrity status;
- independent review status;
- owner decision status.

This prevents a source item from appearing complete when only its text was captured.

### 5.3 Progress dashboard

The dashboard must show:
- total identified items;
- items not yet classified;
- items researched;
- items verified;
- items accepted by the authorized owner, if applicable;
- items blocked and exact blocker;
- items at risk;
- unresolved questions;
- missing or stale evidence;
- roadmap tasks remaining;
- dependencies preventing progress;
- last verified update and source baseline.

Every aggregate must be drillable to the exact IDs and records behind it. Completion percentages must state their denominator and counting rule. Unknown and not-applicable items must not disappear from the denominator without an explicit rule.

## 6. Research lifecycle: the house-building sequence

The phases below are intentionally ordered like building a house: establish the ground and design, verify the foundation, then construct the structure. They are roadmap phases, not claims that work has already been completed.

### PH-00 — Mission, user needs, and research charter

**Purpose:** establish the problem, users, supported subjects, non-goals, constraints, and measurable outcomes.

Work items:
- `RM-NCVES-PH-00-WI-001` — define the mission and problem statement;
- `RM-NCVES-PH-00-WI-002` — define user roles and primary workflows;
- `RM-NCVES-PH-00-WI-003` — define supported subject families and exclusions;
- `RM-NCVES-PH-00-WI-004` — define research-session boundaries and one-subject-at-a-time rule;
- `RM-NCVES-PH-00-WI-005` — define measurable success criteria and stopping rules.

**Exit:** approved charter with explicit scope, user outcomes, constraints, and measurable acceptance criteria.

### PH-01 — Source baseline and provenance foundation

**Purpose:** ensure the system knows exactly what it is researching.

Work items:
- `RM-NCVES-PH-01-WI-001` — define source artifact and source revision models;
- `RM-NCVES-PH-01-WI-002` — define supported import and connector interfaces;
- `RM-NCVES-PH-01-WI-003` — define content fingerprinting and exact source pinning;
- `RM-NCVES-PH-01-WI-004` — define source change and stale-evidence detection;
- `RM-NCVES-PH-01-WI-005` — define source access, confidentiality, retention, and deletion policies.

**Exit:** a source can be imported, pinned, identified, read back, and compared with a later revision without losing its provenance.

### PH-02 — Universal domain model and taxonomy

**Purpose:** model different contract and roadmap types without embedding one governing contract into the core.

Work items:
- `RM-NCVES-PH-02-WI-001` — define domain-neutral entity model;
- `RM-NCVES-PH-02-WI-002` — define source item and requirement taxonomies;
- `RM-NCVES-PH-02-WI-003` — define relation types and dependency semantics;
- `RM-NCVES-PH-02-WI-004` — define uncertainty, ambiguity, conflict, and applicability records;
- `RM-NCVES-PH-02-WI-005` — test the model against materially different sample subject families.

**Exit:** the same core schema can represent at least three different subject families without adding domain-specific fields to the core for each family.

### PH-03 — Identity, registries, and traceability

**Purpose:** guarantee that every source item and roadmap task can be individually tracked.

Work items:
- `RM-NCVES-PH-03-WI-001` — validate stable ID and namespace rules;
- `RM-NCVES-PH-03-WI-002` — define ID assignment for sources with no IDs;
- `RM-NCVES-PH-03-WI-003` — define split, merge, supersede, and duplicate handling;
- `RM-NCVES-PH-03-WI-004` — define source-item-to-requirement-to-finding-to-evidence traceability;
- `RM-NCVES-PH-03-WI-005` — define roadmap phase and work-item identity;
- `RM-NCVES-PH-03-WI-006` — create ID collision, stability, and round-trip tests.

**Exit:** every item in a representative source and every roadmap task has a stable, resolvable ID and a complete traceability path.

### PH-04 — Roadmap and work decomposition model

**Purpose:** convert research into finite, ordered, measurable work.

Work items:
- `RM-NCVES-PH-04-WI-001` — define phase, milestone, gate, task, and deliverable entities;
- `RM-NCVES-PH-04-WI-002` — define dependency graph and cycle handling;
- `RM-NCVES-PH-04-WI-003` — define entry, exit, acceptance, and stopping criteria;
- `RM-NCVES-PH-04-WI-004` — define prioritization by risk, uncertainty, impact, and dependency;
- `RM-NCVES-PH-04-WI-005` — define how roadmap revisions preserve historical status and decisions.

**Exit:** NCVES can generate a finite roadmap from a decomposed sample subject, with each task linked to the items and evidence it addresses.

### PH-05 — Progress state machine and reporting logic

**Purpose:** make progress explicit and prevent false completion claims.

Work items:
- `RM-NCVES-PH-05-WI-001` — define status dimensions and permitted transitions;
- `RM-NCVES-PH-05-WI-002` — define blocker, risk, and owner-decision states;
- `RM-NCVES-PH-05-WI-003` — define aggregate metrics and denominators;
- `RM-NCVES-PH-05-WI-004` — define append-only status events and audit history;
- `RM-NCVES-PH-05-WI-005` — test dashboard projections against underlying item records.

**Exit:** dashboard totals reconcile exactly to item-level records; blocked and unknown work remains visible.

### PH-06 — Evidence and reproducibility foundation

**Purpose:** ensure every important conclusion can be traced to evidence.

Work items:
- `RM-NCVES-PH-06-WI-001` — define evidence record and evidence bundle schemas;
- `RM-NCVES-PH-06-WI-002` — define provenance, hashes, timestamps, custody, and source references;
- `RM-NCVES-PH-06-WI-003` — define claim-to-evidence mapping;
- `RM-NCVES-PH-06-WI-004` — define freshness, invalidation, and source-drift behavior;
- `RM-NCVES-PH-06-WI-005` — define reproducible research package and export;
- `RM-NCVES-PH-06-WI-006` — test tampering, missing evidence, stale evidence, and read-back.

**Exit:** a reviewer can reconstruct what was examined, what was concluded, and why, from a pinned research package.

### PH-07 — Research methods and extension architecture

**Purpose:** make the platform extensible without turning the core into a collection of domain-specific exceptions.

Work items:
- `RM-NCVES-PH-07-WI-001` — define versioned extension interfaces;
- `RM-NCVES-PH-07-WI-002` — define domain method packs and their capability manifests;
- `RM-NCVES-PH-07-WI-003` — define parser, extractor, classifier, graph, and analysis adapters;
- `RM-NCVES-PH-07-WI-004` — define extension compatibility, permission, and isolation rules;
- `RM-NCVES-PH-07-WI-005` — define extension conformance tests and version lifecycle.

**Exit:** a new subject-family pack can be added without modifying the universal core or invalidating existing research sessions.

### PH-08 — Scenario, evaluation, and Oracle model

**Purpose:** define how NCVES checks whether a research action or conclusion is correct.

Work items:
- `RM-NCVES-PH-08-WI-001` — define research question and claim acceptance criteria;
- `RM-NCVES-PH-08-WI-002` — define scenario types and coverage strategy;
- `RM-NCVES-PH-08-WI-003` — define deterministic, reference, property-based, metamorphic, differential, expert-rubric, and human-review methods where appropriate;
- `RM-NCVES-PH-08-WI-004` — define Oracle independence and common-mode checks;
- `RM-NCVES-PH-08-WI-005` — define ambiguity, broken-problem, missing-source, and invalid-ground-truth handling;
- `RM-NCVES-PH-08-WI-006` — calibrate automated assessments against qualified human review where the domain requires it.

**Exit:** each critical claim type has a defined way to be challenged and assessed; unsupported claims remain UNKNOWN or UNDERSPECIFIED.

### PH-09 — Research orchestration and execution core

**Purpose:** implement the smallest engine capable of carrying a research session through the defined lifecycle.

Work items:
- `RM-NCVES-PH-09-WI-001` — define core service boundaries and APIs;
- `RM-NCVES-PH-09-WI-002` — implement session and source-baseline management;
- `RM-NCVES-PH-09-WI-003` — implement item registry and traceability operations;
- `RM-NCVES-PH-09-WI-004` — implement roadmap/work-item state transitions;
- `RM-NCVES-PH-09-WI-005` — implement evidence and report linkage;
- `RM-NCVES-PH-09-WI-006` — implement bounded execution, retry, interruption, and recovery;
- `RM-NCVES-PH-09-WI-007` — prove end-to-end operation on one small research subject.

**Exit:** one complete vertical slice works from source intake through itemization, roadmap, evidence, status projection, and final report.

### PH-10 — User interface, dashboard, and export

**Purpose:** make the actual state understandable without reading raw registries.

Work items:
- `RM-NCVES-PH-10-WI-001` — define user workflows and information architecture;
- `RM-NCVES-PH-10-WI-002` — implement subject overview and source baseline view;
- `RM-NCVES-PH-10-WI-003` — implement item-by-item progress and blocker views;
- `RM-NCVES-PH-10-WI-004` — implement roadmap timeline and dependency view;
- `RM-NCVES-PH-10-WI-005` — implement evidence, findings, and decision views;
- `RM-NCVES-PH-10-WI-006` — implement human-readable and machine-readable export.

**Exit:** a user can identify completed, remaining, blocked, unverified, and accepted work without interpreting implementation logs.

### PH-11 — Security, privacy, permissions, and audit boundaries

**Purpose:** protect source material and prevent unauthorized status or evidence changes.

Work items:
- `RM-NCVES-PH-11-WI-001` — threat model and data classification;
- `RM-NCVES-PH-11-WI-002` — least-privilege access model;
- `RM-NCVES-PH-11-WI-003` — separate research execution, review, audit, and owner decision capabilities;
- `RM-NCVES-PH-11-WI-004` — protect evidence integrity and status history;
- `RM-NCVES-PH-11-WI-005` — define secret handling, data retention, export, and deletion controls;
- `RM-NCVES-PH-11-WI-006` — test unauthorized changes, role escalation, and evidence substitution.

**Exit:** security and audit tests demonstrate that no single research execution path can silently self-certify independent verification or owner acceptance.

### PH-12 — First vertical slice and foundation acceptance

**Purpose:** prove the architecture before expanding it.

Work items:
- `RM-NCVES-PH-12-WI-001` — select one small, low-risk, representative research subject;
- `RM-NCVES-PH-12-WI-002` — define its scope and exact source baseline;
- `RM-NCVES-PH-12-WI-003` — itemize every in-scope source unit and assign IDs;
- `RM-NCVES-PH-12-WI-004` — create the roadmap and acceptance criteria;
- `RM-NCVES-PH-12-WI-005` — execute the research workflow and preserve evidence;
- `RM-NCVES-PH-12-WI-006` — perform an independent review of selected critical conclusions;
- `RM-NCVES-PH-12-WI-007` — reconcile dashboard status with the raw registries;
- `RM-NCVES-PH-12-WI-008` — document failures and revise the architecture before scaling.

**Exit:** the vertical slice passes agreed acceptance criteria, including ID integrity, source traceability, evidence read-back, status reconciliation, and bounded completion.

### PH-13 — Domain pilots and legacy knowledge migration

**Purpose:** test universality and preserve useful historical work without inheriting old coupling.

Work items:
- `RM-NCVES-PH-13-WI-001` — select at least three materially different subject families;
- `RM-NCVES-PH-13-WI-002` — implement separate method packs for those families;
- `RM-NCVES-PH-13-WI-003` — verify that the same core lifecycle supports all selected families;
- `RM-NCVES-PH-13-WI-004` — map useful Rev0.1–Rev0.3 artifacts into the new model as historical inputs;
- `RM-NCVES-PH-13-WI-005` — migrate selected historical IDs through explicit crosswalks, without renumbering source history;
- `RM-NCVES-PH-13-WI-006` — record rejected, obsolete, NCGS-specific, or non-transferable legacy elements.

**Exit:** the platform demonstrates domain neutrality and historical traceability without treating legacy artifacts as current universal requirements.

### PH-14 — Production hardening and controlled expansion

**Purpose:** improve reliability and scale only after the foundation is proven.

Work items:
- `RM-NCVES-PH-14-WI-001` — performance and resource profiling;
- `RM-NCVES-PH-14-WI-002` — storage durability, backup, restore, and migration testing;
- `RM-NCVES-PH-14-WI-003` — concurrency and multi-session isolation testing;
- `RM-NCVES-PH-14-WI-004` — extension ecosystem and compatibility policy;
- `RM-NCVES-PH-14-WI-005` — operational monitoring and failure recovery;
- `RM-NCVES-PH-14-WI-006` — independent system-level assessment;
- `RM-NCVES-PH-14-WI-007` — owner decision on production readiness and next scope.

**Exit:** production readiness is explicitly reviewed against measurable reliability, security, reproducibility, and operational criteria. No scale claim is made from unit tests alone.

## 7. Proposed core architecture

The core should be small, domain-neutral, and stable. The initial logical modules are:

1. **Session Manager** — one active subject, scope, baseline, and lifecycle.
2. **Source Registry** — source artifacts, revisions, hashes, locations, and connectors.
3. **Document Adapter Layer** — parsers and extractors behind versioned interfaces.
4. **Itemization Service** — source sections, clauses, requirements, and roadmap points.
5. **Identity & Traceability Registry** — stable IDs and typed relationships.
6. **Roadmap Planner** — work decomposition, dependencies, gates, and exit criteria.
7. **State & Progress Engine** — valid transitions, event history, aggregates, blockers.
8. **Research Method Runtime** — invokes approved domain methods and analysis steps.
9. **Scenario & Evaluation Service** — reproducible checks and Oracle bindings.
10. **Evidence Store** — provenance, integrity, freshness, and reproducibility.
11. **Review & Decision Boundary** — reviewer findings and owner-controlled decisions.
12. **Reporting & Projection Layer** — dashboards, exports, and human-readable summaries.
13. **Extension Manager** — versioned domain packs and capability checks.

These are logical boundaries, not a mandate to create thirteen deployable services. Start as a modular monolith unless evidence demonstrates a need for separate processes. Avoid premature microservices, distributed execution, or a fixed database choice before data lifecycle and workload requirements are established.

## 8. Extension and plugin principles

- The universal core owns identity, sessions, source provenance, status, traceability, and evidence interfaces.
- Domain packs own specialized parsing, taxonomies, checklists, terminology, and evaluation methods.
- Extensions declare their ID, version, supported interfaces, required permissions, dependencies, compatibility range, and tests.
- Extensions cannot bypass core status transitions, overwrite immutable source history, or self-assign independent acceptance.
- A new extension must pass a conformance suite before being enabled.
- Core schemas and APIs are versioned; breaking changes require migration plans.
- Extension failure must not corrupt the research session or evidence store.
- Optional methods remain optional; the core must not require every domain pack.

## 9. Research quality and evaluation discipline

The research workflow must be evaluation-driven from the beginning:
1. define the research question and claim;
2. define what would count as evidence for and against it;
3. identify the authoritative source or independent evaluation method;
4. construct realistic cases and counterexamples;
5. execute the method against a pinned source baseline;
6. inspect errors, ambiguity, missing data, and scoring validity;
7. calibrate automated judgments with qualified human review where needed;
8. preserve results and rerun affected evaluations after changes.

For agentic or tool-using workflows, the evaluation report must identify the tested system, environment, tool access, harness, budget, retry behavior, scoring method, and validity checks. A score without context is not a reliable conclusion.

NCVES must actively test for:
- ambiguous or broken source items;
- missing or conflicting ground truth;
- stale source revisions;
- parser and extraction errors;
- duplicate or omitted items;
- false-positive and false-negative status;
- shortcut behavior and common-mode Oracle errors;
- contamination between research sessions;
- missing evidence and failed read-back;
- incomplete or unauthorized work;
- misleading dashboard aggregates.

## 10. Legacy roadmap reconciliation

The following documents are historical inputs, not governing specifications for the universal platform:

### Rev0.1
- Established a phased roadmap, source baselines, authority boundaries, research-mode concept, and explicit non-normative status.
- Strong reusable ideas: source pinning, scope control, finite work, status vocabulary, dependencies, evidence, and separation of research from approval.
- Limitation: it was designed around NCGS Rev0.3.2 and NAGAPLAS-specific contract governance.

### Rev0.2
- Expanded the phase and Gate structure, component specifications, namespace reconciliation, finite test register, and independent Oracle requirements.
- Strong reusable ideas: version-qualified identifiers, phase/Gate exit criteria, source-to-test mapping, independent evidence, and bounded closure.
- Limitation: the architecture and acceptance model remained centered on NCGS and a specific NAGAPLAS mandate.

### Rev0.3
- Improved exact source pins, historical ID preservation, semantic decomposition, common-mode Oracle cautions, and explicit distinctions between observation, execution, verification, and acceptance.
- Strong reusable ideas: append-only history, source drift handling, dependency semantics, finite test definitions, and no false PASS.
- Limitation: its own authority section explicitly restricts the roadmap to a narrow NCGS Rev0.3.2 research bridge; its phases, Gates, tests, and component mappings are not universal.

### Migration rule

- Preserve all Rev0.1–Rev0.3 files and their original hashes.
- Do not rewrite their historical claims as if they had been written for this universal roadmap.
- Create explicit crosswalk records when a legacy ID maps to a new NCVES ID.
- Mark each legacy element as `REUSE`, `ADAPT`, `HISTORICAL_ONLY`, `REJECT`, or `REQUIRES_REVIEW`.
- NCGS-specific clauses, acceptance criteria, and tests remain in a future NCGS method pack or historical research session; they do not enter the universal core.
- The previous 250-case register is a legacy dataset to reconcile and selectively migrate, not the universal platform's initial architecture or acceptance suite.

## 11. Public methodology references

This roadmap borrows only publicly described principles; it does not claim to reproduce any company's confidential internal development process.

- OpenAI, **Evaluation best practices**: define evaluation objectives, use task-specific examples and criteria, evaluate early and continuously, and calibrate automated metrics with human judgment.  
  https://developers.openai.com/api/docs/guides/evaluation-best-practices
- OpenAI, **A shared playbook for trustworthy third party evaluations** (2026-05-29): evaluation validity depends on the tested system, harness, tools, budget, scoring, and checks for broken tasks, shortcuts, contamination, and other distortions.  
  https://openai.com/index/trustworthy-third-party-evaluations-foundations/
- OpenAI, **Priorities and principles for effective third party assessments** (2026-09-22): independent assessment should be able to challenge assumptions and produce independently supported conclusions.  
  https://openai.com/index/priorities-principles-third-party-assessments/
- NIST, **AI Risk Management Framework 1.0**: the Govern, Map, Measure, and Manage functions provide a lifecycle-oriented risk-management structure; measurement includes repeatable testing, documentation, and independent review.  
  https://www.nist.gov/itl/ai-risk-management-framework
- ISO/IEC, **ISO/IEC 42001:2023**: a management-system approach for establishing, maintaining, and continually improving organizational AI governance. It is a reference for lifecycle discipline, not a requirement that NCVES itself be an AI management system.  
  https://www.iso.org/standard/42001

These sources inform evaluation and governance practices only. They do not define the NCVES product requirements or prove that this roadmap is correct.

## 12. Initial acceptance gates

| Gate ID | Name | Required proof |
|---|---|---|
| `NCVES-GATE-00` | Charter | Mission, scope, users, exclusions, measurable outcomes approved |
| `NCVES-GATE-01` | Source foundation | Exact source identity, revision, provenance, read-back, drift model |
| `NCVES-GATE-02` | Universal model | Representative subject families fit one domain-neutral model |
| `NCVES-GATE-03` | Identity and traceability | Stable IDs, collision tests, source-to-evidence links |
| `NCVES-GATE-04` | Roadmap and progress | Every work item has ID, dependencies, status, and exit criteria |
| `NCVES-GATE-05` | Evidence | Claim-to-evidence, integrity, freshness, and reproducibility |
| `NCVES-GATE-06` | Extension model | New domain pack added without core modification |
| `NCVES-GATE-07` | Vertical slice | One end-to-end session passes agreed tests |
| `NCVES-GATE-08` | Independent review | Reviewer can challenge and reproduce selected critical results |
| `NCVES-GATE-09` | Pilot universality | At least three distinct subject families pass core conformance |
| `NCVES-GATE-10` | Production readiness | Security, recovery, durability, and operational acceptance |

A gate is not passed by document existence. Its proof package must identify the exact tested revision, procedures, results, evidence, known limitations, and reviewer/owner status.

## 13. Technology selection policy

Do not freeze a programming language, database, UI framework, or deployment model in this roadmap.

Technology selection occurs after PH-02 through PH-06 define:
- data volume and retention;
- source formats and connector requirements;
- offline and online operating needs;
- concurrency and isolation requirements;
- evidence immutability and recovery needs;
- device and budget constraints;
- security and privacy requirements;
- extension interface needs.

Prefer the simplest architecture that meets verified requirements. A modular monolith is the default starting hypothesis, not a permanent constraint. A distributed architecture must be justified by measured requirements.

## 14. Repository, visibility, and data handling

The GitHub repository was observed as **PUBLIC** when this roadmap was prepared. Until its visibility and data-handling policy are explicitly reviewed:
- do not commit confidential contracts, personal data, credentials, private customer information, or proprietary source material;
- use synthetic or explicitly publishable fixtures;
- store only public methodology, schemas, and non-sensitive development artifacts;
- define a data-classification and redaction policy before adding real research subjects.

This roadmap does not change repository visibility or permissions.

## 15. Risks, assumptions, and unresolved decisions

### Risks
- Overbuilding a generalized framework before validating a real workflow.
- Treating all contract types as semantically identical.
- Creating too many identifiers or status fields without clear ownership.
- Allowing AI-generated interpretations to appear authoritative without review.
- Building a dashboard that hides unresolved or unknown work.
- Allowing extensions to bypass provenance or state controls.
- Migrating old NCVES artifacts without preserving their historical scope.
- Exposing confidential material in a public repository.

### Assumptions to validate
- A domain-neutral core can represent materially different research subjects.
- One active subject per session improves traceability and reduces context contamination.
- Sidecar IDs are sufficient for stable references when original documents cannot be modified.
- A modular monolith is sufficient for the first working version.

### Owner decisions required
- Approve or revise the mission and universal scope.
- Confirm repository visibility and data policy.
- Approve the proposed ID namespaces before they are frozen.
- Select the first low-risk vertical-slice subject.
- Approve the initial acceptance criteria and independent review boundary.

## 16. Immediate next steps

The first implementation work must not start with the execution engine.

1. Review and approve the mission, scope, and one-subject session rule.
2. Create the NCVES Constitution / Product Charter.
3. Create the domain-neutral Conceptual Data Model.
4. Create the ID and Traceability Standard.
5. Create the Status and Progress State Machine.
6. Create the Evidence and Provenance Specification.
7. Create the Extension Interface Specification.
8. Define acceptance tests for those specifications.
9. Validate the model against three different synthetic subject examples.
10. Only then authorize the first vertical-slice implementation.

## 17. Revision history

| Revision | Date | Change | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-24 | First universal roadmap, independent of NCGS; incorporates reusable lessons from Rev0.1–Rev0.3 | DRAFT / OWNER REVIEW REQUIRED |

**Final status:** this is a proposed universal roadmap. It is not an approved product specification, implementation authorization, completed research system, or independent audit result.
