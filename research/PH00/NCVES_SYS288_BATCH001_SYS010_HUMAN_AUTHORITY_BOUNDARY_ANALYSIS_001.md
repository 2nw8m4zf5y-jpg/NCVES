# NCVES PH-00 / FND-008 Batch001 — SYS-010 Human Authority Boundary Analysis 001

**Artifact:** NCVES_SYS288_BATCH001_SYS010_HUMAN_AUTHORITY_BOUNDARY_ANALYSIS_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE GOVERNANCE EVIDENCE INVENTORY / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-010 only.

## 1. Objective and exact clause

System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`) declares:

“Owner-controlled decisions and professional judgments MUST remain with authorized humans unless an explicitly approved governance model defines otherwise.”

Existing verification text: “authorization and role-boundary tests.”

Decision Evidence Request Map 002 requires continued role-boundary analysis with no authority or exception granted. Owner approval is required for the role/authority model, pilot role assignments and governance exceptions.

## 2. Source and authority boundaries

Claim-Support Reassessment 004 (blob `597b111afd69ac0ef26912effa7a8058cd981e85`) records:
- B02:E-15 NIST SP 800-53 AC-5/AC-6 supports separation of duties and least privilege as security-control context.
- B02:E-11/E-26 NIST AI RMF describes lifecycle actor roles, but role labels do not establish independence or authority.
- B02:E-14 W3C PROV-DM models agents, responsibility and attribution; it does not grant NCVES Owner authority or define professional competence.
- External sources do not identify authorized NCVES humans, appoint roles, define delegation, or approve governance exceptions.

## 3. Inspected governance artifacts

1. Product Charter DRAFT, blob `a633b153ccd51b480727f40842fe5274bb0ead5a`.
   - Lists Owner/Sponsor, Research Lead, Research Operator, Domain Expert, Independent Reviewer/Auditor, Security/Privacy Reviewer, System Administrator and Extension Maintainer as capability roles.
   - Explicitly states these roles do not claim that separate people have been appointed.
   - Requires combined roles and independence limitations to be disclosed.
   - States high-risk separation of duties is required where feasible.
2. Conceptual Data Model Rev0.1.0 DRAFT, blob `c1d5bc0baaae3d0bb7562f208e8922754dc82f45`.
   - Includes generic Actor/Role records with identity, role grant, scope and authorization history.
   - Does not define a decision-class/role matrix or actual assignments.
3. Initial Threat Model Rev0.2.0 DRAFT, blob `ecdb1b1ce8832273929b1711b37aa9486cb73c68`.
   - Lists role separation, scoped credentials, revocation and separate approval channel as proposed controls.
   - Explicitly says treatment owners are role proposals, not appointments; controls are not claimed implemented and Owner approval is pending.
4. Owner Decision Register Rev0.1.0 DRAFT:
   - ODR-PH00-004: approve initial user roles and authority boundaries; evidence needed includes role/permission matrix, delegation scenarios and conflict-of-interest review. Status PENDING_OWNER_DECISION / owner disposition NOT_RECORDED.
   - ODR-PH00-015: approve initial pilot users and role combinations; evidence needed includes participant roles, access matrix, conflict disclosures, training and exit criteria. Status PENDING_OWNER_DECISION / owner disposition NOT_RECORDED.
   - ODR-PH00-012 is a related pilot-subject/success-scenario decision, not approval of human authority.
   - ODR-PH00-010 concerns accessibility, language and human-factors targets; it is not the SYS-010 authority decision.
5. The Decision Map 002 references FND-015 partial role/permission coverage and a role/authority evidence matrix. No exact matching FND-015 file was located by filename in the current branch tree search. The reference remains unresolved; no conclusion of nonexistence is made.

## 4. Boundary inventory

The companion matrix separates 14 dimensions:
- Owner-controlled decision classes;
- authorized roles and decision rights;
- professional competence;
- decision scope;
- delegation limits;
- conflicts of interest;
- expiry/revocation;
- escalation/appeal;
- governance exceptions;
- role combinations/separation of duties;
- pilot role assignments;
- pilot subject/success context;
- external source/agent boundaries;
- unresolved FND-015 evidence locator.

### Bounded result

Existing drafts provide a useful role vocabulary and several boundary principles, but they do not establish:
- which decision classes require Owner-only approval;
- which actual humans are authorized;
- how professional competence is qualified or expires;
- role-specific decision scope;
- delegation/subdelegation limits;
- conflict mitigation, recusal and appeal;
- role-grant expiry/revocation;
- approved governance exceptions;
- risk tiers that trigger mandatory separation;
- named pilot users or actual role assignments.

Credential revocation is not equivalent to professional competence expiry or revocation of a human's decision authority. A role label or PROV agent attribution is not proof of decision rights.

## 5. Explicit non-goals

This analysis does not:
- appoint any person or assign a role;
- approve a decision-class taxonomy or role/permission matrix;
- define professional competence or licensing criteria;
- authorize delegation, exception or pilot access;
- create a governance state machine or approval workflow;
- modify the ODR, Product Charter, Threat Model, Proposal 004, contract or normative records.

## 6. Artifacts

- NCVES matrix: `research/PH00/NCVES_SYS288_BATCH001_SYS010_HUMAN_AUTHORITY_BOUNDARY_MATRIX_001.csv`
- Documents matrix: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS010_HUMAN_AUTHORITY_BOUNDARY_MATRIX_001.csv`
- Shared Git blob SHA: `135ed7ce573326f3e5d9126af9c677b6ffa92c0c`
- Data rows: 14.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

**Result:** role vocabulary and some boundaries exist in DRAFT; decision rights, competence, delegation, conflicts, revocation, exceptions and actual assignments remain PENDING / UNKNOWN.

**End of SYS-010 Human Authority Boundary Analysis 001.**
