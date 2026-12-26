# NCVES Universal Research Platform
# Roadmap v1.2.0 — Executable Architecture, Capability Registry, and Controlled Operations

**Document ID:** NCVES-RM-UNIVERSAL-001  
**Roadmap ID:** NCVES-RM-UNIVERSAL-001  
**Revision:** 1.2.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Owner acceptance:** NOT RECORDED  
**Independent review:** PENDING  
**Target repository:** `2nw8m4zf5y-jpg/NCVES`  
**Date:** 2026-12-24  
**Predecessor:** NCVES_UNIVERSAL_ROADMAP_Rev1.1.0.md (immutable; blob SHA abf5223160118054aba9a4d3dda9b24d4b7b2beb)
**Prior audit lineage:** NCVES-AUDIT-027 (Rev1.0.0 audit; blob SHA 746738002c1261fa4fef91752fa46d13fed8dc89). Rev1.1.0 independent audit remains pending.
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
- `UNKNOWN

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

**Rev1.1 security entry requirement:** establish initial threat model, data classification, least-privilege assumptions, retention/deletion policy outline, untrusted-input boundary, and safe-intake stop rules. PH-01 MUST NOT enable a real source connector until connector-specific controls are approved.

Work items:
- `RM-NCVES-PH-00-WI-001` — define the mission and problem statement;
- `RM-NCVES-PH-00-WI-002` — define user roles and primary workflows;
- `RM-NCVES-PH-00-WI-003` — define supported subject families and exclusions;
- `RM-NCVES-PH-00-WI-004` — define research-session boundaries and one-subject-at-a-time rule;
- `RM-NCVES-PH-00-WI-005` — define measurable success criteria and stopping rules.

**Exit:** approved charter with explicit scope, user outcomes, constraints, and measurable acceptance criteria.

### PH-01 — Source baseline and provenance foundation

**Rev1.1 entry condition:** real-source ingestion is disabled until PH-00 security/privacy prerequisites and connector-specific authorization are recorded. Synthetic public fixtures may be used for design tests under their own classification.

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
- `RM-NCVES-PH-03-WI-006` — create ID collision, stability, and round-trip tests;
- `RM-NCVES-PH-03-WI-007` — define the versioned capability/function registry, stable function IDs, ownership, and lifecycle.

**Exit:** every source item, requirement, roadmap task, capability, and executable function has a stable, resolvable identity and a complete traceability path.

### PH-04 — Roadmap and work decomposition model

**Purpose:** convert research into finite, ordered, measurable work.

Work items:
- `RM-NCVES-PH-04-WI-001` — define phase, milestone, gate, task, and deliverable entities;
- `RM-NCVES-PH-04-WI-002` — define dependency graph and cycle handling;
- `RM-NCVES-PH-04-WI-003` — define entry, exit, acceptance, and stopping criteria;
- `RM-NCVES-PH-04-WI-004` — define prioritization by risk, uncertainty, impact, and dependency;
- `RM-NCVES-PH-04-WI-005` — define how roadmap revisions preserve historical status and decisions;
- `RM-NCVES-PH-04-WI-006` — define finite work-package activation, critical-path scheduling, capacity limits, and safe parallelism.

**Exit:** NCVES can generate and activate finite work packages from a decomposed subject, with dependencies, capacity limits, stop conditions, and evidence links.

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
- `RM-NCVES-PH-08-WI-006` — calibrate automated assessments against qualified human review where the domain requires it;
- `RM-NCVES-PH-08-WI-007` — define claim-to-capability/function-to-scenario-to-Oracle coverage and uncovered-critical-function handling.

**Exit:** each critical claim type and executable function class has a defined way to be challenged and assessed; unsupported claims remain UNKNOWN, UNDERSPECIFIED, or BLOCKED.

### PH-09 — Research orchestration and execution core

**Purpose:** implement the smallest engine capable of carrying a research session through the defined lifecycle.

Work items:
- `RM-NCVES-PH-09-WI-001` — define core service boundaries and APIs;
- `RM-NCVES-PH-09-WI-002` — implement session and source-baseline management;
- `RM-NCVES-PH-09-WI-003` — implement item registry and traceability operations;
- `RM-NCVES-PH-09-WI-004` — implement roadmap/work-item state transitions;
- `RM-NCVES-PH-09-WI-005` — implement evidence and report linkage;
- `RM-NCVES-PH-09-WI-006` — implement bounded execution, retry, interruption, and recovery;
- `RM-NCVES-PH-09-WI-007` — prove end-to-end operation on one small research subject;
- `RM-NCVES-PH-09-WI-008` — implement versioned function registration and dispatch with contract validation, capability grants, and append-only invocation records;
- `RM-NCVES-PH-09-WI-009` — enforce per-run budgets, deadlines, concurrency limits, backpressure, circuit breakers, and safe cancellation.

**Exit:** one complete vertical slice works from authorized source intake through itemization, registered-function execution, evidence, status projection, recovery, and final report.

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
- `RM-NCVES-PH-14-WI-007` — owner decision on production readiness and next scope;
- `RM-NCVES-PH-14-WI-008` — define continuous operations: monitoring, incident handling, patching, rollback, compatibility windows, deprecation, and periodic reassessment.

**Exit:** production readiness and the post-release operating lifecycle are explicitly reviewed against measurable reliability, security, reproducibility, support, and operational criteria. No scale claim is made from unit tests alone.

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
- The existing NCVES Level 4 250-case register is a separately governed active workstream. This roadmap MUST NOT reset, renumber, filter, discard, re-baseline, or treat it as complete. Any migration requires a separate Owner-approved append-only crosswalk and cannot satisfy, waive, or alter any Level 4 obligation.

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
| 1.0.0 | 2026-12-24 | First universal roadmap, independent of NCGS | Historical draft; immutable predecessor |
| 1.1.0 | 2026-12-24 | Integrates NCVES-AUDIT-027 findings and adds executable traceability, security, Oracle, provenance, recovery, acceptance, and governance controls | DRAFT / OWNER REVIEW REQUIRED |
| 1.2.0 | 2026-12-24 | Adds capability/function registry, function-count derivation, work-package activation/scheduling, function-level Oracle coverage, bounded runtime budgets, and continuous operations | DRAFT / OWNER REVIEW REQUIRED; independent audit pending |

**Rev1.1.0 predecessor status:** historical draft; not an approved specification, implementation authorization, completed system, independent audit result, or Owner acceptance. Its successor Rev1.2.0 is separately controlled below.


---

# REVISION 1.1.0 CONTROLLED DESIGN ADDENDUM

This controlled design addendum originated in Rev1.1.0 and is carried forward as predecessor material. Rev1.2.0 §§34–38 extend it and control over conflicting inherited draft prose. No normative product requirement arises until Owner approval.

## 18. Authority and non-interference

Rev1.0.0 and Rev1.1.0 remain immutable historical drafts. The current Rev1.2.0 remains DRAFT / OWNER REVIEW REQUIRED; Normative effect NONE; Owner acceptance NOT RECORDED; Independent review PENDING. No phase, gate, WI, test, or artifact is complete merely because it appears here.

This universal design track does not replace, reopen, close, weaken, waive, renumber, reset, re-baseline, or satisfy existing NAGAPLAS/NCVES obligations. Protected artifacts include NCGS Rev0.3.2, ICM-001, Frozen Master Test Register, active NCVES Level 4 250-case register, current Level 4 findings/gates, and Owner decisions. Their content, authority, hashes, statuses and acceptance states remain unchanged. Any proposed crosswalk is separate, append-only and requires explicit Owner approval. No case may be deleted, silently excluded, renumbered, reset or used to waive Level 4 obligations. No merge, release, production activation, repository visibility change, or protected-artifact modification is authorized.

## 19. Security, privacy and safe-intake prerequisites

Security is cross-cutting from PH-00. PH-11 is detailed assurance, not the first security phase. Before any real source connector or ingestion is enabled, require: threat model and abuse cases; data classification and allowed storage; least-privilege access and credential handling; retention/export/deletion/incident rules; untrusted-document and prompt-injection-as-data handling; parser/archive resource limits; safe URL/SSRF and path handling; malformed-input tests; and explicit connector authorization. PH-00 establishes the baseline; PH-01 requires connector-specific approval before real intake; PH-11 deepens assurance; PH-14 runs production regression. No real-source intake may precede those controls.

## 20. Lifecycle state model

### 20.1 Independent dimensions

Track separate event-backed dimensions: source_state (NOT_ACQUIRED/ACQUIRED/PINNED/STALE/INVALID/UNKNOWN; itemization_state (NOT_STARTED/IN_PROGRESS/COMPLETE/DISPUTED/BLOCKED); research_state (NOT_STARTED/IN_PROGRESS/REVIEW_READY/REVIEWED/BLOCKED/UNKNOWN; sut_execution_state (NOT_SCHEDULED/QUEUED/RUNNING/EXECUTED/FAILED/CANCELLED/NOT_APPLICABLE); evaluation_state (NOT_EVALUATED/PASS/FAIL/INCONCLUSIVE/BLOCKED/NOT_APPLICABLE); independent_review_state (NOT_REQUESTED/PENDING/REVIEWED/DISPUTED/INDEPENDENTLY_ACCEPTED/REJECTED); owner_decision_state (NOT_REQUIRED/PENDING/ACCEPTED/REJECTED/DEFERRED); evidence_state (MISSING/PRESENT_UNVERIFIED/VERIFIED_INTEGRITY/STALE/INVALIDATED/DISPUTED). No dimension implies another.

The inherited malformed status token is corrected to `UNKNOWN`. This is not a single flat state machine. Display labels such as AT_RISK and SUPERSEDED are metadata or dimension-specific values, not universal promotions.

### 20.2 Transition event and guards

Each transition is an append-only event with event ID, item ID, dimension, prior/next state, actor/role, timestamp and ordering token, reason, source revision, WI/run/evidence references, state-machine version, idempotency key and correlation ID.

Only authorized actors may change the relevant dimension. EXECUTED requires exact run evidence. PASS requires a criterion and evaluation record, not independent acceptance. INDEPENDENTLY_ACCEPTED requires an authorized independent reviewer, recorded independence assessment and evidence. OWNER ACCEPTED requires a recorded Owner decision. VERIFIED_INTEGRITY proves read-back/integrity only. STALE/INVALIDATED evidence cannot support current PASS. Missing mandatory Oracle or conflicted expected result fails closed to BLOCKED/INCONCLUSIVE. Invalid, unauthorized, duplicate, or out-of-order transitions are rejected and logged without partial mutation.

### 20.3 Required transition tests

Positive: NOT_STARTED→IN_PROGRESS; IN_PROGRESS→REVIEW_READY; REVIEW_READY→REVIEWED; NOT_SCHEDULED→QUEUED→RUNNING→EXECUTED; NOT_EVALUATED→PASS with valid criterion/Oracle; PENDING→INDEPENDENTLY_ACCEPTED with valid reviewer/evidence; PENDING→OWNER ACCEPTED with Owner authority.

Negative: execution cannot set independent review; Engineer cannot set Owner acceptance; Auditor cannot set Owner acceptance; file creation cannot set VERIFIED; missing Oracle cannot set PASS; stale evidence cannot support PASS; unauthorized actor rejected; duplicate event has no second logical effect; out-of-order event cannot overwrite later state; invalid transition produces no partial mutation.

### 20.4 Progress denominator rules

Every metric declares numerator, denominator, included/excluded statuses, snapshot time/event watermark and drill-down IDs. UNKNOWN, BLOCKED and DISPUTED remain visible. NOT_APPLICABLE requires authorized rationale and is reported separately. SUPERSEDED remains historical and links to successor. Percentages without denominator rules are prohibited.

## 21. Evidence identity and reproducibility

Distinguish Git blob SHA, Git commit SHA, SHA-256 of exact bytes, normalized/derived digest, external revision/ETag and artifact-store ID. Proposed content digest: SHA-256, with algorithm and encoding explicit. Git object IDs are not SHA-256 content digests.

Raw-source manifest: locator/retrieval method, exact bytes or approved immutable snapshot, byte length, media type/encoding, SHA-256, source revision/ETag, retrieval time, access authority/classification, capture tool/version. Derived-artifact manifest additionally binds parent raw identity, parser/extractor exact version, normalization/configuration, runtime/dependency lock, tool/model identifiers, prompt/template revision where applicable, derived digest/length, timestamp and warnings. Normalized text digest never replaces raw-byte digest. If raw retention is not permitted, record reason, authority, available revision token and reproducibility limitation.

Evidence relation must be SUPPORTS, REFUTES, QUALIFIES, CONTEXT_ONLY or NEUTRAL and bind the exact claim, scope, source revision and applicability. Evidence becomes stale/requires re-evaluation after material change to source bytes/revision, parser, normalization, schema, runtime, tool/model, prompt/template, configuration, expected-result source, Oracle or policy. Invalidation is append-only. Every published evidence package requires exact read-back of identity, byte length, digest, manifest references and claim bindings.

## 22. Oracle Registry and independence

Each Oracle registry entry records stable ID/revision, method/type, claim classes, author/custodian, expected-result source/revision/authority, code/parser/fixture/model/runtime/evaluator dependencies, limitations, calibration, independence dimensions, conflicts and lifecycle/revocation. Each claim binding pins the exact Oracle revision, expected-result authority, input/fixture, execution context and result.

Assess independence across implementation, parser/normalization, expected-result source, fixtures, model/prompt, runtime/libraries, evaluator/scoring, and operator/custodian/organizational control where relevant. Different names, prompts, second runs, or a second AI answer do not prove independence. Where no independent automated Oracle exists, use qualified human adjudication with expertise, evidence, conflicts and authority declared.

Missing mandatory Oracle => BLOCKED / INDEPENDENCE_NOT_ESTABLISHED. Unknown expected-result authority => INCONCLUSIVE/BLOCKED. Unassessed common-mode risk => NOT_INDEPENDENT. Conflicting Oracle => DISPUTED pending authorized adjudication. Revoked/stale Oracle cannot support a new PASS. Engineer reference output is not independent merely because Auditor reads it.

## 23. Persistence, retry and recovery

Define durable boundaries for session creation, source pinning, item registry updates, status events, execution records, evidence writes, report publication and Owner decisions. Each event has immutable identity and ordering; projections must be rebuildable or reconciled against the event/evidence ledger.

Retryable operations carry stable idempotency keys scoped to operation/input. Same key and same payload returns/references prior logical result; same key with different payload is rejected. Do not claim exactly-once execution without proof; prefer at-least-once delivery with idempotent effects where appropriate.

Specify transaction boundaries, checkpoints, cancellation safe points, bounded retry classes, resume validation against source/schema/policy/dependencies, partial-write detection, concurrency conflicts, backup/restore and schema migration. Fault injection must cover interruption before/during/after durable writes, duplicate/reordered delivery, corrupted events, partial upload, failed read-back, stale checkpoint, concurrent conflict, cancellation, restart during retry, backup restore and migration rollback. No incomplete operation may be reported complete; no duplicate logical effect may appear; restored state must reconcile.

## 24. Extension trust and isolation

Every extension declares stable identity/version, maintainer/provenance, package digest and signature or justified alternative, API/schema compatibility, dependency inventory, capabilities, filesystem/network/process/secret/session access, resource limits, update/disable/revoke/rollback behavior and conformance evidence. Default deny network, filesystem, cross-session, secret and mutable-evidence access unless explicitly granted. Extensions cannot mutate immutable source history, directly promote statuses, alter Oracle authority or self-accept. If runtime isolation cannot be enforced, untrusted extensions remain disabled and the limitation is explicit. Revoked/incompatible extensions cannot execute new work; historical outputs retain provenance.

## 25. Public repository and data lifecycle

NCVES was observed public in the audit context; recheck visibility before publication. This roadmap does not change it. Classes: PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED, SECRET. Unclassified, real contracts, personal data, customer material, proprietary source, credentials and unknown-origin attachments are default-deny for public repositories. Synthetic fixtures must be labelled and not leak sensitive source.

Each artifact has classification, owner and publication disposition. Require automated secret scanning plus human publication review, redaction records with before/after identities, retention/export/deletion rules and incident response. Scanner pass alone is not approval. Repository deletion does not prove removal from forks, caches, clones or backups; document those limits.

## 26. Work-item contract and full traceability

### 26.1 Mandatory WI card

All 88 predecessor WI IDs are preserved unchanged; six additional WIs are appended, bringing the Rev1.2.0 inventory to 94. Before a WI enters IN_PROGRESS its card contains: stable ID/objective; scope/exclusions; exact inputs/source revisions; dependencies and dependency owner; accountable role and approving authority; deliverable paths/artifact identities; entry criteria; procedure/design decision; positive/negative tests; Oracle/evaluation method and independence; evidence manifest/read-back; measurable exit criteria/denominator; failure/rollback/recovery; lifecycle state and change history.

The existing WI description is its objective. The phase profile supplies default accountable role, deliverable class, test/Oracle class and evidence class. Exact artifact paths, inputs, case IDs and any workload-derived thresholds must be populated before execution. No arbitrary performance threshold is invented here.

### 26.2 Phase-to-gate and dependency matrix

| Phase | Gate | Required predecessors | Security entry condition | Exit proof |
|---|---|---|---|---|
| PH-00 | NCVES-GATE-00 | None | Initial threat model and classification | Charter, roles, stop rules and security baseline |
| PH-01 | NCVES-GATE-01 | PH-00 | Connector controls approved before intake | Pinned source, raw identity, drift and safe-intake tests |
| PH-02 | NCVES-GATE-02 | PH-00, PH-01 | Classified/synthetic fixtures | Domain-neutral model invariants |
| PH-03 | NCVES-GATE-03 | PH-02 | Registry access policy | Unique IDs, zero orphans, round-trip |
| PH-04 | NCVES-GATE-04 | PH-02, PH-03 | Roadmap data classified | Acyclic DAG and complete WI cards |
| PH-05 | NCVES-GATE-04 | PH-03, PH-04 | Status roles defined | Transition tests and denominator reconciliation |
| PH-06 | NCVES-GATE-05 | PH-01, PH-03 | Evidence-store access policy | Provenance, freshness, integrity/read-back |
| PH-07 | NCVES-GATE-06 | PH-02, PH-03, PH-06 | Extension trust policy | Isolation and conformance tests |
| PH-08 | NCVES-GATE-08 | PH-02, PH-03, PH-06 | Oracle/reviewer data policy | Oracle Registry and fail-closed tests |
| PH-09 | NCVES-GATE-07 | PH-04, PH-05, PH-06, PH-08; PH-07 when used | Runtime and connector controls | Bounded crash-safe execution |
| PH-10 | NCVES-GATE-07 | PH-03, PH-04, PH-05, PH-06 | UI/export role policy | Projections equal registries; safe export |
| PH-11 | NCVES-GATE-10 | PH-00 onward as applicable | Continuous security assurance | Adversarial security/privacy review |
| PH-12 | NCVES-GATE-07 | Foundations PH-01–PH-10 required for selected slice | Approved low-risk classified subject | Reproducible end-to-end slice, independently reviewed |
| PH-13 | NCVES-GATE-09 | PH-12 | Each pilot classified/authorized | Three-family conformance and migration accounting |
| PH-14 | NCVES-GATE-10 | PH-11, PH-12, PH-13 | Production controls approved | Restore, reliability, security and operations review |

The phase graph is a DAG, not necessarily a strictly serial schedule. PH-11 deep assurance does not defer PH-00/PH-01 security prerequisites. GATE-07 is a composite vertical-slice gate; GATE-08 Oracle readiness is required before claiming independently evaluated critical results.

### 26.3 Complete WI-to-gate register

Every row inherits §26.1 and its phase profile in §26.4.

| WI ID | Phase | Gate | Objective | Phase profile |
|---|---|---|---|---|
| `RM-NCVES-PH-00-WI-001` | PH-00 | NCVES-GATE-00 | define the mission and problem statement | PH-00 profile |
| `RM-NCVES-PH-00-WI-002` | PH-00 | NCVES-GATE-00 | define user roles and primary workflows | PH-00 profile |
| `RM-NCVES-PH-00-WI-003` | PH-00 | NCVES-GATE-00 | define supported subject families and exclusions | PH-00 profile |
| `RM-NCVES-PH-00-WI-004` | PH-00 | NCVES-GATE-00 | define research-session boundaries and one-subject-at-a-time rule | PH-00 profile |
| `RM-NCVES-PH-00-WI-005` | PH-00 | NCVES-GATE-00 | define measurable success criteria and stopping rules | PH-00 profile |
| `RM-NCVES-PH-01-WI-001` | PH-01 | NCVES-GATE-01 | define source artifact and source revision models | PH-01 profile |
| `RM-NCVES-PH-01-WI-002` | PH-01 | NCVES-GATE-01 | define supported import and connector interfaces | PH-01 profile |
| `RM-NCVES-PH-01-WI-003` | PH-01 | NCVES-GATE-01 | define content fingerprinting and exact source pinning | PH-01 profile |
| `RM-NCVES-PH-01-WI-004` | PH-01 | NCVES-GATE-01 | define source change and stale-evidence detection | PH-01 profile |
| `RM-NCVES-PH-01-WI-005` | PH-01 | NCVES-GATE-01 | define source access, confidentiality, retention, and deletion policies | PH-01 profile |
| `RM-NCVES-PH-02-WI-001` | PH-02 | NCVES-GATE-02 | define domain-neutral entity model | PH-02 profile |
| `RM-NCVES-PH-02-WI-002` | PH-02 | NCVES-GATE-02 | define source item and requirement taxonomies | PH-02 profile |
| `RM-NCVES-PH-02-WI-003` | PH-02 | NCVES-GATE-02 | define relation types and dependency semantics | PH-02 profile |
| `RM-NCVES-PH-02-WI-004` | PH-02 | NCVES-GATE-02 | define uncertainty, ambiguity, conflict, and applicability records | PH-02 profile |
| `RM-NCVES-PH-02-WI-005` | PH-02 | NCVES-GATE-02 | test the model against materially different sample subject families | PH-02 profile |
| `RM-NCVES-PH-03-WI-001` | PH-03 | NCVES-GATE-03 | validate stable ID and namespace rules | PH-03 profile |
| `RM-NCVES-PH-03-WI-002` | PH-03 | NCVES-GATE-03 | define ID assignment for sources with no IDs | PH-03 profile |
| `RM-NCVES-PH-03-WI-003` | PH-03 | NCVES-GATE-03 | define split, merge, supersede, and duplicate handling | PH-03 profile |
| `RM-NCVES-PH-03-WI-004` | PH-03 | NCVES-GATE-03 | define source-item-to-requirement-to-finding-to-evidence traceability | PH-03 profile |
| `RM-NCVES-PH-03-WI-005` | PH-03 | NCVES-GATE-03 | define roadmap phase and work-item identity | PH-03 profile |
| `RM-NCVES-PH-03-WI-006` | PH-03 | NCVES-GATE-03 | create ID collision, stability, and round-trip tests | PH-03 profile |
| `RM-NCVES-PH-03-WI-007` | PH-03 | NCVES-GATE-03 | define the versioned capability/function registry, stable function IDs, ownership, and lifecycle | PH-03 profile |
| `RM-NCVES-PH-04-WI-001` | PH-04 | NCVES-GATE-04 | define phase, milestone, gate, task, and deliverable entities | PH-04 profile |
| `RM-NCVES-PH-04-WI-002` | PH-04 | NCVES-GATE-04 | define dependency graph and cycle handling | PH-04 profile |
| `RM-NCVES-PH-04-WI-003` | PH-04 | NCVES-GATE-04 | define entry, exit, acceptance, and stopping criteria | PH-04 profile |
| `RM-NCVES-PH-04-WI-004` | PH-04 | NCVES-GATE-04 | define prioritization by risk, uncertainty, impact, and dependency | PH-04 profile |
| `RM-NCVES-PH-04-WI-005` | PH-04 | NCVES-GATE-04 | define how roadmap revisions preserve historical status and decisions | PH-04 profile |
| `RM-NCVES-PH-04-WI-006` | PH-04 | NCVES-GATE-04 | define finite work-package activation, critical-path scheduling, capacity limits, and safe parallelism | PH-04 profile |
| `RM-NCVES-PH-05-WI-001` | PH-05 | NCVES-GATE-04 | define status dimensions and permitted transitions | PH-05 profile |
| `RM-NCVES-PH-05-WI-002` | PH-05 | NCVES-GATE-04 | define blocker, risk, and owner-decision states | PH-05 profile |
| `RM-NCVES-PH-05-WI-003` | PH-05 | NCVES-GATE-04 | define aggregate metrics and denominators | PH-05 profile |
| `RM-NCVES-PH-05-WI-004` | PH-05 | NCVES-GATE-04 | define append-only status events and audit history | PH-05 profile |
| `RM-NCVES-PH-05-WI-005` | PH-05 | NCVES-GATE-04 | test dashboard projections against underlying item records | PH-05 profile |
| `RM-NCVES-PH-06-WI-001` | PH-06 | NCVES-GATE-05 | define evidence record and evidence bundle schemas | PH-06 profile |
| `RM-NCVES-PH-06-WI-002` | PH-06 | NCVES-GATE-05 | define provenance, hashes, timestamps, custody, and source references | PH-06 profile |
| `RM-NCVES-PH-06-WI-003` | PH-06 | NCVES-GATE-05 | define claim-to-evidence mapping | PH-06 profile |
| `RM-NCVES-PH-06-WI-004` | PH-06 | NCVES-GATE-05 | define freshness, invalidation, and source-drift behavior | PH-06 profile |
| `RM-NCVES-PH-06-WI-005` | PH-06 | NCVES-GATE-05 | define reproducible research package and export | PH-06 profile |
| `RM-NCVES-PH-06-WI-006` | PH-06 | NCVES-GATE-05 | test tampering, missing evidence, stale evidence, and read-back | PH-06 profile |
| `RM-NCVES-PH-07-WI-001` | PH-07 | NCVES-GATE-06 | define versioned extension interfaces | PH-07 profile |
| `RM-NCVES-PH-07-WI-002` | PH-07 | NCVES-GATE-06 | define domain method packs and their capability manifests | PH-07 profile |
| `RM-NCVES-PH-07-WI-003` | PH-07 | NCVES-GATE-06 | define parser, extractor, classifier, graph, and analysis adapters | PH-07 profile |
| `RM-NCVES-PH-07-WI-004` | PH-07 | NCVES-GATE-06 | define extension compatibility, permission, and isolation rules | PH-07 profile |
| `RM-NCVES-PH-07-WI-005` | PH-07 | NCVES-GATE-06 | define extension conformance tests and version lifecycle | PH-07 profile |
| `RM-NCVES-PH-08-WI-001` | PH-08 | NCVES-GATE-08 | define research question and claim acceptance criteria | PH-08 profile |
| `RM-NCVES-PH-08-WI-002` | PH-08 | NCVES-GATE-08 | define scenario types and coverage strategy | PH-08 profile |
| `RM-NCVES-PH-08-WI-003` | PH-08 | NCVES-GATE-08 | define deterministic, reference, property-based, metamorphic, differential, expert-rubric, and human-review methods where appropriate | PH-08 profile |
| `RM-NCVES-PH-08-WI-004` | PH-08 | NCVES-GATE-08 | define Oracle independence and common-mode checks | PH-08 profile |
| `RM-NCVES-PH-08-WI-005` | PH-08 | NCVES-GATE-08 | define ambiguity, broken-problem, missing-source, and invalid-ground-truth handling | PH-08 profile |
| `RM-NCVES-PH-08-WI-006` | PH-08 | NCVES-GATE-08 | calibrate automated assessments against qualified human review where the domain requires it | PH-08 profile |
| `RM-NCVES-PH-08-WI-007` | PH-08 | NCVES-GATE-08 | define claim-to-capability/function-to-scenario-to-Oracle coverage and uncovered-critical-function handling | PH-08 profile |
| `RM-NCVES-PH-09-WI-001` | PH-09 | NCVES-GATE-07 | define core service boundaries and APIs | PH-09 profile |
| `RM-NCVES-PH-09-WI-002` | PH-09 | NCVES-GATE-07 | implement session and source-baseline management | PH-09 profile |
| `RM-NCVES-PH-09-WI-003` | PH-09 | NCVES-GATE-07 | implement item registry and traceability operations | PH-09 profile |
| `RM-NCVES-PH-09-WI-004` | PH-09 | NCVES-GATE-07 | implement roadmap/work-item state transitions | PH-09 profile |
| `RM-NCVES-PH-09-WI-005` | PH-09 | NCVES-GATE-07 | implement evidence and report linkage | PH-09 profile |
| `RM-NCVES-PH-09-WI-006` | PH-09 | NCVES-GATE-07 | implement bounded execution, retry, interruption, and recovery | PH-09 profile |
| `RM-NCVES-PH-09-WI-007` | PH-09 | NCVES-GATE-07 | prove end-to-end operation on one small research subject | PH-09 profile |
| `RM-NCVES-PH-09-WI-008` | PH-09 | NCVES-GATE-07 | implement versioned function registration and dispatch with contract validation, capability grants, and append-only invocation records | PH-09 profile |
| `RM-NCVES-PH-09-WI-009` | PH-09 | NCVES-GATE-07 | enforce per-run budgets, deadlines, concurrency limits, backpressure, circuit breakers, and safe cancellation | PH-09 profile |
| `RM-NCVES-PH-10-WI-001` | PH-10 | NCVES-GATE-07 | define user workflows and information architecture | PH-10 profile |
| `RM-NCVES-PH-10-WI-002` | PH-10 | NCVES-GATE-07 | implement subject overview and source baseline view | PH-10 profile |
| `RM-NCVES-PH-10-WI-003` | PH-10 | NCVES-GATE-07 | implement item-by-item progress and blocker views | PH-10 profile |
| `RM-NCVES-PH-10-WI-004` | PH-10 | NCVES-GATE-07 | implement roadmap timeline and dependency view | PH-10 profile |
| `RM-NCVES-PH-10-WI-005` | PH-10 | NCVES-GATE-07 | implement evidence, findings, and decision views | PH-10 profile |
| `RM-NCVES-PH-10-WI-006` | PH-10 | NCVES-GATE-07 | implement human-readable and machine-readable export | PH-10 profile |
| `RM-NCVES-PH-11-WI-001` | PH-11 | NCVES-GATE-10 | threat model and data classification | PH-11 profile |
| `RM-NCVES-PH-11-WI-002` | PH-11 | NCVES-GATE-10 | least-privilege access model | PH-11 profile |
| `RM-NCVES-PH-11-WI-003` | PH-11 | NCVES-GATE-10 | separate research execution, review, audit, and owner decision capabilities | PH-11 profile |
| `RM-NCVES-PH-11-WI-004` | PH-11 | NCVES-GATE-10 | protect evidence integrity and status history | PH-11 profile |
| `RM-NCVES-PH-11-WI-005` | PH-11 | NCVES-GATE-10 | define secret handling, data retention, export, and deletion controls | PH-11 profile |
| `RM-NCVES-PH-11-WI-006` | PH-11 | NCVES-GATE-10 | test unauthorized changes, role escalation, and evidence substitution | PH-11 profile |
| `RM-NCVES-PH-12-WI-001` | PH-12 | NCVES-GATE-07 | select one small, low-risk, representative research subject | PH-12 profile |
| `RM-NCVES-PH-12-WI-002` | PH-12 | NCVES-GATE-07 | define its scope and exact source baseline | PH-12 profile |
| `RM-NCVES-PH-12-WI-003` | PH-12 | NCVES-GATE-07 | itemize every in-scope source unit and assign IDs | PH-12 profile |
| `RM-NCVES-PH-12-WI-004` | PH-12 | NCVES-GATE-07 | create the roadmap and acceptance criteria | PH-12 profile |
| `RM-NCVES-PH-12-WI-005` | PH-12 | NCVES-GATE-07 | execute the research workflow and preserve evidence | PH-12 profile |
| `RM-NCVES-PH-12-WI-006` | PH-12 | NCVES-GATE-07 | perform an independent review of selected critical conclusions | PH-12 profile |
| `RM-NCVES-PH-12-WI-007` | PH-12 | NCVES-GATE-07 | reconcile dashboard status with the raw registries | PH-12 profile |
| `RM-NCVES-PH-12-WI-008` | PH-12 | NCVES-GATE-07 | document failures and revise the architecture before scaling | PH-12 profile |
| `RM-NCVES-PH-13-WI-001` | PH-13 | NCVES-GATE-09 | select at least three materially different subject families | PH-13 profile |
| `RM-NCVES-PH-13-WI-002` | PH-13 | NCVES-GATE-09 | implement separate method packs for those families | PH-13 profile |
| `RM-NCVES-PH-13-WI-003` | PH-13 | NCVES-GATE-09 | verify that the same core lifecycle supports all selected families | PH-13 profile |
| `RM-NCVES-PH-13-WI-004` | PH-13 | NCVES-GATE-09 | map useful Rev0.1–Rev0.3 artifacts into the new model as historical inputs | PH-13 profile |
| `RM-NCVES-PH-13-WI-005` | PH-13 | NCVES-GATE-09 | migrate selected historical IDs through explicit crosswalks, without renumbering source history | PH-13 profile |
| `RM-NCVES-PH-13-WI-006` | PH-13 | NCVES-GATE-09 | record rejected, obsolete, NCGS-specific, or non-transferable legacy elements | PH-13 profile |
| `RM-NCVES-PH-14-WI-001` | PH-14 | NCVES-GATE-10 | performance and resource profiling | PH-14 profile |
| `RM-NCVES-PH-14-WI-002` | PH-14 | NCVES-GATE-10 | storage durability, backup, restore, and migration testing | PH-14 profile |
| `RM-NCVES-PH-14-WI-003` | PH-14 | NCVES-GATE-10 | concurrency and multi-session isolation testing | PH-14 profile |
| `RM-NCVES-PH-14-WI-004` | PH-14 | NCVES-GATE-10 | extension ecosystem and compatibility policy | PH-14 profile |
| `RM-NCVES-PH-14-WI-005` | PH-14 | NCVES-GATE-10 | operational monitoring and failure recovery | PH-14 profile |
| `RM-NCVES-PH-14-WI-006` | PH-14 | NCVES-GATE-10 | independent system-level assessment | PH-14 profile |
| `RM-NCVES-PH-14-WI-007` | PH-14 | NCVES-GATE-10 | owner decision on production readiness and next scope | PH-14 profile |
| `RM-NCVES-PH-14-WI-008` | PH-14 | NCVES-GATE-10 | define continuous operations: monitoring, incident handling, patching, rollback, compatibility windows, deprecation, and periodic reassessment | PH-14 profile |

### 26.4 Phase execution profiles

| Phase | Accountable role | Deliverable class | Test / Oracle class | Evidence / read-back |
|---|---|---|---|---|
| PH-00 — Charter | Owner/Product Lead; Security Lead | Charter, scope, role matrix, threat model, classification, stop rules | Scope scenarios and data-classification misuse cases; Owner is scope authority | Charter, risk/decision records, review evidence |
| PH-01 — Source/provenance | Source & Provenance Lead; Security Lead | Source/revision schema, connector contract, raw capture, access/retention rules | Raw-byte/digest comparison; hostile-input fixtures | Source manifest, retrieval log, parser provenance, read-back |
| PH-02 — Domain model | Chief Architect / Domain Model Lead | Domain-neutral schema, taxonomy, relationship model | Schema invariants, property and round-trip tests; independent schema oracle | Versioned schema, fixture corpus, validation report |
| PH-03 — Identity/traceability | Identity & Traceability Lead | Namespace, immutable IDs, overlay, split/merge/supersession and capability/function registry | Collision, uniqueness, referential integrity, function identity and round-trip tests | ID/function registry, crosswalk, graph/orphan report |
| PH-04 — Roadmap decomposition | Roadmap & Planning Lead | Phase/WI/gate model, DAG, WI cards, work-package activation and prioritization | Independent graph cycle, capacity and completeness checks | Roadmap model, dependency graph, gate crosswalk, activated work-package records |
| PH-05 — State/progress | Lifecycle & Reporting Lead | State dimensions, guards, roles, append-only events and denominators | Positive/negative transition tests; projection-ledger reconciliation | State machine, transition matrix, event samples |
| PH-06 — Evidence | Evidence & Provenance Lead | Raw/derived identity, evidence schema, custody, freshness and export | Tamper, substitution, stale-source, parser-drift, missing-provenance tests | Evidence manifest, custody log, reproducibility package |
| PH-07 — Extensions | Extension & Runtime Security Lead | Extension trust, capability manifest, isolation, compatibility and revocation | Malicious extension, capability-denial, resource-limit, revocation tests | Manifest, dependency inventory, conformance report |
| PH-08 — Oracle/evaluation | Test & Oracle Lead; Qualified Domain Reviewer | Claim taxonomy, Oracle Registry, capability/function coverage, independence and adjudication | Common-mode challenge, uncovered-critical-function, missing-oracle fail-closed and conflict tests | Oracle registry, independence matrix, function-to-Oracle coverage, expected-result provenance |
| PH-09 — Execution | Implementation Lead; Runtime Security Lead; Persistence Lead | Versioned function registry/dispatch, execution APIs, event persistence, idempotency, budgets, retry/cancel/resume and recovery | Contract rejection, capability-denial, budget exhaustion, backpressure, fault injection, replay and idempotency tests | Function registry, invocation ledger, run manifest, event ledger, recovery and reconciliation |
| PH-10 — UI/reporting | UX / Reporting Lead | Read-only projections, subject/item/gate views, safe exports | Projection equality to registries; export round-trip and usability review | UI spec, projection fixtures, export package, review notes |
| PH-11 — Security | Security & Privacy Lead; Independent Security Reviewer | Threat model, permissions, privacy lifecycle, audit and incident controls | Privilege escalation, exfiltration, tampering, retention/deletion tests | Threat/control matrix, security evidence, residual-risk review |
| PH-12 — Vertical slice | Vertical Slice Lead; Independent Reviewer | Pinned subject, source accounting, traceability, evidence and status | Independent end-to-end replay and raw-ledger reconciliation | Reproducible slice bundle, issue log, reviewer report |
| PH-13 — Domain pilots/migration | Domain Pilot Lead; Migration/Records Lead | Three subject-family pilots, method-pack and historical crosswalks | Cross-domain conformance, immutable source comparison, negative mutation tests | Pilot manifests, conformance reports, migration crosswalk |
| PH-14 — Production hardening | Reliability / Operations Lead; Independent System Reviewer | Operational targets, continuous operations, incident/patch/rollback/deprecation, restore/recovery and readiness package | Owner-targeted load tests, incident/rollback drills, crash/restore and security regression | Runbook, operations policy, measured report, restore evidence, independent assessment |

These are functional roles, not claims that separate humans or AI agents have been appointed. The Owner assigns actual people. Engineer cannot self-assign Independent Reviewer or Owner authority.

## 27. Gate Acceptance Specifications

A gate does not pass because a document exists, CI is green, or an AI agrees.

| Gate | Measurable PASS criteria | Independent check | Owner decision and reopen trigger |
|---|---|---|---|
| NCVES-GATE-00 | Scope, exclusions, roles, outcomes, classification, threat model and stop rules explicit; no unresolved authority contradiction | Scope/risk review | Owner approves charter; reopen on scope/authority change |
| NCVES-GATE-01 | 100% in-scope sources dispositioned; raw identity/revision captured or limitation declared; no unapproved intake; safe-intake tests pass | Independent source/digest read-back | Owner authorizes connector; reopen on connector/parser/source policy change |
| NCVES-GATE-02 | Representative subject families fit one domain-neutral model; schema invariants pass | Independent schema/fixture validation | Owner accepts model; reopen on unsupported family |
| NCVES-GATE-03 | 100% source, roadmap, capability and executable-function IDs unique; zero orphan mandatory references; split/merge/supersession traceable; round-trip pass | Independent registry reconstruction | Owner accepts ID policy; reopen on namespace/schema migration |
| NCVES-GATE-04 | 15/15 phases and 94/94 WIs mapped; 100% active WIs have complete cards; every activated work package has bounded scope/capacity/stop conditions; DAG acyclic; positive/negative transitions pass; projections reconcile | Independent graph and transition oracle | Owner approves roadmap/state baseline; reopen on WI/gate/state/dependency change |
| NCVES-GATE-05 | 100% mandatory claims have evidence or explicit BLOCKED/UNKNOWN; raw/derived identity distinct; exact read-back; tamper/stale tests pass | Independent digest/provenance replay | Owner accepts evidence policy; reopen on provenance change |
| NCVES-GATE-06 | Every enabled extension has provenance/capabilities/compatibility/conformance; malicious extension cannot escape grants | Independent adversarial extension review | Owner approves extension trust; revoke/reopen on package/dependency change |
| NCVES-GATE-07 | 100% in-scope sources accounted/dispositioned; every invoked function resolves to a pinned registry revision and valid contract; denied capabilities and exhausted budgets fail closed; WI cards complete; no unauthorized transitions; exact source/evidence read-back; recovery tests pass; critical unresolved claims stay blocked | Independent end-to-end replay and ledger reconciliation | Owner decides slice acceptance; reopen on source/schema/runtime/policy/evidence drift |
| NCVES-GATE-08 | 100% critical claim classes and critical function classes have evaluation strategies; every critical evaluated claim/function has a justified Oracle or qualified human route; uncovered critical functions and missing/common-mode Oracle tests fail closed | Independent challenge of expected-result authority/dependencies | Owner approves evaluation boundary; reopen on Oracle/fixture/model/parser/evaluator change |
| NCVES-GATE-09 | At least three materially different families complete same core lifecycle; 100% source accounting; no core fork; every migration item crosswalked | Independent cross-family and legacy accounting | Owner approves expansion; reopen on new family/migration change |
| NCVES-GATE-10 | Threat/control matrix complete; no unresolved critical security finding; restore/recovery verified; continuous operations, incident, rollback and deprecation controls exercised; approved operational targets measured; publication controls pass; residual risks explicit | Independent security/system assessment | Owner alone decides production readiness; reopen on material threat/deployment/dependency/data/architecture change |

Global invariants: 100% source accounting or explicit disposition; 100% unique canonical IDs; zero orphan mandatory references; every mandatory claim class has an evaluation strategy; no critical claim independently verified without independence assessment; every state transition authorized and event-recorded; all required evidence exact-read-back verified; UNKNOWN/BLOCKED/DISPUTED visible; no mutation without authorized versioned event; no scale claim from unit tests/synthetic fixtures alone; no universal-roadmap activity changes Level 4 protected records.

Exceptions require stable ID, scope, rationale, risk, compensating control, expiry/review, authority and denominator impact. No exception waives protected contracts or Level 4 obligations. Reopen a gate after material source/schema/policy/Oracle/dependency/criterion changes; preserve old result as history and run a new evaluation.

## 28. Append-only change control

Every material change records change ID, proposer/time/status, exact predecessor/successor revision and blob IDs, before/after delta, rationale, affected phases/WIs/gates/contracts/tests/Oracles/evidence, impact/risk, evidence invalidation/retest decision, reviewer and Owner authority, and disposition PROPOSED / OWNER_APPROVED / REJECTED / SUPERSEDED. Draft commit is not Owner approval. No revision retroactively changes earlier accepted results. Breaking changes require crosswalk and retest plan.

## 29. Technology decision gate

Modular monolith remains a starting hypothesis, not a frozen architecture. Choose technology only after requirements are stable for data/identity, evidence/provenance, security/privacy, execution/Oracle isolation, extension sandbox, persistence/recovery, deployment/offline/online/portability, workload/resource limits, maintenance/licensing/budget/operator capability. Compare at least two viable options where alternatives exist. Record constraints, trade-offs, reversibility and why the simplest viable option suffices. Owner approves workload-derived targets; no arbitrary SLO is invented.

## 30. One-active-subject assumption and scale gate

One active subject per standard session remains the conservative initial constraint, but is a product assumption to validate. Before parallel/batch execution, prove session/source isolation, no cross-session data/credential/evidence leakage, correct separation of reusable methods and subject conclusions, independent per-session status/denominator reconciliation, concurrency recovery, and demonstrated user/workload need. Until proof and Owner approval, retain one active subject. Multi-subject comparison is separately scoped.

## 31. Public reference verification register

All external URLs inherited from Rev1.0.0 are PENDING; link-by-link verification was NOT EXECUTED during this documentation update. Do not claim current availability, correct attribution, applicability or endorsement until source title/publisher/date/revision, exact supporting passage, retrieval timestamp and applicability are recorded.

| Reference | Intended use | Status |
|---|---|---|
| OpenAI Evaluation best practices — https://developers.openai.com/api/docs/guides/evaluation-best-practices | Evaluation design | PENDING — URL/content/date/claim mapping not rechecked |
| OpenAI third-party evaluations foundations — https://openai.com/index/trustworthy-third-party-evaluations-foundations/ | Harness validity | PENDING — URL/content/date/claim mapping not rechecked |
| OpenAI third-party assessment principles — https://openai.com/index/priorities-principles-third-party-assessments/ | Independent challenge | PENDING — URL/content/date/claim mapping not rechecked |
| NIST AI RMF — https://www.nist.gov/itl/ai-risk-management-framework | Risk lifecycle reference | PENDING — current version/applicability not rechecked |
| ISO/IEC 42001:2023 — https://www.iso.org/standard/42001 | Management-system reference only | PENDING — metadata/licensing/quotation limits not rechecked |

## 32. NCVES-AUDIT-027 finding disposition

| Finding | Disposition | Sections | Status |
|---|---|---|---|
| NCVES-URM-F-001 | Phase/WI/gate traceability, DAG, orphan controls | §§26–27 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-002 | UNKNOWN corrected; dimension-specific state machine, guards and tests | §§5.1, 20 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-003 | Security moved to PH-00/PH-01 entry prerequisites | §§19, 26.2 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-004 | Raw/derived identity, provenance, freshness and invalidation | §21 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-005 | Oracle Registry, independence, adjudication, fail-closed | §22 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-006 | Measurable gates, denominators, reviewer, Owner authority, reopen | §27 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-007 | Persistence, idempotency, retry, crash/restore and fault injection | §23 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-008 | Non-interference for NCGS, ICM-001, frozen register and Level 4 | §§10, 18 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-009 | Public data classification, default-deny, scan/review, retention/incident | §25 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-010 | Extension provenance, capabilities, isolation, resource limits, revocation | §24 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-011 | Append-only change control and evidence retest/invalidation | §28 | FIXED_PENDING_AUDIT |
| NCVES-URM-F-012 | Bounded technology decision gate | §29 | FIXED_PENDING_AUDIT |

## 33. Engineering validation and limitations

Required documentation checks: exact Rev1.1.0 source blob SHA `abf5223160118054aba9a4d3dda9b24d4b7b2beb`; 15 phases/94 WIs/11 gates; unique stable phase/WI/function IDs; every WI mapped to a gate and phase profile; acyclic dependency graph; complete WI cards and profiles; capability-to-function and claim-to-Oracle traceability; transition positive/negative tests; Oracle independence/fail-closed cases; security before intake; persistence fault injection; Level 4 non-interference; public data default-deny; external references marked pending; full successor read-back and exact blob SHA.

This is documentation-only. No engine implementation, build, runtime test, security penetration test, external URL verification, independent audit of Rev1.1.0/Rev1.2.0, or Owner acceptance is claimed. These remain NOT EXECUTED/PENDING.

**Final draft status:** DRAFT / OWNER REVIEW REQUIRED. Normative effect NONE. Owner acceptance NOT RECORDED. Independent review PENDING.


---

# REVISION 1.2.0 CONTROLLED EXECUTION ADDENDUM

This addendum extends Rev1.1.0 without changing its 15 phase IDs, 11 Gate IDs, or any of its 88 existing WI IDs. It adds six justified WIs. Where inherited text conflicts with this addendum, this addendum controls for Rev1.2.0. No product or normative authority is created before Owner approval.

## 34. Capability and executable-function architecture

### 34.1 Separate concepts; never use one count as a substitute for another

NCVES MUST maintain separate registries and identities for:

- **Research requirement:** what the selected subject or approved product specification requires.
- **User capability:** an observable outcome NCVES offers to a user or authorized operator.
- **Executable function:** a versioned callable unit that performs one bounded responsibility inside the NCVES runtime.
- **Roadmap work item (WI):** a finite unit of planned engineering/research work that creates or changes an artifact.
- **Scenario/test case:** a reproducible input and procedure used to evaluate a claim, capability, function, or system behavior.
- **Oracle:** the justified expected-result/evaluation authority used to assess an observation.
- **Research source item:** a unit extracted from the subject under study.

These counts are not interchangeable. In particular, 94 WIs are not 94 executable functions, and the historical 250-case NCVES Level 4 register is not a target function count or a universal test-suite size.

### 34.2 No predetermined function count

Rev1.2.0 DOES NOT prescribe 250, 120, 94, or any other fixed number of executable functions. The final function count is UNKNOWN until the approved use cases, domain model, security boundaries, runtime design, and vertical-slice evidence establish the required responsibilities.

Function inventory is derived in this order:

1. identify approved user outcomes and product requirements;
2. decompose each outcome into capabilities with observable acceptance conditions;
3. derive candidate functions from capability responsibilities and trust boundaries;
4. assign each function one bounded responsibility, explicit inputs/outputs, and side-effect classification;
5. identify shared operations and remove duplicate or overlapping responsibilities;
6. define dependencies, permissions, idempotency, failure behavior, budgets, and recovery;
7. map each function to tests/scenarios and an Oracle or qualified human adjudication route;
8. challenge the decomposition independently for missing, duplicated, oversized, or artificially fragmented functions;
9. baseline the registry only after the selected vertical slice demonstrates that the decomposition is usable.

The function count is a measured output of this process, not a design target. New functions require traceable need; deleting or merging published IDs requires an append-only supersession/split/merge record. Function IDs are never silently reused.

### 34.3 Mandatory executable-function record

Every function record MUST include, as applicable:

- immutable function ID, name, revision, lifecycle state, and owning capability;
- originating requirement IDs and linked WI IDs;
- single responsibility, scope, and explicit non-responsibilities;
- input/output schema versions and preconditions/postconditions;
- side-effect class and data classification;
- caller identity, required capability grants, and denied-by-default permissions;
- dependency IDs and compatible function/API versions;
- idempotency-key scope and duplicate-call behavior;
- timeout, retry classification, cancellation and compensation behavior;
- resource budget (time, memory, concurrency, tokens/network/storage where relevant);
- error taxonomy, fail-closed conditions, and recovery route;
- audit/invocation event fields and observability requirements;
- required tests, scenario IDs, Oracle bindings, and independence assessment;
- evidence manifest, exact source/build/runtime identity, and read-back requirement;
- security review, compatibility range, deprecation/supersession links.

A function without a stable contract, permission boundary, failure behavior, and verification route MUST NOT be enabled for production research execution.

### 34.4 Function classes and architecture boundaries

The registry may contain functions in classes such as session/control, source connectors, parsing/extraction, normalization, itemization, identity/traceability, roadmap planning, research methods, scenario orchestration, Oracle evaluation, evidence/provenance, state transitions, reporting/export, extension lifecycle, and audit/decision boundary.

These are classification examples, not mandatory separate services or a requirement to create one function per bullet. A logical responsibility may be implemented as a library call, service operation, worker, adapter, or external connector according to the approved architecture. The roadmap does not prescribe a microservice per function.

The control plane MUST remain distinct from research execution and evaluation authority. A function may request a status transition but cannot grant itself authority to perform it. The execution runtime MUST validate the pinned function revision, caller, contract, capability grants, budget, and session scope before dispatch.

### 34.5 Function-level acceptance invariants

Before Gate 07 can pass:

- 100% of enabled functions resolve to one immutable registry identity and compatible contract revision;
- 100% of enabled functions trace to at least one approved requirement/capability and one WI that introduced or maintains them;
- zero orphan or duplicate canonical function IDs;
- every side-effecting function has an explicit permission, idempotency, retry, and compensation/recovery policy;
- every critical function has a scenario/test strategy and a justified independent Oracle or qualified human route;
- missing permission, stale registry, incompatible contract, missing mandatory Oracle, or exceeded hard budget fails closed;
- invocation records bind function revision, input identity, caller, session, environment, result, and evidence references;
- function coverage is measured against requirements and risk, not by raw function count.

### 34.6 Legacy 250-case separation

The 250-case Level 4 register remains a separately governed active workstream. Its cases are test/evaluation records, not executable-function definitions. No one-to-one mapping between a test case and a function is presumed: one case may exercise several functions, several cases may exercise one function, and some cases may be governance or persistence scenarios rather than function tests. Any crosswalk is separate, append-only, and requires explicit Owner approval under the existing Level 4 authority. No universal roadmap metric, function registry, pilot, or gate may satisfy, waive, reset, filter, renumber, or close a Level 4 obligation.

## 35. Work-package activation and execution control

### 35.1 Activation contract

A WI remains PLANNED until its activation record is complete. Activation requires:

- exact roadmap revision and WI ID;
- objective, scope, explicit exclusions, and expected user/system outcome;
- pinned inputs, source revisions, repository baseline, and data classification;
- prerequisite WIs/Gates and verified dependency states;
- accountable role and separate approval authority where required;
- deliverable paths and immutable artifact identity strategy;
- test/scenario/Oracle plan and required independence level;
- evidence/read-back plan;
- resource/capacity budget, deadline or stopping rule where applicable;
- rollback/recovery path and escalation condition.

A missing mandatory field blocks activation; it does not become an undocumented assumption.

### 35.2 Scheduling and safe parallelism

The scheduler MUST distinguish hard prerequisites, ordering constraints, integration dependencies, verification dependencies, and optional relationships. It may run work in parallel only when inputs are immutable/pinned, write sets do not conflict, resource budgets are respected, and no authority boundary is crossed. A topological sort alone is insufficient to prove safe parallel execution.

The scheduler MUST expose the critical path, blocked dependency chain, resource saturation, work in progress, retry state, and next eligible finite work package. It MUST NOT launch work solely to maximize concurrency or to create activity.

### 35.3 Bounded execution and stop conditions

Every execution run has a stable run ID, pinned roadmap/WI/function revisions, input manifest, caller/authority, resource budget, deadline or bounded attempt policy, checkpoint, and terminal disposition. Stop conditions include: missing authority, source drift, untrusted or misclassified input, missing mandatory Oracle, budget exhaustion, repeated non-progress, integrity failure, conflicting result, and unrecoverable persistence error.

A stopped run is recorded as BLOCKED, FAILED, CANCELLED, or INCONCLUSIVE with evidence and recovery instructions. It cannot be silently retried as a new logical task or reported as PASS.

### 35.4 Scheduling acceptance tests

The scheduler must demonstrate: no execution before activation; no execution with unresolved hard dependencies; safe parallel runs do not share mutable state; conflicting writes are serialized or rejected; resource caps are enforced; retries preserve run identity and idempotency; cancellation prevents unauthorized post-cancel effects; stale checkpoints are rejected; and the reported critical path is reproducible from the dependency graph.

## 36. Continuous operations and lifecycle governance

Production readiness is not the end of engineering responsibility. PH-14 must establish a bounded operating lifecycle covering:

- health and integrity monitoring for source connectors, registries, execution runtime, evidence storage, and projections;
- incident severity, containment, preservation of evidence, notification, recovery, and post-incident review;
- security and dependency patch intake, impact assessment, regression and rollback;
- schema/API/function/extension compatibility windows and migration;
- deprecation notices, replacement paths, retained historical identity, and removal authorization;
- backup verification, restore drills, retention enforcement, and deletion limitations;
- periodic review of Oracle validity, source freshness, threat model, operational targets, and unresolved risks.

No automatic update may silently change a pinned function, parser, Oracle, model, prompt, schema, or evidence interpretation. Updates create new version identities and trigger impact analysis plus targeted retesting. Production operation may be suspended when integrity, authorization, security, or evidence trust is not established.

## 37. Revision 1.2.0 change register

| Change ID | Change | Affected WI / Gate | Rationale | Status |
|---|---|---|---|---|
| \`NCVES-RM-CR-120-001\` | Add versioned capability/function registry and explicit function-count derivation policy | PH-03-WI-007 / GATE-03 | Prevent confusion between work items, tests, capabilities, and executable functions; avoid arbitrary fixed function count | PROPOSED |
| \`NCVES-RM-CR-120-002\` | Add bounded work-package activation, critical-path and capacity-aware scheduling | PH-04-WI-006 / GATE-04 | Convert DAG structure into safe, finite, executable scheduling | PROPOSED |
| \`NCVES-RM-CR-120-003\` | Add claim/capability/function-to-scenario/Oracle coverage mapping | PH-08-WI-007 / GATE-08 | Make verification coverage measurable at function and claim level | PROPOSED |
| \`NCVES-RM-CR-120-004\` | Add runtime function registration/dispatch and invocation audit | PH-09-WI-008 / GATE-07 | Enforce contract, revision, permission and traceability checks at execution time | PROPOSED |
| \`NCVES-RM-CR-120-005\` | Add runtime budgets, backpressure and safe cancellation | PH-09-WI-009 / GATE-07 | Bound execution cost and prevent runaway or unsafe orchestration | PROPOSED |
| \`NCVES-RM-CR-120-006\` | Add continuous operations, incident, patch, rollback and deprecation lifecycle | PH-14-WI-008 / GATE-10 | Close the gap between production-readiness assessment and safe ongoing operation | PROPOSED |

All six changes remain PROPOSED until Owner approval. They do not amend accepted contracts, activate product implementation, or modify the Level 4 register.

## 38. Revision history

| Revision | Date | Change | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-24 | First universal roadmap, independent of NCGS | Historical draft; immutable predecessor |
| 1.1.0 | 2026-12-24 | Integrated NCVES-AUDIT-027 findings and added executable traceability, security, Oracle, provenance, recovery, acceptance, and governance controls | DRAFT / OWNER REVIEW REQUIRED; independent audit pending |
| 1.2.0 | 2026-12-24 | Added capability/function registry, derived function-count policy, work-package activation/scheduling, function-level Oracle coverage, bounded runtime budgets, and continuous operations | DRAFT / OWNER REVIEW REQUIRED; independent audit pending |

**Rev1.2.0 final status:** DRAFT / OWNER REVIEW REQUIRED. Normative effect NONE. Owner acceptance NOT RECORDED. Independent review PENDING.
