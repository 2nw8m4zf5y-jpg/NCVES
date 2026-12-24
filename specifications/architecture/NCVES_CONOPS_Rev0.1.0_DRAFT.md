# NCVES Concept of Operations (ConOps)

**Document ID:** NCVES-CONOPS-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Product:** NCVES Universal Research Platform  
**Roadmap:** Rev1.2.0 (DRAFT)  
**System contract:** Rev0.3.0 (DRAFT)  
**Prepared:** 2026-12-24

## 1. Purpose

Describe the intended users, operating context, lifecycle, external dependencies, normal and degraded workflows, and retirement conditions of the new NCVES product. This ConOps is a design input for PH-00 and the later domain model. It is not proof of implementation or owner approval.

## 2. Product identity and clean start

NCVES is a new, standalone, universal research platform. Its product lifecycle begins at PH-00 / NCVES-GATE-00. The historical NAGAPLAS Level 4 250-case register is not its initial backlog, requirements baseline, acceptance suite, architecture, or progress denominator. Historical material is not imported automatically. Any later historical reuse requires a separate scope, source pin, applicability review, and owner-authorized migration decision. Historical records are not modified by this clean-start decision.

## 3. Mission and outcomes

NCVES enables an authorized user to research one explicitly scoped subject at a time; pin exact sources and revisions; itemize source content; create stable identities; plan finite work; distinguish claims, interpretations, assumptions, and unknowns; evaluate claims using justified methods and Oracles; preserve evidence; expose blockers and uncertainty; and publish reproducible reports.

A user must be able to answer: what was studied, from which revision, what was found, how each conclusion was evaluated, what evidence supports or challenges it, what remains unknown, who reviewed it, and which decisions remain with the owner or a qualified expert.

## 4. Actors and authority

| Actor | Goal | Allowed authority |
|---|---|---|
| Owner / Sponsor | Set product purpose, approve baselines, authorize use and accept outcomes | Owner-controlled approval and acceptance |
| Research Lead | Define session scope and work plan | Plan and coordinate; cannot self-accept |
| Research Operator / Agent | Acquire authorized sources and perform research work | Execute granted tasks only |
| Domain Expert | Assess specialist interpretations | Review within declared competence |
| Independent Reviewer / Auditor | Challenge methods, claims, evidence and results | Read-only against audited baseline by default |
| Security / Privacy Reviewer | Review data flows, threats, retention and access | Security/privacy recommendation within assigned scope |
| Administrator | Maintain platform configuration | Administrative authority does not imply research or acceptance authority |

Role separation is a logical control. If one actor holds multiple roles, conflicts and independence limitations must be disclosed.

## 5. Standard operating scenario

1. Owner or authorized lead creates a project and declares its purpose.
2. Lead opens a research session for exactly one subject and records scope, exclusions, decision authority and risk tier.
3. System classifies the data and verifies that the proposed source intake is permitted.
4. Authorized source artifacts are registered and pinned to exact revisions.
5. The system itemizes addressable source units and reports extraction coverage and omissions.
6. Stable IDs are assigned in a sidecar registry without modifying source material.
7. Lead creates finite work packages with dependencies, exit criteria, stopping rules and evidence requirements.
8. Operators record observations, interpretations, questions, assumptions, hypotheses and findings as separate objects.
9. Evaluation methods and Oracles assess declared claims; missing or conflicted expected results remain BLOCKED or INCONCLUSIVE.
10. Evidence is preserved with provenance and freshness metadata.
11. Reviewers challenge selected critical claims and disclose independence limits.
12. Authorized humans make owner or professional decisions.
13. System publishes a report and reproducibility package with item-level status and explicit limitations.
14. Session is completed, paused, cancelled or reopened through recorded events.

## 6. Operating modes

- **Design mode:** synthetic/public fixtures only; validates schemas, methods and workflows.
- **Research mode:** authorized source set, exact scope and data policy; source intake only after connector and privacy controls are approved.
- **Review mode:** read-only access to pinned baseline and evidence; findings are appended, not silently substituted.
- **Export mode:** emits a scoped package with manifest, access classification and redaction rules.
- **Maintenance mode:** schema, method, connector and extension lifecycle work; affected evidence is invalidated or revalidated as required.

No mode grants authority implicitly. Connector, filesystem, network, model and extension permissions are explicit.

## 7. Degraded and exceptional operation

| Condition | Required behavior |
|---|---|
| Source unavailable or partial | Record failure and missing coverage; do not infer missing content |
| Source changes after pinning | Preserve old revision; mark affected evidence stale and require impact review |
| Parser/OCR uncertainty | Preserve raw source and transformation metadata; expose uncertainty |
| Missing Oracle | BLOCKED / INCONCLUSIVE; no PASS |
| Conflicting Oracles | DISPUTED; route to authorized adjudication |
| Evidence write/read-back failure | Do not publish completion; preserve partial state and recovery reference |
| Operator interruption | Preserve completed durable work; mark incomplete work explicitly |
| Unauthorized action attempt | Deny, record, and expose the security event |
| Retention/deletion constraint | Apply approved policy and disclose residual copies or reproducibility limits |

## 8. External dependencies

External dependencies include source publishers and custodians, repositories, storage providers, parsers, OCR systems, AI/model providers, research tools, domain experts, legal authorities, and independent reviewers. Each material dependency must be identified, versioned where possible, and assessed for authority, availability, trust, licensing, data handling and common-mode risk.

## 9. Boundaries and non-goals

NCVES does not replace professional advice or owner decisions; does not silently alter source documents; does not treat AI fluency as evidence; does not claim exhaustive discovery; and does not infer legal or technical authority from a source classification alone.

## 10. Retirement and migration

Retirement of a project, session, connector, method pack or platform release requires a recorded decision, retention/deletion handling, export/restore consideration, and traceability to successor records. Historical records remain immutable. Migration is explicit, versioned and verifiable.

## 11. PH-00 validation scenarios

- Walk through the same lifecycle with a synthetic agreement, software interface specification and operational policy.
- Confirm one active subject per standard session.
- Confirm a comparison between subjects requires a separate session.
- Confirm a user can see blockers, unknowns, exclusions and evidence gaps.
- Confirm no role can grant itself independent or owner acceptance.
- Confirm a public repository cannot receive unclassified/confidential source material by default.

## 12. Open decisions

Owner review is required for supported initial subject families, user/role model, repository publication policy, first synthetic vertical slice, data classes, retention model, risk tiers and measurable product outcomes.

**Status:** DRAFT / OWNER REVIEW REQUIRED. No operational capability is claimed.