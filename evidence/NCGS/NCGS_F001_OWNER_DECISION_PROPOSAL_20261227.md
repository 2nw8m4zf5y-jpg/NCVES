# NCGS F-001 — Owner Decision Proposal: Role-Dependent Applicability Criteria

**Status:** PROPOSED / OWNER DECISION REQUIRED / NO NORMATIVE EFFECT  
**Affected finding:** F-001 (HIGH / OPEN)  
**Affected dimensions:** implementation_status, integration_status, delivery_status  
**Scope:** 757 NCGS registry objects

## 1. Decision required

The registry model identifies implementation, integration and delivery as role-assessment dimensions. All 757 objects currently remain UNASSESSED / NOT_ASSESSED for these dimensions. The current model also states that no execution obligation or NOT_APPLICABLE conclusion is inferred from Markdown kind alone.

The schema now enforces the data model, but it cannot decide whether a specific object is applicable. Owner must approve or replace the assessment criteria before Engineering changes any of the 2,271 current UNASSESSED dimension values.

## 2. Proposed assessment criteria — for review only

These are proposals, not accepted rules.

### implementation_status
- APPLICABLE when the object's meaning imposes, constrains, defines or evidences a product/system/process implementation outcome.
- NOT_APPLICABLE only when semantic review of the object and its normative context establishes that no implementation outcome is governed by it.
- UNASSESSED when the object or its context does not provide enough evidence to decide.

### integration_status
- APPLICABLE when the object governs an interface, interaction, dependency, compatibility boundary, data exchange or integration outcome between components or systems.
- NOT_APPLICABLE only when semantic review establishes that no integration relationship or outcome is governed by the object.
- UNASSESSED when the evidence is insufficient or conflicting.

### delivery_status
- APPLICABLE when the object governs a deliverable, package, release, deployment, handoff, distribution, acceptance or delivery outcome.
- NOT_APPLICABLE only when semantic review establishes that no delivery outcome is governed by the object.
- UNASSESSED when the evidence is insufficient or conflicting.

## 3. Evidence requirements proposed for each decision

For each object/dimension assessment:
- exact NCGS ID;
- exact source contract blob SHA and source_line;
- full semantic context, including relevant parent/child objects;
- chosen applicability value;
- field-specific rationale for NOT_APPLICABLE;
- evidence references supporting APPLICABLE or NOT_APPLICABLE;
- assessor and independent reviewer identities/roles;
- assessment timestamp;
- any conflict or unresolved interpretation;
- transition-event reference if the registry status changes.

Markdown kind alone must never determine applicability. Parent/child applicability must not be inherited automatically unless Owner approves an explicit inheritance rule.

## 4. Owner decisions requested

1. Approve, amend or reject the three proposed dimension-specific criteria.
2. Confirm whether parent/child relationships may inform applicability and whether any inheritance is permitted.
3. Define the minimum evidence and review requirements for NOT_APPLICABLE rationale.
4. Confirm the handling of ambiguous objects: retain UNASSESSED and leave F-001 OPEN, or route them to explicit Owner adjudication.
5. Confirm whether applicability assessment requires one assessor plus independent reviewer for all 757 objects or only for disputed/NOT_APPLICABLE cases.

## 5. Safe default pending decision

Until Owner decides:
- preserve all current 757 UNASSESSED / NOT_ASSESSED role-dimension values;
- do not infer N/A from headings, paragraphs, lists, object kind or parent-child position;
- do not populate invented rationales;
- keep F-001 OPEN;
- continue schema, validator and test implementation that does not depend on these criteria.

**No normative requirement is changed by this proposal.**
