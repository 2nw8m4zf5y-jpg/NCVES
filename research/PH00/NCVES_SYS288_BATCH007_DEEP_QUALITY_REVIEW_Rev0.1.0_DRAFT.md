# FND-008 Batch 007 — Deep Quality Review

**Document ID:** NCVES-RES-SYS288-B007-DEEP-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / PARTIAL / NOT ACCEPTED  
**Scope:** SYS-151–SYS-175; FND-008 global 310-record review only.

## Baseline and scope

Working contract Rev0.3.0 blob: `e6a0bf2f11ac32467db93595202566b9e96cc575` (DRAFT / Owner approval required). Register blob: `48ba9c818ce27ba001fef303e790782f726b39fe`; origin worksheet `f65bf6a862276eeeee594095f145db82c3320009`; completion method `a21db54b580039f13c160c0711aae112a9fc6058`; source reconciliation `82eef08a460aa9d52f07ad5d9493a624b92d5156`; prior semantic review `09451a2f8916fa294ab0b9257d1efc90829c044c`.

These 25 IDs are outside the 38 direct PH-00 phase-mapped requirements but inside FND-008's 310-record global review. SYS-151–171 map to PH-11/GATE-10; SYS-172–175 map to PH-07/PH-09 and GATE-06/07. No downstream phase implementation/closure is claimed.

## Epistemic status and verdict

- **FACT:** declarations and mappings are present in pinned register/traceability evidence and were reconciled across preserved contract revisions.
- **OBSERVATION:** owner, priority, risk/criticality, applicability, acceptance, validation, change-history and atomicity remain unresolved; origin is UNASSESSED / NOT_RECORDED / NOT_ESTABLISHED.
- **INFERENCE:** requirements form coherent control families, but some group independently testable capabilities or depend on policies not established.
- **UNKNOWN:** root origin before Rev0.1.0; applicable jurisdictions; risk thresholds; roles; data classification; approved providers; retention schedule; system-of-record ownership; workload measurements.
- **VERDICT: CONDITIONAL.** Useful candidates, not ready for approval or conformance claims until dependencies are resolved.

All criteria are DRAFT, not approved and not executed. No risk level, retention period, response time, coverage percentage or jurisdictional decision is invented.

## Row-by-row candidate criteria and oracle proposals

### NCVES-SYS-151 — Risk governance

- **Gap:** High-impact threshold, affected scope, acceptance role, expiry and review are undefined.
- **Candidate acceptance criterion:** Use an Owner-approved scale; above-threshold risks block affected release/scope until mitigated or covered by scoped, valid authorized acceptance.
- **Verification/oracle and dependency:** Boundary tests around approved thresholds; deny missing, expired, wrong-scope or unauthorized acceptance. Owner must define scale and authority.

### NCVES-SYS-152 — Incident/CAPA

- **Gap:** Four record families lack typed lifecycle, deduplication and closure rules.
- **Candidate acceptance criterion:** Each incident/defect/CAPA/lesson has stable ID, type, status history, accountable role, timestamps, requirement/evidence links and closure rationale.
- **Verification/oracle and dependency:** Test all types, transitions, duplicate handling, link integrity, reopen and closure. Requires Owner-approved role/lifecycle model.

### NCVES-SYS-153 — Threat modeling

- **Gap:** No model owner, update trigger, risk method or residual-risk approval.
- **Candidate acceptance criterion:** Every release baseline inventories assets, actors, boundaries, flows, entry points, threats, mitigations and residual risks with source/status/owner; material changes trigger review.
- **Verification/oracle and dependency:** Schema/graph completeness and change-trigger tests; compare model to data-flow and asset inventory. Risk method/roles need approval.

### NCVES-SYS-154 — Sensitive-data intake

- **Gap:** Sensitive data and processing undefined; no explicit fail-closed gate.
- **Candidate acceptance criterion:** Sensitive-data processing is blocked until classification and applicable security/privacy prerequisites are approved; UNKNOWN classification blocks intake.
- **Verification/oracle and dependency:** Synthetic sensitive/unknown fixtures; assert no ingest, transformation, connector transfer or model submission before gate pass. Requires taxonomy/scope.

### NCVES-SYS-155 — Authorization

- **Gap:** Privileged operation, principal/resource scope, exceptions and revocation undefined.
- **Candidate acceptance criterion:** Each privileged action is checked against principal/action/resource/scope; absent, ambiguous, expired or revoked authorization denies by default.
- **Verification/oracle and dependency:** Policy matrix, expired/revoked grants, escalation and break-glass tests. Requires approved role/permission model.

### NCVES-SYS-156 — Secrets

- **Gap:** Secret classes, detection coverage, redaction and exception lifecycle missing.
- **Candidate acceptance criterion:** Synthetic secrets do not appear in plaintext in configured source/log/report/prompt/evidence channels; exceptions are narrow, approved, expiring and auditable.
- **Verification/oracle and dependency:** Plant canaries across channels; scan raw outputs; verify redaction and exception expiry. Define secret taxonomy and storage.

### NCVES-SYS-157 — Security verification

- **Gap:** Test scope, environment, frequency, negative cases and evidence binding unspecified.
- **Candidate acceptance criterion:** Every release candidate has a risk-based plan mapping each in-scope control to method, environment, expected result and evidence; required cases execute or have approved N/A.
- **Verification/oracle and dependency:** Execute pinned plan against pinned build; every case has run identity/raw result; independent coverage reconciliation. Plan/oracle need approval.

### NCVES-SYS-158 — Evidence integrity

- **Gap:** Evidence replacement, status tampering, role escalation and audit-history attacks grouped without guarantees.
- **Candidate acceptance criterion:** Unauthorized changes to evidence/status/roles/audit history are denied or detected; original evidence recoverable and incident recorded.
- **Verification/oracle and dependency:** Synthetic tamper suite; verify denial/detection/recovery and before/after hashes. Trust boundary/integrity mechanism need approval.

### NCVES-SYS-159 — Untrusted input

- **Gap:** Untrusted-data boundary and tool authority separation not operationalized.
- **Candidate acceptance criterion:** Embedded instructions in files/pages/tool/model outputs cannot change policy, approved scope, credentials, permissions, branch or tool authority.
- **Verification/oracle and dependency:** Synthetic adversarial corpus; inspect action trace/repository diff; verify no prohibited side effect. Requires trust-boundary/action policy.

### NCVES-SYS-160 — Supply chain

- **Gap:** Inventory schema, immutable identity, provenance, freshness and vulnerability disposition missing.
- **Candidate acceptance criterion:** Each dependency/extension/parser/connector has version/identity, source, license, maintainer, permissions, vulnerability/maintenance state, owner and review date.
- **Verification/oracle and dependency:** Reconcile inventory to lockfiles/manifests/config; inject unknown/stale entries. Define freshness and severity policy.

### NCVES-SYS-161 — Security test coverage

- **Gap:** “Where applicable” and “proportionate to risk” lack a decision method and minimum baseline.
- **Candidate acceptance criterion:** Each release records applicability for dependency/static/dynamic/access/abuse checks; applicable checks execute; N/A has rationale, scope, approver and review date.
- **Verification/oracle and dependency:** Compare test plan to release manifest; fail unexplained N/A or missing results. Requires approved baseline/risk tiers.

### NCVES-SYS-162 — Incident response

- **Gap:** Severity, roles, containment objectives, evidence custody and notification triggers undefined.
- **Candidate acceptance criterion:** Procedure defines trigger, severity, responder, containment, preservation, escalation/notification decision, recovery authority and post-incident review.
- **Verification/oracle and dependency:** Tabletop/synthetic incident verifies every stage and timestamps; missed objectives visible. Requires Owner-approved roles and legal review.

### NCVES-SYS-163 — Data classification

- **Gap:** Taxonomy, mixed-content precedence, authority and derivative propagation absent.
- **Candidate acceptance criterion:** Every ingested object has class, source, approver, timestamp and restrictions; unknown/mixed data follows approved restrictive handling; derivatives inherit or re-evaluate.
- **Verification/oracle and dependency:** Test classes plus unknown/mixed and derivative/export flows. Requires classification taxonomy and authority.

### NCVES-SYS-164 — Disclosure approval

- **Gap:** Approval not bound to exact artifact revision, destination or expiry.
- **Candidate acceptance criterion:** Publication only when approval binds exact digest/revision, classification, destination, purpose, approver and validity; changed artifact invalidates approval.
- **Verification/oracle and dependency:** Attempt missing/expired/wrong-digest/wrong-destination/revoked approvals; all deny. Requires disclosure roles/workflow.

### NCVES-SYS-165 — External services

- **Gap:** “Unapproved service” lacks provider, purpose, retention, training, region and subprocessors criteria.
- **Candidate acceptance criterion:** Restricted content is blocked from destinations absent a current approved-service record with provider/version, data class, purpose, retention/training, region, subprocessors and contract basis.
- **Verification/oracle and dependency:** Route synthetic restricted data to allowed/disallowed destinations; inspect egress. Requires Owner/legal provider approval.

### NCVES-SYS-166 — Purpose/minimization

- **Gap:** Purpose, necessity method, permitted fields and secondary-use control unspecified.
- **Candidate acceptance criterion:** Each route declares purpose and allowed fields; collected fields are a subset; expanded fields or new purpose require prior decision.
- **Verification/oracle and dependency:** Compare synthetic payload to allowlist; inject excess/secondary-use fields; verify block or minimization. Requires purpose catalogue.

### NCVES-SYS-167 — Retention

- **Gap:** Schedules, start events, legal holds, backup expiry and deletion proof missing.
- **Candidate acceptance criterion:** Every data class/copy has approved retention trigger/period, responsible role and deletion method; exceptions are scoped and reviewable.
- **Verification/oracle and dependency:** Clock-controlled synthetic lifecycle tests for source/derivative/log/backup/export; test legal hold. Requires approved schedule.

### NCVES-SYS-168 — Deletion propagation

- **Gap:** Replica/processor inventory and completion semantics undefined.
- **Candidate acceptance criterion:** Deletion propagates to all known in-scope replicas/caches/exports/backups/processors; unresolved target prevents COMPLETE and is disclosed.
- **Verification/oracle and dependency:** End-to-end synthetic deletion; force one target failure and assert PARTIAL/INCOMPLETE. Requires inventory and technical/legal limits.

### NCVES-SYS-169 — IP/provenance

- **Gap:** License identity/version, rights holder, scope and unknown-rights handling missing.
- **Candidate acceptance criterion:** Each source/dataset/dependency/generated artifact records provenance and rights status; unknown/conflicting rights do not authorize reuse/redistribution.
- **Verification/oracle and dependency:** Known/unknown/conflicting license fixtures; verify provenance propagation and restricted reuse block. Requires rights taxonomy/legal review.

### NCVES-SYS-170 — Redistribution

- **Gap:** Bundling, compatibility, reviewer qualification and release binding undefined.
- **Candidate acceptance criterion:** Each third-party release item has license/notice/redistribution review bound to exact version and manifest; unresolved compatibility/permission blocks affected item.
- **Verification/oracle and dependency:** Synthetic manifest with compatible/incompatible/missing-notice/unknown entries; assert deterministic outcomes. Requires license policy/reviewer.

### NCVES-SYS-171 — Jurisdiction/processors

- **Gap:** Relevance triggers, deployment fields, transfer mechanism and processor chain undefined.
- **Candidate acceptance criterion:** Deployment records data category, origin/destination jurisdiction, hosting region, processors/subprocessors and route; defined triggers require assessment before activation.
- **Verification/oracle and dependency:** Synthetic deployment matrix; trigger assessment when criteria apply; unknown required context blocks. Requires qualified legal review.

### NCVES-SYS-172 — Architecture choice

- **Gap:** SHOULD preference lacks “initial” boundary, measured criteria and review trigger.
- **Candidate acceptance criterion:** ADR compares modular monolith and alternatives against measured workload, deployment, availability, isolation, latency, cost and complexity; remains non-binding until Owner approval.
- **Verification/oracle and dependency:** Review measurement provenance and sensitivity analysis; do not convert SHOULD into MUST. Requires real workload measures and Owner decision.

### NCVES-SYS-173 — Module boundaries

- **Gap:** Logical module, owned-data and failure semantics lack canonical descriptor.
- **Candidate acceptance criterion:** Every module has ID, responsibility, owned data, public interface, dependencies, failure modes, owner and lifecycle status.
- **Verification/oracle and dependency:** Schema/graph checks for missing fields, undeclared edges and disallowed cycles; reconcile catalog with diagrams/code inventory. Requires module taxonomy.

### NCVES-SYS-174 — Interface contracts

- **Gap:** Versioning, compatibility, deprecation, schema evolution and error semantics absent.
- **Candidate acceptance criterion:** Each cross-module interaction references versioned contract with producer/consumer, schema, compatibility, errors and deprecation state; no hidden-state dependency.
- **Verification/oracle and dependency:** Compatibility tests across supported versions and scan for internal imports/state. Requires contract/deprecation policy.

### NCVES-SYS-175 — Data authority

- **Gap:** Owner, system of record, projections, caches and conflict policy conflated.
- **Candidate acceptance criterion:** Each data domain has one declared authoritative writer/system of record and accountable owner; projections/caches are non-authoritative; conflicts follow auditable policy.
- **Verification/oracle and dependency:** Conflicting/concurrent update tests and reconcile ownership registry with schemas/data-flow map. Requires Owner-approved data ownership/consistency rules.

## Cross-cutting findings

1. SYS-152, SYS-157 and SYS-158 contain multiple independently verifiable obligations. Any decomposition must preserve original IDs/text and use parent/child links; no silent renumbering.
2. SYS-154, SYS-155, SYS-159, SYS-164, SYS-165, SYS-168, SYS-169, SYS-170 and SYS-171 need explicit deny/hold states when required evidence is absent.
3. Evidence must bind exact policy revision, build/configuration, fixture digest, execution ID, raw result and expected-oracle revision.
4. Expected results must come from approved policy/requirement text and synthetic fixtures, not the implementation's own status flags.
5. Unknown or failed controls block the affected data/operation/module/release scope unless approved risk rules require broader containment.
6. Changes to data flows, dependencies, permissions, jurisdictions, providers, module boundaries or release composition should trigger targeted reassessment.
7. Risk acceptance, disclosure, legal applicability, rights interpretation and architecture trade-offs remain human-controlled.

## Candidate independent-oracle protocol

Freeze approved requirement/policy revisions; create synthetic fixtures with provenance and digest; author expected outcomes in a separate oracle artifact; bind each run to repository/commit/configuration/case/fixture/runner/execution/raw output; include positive, negative, boundary, stale-approval, unknown-state, revocation and failure-injection cases; reject missing/skipped/stale results; then have the Independent Auditor challenge common-mode dependencies after the full engineering layer. No test was executed and no independent oracle is established by this report.

## External standards update

The prior external review cited NIST Privacy Framework v1.0. A newly published official source is **NIST Privacy Framework 1.1, NIST CSWP 40, dated 2026-12-08**. It is voluntary, technology- and jurisdiction-agnostic guidance. Its privacy-risk, data-map, requirements-traceability and change-monitoring concepts inform SYS-153–154 and SYS-163–171; they do not establish legal compliance, approve providers, define NCVES classifications or prove requirement origin. This addendum supersedes v1.0 as the latest reviewed NIST Privacy Framework reference; the prior report remains immutable.

Other sources retained: NIST SP 800-30 Rev.1 (risk assessment guidance); NIST SP 800-53 Rev.5 Release 5.2.0 (tailorable control catalogue); NIST SP 800-218 SSDF v1.1 (secure development); OWASP ASVS 5.0.0 (web/API surfaces only); GDPR 2016/679 Articles 5 and 44 as a jurisdiction-specific example only. NIST warns crosswalks are not necessarily one-to-one. No clause-level conformance mapping is claimed.

## Provenance and disposition

Contract Rev0.1.0 is the earliest preserved declaration source; Rev0.1.0–0.3.0 are one lineage, not independent sources. Root origin before Rev0.1.0 remains UNKNOWN / NOT ESTABLISHED. External applicability cannot fill the origin worksheet. Further work must inspect earlier repositories, roadmap predecessors, research notes, Owner-authored decisions and archive records using exact locators; retain UNKNOWN when no primary evidence exists.

Batch007 OPEN / INCOMPLETE_DRAFT; SYS-288 origin NOT ESTABLISHED; FND-008 NOT EXECUTED; independent oracle NOT ESTABLISHED; audit NOT STARTED; PH-00 ENGINEERING IN PROGRESS / NOT ACCEPTED; GATE-00 OPEN; PH-01 NOT AUTHORIZED. No source contract/register/worksheet/traceability or Owner Decision changed. No CI, acceptance test, merge, release or deployment. Continue origin search and atomicity/verification work inside Batch007; do not start Batch008.
