# NCVES PH-00 Research Batch 03 — SYS-019 through SYS-025

**Document ID:** NCVES-RES-PH00-B03-001  
**Revision:** 0.1.0  
**Status:** PRELIMINARY RESEARCH / DRAFT / OWNER AND DOMAIN REVIEW REQUIRED  
**Normative effect:** NONE  
**Research date:** 2026-12-24  
**Scope:** NCVES-SYS-019 through NCVES-SYS-025 (7 requirements)  
**Research branch:** `research/ncves-ph00-group03-sys019-sys025-20261224`  
**Research base:** NCVES Batch 02 branch HEAD `6ab7da30f683f078a093132a54020016c2d35bb0`  
**Documents base:** Batch 02 archive branch HEAD `51367aaf85c13baba85ff82a48b89cb10216e3f2`  
**Contract:** `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md`, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`  
**Requirement register:** blob `48ba9c818ce27ba001fef303e790782f726b39fe`  
**Traceability companion:** blob `05ba18d3297d5ca7704c451868cb8a361de22b81`

## 1. Executive conclusion

**Primary group verdict: CONDITIONAL.** All seven principles are defensible, but the current candidate statements do not yet define a complete, testable authorization and assurance model. The main gap is not a missing list of roles. It is the absence of an operational model connecting identities, actors, role assignments, delegation, action permissions, resource scope, decision authority, audit evidence, and independence limitations.

Preliminary per-requirement disposition:

| Requirement | Preliminary verdict | Main issue |
|---|---|---|
| SYS-019 | CONDITIONAL | “Stable actor identity” and minimum privileged-action record need precise semantics. |
| SYS-020 | CONDITIONAL | Permission vocabulary is useful but lacks scope, policy evaluation, deny/revocation semantics and enforcement boundary. |
| SYS-021 | CONDITIONAL | Separation of acceptance authority needs an enforceable state machine and explicit treatment of combined roles/service identities. |
| SYS-022 | CONDITIONAL | Read-only access to the audited baseline needs a technical trust boundary, evidence access rules and challenge channel. |
| SYS-023 | CONDITIONAL | Owner decisions need immutable target revision, scope, decision type, rationale, conditions and effective status. |
| SYS-024 | UNDERSPECIFIED | “Where practical” makes scope and duration bounds discretionary without criteria or exception records. |
| SYS-025 | CONDITIONAL | Disclosure is necessary but not sufficient; threat evaluation, safeguards, recusal and residual-risk reporting are needed. |

No requirement is approved by this research. The contract, register, traceability companion, roadmap and acceptance suite remain unchanged. No implementation or independent audit was performed.

## 2. Source baseline and exact declarations

The seven declarations were read from Contract Rev0.3.0 and cross-checked against the requirement register and traceability companion. The register marks each as `PROPOSED_CANDIDATE`, `PROPOSED`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`, with owner assignment, decomposition, validation plan and change-control record still pending. This status is material: external standards support the design rationale but cannot turn these candidate declarations into approved NCVES requirements.

- **SYS-019:** Every privileged action MUST be attributable to a stable actor identity, role, time, target object, and authorization context.
- **SYS-020:** Read, create, modify, approve, reject, export, delete, and administer permissions MUST be separately expressible.
- **SYS-021:** The research executor MUST NOT grant itself independent acceptance or owner acceptance.
- **SYS-022:** The auditor MUST be able to inspect relevant evidence and challenge conclusions without modifying the audited baseline.
- **SYS-023:** The owner MUST be able to approve, reject, defer, or return a proposed baseline with a recorded rationale.
- **SYS-024:** Role changes and delegation MUST be logged and bounded by scope and duration where practical.
- **SYS-025:** Conflicts of interest, shared authorship, shared credentials, and other independence limitations MUST be disclosed in the review record.

## 3. Research method and sources

Primary-source review focused on official NIST publications, the U.S. Government Accountability Office's 2024 Government Auditing Standards, and the ISO/IEC 27001 official publication page. The source inventory records the actual inspected scope and limitations. NIST publications are U.S. federal guidance/control catalogues; GAO Yellow Book applies to engagements claiming compliance with GAGAS. Neither is automatically binding on NCVES. ISO's public page establishes the standard's scope and edition but does not expose its full normative controls.

### E-01 — NIST SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations
Publisher: NIST. Revision 5; inspected official OSCAL-derived Rev 5.1 controls extract and NIST publication page noting 5.2.0 update (2025).  
URLs:
- https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- https://csrc.nist.gov/CSRC/media/Projects/risk-management/800-53%20Downloads/800-53r5/SP_800-53_v5_1-derived-OSCAL.pdf
Inspected: AC-2, AC-3, AC-5, AC-6, AU-3, AU-8, AU-9, AU-12 control text in the derived extract.  
Supports: account lifecycle and revocation, access enforcement, separation of duties, least privilege, audit record content, time-stamping, protection of audit information, read-only audit access and audit generation.  
Limit: the derivative extract expressly warns that the latest official publication is normative if discrepancies exist; the page identifies later 5.2.0 updates. Do not claim full Rev 5.2.0 control-by-control inspection or NIST compliance. Controls require organization-specific tailoring.

### E-02 — NIST SP 800-162, Guide to Attribute Based Access Control (ABAC) Definition and Considerations
Publisher: NIST. Final update 2019-08-02.  
URL: https://csrc.nist.gov/pubs/sp/800/162/upd2/final  
Inspected: official publication page and ABAC definition; subject, object, operation, environment and policy model.  
Supports: authorization should evaluate subject, object, requested operation and relevant environmental attributes against explicit policy, rather than relying solely on broad role labels.  
Limit: ABAC is a model, not a requirement that NCVES implement a specific product or policy engine.

### E-03 — NIST SP 800-63-4, Digital Identity Guidelines
Publisher: NIST. Final, 2025-07-31.  
URL: https://csrc.nist.gov/pubs/sp/800/63/4/final  
Inspected: official scope and publication history; identity proofing, authentication and federation.  
Supports: distinguish an asserted actor identifier from the assurance of the authentication event and the provenance of a federated identity assertion.  
Limit: federal digital identity guidance; does not decide NCVES role authorization, legal identity requirements for every domain, or acceptance authority.

### E-04 — GAO-24-106786, Government Auditing Standards, 2024 Revision
Publisher: U.S. Government Accountability Office. February 2024.  
URL: https://www.gao.gov/assets/gao-24-106786.pdf  
Inspected: Chapter 3, paragraphs 3.18–3.63 on independence, threats and safeguards.  
Supports: independence is not established by labels or disclosure alone; threats include self-interest, self-review, bias, familiarity, undue influence, management participation and structural conditions; safeguards must be evaluated and ineffective safeguards require declining or terminating an engagement under GAGAS.  
Limit: these are professional requirements for GAGAS engagements, not universally applicable law or an automatic NCVES rule. The threat taxonomy is useful as a design reference, subject to scope tailoring.

### E-05 — ISO/IEC 27001:2022, Information security management systems
Publisher: ISO. Edition 3, October 2022; official page reports one amendment.  
URL: https://www.iso.org/standard/27001  
Inspected: official scope, edition and publication information only.  
Supports: security and privacy controls belong within a risk-managed information-security management system.  
Limit: full normative text was not inspected; no detailed control claim or conformity claim is made.

### E-06 — NIST SP 800-53 AU-3 / AU-9 / AU-8 / AC-5 / AC-6 detailed control text
Publisher: NIST. Same source family as E-01; recorded separately here to preserve exact control-level evidence linkage.  
URL: https://csrc.nist.gov/CSRC/media/Projects/risk-management/800-53%20Downloads/800-53r5/SP_800-53_v5_1-derived-OSCAL.pdf  
Inspected: event type, time, location/source, outcome, associated identity; privacy minimization in audit records; UTC/time granularity; protection from unauthorized modification/deletion; separate audit storage; cryptographic integrity; read-only audit access; separation of duties and least privilege.  
Limit: see E-01; controls are a tailored reference, not a certification claim.

### E-07 — GAO Independence Framework, Government Auditing Standards 2024 Revision
Publisher: U.S. GAO. February 2024.  
URL: https://www.gao.gov/assets/gao-24-106786.pdf  
Inspected: paragraphs 3.30 and 3.59–3.63; threat categories, safeguard effectiveness and consequences of unmitigated impairment.  
Supports: independence limitations should be assessed, mitigated and dispositioned, not merely listed.  
Limit: applies within GAGAS professional context; NCVES should adapt the reasoning, not claim GAGAS compliance.

## 4. Findings by requirement

### 4.1 SYS-019 — Attribution of privileged actions

**Finding:** The requirement's direction is sound but “stable actor identity” is ambiguous. A stable identifier does not prove that the claimed person controlled the session, that a service acted under valid delegation, or that the authorization was correct at the time.

**Recommended decomposition for future owner review:**
- distinguish authenticated principal, effective actor, service/process identity, and “on behalf of” delegator;
- record role/attribute assignments and their source/version at decision time;
- identify action, target object and target revision, scope, authorization decision and policy revision;
- record event time in UTC with stated precision, event source, outcome, correlation/transaction identifier, and relevant session/authentication context;
- record delegation chain and expiry when an actor acts for another;
- protect records against unauthorized modification/deletion and monitor logging failure;
- minimize sensitive data in logs; do not capture full payloads or personal data merely because they might be useful later.

NIST AU-3 supports event type, time, source/location, outcome and associated identities; AU-8 supports explicit timestamp precision; AU-9 supports protection of audit information. NIST also cautions that audit records can create privacy risks. Thus, “log everything” is not a safe interpretation.

**Counterexample:** a log entry saying “admin changed baseline” is insufficient if “admin” is a shared account, the object revision is absent, the policy version is unknown, or the event time cannot be correlated with other evidence.

**Proposed test family:** privileged-action coverage; identity/session attribution; service delegation; stale/revoked identity; clock skew; failed logging; tampering detection; privacy minimization; missing target revision.

### 4.2 SYS-020 — Separately expressible permissions

**Finding:** The permission verbs are a useful starting vocabulary, not a complete authorization model. Permission decisions also require resource scope, object/data classification, action parameters, context, delegation, and policy version.

**Recommended decomposition:**
- represent permissions as subject/principal × action × resource/scope × context × policy;
- distinguish read, create, modify, approve, reject, submit, export, delete, administer, delegate, and audit-log management where those operations exist;
- apply least privilege and default-deny for privileged operations, with explicit exceptions;
- distinguish permission to submit a proposal from permission to approve it;
- make grants revocable and test revocation propagation;
- enforce authorization at the actual execution boundary, not only in the user interface;
- preserve an authorization decision record sufficient to explain allow/deny;
- consider RBAC for stable role groupings and ABAC for resource, classification, task, time, jurisdiction or risk context. Neither model is universally superior; a hybrid may be justified but adds policy complexity.

**Counterexample:** a single “editor” role that can edit a draft, approve it, export protected evidence and administer reviewer access violates the separation that the contract intends.

**Proposed test family:** permission matrix; deny-by-default; cross-project access; object-scope boundary; approval-vs-edit; export restrictions; revocation; time-limited context; policy-version drift; direct API bypass of UI controls.

### 4.3 SYS-021 — No self-acceptance by the research executor

**Finding:** This is a core separation-of-duties invariant. It must apply to the real effective principal and authority chain, not merely compare display names or plugin labels.

**Recommended decomposition:**
- acceptance is a protected state transition, not a free-form status field;
- the executor may prepare, submit, correct and explain a deliverable, but cannot issue the independent-acceptance or owner-acceptance event for its own work;
- enforce the rule at the service/API and persisted-state transition layer;
- resolve combined roles explicitly. Where a person legitimately holds multiple roles in a small project, the system must not silently treat the same person as independent from themselves;
- service accounts and automated agents must not inherit owner or auditor authority through broad administrative privileges;
- record any emergency override separately, with an authorized approver, scope, expiry and rationale; an override must not be relabelled independent acceptance.

**Counterexample:** an executor submits a report and a second account controlled by the same person approves it. Different account names do not establish separation.

**Proposed test family:** same principal across roles; shared credential; delegated acceptance; service-account privilege escalation; API state-transition bypass; approval after role revocation; emergency override; owner acceptance actor mismatch.

### 4.4 SYS-022 — Auditor access without baseline modification

**Finding:** “Read-only by default” is not enough unless the technical boundary is defined. The auditor needs sufficient access to source evidence and the exact baseline, but should not have write authority over the target baseline or its audit trail.

**Recommended decomposition:**
- pin the audited baseline by repository, branch/ref, commit SHA, artifact digests and relevant configuration;
- provide a read-only view or independently materialized evidence snapshot;
- place auditor findings, notes and challenge artifacts in a separate review namespace/repository/branch;
- separate permission to comment/challenge from permission to alter the target;
- protect audit logs and evidence custody from the audited executor's unilateral modification;
- define access request, denial, missing-evidence, confidentiality and retention paths;
- disclose if the auditor cannot inspect relevant primary evidence or relies on engineer-produced extracts.

**Counterexample:** an auditor has read-only GitHub repository access but depends on a generated report chosen by the engineer and cannot inspect the source or test evidence. This is read-only, but not meaningful evidence access.

**Proposed test family:** baseline mutation denied; reviewer can read all in-scope evidence; reviewer can create separate findings; snapshot integrity; stale-ref detection; audit-log protection; evidence-access denial disclosure; unauthorized export prevention.

### 4.5 SYS-023 — Owner decision and rationale

**Finding:** The four decision verbs are appropriate but the target and semantics of a decision must be explicit. A generic “approved” comment is not a durable decision record.

**Recommended decision record:**
- owner identity and authority basis;
- exact target baseline/revision and digest;
- decision type: approve, reject, defer, return;
- scope and affected requirements/artifacts;
- rationale and evidence considered;
- conditions, limitations, expiry or review trigger where relevant;
- effective timestamp and applicable policy/contract revision;
- links to superseded decisions and the resulting state transition.

Approval must be explicit. Silence, elapsed time, green CI, merge, or an engineer's “ready” status must not be interpreted as owner acceptance unless an explicitly approved governance rule says so. Conversely, owner approval of a baseline should not automatically authorize every future operational action or waive independent verification.

**Counterexample:** “Approved” without a commit SHA can be misapplied to a later revision that the owner never reviewed.

**Proposed test family:** exact revision binding; each decision verb; missing rationale; stale baseline; conditional approval; superseding decision; silence/no-response; unauthorized actor; approval of one artifact mistakenly propagating to another.

### 4.6 SYS-024 — Role changes and delegation

**Finding:** The phrase “where practical” is the weakest and least testable qualifier in this group. It allows duration and scope limits to be omitted without defining when omission is acceptable.

**Recommended decomposition:**
- every grant/change/revocation records grantor, grantee, role, permitted actions, resource scope, purpose, effective time, expiry, delegation rights, conditions and rationale;
- default to time-bounded grants for elevated privileges; persistent grants require documented justification and periodic review;
- prohibit onward delegation unless expressly allowed and bounded;
- constrain delegated authority to no more than the grantor's own authority and scope;
- propagate revocation to active sessions/tokens and downstream services within a defined interval;
- provide emergency/break-glass access with a narrow scope, expiry, alerting and post-event review;
- require a documented exception when duration or scope cannot be bounded, including compensating safeguards and a review date.

**Counterexample:** an administrator grants a reviewer permanent access to all projects “temporarily” and no expiry/review event exists.

**Proposed test family:** expiry enforcement; scope escalation; delegation chain; revocation propagation; role reassignment; emergency grant; periodic review; missing exception rationale; stale role cache.

### 4.7 SYS-025 — Conflicts of interest and independence limitations

**Finding:** Disclosure is necessary but not sufficient. A disclosed conflict may still make the review unsuitable. The requirement needs a process to evaluate threats, apply safeguards, and determine whether the reviewer must recuse or the review must be described as limited/non-independent.

**Threat dimensions worth recording:**
- self-review or prior authorship of the subject work;
- shared assumptions, requirements interpretation, expected results, fixtures or oracle construction;
- shared source datasets, model/provider, training material, prompts, tools, execution environment or credentials;
- financial, employment, contractual, personal or organizational interests;
- management participation, reporting-line pressure, incentives, funding dependence or restrictions on reporting;
- common evidence custody or control over the target system;
- inability to inspect primary evidence or reproduce critical observations.

**Recommended disposition model:** disclosed → threat assessed → safeguards selected → residual threat evaluated → accept assignment / restrict scope / add independent reviewer / recuse / decline. The record should identify who made this determination and on what evidence.

GAO's 2024 Yellow Book distinguishes independence of mind and appearance and identifies self-interest, self-review, bias, familiarity, undue influence, management-participation and structural threats. It requires effective safeguards for GAGAS engagements; if unacceptable impairment remains, the auditor should decline or terminate. This is a useful rigorous reference, but NCVES must not claim GAGAS compliance unless its full applicability requirements are met.

**Critical distinction:** shared credentials are not merely a conflict disclosure issue. They undermine reliable attribution under SYS-019 and can defeat access separation under SYS-020/021. They should be treated as an identity/accountability defect, not cured by adding a note to the review report.

**Proposed test family:** self-review disclosure; common model/data/fixture/logic; shared credentials; common administration; financial/familiarity/management threats; safeguards effectiveness; recusal; residual-threat statement; false independence claim.

## 5. Cross-requirement architecture and dependency model

These requirements form a connected authorization and assurance chain:

1. SYS-019 establishes who actually acted and what occurred.
2. SYS-020 determines whether that actor was authorized for that action on that object in that context.
3. SYS-024 controls how authority is granted, delegated, bounded, changed and revoked.
4. SYS-021 prevents the executor from crossing into independent or owner acceptance.
5. SYS-022 provides a separate review boundary and evidence access without baseline mutation.
6. SYS-025 assesses whether the reviewer's independence is impaired or limited.
7. SYS-023 records the owner's explicit decision against an exact baseline.

This is not a strictly linear sequence. SYS-019 and SYS-024 support the evidence needed to verify SYS-020; SYS-020 enforces SYS-021 and SYS-022; SYS-025 qualifies the assurance status of SYS-022; SYS-023 consumes the resulting evidence and review record.

**Design implication:** avoid implementing seven isolated role features. A single coherent authorization/decision model is needed, with independently testable controls. However, do not collapse all seven requirements into one broad “RBAC” feature: identity attribution, permission evaluation, acceptance authority, read-only review, owner decision recording, delegation lifecycle and independence assessment are distinct obligations.

## 6. Important counterexamples and limitations

- Different usernames do not prove different people or independent control.
- Different plugin names do not prove different models, custodians, environments, credentials or evidence sources.
- Read-only access to a summary is not equivalent to access to primary evidence.
- A disclosed conflict is not automatically an acceptable conflict.
- A second approval click is not separation of duties if both approvals are controlled by the same principal.
- A role label does not prove current authentication or authorization.
- A time-bounded role is not safe if its token or delegated child grant remains active after expiry.
- An owner decision without immutable target identity can be misapplied.
- Full audit logging can create privacy and confidentiality risks; minimum necessary evidence should be captured.
- Strict separation of duties may be impractical in a small team. The correct response is an explicit limitation and compensating review, not a false claim of independence.

## 7. Proposed acceptance-test families (not executed)

The tests listed under each requirement are candidate families only. They are not a validated acceptance suite, and no test was run during this research. Future test cases should include positive, negative, boundary, adversarial and recovery scenarios, with independent expected results and exact baseline pinning.

Minimum integrated scenarios:
- executor cannot approve its own work through UI, API, service identity or delegated account;
- auditor can inspect primary evidence and publish challenge findings but cannot modify the pinned baseline or audit trail;
- owner can issue all four decision types against an exact revision and rationale;
- expired/revoked/out-of-scope grants fail closed;
- every privileged operation has attributable event records, including failed and denied operations;
- shared credentials or common-mode review dependencies prevent an unqualified independence claim;
- a compromised administrator cannot silently rewrite or delete the only audit evidence;
- logging failure produces an explicit degraded/blocked state rather than a false success.

## 8. Verdict and conditions for reconsideration

**Primary verdict: CONDITIONAL.**

The seven candidate requirements should remain separate but be developed as one coherent control architecture. Before approval, the owner and domain reviewers should require:
1. a glossary distinguishing principal, actor, effective actor, service identity, role, attribute, permission, delegation, decision authority and reviewer independence;
2. a policy model for subject/action/resource/context, including deny, expiry, revocation and enforcement semantics;
3. a protected decision-state machine for submit, review, test, verify, independent acceptance and owner acceptance;
4. a pinned-baseline and auditor-evidence access model;
5. an owner-decision record schema;
6. a role/delegation lifecycle with default bounds and explicit exception handling;
7. an independence threat/safeguard assessment model;
8. integrated acceptance tests with independent oracles.

The verdict could improve if those models and tests are specified and shown to work against the same immutable baseline. It should worsen if the implementation relies on UI-only restrictions, shared accounts, engineer-controlled audit evidence, or role names as substitutes for identity and independence.

## 9. Governance disposition

- Contract Rev0.3.0: unchanged.
- Requirement register Rev0.1.0 DRAFT: unchanged.
- Traceability companion Rev0.3.0: unchanged.
- Universal Roadmap Rev1.2.0: unchanged.
- Requirements SYS-019–SYS-025: remain candidate/proposed; no approval implied.
- Acceptance tests: proposed only; NOT EXECUTED.
- Implementation: NOT STARTED.
- Independent audit: NOT EXECUTED, per owner instruction.
- PR, merge, release and main-branch changes: NOT PERFORMED.
- Owner decisions: none created or approved.

## 10. Research conclusion

The strongest result of this batch is that role separation cannot be proven by role names or a permission table alone. It requires identity assurance, policy enforcement, immutable decision records, controlled delegation, protected evidence access and an explicit independence assessment. The current declarations point in the right direction, but SYS-024 is underspecified and the other six need testable semantics before they are implementation-ready.

**Status:** PRELIMINARY RESEARCH COMPLETE / CONDITIONAL / OWNER REVIEW REQUIRED.
