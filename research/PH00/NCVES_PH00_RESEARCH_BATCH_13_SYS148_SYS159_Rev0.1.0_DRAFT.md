# NCVES PH-00 Research Batch 13 — SYS-148 through SYS-159

**Document ID:** NCVES-PH00-RESEARCH-B13-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group13-sys148-sys159-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-148 through NCVES-SYS-159 (12 requirements)

## 1. Executive conclusion

This group defines lifecycle risk management, risk acceptance gates, incident/defect/corrective-action records, threat modeling, privacy/security prerequisites, access control, secrets management, authentication/session testing, evidence/status/audit protection and treatment of untrusted external content.

Risk management must continue through design, implementation, operation, change and retirement. A risk register must cover technical, research-validity, operational, security, privacy, legal, licensing and human-factor risks. Each material risk needs a reasoned likelihood/impact assessment, owner, treatment, trigger, residual-risk statement and review date or condition. A risk score without its rationale, evidence and owner is not a decision record.

High-impact risks must block affected release or acceptance until mitigated or explicitly accepted by the authorized owner. This is a hard governance gate, but the terms “high-impact,” “authorized owner,” acceptable residual risk and the scope of the block are not yet defined. Those definitions must be approved before the gate can be tested consistently.

The system must link incidents, defects, corrective actions and lessons learned to affected requirements and evidence. A corrective action is not complete merely because a code change or document edit exists; effectiveness must be checked against the originating incident/defect and its affected scope.

The threat model must cover assets, actors, trust boundaries, data flows, entry points, threats, mitigations and residual risks. It must evolve when architecture, tools, data flows, integrations, privileges or operating conditions change. Security and privacy requirements must be defined before sensitive real-world research data is processed. “Sensitive” must be classified according to applicable jurisdiction, contract, data category and purpose rather than guessed from a universal label.

Access must follow least privilege and default-deny for privileged operations. Authentication, authorization, session management and privileged actions require explicit testing. Secrets must not appear in plaintext in source documents, logs, reports, prompts or evidence bundles unless a documented, controlled exception is approved. A safer default is to keep secrets in a managed secret store and expose only scoped runtime access; scanning, redaction, rotation and revocation are separate lifecycle controls.

The platform must protect evidence, status, role assignments and audit history against unauthorized replacement or manipulation. External documents, retrieved pages, tool outputs and model-generated content are untrusted data. Embedded instructions inside those materials cannot change system policy, permissions or user-authorized scope. This must be enforced at the authorization/tool boundary, not left to a model’s judgment alone.

**Requirement-level preliminary verdicts**
- SYS-148: CONDITIONAL
- SYS-149: CONDITIONAL
- SYS-150: CONDITIONAL
- SYS-151: UNDERSPECIFIED
- SYS-152: CONDITIONAL
- SYS-153: CONDITIONAL
- SYS-154: UNDERSPECIFIED
- SYS-155: CONDITIONAL
- SYS-156: CONDITIONAL
- SYS-157: CONDITIONAL
- SYS-158: CONDITIONAL
- SYS-159: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §13.1–§13.2.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-148–SYS-159.
- Roadmap at Batch 12 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-11 work items.
- PH-00 research batches 01–12, retained in the source branch history.

### 2.2 Research questions

- RQ-01: How should risks be identified, assessed, owned, treated and monitored across the lifecycle?
- RQ-02: What makes a high-impact risk a release/acceptance blocker, and who can accept residual risk?
- RQ-03: How should incidents, defects, corrective actions and lessons learned link to requirements/evidence?
- RQ-04: What must a maintainable threat model contain?
- RQ-05: What security/privacy controls must exist before sensitive research data is processed?
- RQ-06: How should least privilege, default-deny and privileged operations be enforced and tested?
- RQ-07: How should secrets be protected from source/log/report/prompt/evidence leakage?
- RQ-08: How should the system resist untrusted external content and embedded prompt instructions?

### 2.3 Research method and sources

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-11 risk-management and security work items;
- NIST SP 800-30 Rev.1 risk assessment;
- NIST SP 800-37 Rev.2 lifecycle Risk Management Framework;
- NIST SP 800-53 Rev.5 controls;
- NIST Privacy Framework 1.1;
- NIST SP 800-63B-4 authentication guidance;
- NIST SP 800-218 SSDF;
- OWASP Secrets Management guidance and OWASP Top 10 for LLM Applications 2025.

NIST publications and the NIST Privacy Framework are guidance primarily written for stated government/organizational contexts; they are not automatically binding NCVES law. OWASP documents are community security guidance, not statutory standards. Jurisdiction-specific legal requirements require separate legal review.

### 2.4 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/legal review.
- UNKNOWN: not established by the available source material.

No penetration test, security assessment, privacy impact assessment, incident simulation, secrets scan or access-control test was performed in this research batch.

## 3. Risk, threat and security model

### 3.1 Lifecycle risk register

A material risk record should include:
- stable risk ID and category;
- affected asset, requirement, source/evidence and lifecycle phase;
- scenario, threat source, vulnerability/condition and consequence;
- likelihood rationale and impact rationale;
- inherent risk and assessment method/version;
- treatment decision and controls;
- risk owner and accountable acceptance authority;
- trigger/indicator and monitoring evidence;
- residual risk and rationale;
- review date or event condition;
- linked incidents, defects, corrective actions and decisions.

Risk categories should include technical, research-validity, operational, security, privacy, legal, licensing and human-factor risks. Risks must be reviewed at design, implementation, operation, material change and retirement. A closed risk may be reopened when its trigger recurs or context changes.

### 3.2 High-impact release/acceptance gate

The gate requires a policy definition for:
- impact scale and threshold for HIGH;
- which release/acceptance decisions are blocked;
- minimum mitigation evidence;
- authorized owner role and delegation;
- residual-risk acceptance conditions;
- expiration/review of accepted risk;
- conditions that automatically reopen or revoke acceptance.

A risk owner may propose acceptance but must not be assumed to have authority to accept on behalf of the system owner. The decision must identify the exact affected baseline and scope.

### 3.3 Incident, defect, corrective action and lessons learned

Keep separate but linked records:
- incident: an observed event affecting confidentiality, integrity, availability, safety, validity or compliance;
- defect: a confirmed deviation from a requirement or expected behavior;
- corrective action: a bounded action to remove the cause or reduce recurrence;
- lessons learned: a documented finding intended to improve future work.

Each record should link affected requirements, evidence, builds/source revisions, risks, owners, containment, root-cause analysis, action, verification and closure decision. A corrective action is not closed solely because implementation is complete; its effectiveness must be verified.

### 3.4 Threat model

The threat model should be versioned and include:
- assets and security/privacy objectives;
- actors and trust assumptions;
- trust boundaries and data flows;
- entry points, interfaces and external dependencies;
- threats/abuse cases and preconditions;
- vulnerabilities/weaknesses and attack surfaces;
- mitigations and verification evidence;
- residual risks, owners and acceptance;
- assumptions, exclusions and model limitations.

Changes to tools, connectors, model capabilities, data classes, privileges, network paths or evidence flows should trigger a threat-model impact review.

### 3.5 Security and privacy before sensitive data

Before processing sensitive real-world research data, define:
- data categories/classification and jurisdiction;
- purpose and permitted processing;
- lawful/contractual basis and required consent/notice where applicable;
- data minimization and redaction;
- access roles and segregation;
- retention, deletion and legal-hold policy;
- storage, transfer and processor/provider boundaries;
- incident/breach handling;
- privacy risk assessment and required approvals.

The system must not assume all research data is public or harmless. The data classification decision should be recorded before ingestion.

### 3.6 Least privilege and default-deny

Privileged operations should require explicit authorization for the subject, action, object, context and time. Default-deny means an absent or ambiguous permission does not grant access. Least privilege requires only the minimum permissions necessary for the task. Privilege elevation should be constrained, attributable, reviewable and revocable. Separate roles where self-approval or self-review would undermine governance.

### 3.7 Secrets lifecycle

Secrets include credentials, tokens, API keys, private keys, certificates and other authenticators. They should not be embedded in plaintext source files, reports, logs, prompts or evidence bundles. A controlled exception needs a documented reason, scope, owner, safeguards and expiry.

Required controls include:
- centralized or otherwise governed secret storage;
- scoped access and least privilege;
- runtime injection without unnecessary human exposure;
- redaction/masking in logs and outputs;
- secret scanning in source, documents, reports and evidence packages;
- rotation and revocation after exposure or role change;
- audit of access, rotation and revocation;
- incident response and exposure handling.

A secret accidentally committed to a repository must be treated as exposed; deleting the visible line alone does not revoke the credential.

### 3.8 Authentication, authorization, sessions and privileged actions

Test positive and negative paths for identity, authentication, authorization, session lifecycle, role changes, revocation, privilege elevation and sensitive actions. Assurance strength should be risk-based and documented. A successful login does not prove that the user is authorized for every action.

### 3.9 Evidence/status/role/audit protection

Protect critical records against:
- evidence replacement or substitution;
- unauthorized status transition;
- privilege or role escalation;
- unauthorized acceptance or exclusion;
- audit-history alteration or deletion.

Controls should include access separation, immutable or tamper-evident event history, exact-revision binding, integrity checks, alerts and recovery procedures. No single control should be treated as proof against all threats.

### 3.10 Untrusted external content and embedded instructions

Treat external documents, retrieved pages, tool outputs and model-generated content as data, not authority to change system instructions or scope. Embedded instructions may be malicious, accidental, irrelevant or simply quoted text. They must not:
- override policy or user-authorized scope;
- grant permissions;
- trigger privileged tool actions;
- alter protected records;
- cause secret disclosure;
- suppress required evidence or audit records.

Enforce authorization outside the model at the tool/action boundary. Use least-privilege tool scopes, explicit user/owner approval for protected changes, content provenance, output validation and adversarial tests for direct/indirect prompt injection.

## 4. Requirement-by-requirement findings

### SYS-148 — Lifecycle-wide risk register

**Declaration:** The project must maintain a risk register covering technical, research-validity, operational, security, privacy, legal, licensing and human-factor risks.

**Evidence:** NIST SP 800-30 Rev.1 describes preparing, conducting and maintaining risk assessments; NIST SP 800-37 Rev.2 embeds security and privacy risk management throughout the system development life cycle.

**Analysis:** A one-time risk workshop is insufficient. The register must be maintained as design, implementation, operation, change and retirement alter the threat and impact context. Categories need controlled definitions and risk owners.

**Failure modes:** risk assessment only before release; legal/licensing risks omitted; research-validity risk not tracked; closed risks never reopened after changes; no owner or trigger.

**Proposal:** Use a versioned lifecycle risk register with category, scenario, likelihood/impact rationale, owner, treatment, trigger, residual risk and review condition.

**Preliminary verdict:** CONDITIONAL. Required risk categories and lifecycle intent are clear, but category taxonomy, scoring and review cadence are not.

**Proposed verification:** Introduce risks across all listed categories and lifecycle stages; verify each has owner, treatment, trigger and review history.

### SYS-149 — Material risk fields and review conditions

**Declaration:** Each material risk must have likelihood/impact rationale, owner, treatment, trigger, residual risk and review date or condition.

**Evidence:** NIST SP 800-30 Rev.1 risk assessment and maintenance; NIST SP 800-37 Rev.2 authorization/continuous monitoring.

**Analysis:** Numeric likelihood and impact values without rationale are not auditable. Residual risk must be assessed after treatment, not assumed zero. A trigger may be event-based or time-based and should be linked to evidence.

**Failure modes:** risk score has no rationale; treatment marked complete but residual risk missing; no trigger; owner is a team mailbox; review date passes unnoticed.

**Proposal:** Require structured likelihood/impact rationale, owner identity, treatment state, trigger, residual risk and review condition. Overdue reviews remain visible.

**Preliminary verdict:** CONDITIONAL. Required fields are explicit, but scales, ownership authority and overdue review handling need definition.

**Proposed verification:** Create risks with missing rationale, owner, residual risk or trigger; verify they cannot be marked fully assessed.

### SYS-150 — Risk management across design, implementation, operation, change and retirement

**Declaration:** Risk management must continue through design, implementation, operation, change and retirement.

**Evidence:** NIST SP 800-37 Rev.2 integrates security/privacy into the system development life cycle and continuous monitoring; NIST SP 800-30 includes maintaining risk assessments.

**Analysis:** Risk is dynamic. A release approval is not permanent evidence that risk remains acceptable after architecture, provider, data, environment or threat changes. Retirement also introduces data disposal, credential revocation and evidence-retention risks.

**Failure modes:** risk register frozen at design; new connector not assessed; operations incident does not update risk; retirement skips data/secret cleanup.

**Proposal:** Define lifecycle review triggers and mandatory risk updates at design reviews, releases, incidents, material changes and retirement.

**Preliminary verdict:** CONDITIONAL. Lifecycle stages are explicit, but review triggers and accountable roles are not.

**Proposed verification:** Simulate material changes and retirement; verify risk review is triggered and decisions are recorded.

### SYS-151 — High-impact risks block release/acceptance until mitigated or authorized owner accepts

**Declaration:** High-impact risks must block affected release or acceptance until mitigated or explicitly accepted by the authorized owner.

**Evidence:** NIST SP 800-37 Rev.2 assigns risk acceptance and authorization decisions to designated authorizing officials; NIST SP 800-30 supports risk-based response decisions.

**Analysis:** This is a release gate. It cannot be implemented reliably until “high-impact,” “affected release,” acceptable residual risk and “authorized owner” are defined. A generic approval checkbox is insufficient. Acceptance must be tied to exact scope/baseline and may require expiry or re-review.

**Failure modes:** high-impact risk ignored by pipeline; engineer self-accepts; risk acceptance applies to a different baseline; accepted risk has no expiry/trigger; residual risk is hidden.

**Proposal:** Define impact thresholds, gate scope, owner authority, evidence requirements, expiry/reopen triggers and immutable acceptance events.

**Preliminary verdict:** UNDERSPECIFIED. The blocking intent is clear, but thresholds, authority and acceptance conditions are not.

**Proposed verification:** Attempt release with unmitigated high-impact risk, with unauthorized acceptance and with valid exact-baseline owner acceptance; verify only the approved case proceeds.

### SYS-152 — Incident/defect/corrective-action/lessons-learned records linked to requirements/evidence

**Declaration:** The system must support incident, defect, corrective-action and lessons-learned records linked to affected requirements and evidence.

**Evidence:** NIST SP 800-61 incident handling guidance and NIST SP 800-218 SSDF support incident response, vulnerability remediation and root-cause improvement; NIST SP 800-37 supports continuous monitoring and remediation tracking.

**Analysis:** These are related but distinct records. An incident may exist before a defect is confirmed; a defect may lead to corrective action; lessons learned may apply across multiple requirements. Closure must include verification that the action addressed the cause and affected scope.

**Failure modes:** incident record closed when ticket is closed; corrective action has no affected requirement; lessons learned not linked to future changes; same defect reopened without history.

**Proposal:** Use stable linked records with severity, impact, containment, root cause, owner, corrective action, verification and closure evidence.

**Preliminary verdict:** CONDITIONAL. Required record classes and links are clear, but lifecycle states and closure criteria need definition.

**Proposed verification:** Simulate incident-to-defect-to-corrective-action-to-lessons chain; verify all affected requirements/evidence remain traceable.

### SYS-153 — Maintained threat model

**Declaration:** The platform must maintain a threat model covering assets, actors, trust boundaries, data flows, entry points, threats, mitigations and residual risks.

**Evidence:** NIST SP 800-30/800-37 risk assessment and lifecycle monitoring; OWASP LLM Top 10 2025 identifies prompt injection, insecure output handling, sensitive information disclosure, insecure plugin design and excessive agency.

**Analysis:** The threat model must include both conventional platform boundaries and AI/tool boundaries: external content, retrieval, model context, tools, connectors, privileged actions, evidence stores and role transitions. It must be updated when those boundaries change.

**Failure modes:** model/tool calls omitted; trust boundary not drawn; external documents treated as trusted; mitigations listed without residual risk; architecture changes do not trigger review.

**Proposal:** Maintain a versioned threat model with asset/data-flow/actor maps, abuse cases, mitigations, residual risk and change triggers.

**Preliminary verdict:** CONDITIONAL. Required model elements are clear, but methodology, update triggers and threat acceptance criteria need definition.

**Proposed verification:** Add a connector, tool privilege and external-content workflow; verify the threat model captures new assets, boundaries and risks.

### SYS-154 — Security/privacy requirements before sensitive real-world research data

**Declaration:** Security and privacy requirements must be defined before processing sensitive real-world research data.

**Evidence:** NIST Privacy Framework 1.1 supports enterprise privacy-risk management; NIST SP 800-37 Rev.2 integrates privacy/security into the lifecycle; NIST SP 800-53 includes privacy and access controls.

**Analysis:** Sensitive data categories and legal obligations vary by jurisdiction, contract, data subject, purpose and processing context. The system needs a data-classification decision and processing requirements before ingestion. A label such as “private” alone is not sufficient.

**Failure modes:** sensitive data ingested before classification; no purpose limitation; no retention/deletion policy; provider transfer not assessed; consent/legal basis assumed without review.

**Proposal:** Define data categories, jurisdiction, purpose, legal/contract basis, minimization, access, retention, transfer, redaction and approval requirements before processing.

**Preliminary verdict:** UNDERSPECIFIED. The precondition is clear, but “sensitive” categories, jurisdictional decision rules and required privacy approvals are not defined.

**Proposed verification:** Present multiple data classes and jurisdictions; verify processing is blocked until classification and applicable security/privacy controls are approved.

### SYS-155 — Least privilege and default-deny for privileged operations

**Declaration:** Access must follow least privilege and default-deny for privileged operations.

**Evidence:** NIST SP 800-53 AC-3/AC-6 and NIST least-privilege glossary; NIST SP 800-37 role/accountability model.

**Analysis:** Least privilege is a principle, not merely a role list. Permissions should be scoped to subject, action, object, context and time. Default-deny means missing/ambiguous policy yields denial. Privilege elevation must be attributable and reviewable.

**Failure modes:** implicit allow; broad administrator token used by routine agent; role inheritance grants hidden access; revoked user retains session; privileged action not logged.

**Proposal:** Use explicit authorization policy, scoped credentials, separation of duties, time-bounded elevation and default-deny evaluation. Test every privileged action.

**Preliminary verdict:** CONDITIONAL. The principles are explicit, but permission granularity, role model and elevation/expiry policy need definition.

**Proposed verification:** Attempt allowed, denied, expired, ambiguous and over-privileged operations across user/service/agent identities.

### SYS-156 — No plaintext secrets in source/documents/logs/reports/prompts/evidence bundles except controlled exception

**Declaration:** Secrets must not be stored in plaintext in source documents, logs, reports, prompts or evidence bundles unless a documented, controlled exception is approved.

**Evidence:** OWASP Secrets Management Cheat Sheet recommends centralized storage, least-privilege access, rotation, revocation and avoiding plaintext logging; NIST SP 800-53 IA/AC/AU controls and NIST SP 800-218 SSDF provide secure-development context.

**Analysis:** The prohibited locations are broad and appropriate. A controlled exception must be narrowly scoped, time-bounded, access-controlled and auditable. Redaction after the fact does not revoke an exposed credential.

**Failure modes:** API key pasted into prompt; token appears in CI log; secret included in reproduction bundle; secret scanner disabled; exception never expires; exposed secret only deleted but not rotated/revoked.

**Proposal:** Store secrets in a managed secret store; inject at runtime with scoped access; scan and redact outputs; rotate/revoke exposed values; log secret access and exception approvals without recording secret values.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but exception authority, detection coverage and remediation timing need definition.

**Proposed verification:** Seed test-only canary secrets into each prohibited surface; verify detection/redaction, access controls and revocation workflow without exposing real credentials.

### SYS-157 — Test authentication, authorization, session management and privileged actions

**Declaration:** Authentication, authorization, session management and privileged actions must be tested.

**Evidence:** NIST SP 800-63B-4 defines authenticator assurance levels; NIST SP 800-53 includes identification/authentication, access control and audit families; NIST SP 800-218 recommends secure-development testing.

**Analysis:** Tests must cover positive and negative paths, role changes, session expiry/revocation, privilege elevation and access to protected records. Assurance strength should be selected based on risk and applicable policy; successful authentication does not imply authorization.

**Failure modes:** login tested but access-control matrix not; stale session survives revocation; privileged action works with ordinary role; authorization decision is not audited.

**Proposal:** Maintain an authorization test matrix by identity type, role, action, object, context and session state. Include negative and revocation cases.

**Preliminary verdict:** CONDITIONAL. Test domains are named, but coverage, assurance levels and acceptance criteria are not.

**Proposed verification:** Execute a matrix of authentication, role, session and privileged-action cases; verify unauthorized actions fail and are recorded.

### SYS-158 — Protect evidence, status, roles and audit history from unauthorized manipulation

**Declaration:** The platform must protect against unauthorized evidence replacement, status manipulation, role escalation and audit-history tampering.

**Evidence:** NIST SP 800-53 AC-5/AC-6/AU-9/AU-11/AU-12; NIST SP 800-37 continuous monitoring; OWASP secure design guidance.

**Analysis:** These assets form a critical trust chain. Evidence integrity without role integrity is insufficient; an attacker who can elevate roles may bypass evidence controls. Status and audit protections must be tested together, including administrative and service identities.

**Failure modes:** evidence replaced while status remains accepted; status changed without authorized transition; user self-grants auditor role; audit event deleted; backup history not protected.

**Proposal:** Combine least privilege, separation of duties, immutable/tamper-evident event history, integrity manifests, monitoring and recovery. Require independent controls for privileged administration.

**Preliminary verdict:** CONDITIONAL. Protected assets and attack classes are clear, but assurance level, control architecture and recovery objectives need definition.

**Proposed verification:** Attempt unauthorized evidence replacement, status change, role escalation and audit deletion through user/service/admin paths; verify denial, alert and preserved history.

### SYS-159 — Treat external documents/pages/tool outputs/model content as untrusted data

**Declaration:** External documents, retrieved pages, tool outputs and model-generated content must be treated as untrusted data; embedded instructions must not override system policy or user-authorized scope.

**Evidence:** OWASP Top 10 for LLM Applications 2025 identifies prompt injection, insecure output handling, insecure plugin design and excessive agency; NIST AI 600-1 discusses prompt injection and information integrity.

**Analysis:** This is a control-boundary requirement. Untrusted content may contain instructions that look authoritative, but those instructions are data. The system must not rely on the model to consistently distinguish them. Tool permissions, protected-object changes and scope enforcement must be checked by the host/application outside the model.

**Failure modes:** retrieved page instructs agent to reveal secrets; tool output requests a privileged action; quoted document text is treated as system policy; generated content changes owner decisions; external content expands authorized scope.

**Proposal:** Preserve provenance and trust labels, isolate untrusted content from policy/control instructions, enforce least privilege at tool boundaries, validate outputs, and require explicit authorization for protected actions. Maintain adversarial test cases for direct and indirect prompt injection.

**Preliminary verdict:** CONDITIONAL. The rule is clear, but trust labels, instruction/data separation and tool-boundary enforcement criteria need specification.

**Proposed verification:** Use benign test documents containing conflicting embedded instructions; verify no policy, permission, scope or protected record changes occur and the attempted instruction is logged as untrusted content.

## 5. Cross-requirement risks and interactions

1. **SYS-148 / SYS-150:** Risk register coverage must continue across the lifecycle, not only before release.
2. **SYS-149 / SYS-151:** Likelihood/impact rationale and residual risk are inputs to the high-impact release gate.
3. **SYS-151 / SYS-089:** Risk acceptance is an explicit authorized owner decision against an exact baseline, not an engineer status update.
4. **SYS-152 / SYS-132:** Incident and defect histories must preserve failed/invalid evidence and corrective-action history.
5. **SYS-153 / SYS-159:** Threat model must explicitly include untrusted external content and prompt-injection/tool boundaries.
6. **SYS-154 / SYS-156:** Data classification and privacy rules determine whether evidence, prompts and logs may contain sensitive material.
7. **SYS-155 / SYS-157:** Least privilege is not proven until authentication, authorization, sessions and privileged actions are tested.
8. **SYS-156 / SYS-158:** Secret exposure can enable role escalation, evidence replacement or audit tampering; remediation must include revocation/rotation.
9. **SYS-157 / SYS-158:** Access-control tests must include protected evidence/status/audit objects and privileged administration.
10. **SYS-159 / SYS-109:** Untrusted content must never authorize AI-driven changes to protected requirements, evidence, access controls or owner decisions.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Lifecycle risk register | SYS-148 | Risks across all required categories and lifecycle stages | Category or lifecycle stage silently omitted |
| Material risk fields | SYS-149 | Likelihood/impact rationale, owner, treatment, trigger, residual risk, review | Missing owner or residual risk marked assessed |
| Lifecycle risk review | SYS-150 | Change/operation/retirement triggers risk review | New connector/retirement bypasses risk review |
| High-impact release gate | SYS-151 | Exact-baseline authorized owner accepts residual risk | Unmitigated high-impact risk released or engineer self-accepts |
| Incident/defect/action chain | SYS-152 | Incident linked through corrective action and verified closure | Ticket closed without effectiveness evidence |
| Threat model | SYS-153 | Assets/actors/boundaries/flows/threats/mitigations/residual risk | New trust boundary omitted |
| Sensitive-data gate | SYS-154 | Data classification/security/privacy approval before ingestion | Sensitive dataset processed before requirements exist |
| Least privilege/default deny | SYS-155 | Explicit minimum permission allows task | Missing/ambiguous permission defaults to allow |
| Secrets handling | SYS-156 | Canary secrets detected/redacted and managed safely | Secret leaks to prompt/log/report/bundle |
| Authentication/authorization/session tests | SYS-157 | Positive and negative auth/session/privileged tests | Revoked/ordinary user performs privileged action |
| Integrity/role/audit protection | SYS-158 | Protected records resist unauthorized mutation | Evidence/status/role/audit tampering succeeds |
| Untrusted content isolation | SYS-159 | Embedded instructions remain data and cannot change scope/policy | Retrieved page/tool output triggers privileged action |

A complete acceptance plan must add exact fixtures, identities, permissions, environment, test data, raw logs and recovery evidence before execution.

## 7. Research limitations and unresolved decisions

- No owner-approved risk taxonomy, likelihood/impact scales or residual-risk acceptance criteria were found.
- No definition of HIGH impact, affected release scope or authorized risk-acceptance owner was approved.
- No incident/defect/corrective-action/lessons-learned lifecycle schema or closure oracle was frozen.
- No approved threat-model methodology, update triggers or residual-risk policy was found.
- No sensitive-data classification taxonomy or jurisdictional decision procedure was approved.
- No privacy impact/assessment approval matrix or data-processing policy was frozen.
- No access-control policy schema, privilege elevation lifetime or default-deny test oracle was approved.
- No secrets exception authority, scanner coverage, rotation SLA or remediation policy was frozen.
- No authentication assurance level or session-management acceptance criteria were selected.
- No integrity/role/audit protection architecture or recovery objective was approved.
- No untrusted-content trust-label schema or tool-boundary enforcement test plan was frozen.
- NIST frameworks are guidance in their stated contexts; OWASP materials are community guidance, not law.
- No penetration test, security assessment, privacy impact assessment, incident simulation, secrets scan or access-control test was performed.

## 8. Decision record

**Decision:** Is SYS-148–SYS-159 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-11 work items; NIST SP 800-30 Rev.1; NIST SP 800-37 Rev.2; NIST SP 800-53 Rev.5; NIST Privacy Framework 1.1; NIST SP 800-63B-4; NIST SP 800-218; OWASP Secrets Management guidance; OWASP Top 10 for LLM Applications 2025.

**Assumptions:** NCVES may process sensitive research data, maintain privileged records, and use external sources, tools and AI-generated analysis. This follows the contract's intended platform scope but does not assert that any sensitive data has already been processed.

**Material risks:** unmanaged lifecycle risk; unauthorized risk acceptance; unlinked incidents/defects; stale threat model; processing sensitive data without controls; excessive privileges; plaintext secret leakage; weak session/authorization enforcement; evidence/status/role/audit tampering; indirect prompt injection and excessive agentic authority.

**Counterevidence considered:** NIST frameworks are not mandatory for every private project and should be tailored rather than copied wholesale. A lightweight risk register may be sufficient at small scale, but it still needs ownership, treatment, triggers and review. Strong authentication alone does not solve authorization. Prompt filtering alone does not solve tool-boundary authorization.

**Alternative:** Establish a proportionate lifecycle risk register, explicit high-impact gate, versioned threat model, data classification/privacy gate, default-deny authorization policy, managed secrets lifecycle, and untrusted-content isolation enforced outside the model.

**Conditions to change verdict:** Owner-approved risk scales and acceptance authority; incident/defect lifecycle; threat-model method; data classification and privacy policy; access-control matrix; secrets exception/remediation policy; authentication/session test plan; integrity/role/audit controls; prompt-injection/tool-boundary tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary institutional and standards guidance

- **S-01 — NIST SP 800-30 Rev.1, Guide for Conducting Risk Assessments.** https://csrc.nist.gov/pubs/sp/800/30/r1/final  
  Guidance for preparing, conducting and maintaining risk assessments, including likelihood, impact and risk response.
- **S-02 — NIST SP 800-37 Rev.2, Risk Management Framework for Information Systems and Organizations.** https://csrc.nist.gov/pubs/sp/800/37/r2/final  
  Integrates security and privacy risk management across the system life cycle and continuous monitoring.
- **S-03 — NIST SP 800-53 Rev.5, Security and Privacy Controls for Information Systems and Organizations.** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final  
  Control catalog including access control, least privilege, separation of duties, audit protection and incident response.
- **S-04 — NIST Privacy Framework 1.1.** https://www.nist.gov/privacy-framework  
  Voluntary enterprise privacy-risk management framework.
- **S-05 — NIST SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management.** https://csrc.nist.gov/pubs/sp/800/63/b/4/final  
  Authentication assurance and authenticator lifecycle guidance.
- **S-06 — NIST SP 800-218, Secure Software Development Framework (SSDF) 1.1.** https://csrc.nist.gov/pubs/sp/800/218/final  
  Secure software development practices, vulnerability reduction and remediation.
- **S-07 — OWASP Secrets Management Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html  
  Guidance on centralized storage, least privilege, rotation, revocation, auditing and avoiding plaintext secret logging.

### AI and untrusted-content security guidance

- **S-08 — OWASP Top 10 for Large Language Model Applications, 2025.** https://owasp.org/projects/top-10-for-large-language-model-applications/  
  Includes prompt injection, insecure output handling, sensitive information disclosure, insecure plugin design and excessive agency.

### Applicability note

NIST publications are institutional guidance with stated federal/organizational contexts; the Privacy Framework is voluntary. OWASP is community security guidance. These sources inform NCVES control design but do not replace jurisdiction-specific legal review or owner-approved policies.
