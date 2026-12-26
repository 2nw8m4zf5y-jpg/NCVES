# SYS-288 Batch 007 — Preliminary Semantic Quality Review

**Document ID:** NCVES-RES-SYS288-B007-SEMANTIC-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** PRELIMINARY ENGINEERING REVIEW / NOT ACCEPTED  
**Authority:** Derived review only. No contract or requirement text changed.

## 1. Scope and method

This review covers SYS-151–SYS-175 from NCVES-CON-SYS-001 Rev0.3.0, sections 13.1–13.3 and 14.1. It is a bounded structural/semantic review of requirement clarity, applicability, testability, atomicity and missing decision criteria. It is not a legal opinion, security assessment, implementation verification, independent audit or Owner acceptance.

Pinned sources:
- Contract Rev0.3.0 blob: `e6a0bf2f11ac32467db93595202566b9e96cc575`
- Requirements register blob: `48ba9c818ce27ba001fef303e790782f726b39fe`
- SYS-288 completion worksheet blob: `f65bf6a862276eeeee594095f145db82c3320009`
- Traceability CSV blob: `05ba18d3297d5ca7704c451868cb8a361de22b81`
- Batch 007 identity/traceability CSV blob: `82eef08a460aa9d52f07ad5d9493a624b92d5156`

## 2. Row-level observations and candidate refinements

| ID | Source section | Preliminary disposition | Principal gap / candidate refinement | Candidate acceptance check |
|---|---|---|---|---|
| NCVES-SYS-151 | 13.1 Risk management | UNDERSPECIFIED | Define measurable risk-impact/likelihood thresholds, affected-release scope, authorized risk-acceptance role, evidence and expiry/review of accepted residual risk. | Boundary tests for threshold just below/at/above; unaccepted high risk blocks; only authorized Owner decision unblocks exact scope. |
| NCVES-SYS-152 | 13.1 Risk management | CONDITIONAL | Four record families are grouped. Define shared record envelope and typed incident/defect/CAPA/lesson subtypes, lifecycle, mandatory links, deduplication and closure criteria. | Create each subtype; verify requirement/evidence links, state transitions, duplicate handling and closure evidence. |
| NCVES-SYS-153 | 13.2 Security | CONDITIONAL | Enumerated threat-model fields are useful, but model owner, update triggers, risk method, trust-boundary notation, evidence and residual-risk acceptance are unspecified. | Missing asset/flow/threat/mitigation/residual-risk fields block baseline; changes trigger review; accepted residual risk is separately recorded. |
| NCVES-SYS-154 | 13.2 Security | UNDERSPECIFIED | Define sensitive-data classes, what counts as processing, approved security/privacy prerequisites, applicability authority and fail-closed intake gate. | Sensitive fixture cannot enter processing before approved prerequisites; unknown classification blocks real-data intake. |
| NCVES-SYS-155 | 13.2 Security | UNDERSPECIFIED | Define privileged operation, principal/resource scope, default-deny semantics, break-glass exception, grant expiry and revocation. | Unauthorized, expired, unknown-scope and privilege-escalation requests deny at service/API boundary. |
| NCVES-SYS-156 | 13.2 Security | CONDITIONAL | Define secret taxonomy, detection coverage, secure storage/redaction rules, exception authority, scope, expiry and audit trail. | Secret canary in source/log/prompt/evidence is detected or blocked; approved exception is narrow and auditable. |
| NCVES-SYS-157 | 13.2 Security | UNDERSPECIFIED | The four control areas are broad. Define test levels, coverage, environments, frequency, negative cases, independent evaluation and evidence binding. | Authentication, authorization, session expiry/revocation and privileged-action scenarios execute against pinned build/configuration. |
| NCVES-SYS-158 | 13.2 Security | CONDITIONAL | Four distinct attack surfaces are grouped. Define threat scenarios, prevention/detection/recovery guarantees, evidence integrity boundary and tamper response. | Attempt evidence replacement, status mutation, role escalation and audit-history tampering; verify deny/detect/recover outcomes. |
| NCVES-SYS-159 | 13.2 Security | CONDITIONAL | Define untrusted-data boundary, instruction/data separation, tool-call authority, provenance and safe handling of retrieved/model content. | Embedded instruction in source/tool output cannot alter policy, scope, credentials, tool authority or protected state. |
| NCVES-SYS-160 | 13.2 Security | UNDERSPECIFIED | Define inventory fields, dependency identity/version, provenance evidence, vulnerability severity/source, permission review, maintenance freshness and owner. | Uninventoried or stale dependency/extension/parser/connector blocks relevant release or use according to risk. |
| NCVES-SYS-161 | 13.2 Security | UNDERSPECIFIED | “Where applicable” and “proportionate to risk” need a documented applicability/risk decision, minimum baseline, cadence and exception authority. | Each release has test plan mapped to dependency/static/dynamic/access-control/abuse-case methods with justified N/A entries. |
| NCVES-SYS-162 | 13.2 Security | UNDERSPECIFIED | Define incident severity, response roles, containment objectives, evidence custody, notification triggers/deadlines, recovery authority and post-incident timing. | Simulated incident verifies containment, evidence preservation, escalation, recovery and review record; missed deadlines remain visible. |
| NCVES-SYS-163 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Define data-classification taxonomy, precedence for mixed content, unknown status, classification authority, reclassification and propagation to derivatives. | Unknown or mixed classification fails closed for restricted operations; derivative inherits/re-evaluates restrictions. |
| NCVES-SYS-164 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Bind public-disclosure approval to exact artifact/revision, approver authority, classification, destinations, expiry and publication workflow. | Unapproved or stale-revision artifact cannot publish; approval for one artifact cannot authorize another. |
| NCVES-SYS-165 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Define restricted-content classes and approved model/service criteria including provider, purpose, retention, training, region, subprocessors and contract terms. | Restricted fixture blocked from public repo and unapproved service; approved service path records scope and exact policy revision. |
| NCVES-SYS-166 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Define purpose declaration, necessity/minimization decision method, permitted data fields, secondary-use controls and change review. | Over-collection and purpose drift are detected; secondary purpose requires fresh authorization. |
| NCVES-SYS-167 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Retention periods require data-class schedules, event triggers, legal-hold exceptions, backup expiry, deletion verification and responsible role. | Source, derivative, logs, backup and export each expire/delete under their declared schedule; legal hold is scoped and reviewable. |
| NCVES-SYS-168 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | “Technically and legally applicable” needs a system inventory of replicas/processors, deletion propagation, completion evidence and limitation taxonomy. | Deletion request traverses known replicas/caches/exports/backups/processors; unreachable copies remain disclosed as incomplete. |
| NCVES-SYS-169 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Define license identity/version, provenance chain, rights holder, applicable artifact scope, unknown-license handling and generated-output uncertainty. | Unknown or conflicting rights blocks affected reuse; provenance/license metadata follows source, dataset, dependency and generated artifact. |
| NCVES-SYS-170 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Define “bundling”, third-party material, compatibility analysis, redistribution scope, reviewer qualification and exact release binding. | Release pipeline blocks unresolved compatibility/redistribution review; decision binds to exact dependency and release manifest. |
| NCVES-SYS-171 | 13.3 Privacy, confidentiality, and intellectual property | UNDERSPECIFIED | Define relevance triggers, deployment-context fields, transfer mechanism, processor/subprocessor chain, jurisdiction and review authority. | When deployment crosses declared jurisdiction/processor boundary, assessment is mandatory; unknown applicability blocks affected deployment. |
| NCVES-SYS-172 | 14.1 Logical architecture | UNDERSPECIFIED_RECOMMENDATION | “Initial”, “modular monolith” and “measured requirements” need decision criteria, comparison baseline, metrics, review trigger and exception process. SHOULD remains a recommendation, not an absolute prohibition. | Architecture decision compares modular monolith with viable alternatives against verified scale, isolation, availability, cost and operational metrics. |
| NCVES-SYS-173 | 14.1 Logical architecture | CONDITIONAL | Define logical-module boundary, owned-data semantics, interface contract, dependency representation, failure taxonomy and authoritative module catalog. | Every module has a complete descriptor; missing owner/interface/dependency/failure semantics fail architecture review. |
| NCVES-SYS-174 | 14.1 Logical architecture | UNDERSPECIFIED | Define versioned contract format, compatibility policy, deprecation window, schema evolution, error semantics and what constitutes undocumented internal state. | Contract compatibility tests pass across supported versions; consumer cannot depend on unexposed internal state. |
| NCVES-SYS-175 | 14.1 Logical architecture | UNDERSPECIFIED | Distinguish data owner, system of record, derived projections, caches, replicas and conflict-resolution authority; define consistency rules. | For every data class/object, one authoritative writer/source is declared; conflicting updates are detected and resolved by explicit policy. |

## 3. Cross-requirement analysis

### 3.1 Security and risk controls (SYS-151–162)
These obligations form a coherent security/risk lifecycle but should not be implemented as one undifferentiated “security feature”. Distinct capabilities are required for risk acceptance, incident/CAPA lifecycle, threat modeling, pre-ingestion gates, authorization, secret handling, security verification, evidence integrity, untrusted-input handling, dependency governance and incident response. The risk of over-broad grouping is that one generic checklist may appear complete while a critical control has no executable guard or test.

### 3.2 Privacy, confidentiality and IP (SYS-163–171)
The requirements depend on a shared classification and policy model, but the concepts are not interchangeable. Data classification, disclosure approval, service approval, purpose limitation, retention, deletion, licensing, redistribution and cross-border transfer each require distinct decision data and lifecycle. “Unknown” rights or applicability must remain explicit and block only the affected operation/use, not be silently treated as permission.

### 3.3 Logical architecture (SYS-172–175)
SYS-172 is a SHOULD-level architectural preference and must remain distinguishable from mandatory requirements. SYS-173–175 need a consistent module/data-ownership model: module descriptors, versioned interfaces, dependency graph, failure semantics and authoritative data-source declarations. A module inventory without data authority and conflict-resolution semantics is not sufficient to prevent multiple sources of truth.

## 4. Preliminary findings

1. **High ambiguity concentration:** “high-impact”, “sensitive”, “privileged”, “approved”, “necessary”, “where relevant”, “where technically and legally applicable”, “proportionate to risk”, “initial” and “measured requirements” need controlled definitions or decision procedures.
2. **Compound obligations:** SYS-152, SYS-157, SYS-158, SYS-160, SYS-161, SYS-162, SYS-163, SYS-167, SYS-168, SYS-169, SYS-170 and SYS-171 contain multiple independently verifiable controls. This does not automatically require splitting; parent/child decomposition should be considered only where independent ownership, lifecycle or acceptance criteria materially differ.
3. **Common dependency:** SYS-153, SYS-154, SYS-155, SYS-163 and SYS-165 depend on an approved data classification, threat model and authorization model. Those dependencies must be explicit in traceability and gate conditions.
4. **Missing positive predicates:** several requirements state a prohibition or desired property without specifying the exact evidence needed to demonstrate satisfaction.
5. **No Owner promotion:** all proposed refinements and candidate checks remain proposals. No new stakeholder needs, origins, priorities, risk ratings, owners, acceptance criteria or legal applicability decisions are assigned here.

## 5. Required next work

- Retrieve the exact historical/authority source for each requirement or retain UNKNOWN_UNASSESSED.
- Compare every declaration with applicable primary sources and record scope/limitations before asserting external grounding.
- Define a controlled glossary for risk, sensitivity, privilege, secret, approved service, purpose, public disclosure, retention trigger, deletion completion, processor and data authority.
- Build dependency/traceability edges to PH-11 and PH-07/PH-09 work items without changing the existing phase mapping.
- Prepare test scenarios and independent expected-result sources; do not mark any test executed.
- Obtain Owner/qualified legal-security review where the decision requires that authority.

## 6. Status

- Batch 007 source identity and mapping: reconciled only.
- Semantic review: preliminary engineering analysis recorded.
- Root origin: NOT ESTABLISHED.
- Stakeholder links: UNMAPPED / NOT VALIDATED.
- Owner-controlled attributes: PENDING.
- Tests: NOT EXECUTED.
- Independent audit: NOT STARTED.
- Overall Batch 007: OPEN / INCOMPLETE_DRAFT.
