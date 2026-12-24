# NCVES Requirement Origin and SYS-288 Completion Method — Draft

**Document ID:** NCVES-VER-ORIGIN-001  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING WORKSHEET / OWNER AND INDEPENDENT REVIEW REQUIRED  
**Normative effect:** NONE  
**Pinned input:** Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`  
**Scope:** 310 proposed requirements; no controlled requirement or stakeholder record is changed.

## 1. Purpose

Respond to NCVES-AUDIT-028 findings F-003 and F-004 by making the missing requirement attributes and origin-classification work explicit at the individual requirement level. The companion CSV contains exactly one worksheet row per current requirement ID.

A requirement does not need to be forced into a stakeholder-need link to be legitimate. Its origin may be a governance obligation, security/privacy risk control, architecture constraint, engineering quality rule, operational constraint, or derived system enabler. A section number in the source contract is not proof of the requirement's original authority or stakeholder origin.

## 2. Candidate origin taxonomy

These are classification options, not assignments:

- STAKEHOLDER_NEED: directly supported by a validated need from an identified stakeholder or authorized representative.
- LEGAL_REGULATORY: traceable to an applicable law, regulation, regulator direction or jurisdiction-specific obligation.
- CONTRACTUAL: traceable to an obligation NCVES itself must honor, not merely a contract that NCVES is researching.
- SECURITY_PRIVACY_RISK: traceable to an assessed threat, privacy risk, safety risk or approved risk treatment.
- ARCHITECTURE_INTERFACE: necessary to preserve an approved architecture, interface, interoperability or system boundary.
- ENGINEERING_STANDARD_QUALITY: traceable to a named, applicable engineering or quality standard, policy or approved internal rule.
- OPERATIONAL: traceable to an operating, support, recovery, service or lifecycle need.
- DERIVED_SYSTEM_ENABLER: derived from one or more justified higher-level needs/constraints with an explicit derivation chain.
- UNKNOWN_UNASSESSED: origin not established; remains visible and blocks any claim of complete traceability.

Multiple origins may apply. Record one primary and zero or more secondary origins only when each has separate evidence. Never assign by ID number, roadmap phase, wording similarity or intuition.

## 3. Attribute completion rules

For each of 310 requirements, the worksheet preserves exact declaration and source section, current candidate stakeholder IDs, existing rationale/verification/evidence text and current SYS-288 placeholders. The following remain unresolved until supported by evidence and authorized decisions:

- Accountable owner role: requires an Owner-approved role/authority model and a real assignment.
- Priority: requires an approved prioritization method and documented trade-off.
- Risk/criticality: requires a documented consequence/likelihood method, risk ownership and acceptance authority.
- Applicability: requires approved subject, user, platform, operating-mode and lifecycle boundaries.
- Acceptance criterion: requires an atomic, measurable statement with conditions, tolerances, denominators and negative cases where relevant.
- Verification method: must show how conformance to the requirement is checked.
- Validation method: must separately show how intended stakeholder use/outcomes are demonstrated.
- Change-history reference: must resolve to an actual controlled change record.
- Atomicity: each independently testable obligation must be separated or explicitly justified as a compound requirement.

A non-empty placeholder is not substantive completion.

## 4. Current worksheet semantics

All 310 rows intentionally retain:
- `origin_class_disposition=UNASSESSED`;
- `origin_source_reference=NOT_RECORDED`;
- `origin_evidence_status=NOT_ESTABLISHED`;
- candidate stakeholder links only, never approved;
- existing unresolved SYS-288 fields unchanged;
- `atomicity_status=PENDING_DECOMPOSITION`;
- `overall_assessment_status=INCOMPLETE_DRAFT`.

This is a completeness worklist, not a populated origin register. No owner, priority, risk, applicability, acceptance, validation or change-history value is invented.

## 5. Required review sequence

1. Validate the 12 proposed stakeholder needs with the Owner and representative intended users; retain evidence and scope.
2. Review each existing candidate mapping against the full need and exact requirement text.
3. For each of 310 requirements, identify the true origin class and exact authoritative source location or retain UNKNOWN_UNASSESSED.
4. Record applicability and derivation paths; do not infer applicability from roadmap placement.
5. Approve the role/authority and prioritization/risk methods before assigning owners, priorities or risk ratings.
6. Decompose multi-clause requirements into separately testable units while preserving parent/supersession links.
7. Define verification and validation separately, with evidence and Oracle/human route.
8. Add real change-history references only after controlled change events exist.
9. Independently review the completed matrix and submit controlled changes for Owner disposition.

## 6. Status and authority

All 310 source requirements remain PROPOSED / DRAFT_INPUT_ONLY. This worksheet has no normative effect. It does not validate stakeholder needs, approve a requirement, satisfy SYS-288 or close NCVES-PH00-F-003/F-004. Owner decisions remain Owner-controlled.
