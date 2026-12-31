# NCVES PH-11 — Risk Register Taxonomy, Schema and Lifecycle Work Item Proposal

**Proposal ID:** NCVES-PH11-RISK-WI-PROPOSAL-001  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-31  
**Status:** OWNER-DIRECTED PROPOSAL / NO FINAL ROADMAP WI ID / NOT ACCEPTED  
**Authority:** Owner Disposition Record 001, ODR-REQ-002, Option B  
**Scope:** NCVES-SYS-148, NCVES-SYS-149, NCVES-SYS-150  
**Normative effect:** NONE

## 1. Purpose

Define a dedicated PH-11 work item for the risk-register taxonomy, material-risk record schema, and lifecycle review model required by SYS-148…SYS-150. This addresses the semantic gap identified in NCVES-AUDIT-032 FND-003 without stretching existing security work items beyond their actual scope.

This is a work-item proposal, not an approved Roadmap item. It intentionally assigns **no final WI ID**. A final ID can be assigned only through a controlled Roadmap successor after governance review.

## 2. Owner direction

ODR-REQ-002 Option B rejects the current six-WI mapping as a complete mapping for SYS-148…SYS-150. Existing PH-11 WIs remain applicable only to their actual scopes: threat model/data classification; least privilege; separation of research execution/review/audit/Owner capabilities; evidence integrity/status history; secret handling/retention/export/deletion; and unauthorized-change/role-escalation/evidence-substitution tests.

This proposal does not supersede or re-scope those work items. Gate-10 remains a candidate only.

## 3. Proposed objective and scope

Create a coherent, reviewable risk-management model that identifies, classifies, assesses, owns, treats, monitors, reopens, and retires material risks across the lifecycle.

### 3.1 Taxonomy and coverage
Define controlled categories and inclusion rules for technical, research-validity/evidence, operational/continuity, security, privacy/data protection, legal/regulatory, licensing/IP, and human-factor/organizational risks. Define cross-category representation without duplicate counting or forced single-category assignment. Cover design, implementation, operation, material change, and retirement.

### 3.2 Material-risk record schema
Define mandatory fields and semantics for immutable risk identity/revision; risk statement; affected assets, requirements, sources and boundaries; category and lifecycle stage; event/cause/consequence/exposure/evidence; likelihood and impact with rationale, method/version, assumptions and uncertainty; risk owner; separately identified residual-risk acceptance authority; treatment, controls, accountable action and due date; trigger and monitoring signals; residual-risk statement; review date/event, reviewer and outcome; state history, provenance, reopening, supersession and closure evidence.

Do not invent numeric scales, thresholds or risk appetite. Define structure and evidence obligations first; values require separate Owner and domain review.

### 3.3 Lifecycle and authority
Define risk lifecycle states and guarded transitions, including identified, assessed, treatment-planned, treating, monitored, accepted-with-residual-risk, mitigated, closed, reopened, superseded and unknown/deferred states as justified. Define reassessment triggers for architecture/dependency changes, new data classes/connectors, incidents, source/method changes, threat changes, control failures, scope changes and retirement/disposal.

Risk owner and residual-risk acceptance authority must be distinct. No engineer or risk owner may silently self-accept residual risk. Closure requires evidence and authorized review.

### 3.4 Traceability and reporting
Link risks to requirements, architecture components, assets, sources, incidents, defects, corrective actions, tests, evidence, decisions and affected releases/sessions. Expose gross/residual risk, overdue review, missing owner/evidence and unknown states.

## 4. Explicit exclusions

No Contract, Requirements Register, Roadmap, Gate or normative status change; no final WI ID; no production architecture or storage decision; no universal numeric risk scale; no appointment of owners, acceptance authorities, reviewers or Oracles; no residual-risk acceptance; no Gate-10 pass; no code or production implementation.

## 5. Proposed deliverables

1. Controlled risk taxonomy and inclusion/exclusion rules.
2. Versioned material-risk schema and validation rules.
3. Lifecycle/state-transition model and reassessment triggers.
4. Risk-owner versus acceptance-authority responsibility matrix.
5. Traceability model to assets, requirements, incidents, controls, tests, evidence and decisions.
6. Negative/adversarial tests for incomplete, stale, conflicting, ownerless, overdue, self-accepted and silently closed risks.
7. Applicability/gap crosswalk to SYS-148…SYS-150 and existing PH-11 WIs.
8. Independent review package and controlled Roadmap change proposal if accepted.

## 6. Proposed acceptance conditions

All eight categories and five lifecycle stages are represented or explicitly justified as not applicable; every material-risk field has definition/type/cardinality/provenance/validation; owner and acceptance authority are separated; likelihood/impact requires rationale/evidence/method/uncertainty; treatment, triggers, residual risk and review are visible; reassessment/reopening are testable; closure requires authorized evidence; cross-links resolve; negative tests reject missing owners, absent rationale, silent threshold changes, overdue risks, unsupported closure and unauthorized acceptance; and independent review finds no duplicate or contradictory scope with existing PH-11 WIs.

These are proposed criteria, not executed tests or accepted requirements.

## 7. Dependencies and governance

Pinned inputs: Contract Rev0.3.0 §13.1 (DRAFT / NOT EFFECTIVE); Requirements Register Rev0.1.0 SYS-148…SYS-150 (DRAFT INPUT ONLY); Roadmap Rev1.2.0 PH-11/Gate-10 (DRAFT / OWNER REVIEW REQUIRED); Owner Disposition Record 001 ODR-REQ-002 Option B; B13 review report/matrix successor.

A controlled Roadmap successor must define final WI identity, placement, dependencies, owner role and Gate relationship. Independent Auditor review is required before any mapping is accepted. Owner acceptance remains separate.

**Final WI ID:** NOT ASSIGNED. **Mapping promotion:** NONE. **Normative effect:** NONE. **Auditor review:** REQUIRED.
