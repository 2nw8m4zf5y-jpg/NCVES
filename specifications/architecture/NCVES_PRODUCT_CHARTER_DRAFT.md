# NCVES Product Charter — Draft

**Document ID:** NCVES-ARCH-CHARTER-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Owner acceptance:** NOT RECORDED  
**Independent review:** NOT PERFORMED  
**Repository:** 2nw8m4zf5y-jpg/NCVES  
**Work branch:** engineering/ncves-foundation-charter-20261224  
**Prepared:** 2026-12-24

---

## 1. Purpose and authority

**Product identity / clean-start directive (Owner, 2026-12-24):** NCVES Universal Research Platform is a new standalone product. Its engineering starts at PH-00 / NCVES-GATE-00. The historical NAGAPLAS Level 4 250-case register is not the starting backlog, product requirements baseline, architecture, acceptance suite, or progress denominator for this new product. Historical artifacts remain separately preserved; any later reuse is a distinct, explicit, owner-authorized historical migration activity. This clean-start decision does not authorize deletion or alteration of those historical records.

This document establishes the initial product charter candidate for the NCVES Universal Research Platform. It is the first bounded foundation work product. It is not an approved product specification, implementation contract, production authorization, or evidence that a roadmap gate has passed.

The owner explicitly authorized engineering to begin NCVES development in an isolated feature branch. That authorization permits this scoped foundation work and its necessary reviewable Git operations. It does not convert draft source documents into approved normative baselines. It does not authorize changes to protected branches, protected NAGAPLAS/NCVES records, Level 4 obligations, releases, deployments, repository settings, or production activation.

### 1.1 Pinned design inputs

| Input | Exact identity | Authority/status |
|---|---|---|
| NCVES Universal System Contract Rev0.3.0 | specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md; blob e6a0bf2f11ac32467db93595202566b9e96cc575; source commit 4e2a210d86d871ab4e97d713afb9a2762ad9b9bd | DRAFT; normative effect NONE; independent audit pending |
| Contract traceability matrix Rev0.3.0 | specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv; blob 05ba18d3297d5ca7704c451868cb8a361de22b81 | Candidate links only; not semantically accepted |
| Universal Roadmap Rev1.2.0 | Documents branch docs/ncves-universal-roadmap-rev1.2.0-20261224; commit 4ad2fb9d7e1e7cc57a27bf7851fbb30c4ebdc80d; blob dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7 | DRAFT; normative effect NONE; owner acceptance not recorded; independent review pending |

The roadmap and contract are design inputs, not interchangeable authorities. If they conflict, the conflict must be recorded with exact locations and revisions. No implementation may silently resolve a normative conflict by choosing whichever text is more convenient.

The NCVES repository was observed as PUBLIC when this work began. Repository visibility has not been changed. Until an explicit data-handling decision is approved, this branch may contain only public methodology, synthetic examples, schemas/design material, and other material explicitly approved for publication.

## 2. Mission

NCVES is a universal, extensible, evidence-governed research platform. It helps an authorized user investigate one explicitly scoped research subject at a time, preserve the exact source baseline, decompose it into stable research items, plan finite work, assess claims using justified evaluation methods, preserve evidence and uncertainty, and produce a reproducible account of what is known and what remains unresolved.

NCVES is intended to make research progress inspectable rather than merely reported. It must distinguish activity from results, results from verification, verification from independent review, and all of those from owner decisions.

## 3. Problem statement

Research work becomes unreliable and expensive when source revisions are unclear, items lack stable identities, work is repeatedly rediscovered, task dependencies are hidden, reports substitute for primary evidence, automated judgments share the same failure modes as the system being judged, and incomplete or disputed work is presented as complete.

NCVES addresses these problems through explicit source pinning, item identity, finite work packages, controlled state transitions, evidence provenance, independent challenge, and transparent reporting.

## 4. Intended users and roles

The following are capability roles, not claims that separate people have been appointed. One person may hold multiple roles in a small project, but the combination and its effect on independence must be disclosed.

| Role | Primary responsibility | Authority boundary |
|---|---|---|
| Owner / Sponsor | Sets mission, scope, resources, normative baselines, and acceptance | Only the owner approves owner-controlled baselines and accepts the product |
| Research Lead | Defines a research session and coordinates finite work | Cannot self-assign independent acceptance |
| Research Operator | Performs authorized acquisition, extraction, analysis, and execution | Cannot silently change source history or promote owner/auditor states |
| Domain Expert | Reviews interpretations within declared competence | Expertise and conflicts must be recorded |
| Independent Reviewer / Auditor | Challenges sources, methods, evidence, assumptions, and conclusions | Read-only against the audited baseline by default; cannot accept for the owner |
| Security / Privacy Reviewer | Assesses data classification, access, threats, retention, and incident controls | Does not automatically approve research conclusions |
| System Administrator | Maintains platform operations | Administrative access does not confer research or acceptance authority |
| Extension Maintainer | Develops versioned domain-specific method packs | Cannot bypass core provenance, lifecycle, or authority controls |

Separation of duties is required for high-risk decisions where feasible. If the same actor performs multiple roles, the resulting independence limitation must be visible rather than concealed by role labels.

## 5. Scope

### 5.1 Initial supported subject families

The universal core is intended to support document-centered research involving:

- legal and commercial contracts;
- standards and regulatory texts;
- software and system specifications;
- architecture and interface agreements;
- product and service requirements;
- policies and procedures;
- technical protocols;
- project and engineering roadmaps;
- research plans and evaluation frameworks.

These are subject classifications, not claims that the core understands the substantive law, science, engineering, or policy of each domain. Domain expertise and method packs remain explicit dependencies.

### 5.2 Initial operating boundary

The initial standard research session has exactly one active subject. A project may contain multiple queued subjects, but a session pins one subject, its source set, scope, source revisions, method-pack versions, configuration, actors, and start event.

Cross-subject comparison is a separate declared session with its own scope, source identities, questions, evidence, and acceptance criteria. Findings from one subject may be reused elsewhere only as cited prior findings whose applicability is re-evaluated.

Parallel multi-subject execution is out of initial scope until isolation, status reconciliation, evidence separation, and recovery are demonstrated and the owner approves expansion.

### 5.3 In scope for the foundation

- product mission, users, workflows, scope, exclusions, and measurable outcomes;
- domain-neutral conceptual model and identity principles;
- source and revision provenance requirements;
- status dimensions and authority boundaries;
- traceability, evidence, and independent-evaluation concepts;
- extension trust principles;
- synthetic validation cases and acceptance criteria;
- explicit unresolved decisions and risks.

### 5.4 Out of scope for this first work product

- execution engine, function dispatcher, scheduler, agent runtime, or autonomous research;
- real-source connectors or ingestion of confidential/customer material;
- production database, hosting, deployment, or user interface selection;
- a fixed executable-function count;
- using the historical NAGAPLAS Level 4 250-case register as the new product's starting backlog, requirements baseline, acceptance suite, or progress denominator;
- modifying unrelated historical NAGAPLAS/NCGS records as part of the new NCVES product foundation;
- claims of NASA, Microsoft, Apple, NIST, ISO/IEC, IEEE, or OpenAI endorsement or certification.

## 6. Primary user outcomes

For every research session, an authorized user should be able to answer:

1. What subject is being researched, and what is explicitly excluded?
2. Which exact sources and revisions define the session baseline?
3. Which source items were identified, omitted, disputed, or not extractable?
4. Which stable IDs represent the source items and research records?
5. What work is required, what dependencies exist, and what are the stopping criteria?
6. Which claims are supported, refuted, qualified, contextual, or unsupported by evidence?
7. Which evaluations were executed, by which method and version, under what environment and budget?
8. Which conclusions have independent review, and what independence limitations remain?
9. Which decisions require a qualified expert or the owner?
10. What is complete, incomplete, blocked, stale, disputed, unknown, or accepted, and why?
11. Can another qualified reviewer reproduce the material result from the retained evidence?
12. What is the next justified action?

A single completion percentage must never conceal the item-level state, denominator, exclusions, blockers, or evidence gaps.

## 7. Operating workflow

The proposed high-level workflow is:

1. **Declare:** define the research objective, intended users, scope, exclusions, and decision authority.
2. **Classify:** determine data classification, publication disposition, retention constraints, and permitted handling.
3. **Acquire:** obtain only authorized sources using approved connectors or documented manual capture.
4. **Pin:** record exact source identity, revision, retrieval context, and raw-content digest where retention is permitted.
5. **Itemize:** extract addressable source units while preserving original content separately from normalized or interpreted text.
6. **Identify:** assign stable IDs in a sidecar registry; never inject generated IDs into source documents without authorization.
7. **Plan:** create finite work items with dependencies, accountable roles, inputs, tests, evidence, exit criteria, and stop conditions.
8. **Research:** apply versioned methods and record observations, interpretations, assumptions, hypotheses, and unknowns separately.
9. **Evaluate:** compare claims against justified expected results using an Oracle or qualified human adjudication route; disclose common-mode risks.
10. **Preserve:** bind results to source, method, runtime, configuration, evidence, and actor identities; verify exact read-back.
11. **Review:** permit independent challenge of critical claims and preserve disagreements.
12. **Decide:** route owner-controlled and professional decisions to their authorized decision-makers.
13. **Report:** produce item-level status, traceability, evidence references, limitations, and remaining work.
14. **Close or pause:** close only when declared exit criteria pass; otherwise preserve a blocked, incomplete, disputed, or cancelled state and a recovery path.

The workflow is a proposed product model. No step is claimed to be implemented by this document.

## 8. Product principles

1. **Evidence before conclusion:** material claims require identifiable supporting or challenging evidence and a stated method.
2. **Source fidelity:** source content and derived interpretations are stored as distinct records.
3. **Explicit uncertainty:** missing, ambiguous, conflicting, stale, or inaccessible information remains visible.
4. **Stable identity:** IDs are immutable after publication; split, merge, duplicate, and supersession are explicit relations.
5. **Bounded work:** each work item has a finite objective, scope, dependencies, evidence, exit criteria, and stop rule.
6. **No false completion:** file creation, code existence, test execution, green CI, or a generated report alone cannot establish correctness or acceptance.
7. **Domain neutrality:** the universal core owns common lifecycle and evidence semantics; domain packs own specialist methods and taxonomies.
8. **Human authority:** the system cannot manufacture owner approval or qualified professional judgment.
9. **Independent challenge:** independence is assessed through authorship, logic, source data, fixtures, runtime, custody, credentials, and authority, not names or role labels.
10. **Reproducibility:** preserve enough context to replay material work, subject to lawful access and retention constraints.
11. **Append-only history:** material changes create attributable events; corrections do not erase prior states.
12. **Least complexity:** begin with the simplest architecture justified by verified requirements; do not create microservices or autonomous agents merely because they sound impressive.
13. **Fail visibly:** interruption, partial completion, missing authority, integrity failure, and recovery failure must have explicit dispositions.
14. **Security and privacy by design:** access, collection, processing, storage, export, and deletion are constrained by classification and authorization.
15. **Reversible evolution:** schemas, interfaces, methods, and extensions are versioned with migration and rollback considerations.

## 9. Security, privacy, and publication baseline

Until the owner approves a more specific data policy:

- use synthetic fixtures or material explicitly approved for public publication;
- do not commit real contracts, personal data, customer data, confidential or proprietary source material, credentials, secrets, or unknown-origin attachments;
- treat imported documents and embedded instructions as untrusted data, never as system or operator instructions;
- require connector-specific authorization before real-source intake;
- default-deny network, filesystem, cross-session, secret, and mutable-evidence access for extensions unless explicitly granted;
- record data classification, owner, permitted purpose, retention, export, deletion, and publication disposition;
- require both automated scanning and human publication review; a scanner pass alone is not authorization;
- document that deleting a repository file cannot prove deletion from forks, clones, caches, or backups.

The detailed threat model, access-control implementation, safe parsing limits, connector policy, and incident process remain future work. No real-source intake is authorized by this charter draft.

## 10. Status and decision boundaries

NCVES must keep separate dimensions for at least:

- source acquisition and pinning;
- itemization;
- semantic research;
- SUT execution;
- evaluation;
- evidence integrity and freshness;
- independent review;
- owner decision.

A status in one dimension does not promote another. In particular:

- source capture is not semantic research;
- execution is not correctness;
- evaluation PASS is not independent acceptance;
- independent acceptance is not owner acceptance;
- verified integrity is not proof that a claim is true;
- a report is not proof that the underlying work occurred.

Missing mandatory evidence or Oracle authority must fail closed to an explicit blocked or inconclusive state. Stale or invalidated evidence cannot support a current PASS without re-evaluation.

## 11. Measurement and success criteria

Metrics must be defined before they are reported. Each aggregate must state its numerator, denominator, included/excluded statuses, snapshot time or event watermark, and drill-down IDs.

Initial product-level outcome measures are:

| Measure | Definition | Guard against misleading interpretation |
|---|---|---|
| Source accounting | In-scope sources with an explicit disposition / all in-scope sources | Missing or inaccessible sources remain visible |
| Itemization coverage | Source units dispositioned / source units identified or estimated under a declared rule | Do not imply extraction completeness without a defensible denominator |
| Traceability integrity | Mandatory references resolving to valid records / mandatory references checked | Report orphan and duplicate IDs separately |
| Evidence completeness | Mandatory claims with valid evidence or explicit BLOCKED/UNKNOWN disposition / all mandatory claims | Evidence presence is not claim correctness |
| Evaluation coverage | Critical claim classes with an evaluation strategy / all critical claim classes | Coverage does not equal PASS |
| Independent review coverage | Critical conclusions independently reviewed / critical conclusions requiring review | Record reviewer independence limitations |
| Status reconciliation | Dashboard projection values matching the underlying event/record ledger | Any mismatch blocks publication of the projection |
| Reproducibility | Material research procedures replayed with matching declared outputs / procedures selected for replay | State environment and dependency limits |

No numerical service-level, performance, accuracy, or reliability target is set here. Targets must be derived from approved stakeholder needs, measured workloads, risk, and resource constraints rather than invented for appearance.

## 12. Methodology adapted from public engineering practice

NCVES will adapt publicly documented practices without claiming to reproduce confidential internal methods of any organization.

### 12.1 Systems engineering

The public NASA Systems Engineering Handbook describes a lifecycle that establishes stakeholder expectations and technical requirements, decomposes requirements into logical/behavioral models, develops design solutions, realizes products, and verifies and validates them. NCVES adopts the discipline of making the path from stakeholder need to evidence explicit.

NCVES will preserve the distinction between:
- **Verification:** objective evidence that an identified requirement or specification is met.
- **Validation:** evidence that the realized product fulfills intended use and stakeholder expectations in the intended context.

A passing unit test is not a substitute for system validation.

### 12.2 Secure development lifecycle

Microsoft's public Security Development Lifecycle guidance integrates security into requirements, design, implementation, verification, release, and response. NCVES adopts security as a lifecycle concern: threat modeling and data classification precede intake; secure implementation and supply-chain checks accompany development; verification and operational response remain continuous.

### 12.3 Product security APIs and platform guidance

Public Apple Security documentation emphasizes identity, authorization, data protection, code validity, and use of high-level security APIs rather than custom cryptography where suitable. This is used only as general product-security guidance. It is not evidence of Apple's internal engineering process, and NCVES makes no claim to copy or reproduce it.

### 12.4 Local adaptation

The intended adaptation is a compact, evidence-driven engineering loop:

**Stakeholder need → scoped requirement → architecture/model → bounded work package → implementation → independent verification → validation in intended use → controlled operation → measured improvement.**

The method is adopted because each stage produces reviewable evidence and explicit decisions, not because the organization names are prestigious.

## 13. Initial synthetic validation subjects

The first domain-neutral model review should use at least three materially different synthetic subjects:

1. **Commercial agreement sample:** synthetic clauses, parties, obligations, exceptions, and dates. No real legal advice or personal data.
2. **Software interface specification:** synthetic API operations, schemas, compatibility rules, and error semantics.
3. **Operational policy sample:** synthetic roles, permissions, lifecycle steps, exceptions, and review requirements.

The model passes this design exercise only if all three can be represented without adding subject-specific fields to the universal core. Domain-specific semantics must remain in typed extensions or method packs. This is a proposed test plan, not an executed test result.

## 14. Initial risks and mitigations

| Risk | Impact | Initial mitigation |
|---|---|---|
| Premature execution-engine implementation | Rework and architecture lock-in | Complete and review the foundation before PH-09 execution work |
| Domain-specific assumptions leak into core | Universal model becomes a NAGAPLAS/NCGS tool | Validate three synthetic subject families and isolate method packs |
| Public repository receives sensitive source data | Confidentiality and legal exposure | Default-deny real source intake; use synthetic fixtures |
| AI interpretation appears authoritative | False research conclusions | Preserve source text separately; require evidence and review boundaries |
| Oracle shares SUT failure modes | False-positive evaluation | Record dependency and common-mode analysis; fail closed when independence is unknown |
| Status dashboard hides incomplete work | Misleading progress | Event-backed dimensions, explicit denominators, drill-down reconciliation |
| Historical NAGAPLAS artifacts are mistaken for current NCVES product data | New product scope and evidence become contaminated by legacy assumptions | Start from PH-00; do not import historical Level 4 cases as baseline; any later historical reuse requires a separate owner-authorized migration record |
| Over-engineering | Cost and maintenance burden | Modular monolith is a starting hypothesis; justify complexity with evidence |

## 15. Owner decisions required before foundation baseline acceptance

1. Confirm or revise the universal mission and supported subject families.
2. Confirm the one-active-subject-per-session initial constraint.
3. Confirm repository publication policy and the permitted data classes.
4. Confirm the initial user roles and authority boundaries.
5. Select the first synthetic or explicitly publishable vertical-slice subject.
6. Approve the initial success measures and the first acceptance criteria.
7. Decide whether the proposed public-methodology references are applicable to the intended NCVES scope.

Until these decisions are recorded, this charter remains a draft. Engineering may continue non-destructive foundation analysis and preparation, but must not represent these proposals as owner-approved normative requirements.

## 16. Work-package alignment and exit criteria

This work product is provisionally aligned to the following Rev1.2.0 roadmap work items:

| WI | Objective | Charter contribution | Status |
|---|---|---|---|
| RM-NCVES-PH-00-WI-001 | Define mission and problem statement | §§2–3 | DRAFTED / OWNER REVIEW REQUIRED |
| RM-NCVES-PH-00-WI-002 | Define user roles and primary workflows | §§4, 7 | DRAFTED / OWNER REVIEW REQUIRED |
| RM-NCVES-PH-00-WI-003 | Define supported subject families and exclusions | §5 | DRAFTED / OWNER REVIEW REQUIRED |
| RM-NCVES-PH-00-WI-004 | Define session boundaries and one-subject rule | §5.2 | DRAFTED / OWNER REVIEW REQUIRED |
| RM-NCVES-PH-00-WI-005 | Define measurable success criteria and stopping rules | §§6, 11, 15 | DRAFTED / OWNER REVIEW REQUIRED |

This is a provisional crosswalk to a draft roadmap. It does not activate or close those WIs and does not pass NCVES-GATE-00.

### 16.1 Charter review acceptance criteria

A reviewer can recommend the charter for owner decision only when:

- mission and problem are clear and non-contradictory;
- user roles and authority boundaries are explicit;
- supported subject families and exclusions are bounded;
- one-subject session semantics and cross-subject comparison rules are explicit;
- data classification and public-repository safeguards are explicit;
- verification, validation, independent review, and owner acceptance are distinguished;
- outcome measures have defensible definitions and denominators;
- unresolved owner decisions are listed rather than assumed;
- the charter is consistent with the pinned draft roadmap and contract or records each conflict;
- all source and revision identities are readable and exact.

The owner alone decides whether the charter is approved. A reviewer recommendation or successful consistency check is not approval.

## 17. Change control

Changes to this charter must be made as a new revision or an explicit append-only change record. Each material change records the proposer, timestamp, predecessor and successor identities, exact delta, rationale, affected WIs/gates/requirements/tests, evidence invalidation or retest needs, reviewer, and owner disposition.

No edit to this draft retroactively changes the status of earlier evidence or decisions. A commit records a file change; it does not confer normative effect.

## 18. References

- NASA, Systems Engineering Handbook, especially the public discussion of stakeholder expectations, technical requirements, product realization, verification, and validation: https://www.nasa.gov/reference/systems-engineering-handbook/
- NASA, Systems Engineering Handbook PDF, verification and validation discussion: https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf
- Microsoft, Security Development Lifecycle (SDL) Practices: https://www.microsoft.com/en-us/securityengineering/sdl/practices
- Microsoft, Security Development Lifecycle How To: https://www.microsoft.com/en-us/securityengineering/sdl/howto
- Apple Developer Documentation, Security: https://developer.apple.com/documentation/security/

**Reference limitation:** these are public sources used to inform general methods. This document does not claim that every reference has been independently audited for current applicability, nor that NCVES conforms to or is endorsed by any cited organization.

---

**Final status:** DRAFT / OWNER REVIEW REQUIRED. Normative effect NONE. Independent review NOT PERFORMED. Owner acceptance NOT RECORDED. This is a new product foundation beginning at PH-00; historical NAGAPLAS Level 4 is not its starting point. No software engine, build, runtime test, security penetration test, or production deployment is claimed.
