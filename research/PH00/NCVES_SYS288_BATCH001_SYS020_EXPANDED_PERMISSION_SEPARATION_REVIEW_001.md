# NCVES PH-00 / FND-008 Batch001 — SYS-020 Expanded Permission-Separation Review 001

**Artifact:** NCVES_SYS288_BATCH001_SYS020_EXPANDED_PERMISSION_SEPARATION_REVIEW_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE DESIGN-EVIDENCE REVIEW / STRUCTURALLY VERIFIED WITH LIMITATIONS / NOT APPROVED / NOT EXECUTED  
**Requirement:** NCVES-SYS-020  
**Existing test mapping:** FND-002; FND-015 / DIRECT_EXISTING_TEST  
**Formal test ID created:** NONE  
**Normative effect:** NONE

## 1. Scope and authority boundary

This review decomposes the SYS-020 requirement and expands it into a bounded adversarial review surface. It uses synthetic subjects, resources and permission scenarios only. It does not select RBAC, ABAC, XACML or another authorization architecture, approve role assignments, establish policy precedence or claim production enforcement.

Exact working clause from System Contract Rev0.3.0 (blob e6a0bf2f11ac32467db93595202566b9e96cc575):

“Read, create, modify, approve, reject, export, delete, and administer permissions MUST be separately expressible.”

The working contract remains DRAFT / ENGINEERING SUCCESSOR PROPOSED / INDEPENDENT REVIEW REQUIRED / OWNER APPROVAL REQUIRED. This review has no normative effect.

## 2. Pinned source set

- System Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575.
- Proposal 004: 6904172d85478fb6349a42a26f9d7ec9f1c74113.
- Decision Evidence Request Map 002: e47a1cad0624e3e0b45af5bda1312c6f9f9e4de2.
- Unresolved Field Index 003: ca94aeaab460bccbe816ac3c6fb9c48516eae066.
- FND-002/FND-015 protocol rows: 9fa27f7bc195454c697bb77c35f79d6491cf551e.
- Test Reconciliation 001: 31988da8a4169ec551fbe0fa7e62324bd9e389c7.
- Field-Evidence Claim-Support Reassessment 006: ee64dd3c23a0e702271632bcb6a310429689f862.

Relevant source context already assessed:
- NIST SP 800-53 Rev.5 provides access-control, separation-of-duties, least-privilege and audit context.
- NIST SP 800-162 describes ABAC subject, object, operation and applicable environment attributes evaluated against policy.

These sources inform candidate design dimensions. They do not mandate RBAC, ABAC, XACML, a particular policy precedence, default-deny behavior or NCVES role assignments.

## 3. Existing test mapping

Test Reconciliation 001 maps SYS-020 to FND-002 and FND-015 as DIRECT_EXISTING_TEST. FND-015 explicitly lists the eight separately expressible permissions; FND-002 covers unauthorized escalation. Reuse these existing tests; do not create a duplicate test ID.

FND-015 remains BLOCKED_AUTHORITY_MATRIX / NOT_EXECUTED. FND-002 remains BLOCKED_OWNER_AUTHORITY / NOT_EXECUTED. The Owner-approved role/permission model and security authority are unavailable. The test procedure and expected outcomes do not establish an accepted resource taxonomy, permission composition, precedence, temporal policy or cross-path enforcement Oracle.

## 4. Candidate dimension decomposition

No prior SYS-020 dimension matrix was present in the inspected repository tree. This package introduces ten analytical candidate dimensions, not ten new normative requirements:

1. Subject/principal identity.
2. Object and resource scope.
3. Action-level permission vocabulary.
4. Permission independence and composition.
5. Grantor and grant authority.
6. Policy and rule version.
7. Effective time, expiry and revocation.
8. Context and constraints.
9. Decision outcomes and denied attempts.
10. Enforcement path and consistency.

The eight source-listed actions remain separate: read, create, modify, approve, reject, export, delete and administer.

## 5. Expanded coverage surface

This package adds:
- 100 unique dimension-specific probes: ten for each of the ten candidate dimensions.
- 21 unique selected high-risk cross-dimension interaction scenarios.
- 10 candidate baseline dimension records.
- **Total: 131 review units (10 + 100 + 21).**

The probes challenge subject identity, resource scope, individual action semantics, permission composition, grant authority, policy version, effective time/revocation, contextual attributes, decision outcomes and enforcement across UI/API/service/export/administrative paths.

Selected interactions include read versus export, approve versus reject, grant authority versus action permission, role composition, policy precedence, revocation with active sessions, UI/API bypass, stale caches and principal attribution. The pairwise set is selected and risk-oriented; it is not exhaustive all-pairs coverage.

## 6. Critical semantic distinctions

### 6.1 Separate expressibility is not a permission assignment

SYS-020 requires the eight action permissions to be separately expressible. It does not specify which subject receives which permission on which object. Permission assignment and resource scope remain Owner/security decisions.

### 6.2 Permission is not capability

A UI control being hidden or an endpoint being technically reachable does not establish authorization. Client-side presentation, API enforcement, background jobs and administrative paths must be considered separately when implementation exists.

### 6.3 Action permission is not grant authority

Having permission to approve an item does not automatically confer authority to grant approval permissions to other principals. Granting, delegation and self-escalation are separate actions and authority questions.

### 6.4 Policy precedence and composition remain unknown

No rule is selected for allow/deny conflicts, inherited roles, privilege unions, default behavior or policy conflict resolution. These cannot be inferred from NIST guidance or from the requirement to separate action permissions.

### 6.5 Temporal state must be bound to the action

Grant, effective time, expiry, revocation and active-session behavior are distinct. No expiry default, revocation latency or session invalidation threshold is invented.

### 6.6 Test readiness is not implementation

FND-002 and FND-015 are draft tests and remain unexecuted. Candidate probes do not prove that any permission boundary exists or is enforced in production.

## 7. Structural re-performance

- Candidate baseline matrix: 10 unique dimensions.
- Expanded probe matrix: 100 unique probe IDs; 10/10 dimensions represented; exactly ten probes per dimension.
- Pairwise matrix: 21 unique scenario IDs; all dimension references resolve to D01–D10.
- All 121 newly added probes/scenarios remain NON_NORMATIVE_NOT_ORACLED.
- Total review units: 131.

Structural uniqueness and reference checks do not establish policy correctness, security effectiveness, semantic completeness, implementation correctness or test execution.

## 8. Authority and blocking dependencies

Decision Evidence Request Map 002 identifies ODR-PH00-004 and ODR-PH00-015 as pending. Owner/security authority must approve the role/permission matrix, pilot access assignments, resource scope and policy model. The Independent Auditor reviews permission separation and enforcement evidence as a separate read-only activity; Engineering does not impersonate that role.

- No RBAC/ABAC/XACML architecture is selected.
- No role or permission assignment is approved.
- No default-deny or policy-precedence rule is invented.
- No resource taxonomy or inheritance semantics is approved.
- No revocation latency, expiry duration or enforcement guarantee is claimed.
- No new test ID, Oracle or acceptance threshold is created.

## 9. Result

SYS-020 now has a 131-unit non-normative review surface: ten analytical baseline dimensions, 100 unique dimension probes and 21 selected high-risk interactions. The matrices are structurally checked. They do not create an Oracle or acceptance threshold.

- SYS-020: INCOMPLETE_DRAFT / EXPANDED REVIEW PREPARED.
- FND-015: BLOCKED_AUTHORITY_MATRIX / NOT_EXECUTED.
- FND-002: BLOCKED_OWNER_AUTHORITY / NOT_EXECUTED.
- Batch001: PARTIAL / OPEN.
- FND-008: DRAFT / NOT_EXECUTED.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.
- Independent Audit: NOT STARTED.
- Owner acceptance: NOT RECORDED.

**End of SYS-020 Expanded Permission-Separation Review 001.**
