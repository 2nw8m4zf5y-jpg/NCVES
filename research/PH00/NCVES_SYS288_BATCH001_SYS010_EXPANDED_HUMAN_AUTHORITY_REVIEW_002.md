# NCVES PH-00 / FND-008 Batch001 — SYS-010 Expanded Human-Authority Boundary Review 002

**Artifact:** NCVES_SYS288_BATCH001_SYS010_EXPANDED_HUMAN_AUTHORITY_REVIEW_002  
**Date:** 2026-12-29  
**Session:** NCVES-SESSION-20261229-CONTINUATION-04  
**Status:** EXPANDED NON-NORMATIVE GOVERNANCE REVIEW / STRUCTURALLY VERIFIED WITH LIMITATIONS / NOT APPROVED / NOT EXECUTED  
**Existing test mapping:** FND-015 / PARTIAL_EXISTING_TEST  
**Normative effect:** NONE

## 1. Scope and authority

System Contract Rev0.3.0 (blob e6a0bf2f11ac32467db93595202566b9e96cc575; DRAFT / PROPOSED ONLY) states:

“Owner-controlled decisions and professional judgments MUST remain with authorized humans unless an explicitly approved governance model defines otherwise.”

Test Reconciliation 001 maps SYS-010 to FND-015 / PARTIAL_EXISTING_TEST. FND-015 covers role granularity, delegation and self-acceptance, but does not fully specify human professional-judgment boundaries. The reconciliation requires retaining a distinct human-authority scenario within FND-015; do not infer role/competence policy or create a duplicate test.

ODR-PH00-004, ODR-PH00-012 and ODR-PH00-015 remain pending. No human appointment, authority grant, competence standard, delegation or exception is approved by this review.

## 2. Pinned sources

- Human Authority Boundary Analysis 001: ebbc6d7f2f9a6da95eb02c57d191662b922813b0.
- Human Authority Boundary Matrix 001: 135ed7ce573326f3e5d9126af9c677b6ffa92c0c.
- Test Reconciliation 001: 31988da8a4169ec551fbe0fa7e62324bd9e389c7.
- Product Charter DRAFT: a633b153ccd51b480727f40842fe5274bb0ead5a.
- Conceptual Data Model Rev0.1.0 DRAFT: c1d5bc0baaae3d0bb7562f208e8922754dc82f45.
- Initial Threat Model Rev0.2.0 DRAFT: ecdb1b1ce8832273929b1711b37aa9486cb73c68.
- Claim-Support Reassessment 004: 597b111afd69ac0ef26912effa7a8058cd981e85.

NIST SP 800-53, NIST AI RMF and W3C PROV-DM provide contextual guidance on separation of duties, least privilege, actors and attribution. They do not appoint NCVES humans, establish professional competence, or grant decision authority.

## 3. Baseline 14-dimension re-performance

The existing authority-boundary matrix contains 14 unique dimensions. The exact CSV header uses the status column; the first checker attempt incorrectly expected separate approval_status and execution_status columns. The checker was corrected to validate the actual schema. Re-read result: 14/14 unique dimensions; no row has status APPROVED. The status vocabulary includes PENDING_OWNER_DECISION, DRAFT_ROLE_LABELS_ONLY, PARTIAL_DRAFT, NOT_SPECIFIED, SECURITY_CONTEXT_ONLY, UNKNOWN, NOT_APPROVED, DRAFT_PRINCIPLE_ONLY, RELATED_ONLY_PENDING, CONTEXT_ONLY and NOT_LOCATED_IN_CURRENT_TREE_SEARCH.

The dimensions are:
1. Owner-controlled decision classes.
2. Authorized role and decision rights.
3. Professional competence.
4. Decision scope.
5. Delegation limits.
6. Conflict-of-interest rules.
7. Expiry and revocation.
8. Escalation and appeal.
9. Governance exceptions.
10. Role combination and separation of duties.
11. Pilot user/role assignments.
12. Pilot subject/success context.
13. External role/agent source boundaries.
14. FND-015 / role-authority evidence locator.

The analysis notes that the exact FND-015 role/authority evidence matrix was not located by filename in the current branch tree search. This remains an unresolved locator, not proof of nonexistence.

## 4. Expanded adversarial review surface

This package adds:
- 98 dimension-specific probes: seven for each of the 14 baseline dimensions.
- 21 selected high-risk cross-dimension interactions.
- 14 existing baseline dimension records.
- **Total: 133 review units (14 + 98 + 21).**

The probes challenge decision-class mapping, role grants, professional competence, scope, delegation/subdelegation, conflicts and recusal, expiry/revocation, escalation/appeal, governance exceptions, separation of duties, pilot assignments, external source/agent attribution and unresolved evidence locators.

The 21 selected interactions include role grant versus competence; Owner decision class versus exception; authority versus delegation/revocation; competence versus conflict; conflict versus separation of duties; pilot participant assignment versus pilot subject approval; external agent attribution versus human authority; and unresolved FND-015 locator versus claimed decision rights. This is a selected high-risk set, not exhaustive pairwise coverage across all 14 dimensions.

## 5. Independent structural re-performance

- Baseline matrix: 14 rows, 14 unique authority dimensions, no APPROVED status.
- Expanded probes: 98 unique keys; 14/14 dimensions represented; seven probes per dimension.
- Pairwise interactions: 21 unique scenario keys; all dimension references resolve to A01–A14.
- All 119 added probes remain NON_NORMATIVE_NOT_ORACLED.
- Total review units: 133.

### Checker correction preserved

The first baseline checker assumed fields named approval_status and execution_status, which the source matrix does not contain. This was a checker/schema mismatch, not a source failure. The checker was corrected to read the actual status column and re-run against the unchanged 14-row matrix. The corrected result confirms 14 unique dimensions and zero APPROVED rows. The failed attempt is retained in the event journal.

## 6. Critical authority boundaries

- A role label is not an appointment or decision grant.
- A grant is not proof of professional competence.
- A credential revocation is not identical to competence expiry or revocation of human decision authority.
- A provenance agent attribution is not a permission grant.
- External standards and role taxonomies do not appoint NCVES personnel.
- Delegation cannot create authority the grantor does not hold.
- Owner-controlled decisions remain pending until an explicit Owner decision exists.
- A system/AI recommendation must not be presented as a professional judgment or Owner decision.
- No governance exception is authorized by this review.

## 7. Explicit non-goals

This review does not appoint any person or assign a role; approve decision classes, a role/permission matrix or competence criteria; authorize delegation, subdelegation, pilot access or governance exceptions; define a state machine, escalation/appeal workflow or separation-risk threshold; claim FND-015 execution or Independent Audit; or modify ODR, Product Charter, Threat Model, test register, gate or normative contract.

**Result:** SYS-010 has a 133-unit non-normative human-authority boundary review. The baseline matrix is structurally consistent, but actual decision rights, professional competence, delegation, conflicts, revocation, exceptions and human assignments remain pending/unknown. FND-015 remains DRAFT / NOT_EXECUTED.

- SYS-010: INCOMPLETE_DRAFT.
- FND-015: DRAFT / NOT_EXECUTED.
- ODR-PH00-004: PENDING_OWNER_DECISION.
- ODR-PH00-012: PENDING_OWNER_DECISION.
- ODR-PH00-015: PENDING_OWNER_DECISION.
- Batch001: PARTIAL / OPEN.
- FND-008: DRAFT / NOT_EXECUTED.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.
- Independent Audit: NOT STARTED.
- Owner acceptance: NOT RECORDED.

**End of SYS-010 Expanded Human-Authority Boundary Review 002.**
