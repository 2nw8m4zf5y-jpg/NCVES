# PH-00 Requirement Coverage and Gap Review

**Document ID:** NCVES-REVIEW-PH00-COV-001  
**Revision:** 0.1.0  
**Status:** ENGINEERING DESIGN REVIEW / DRAFT  
**Date:** 2026-12-24  
**Product:** NCVES Universal Research Platform  
**Phase:** PH-00 — Mission, user needs, and research charter  
**Gate:** NCVES-GATE-00 — Charter  
**Normative effect:** NONE  
**Owner approval:** NOT RECORDED  
**Independent review:** PENDING

## 1. Executive result

The new NCVES project correctly starts at PH-00. The current branch contains a substantial set of draft foundation artifacts, but the PH-00 exit conditions are not yet met.

An engineering coverage review found that the original acceptance suite had only 7 PH-00 test definitions and several requirement-reference mismatches. The suite has now been expanded to 55 definitions, including 21 PH-00 definitions. The 38 unique system requirements currently mapped as PH-00 candidates are now referenced by at least one PH-00 test definition.

**This is test-definition coverage only. It is not test execution, semantic acceptance, independent review, or owner approval. All 55 tests remain NOT_EXECUTED.**

## 2. Pinned inputs and observed artifacts

| Input | Exact identity | Status |
|---|---|---|
| Universal System Contract Rev0.3.0 | `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md`; blob `e6a0bf2f11ac32467db93595202566b9e96cc575`; source commit `4e2a210d86d871ab4e97d713afb9a2762ad9b9bd` | DRAFT / normative effect NONE |
| Universal Roadmap Rev1.2.0 | Documents branch `docs/ncves-universal-roadmap-rev1.2.0-20261224`; blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7` | DRAFT / normative effect NONE |
| Product Charter | `specifications/architecture/NCVES_PRODUCT_CHARTER_DRAFT.md`; blob `a633b153ccd51b480727f40842fe5274bb0ead5a` at review start | DRAFT |
| ConOps | `specifications/architecture/NCVES_CONOPS_Rev0.1.0_DRAFT.md`; blob `b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f` | DRAFT |
| Stakeholder Needs | `specifications/requirements/NCVES_STAKEHOLDER_NEEDS_Rev0.1.0_DRAFT.md`; blob `18757f851eeac672415671c5b7dcf812e1007eca` | DRAFT / 12 proposed needs |
| Initial Threat Model | `specifications/security/NCVES_INITIAL_THREAT_MODEL_Rev0.1.0_DRAFT.md`; blob `9e6d98efd45395f8ab75becbfb4d0d82e9eba157` | Preliminary / not tested |
| System Requirements Register | `specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`; blob `318a5ed9058a54ee1d9236acec3f85a0ebfb0192` at review start | 310 PROPOSED records |
| Foundation Acceptance Suite | `specifications/verification/NCVES_FOUNDATION_ACCEPTANCE_TESTS_Rev0.1.0_DRAFT.csv` | Updated to 55 definitions; all NOT_EXECUTED |

## 3. PH-00 requirement coverage

The Rev0.3.0-derived requirement register has 38 unique requirements with PH-00 among their candidate phase IDs:

- NCVES-SYS-001 through NCVES-SYS-018;
- NCVES-SYS-019 through NCVES-SYS-034;
- NCVES-SYS-287 through NCVES-SYS-289;
- NCVES-SYS-309.

The revised acceptance suite contains 21 PH-00 test definitions. Their union references all 38 of those candidate requirements.

Coverage must be interpreted narrowly:
- requirement-to-phase links are still PROPOSED_CANDIDATE;
- a test reference does not prove that the requirement is correctly mapped;
- a test definition does not prove the test has executed;
- some PH-00 tests examine early design constraints whose implementation and runtime enforcement belong to later phases.

## 4. Corrections made to test references

Two mapping defects were corrected:

1. FND-006 previously referenced NCVES-SYS-072 and NCVES-SYS-077. The contract maps those requirements to PH-04/PH-05, not PH-00. The PH-00 test now references SYS-006 and the PH-00 candidate requirements SYS-287/288/289.
2. FND-007 previously referenced SYS-296 and SYS-310. Their contract mappings belong to later source/security/migration/production phases, not PH-00. FND-007 now references SYS-018, which is the relevant privacy/IP-by-design principle.

FND-005 retains SYS-286 as a separate non-interference guard. This does not import the historical 250-case program into the new product baseline; it prevents the new project from modifying a separately governed historical workstream.

## 5. Findings requiring remediation or owner disposition

### PH00-F-001 — Requirement record lacks mandatory acceptance attributes

**Evidence:** the initial 15-column requirements register included rationale, verification and evidence fields but omitted dedicated SYS-288 attributes. The register schema has now been expanded to 24 columns, adding candidate stakeholder links, accountable owner, priority, risk/criticality, applicability, acceptance criterion, validation method, change-history reference and an explicit attribute-assessment status. These fields currently contain controlled pending/UNASSESSED values; they are not yet semantically populated or owner-approved.

**Impact:** the draft register cannot yet demonstrate all attributes required by NCVES-SYS-288.

**Required action:** populate the new fields through controlled analysis and owner/reviewer decisions. Preserve PENDING/UNASSESSED states until evidence supports a value. Do not invent owner assignments, priorities or risk ratings.

**Status:** SCHEMA REMEDIATION IMPLEMENTED / ATTRIBUTE VALUES STILL OPEN.

### PH00-F-002 — Stakeholder-needs trace is explicitly incomplete

**Evidence:** §3 of the Stakeholder Needs Register says the initial need-to-requirement mapping is intentionally incomplete. Twelve needs remain PROPOSED.

**Impact:** NCVES-SYS-289 requires a reviewed stakeholder-needs model and ConOps before the system-level requirement baseline is approved.

**Required action:** add a row-level candidate crosswalk from all 12 stakeholder needs to system requirements and validation scenarios. Keep it PROPOSED_CANDIDATE until owner and reviewer assessment.

**Status:** OPEN / CROSSWALK DRAFT ADDED.

### PH00-F-003 — Retention/deletion policy is only an outline

**Evidence:** the threat model names retention, backup, deletion and residual-copy concerns, but does not define per-class triggers, durations or decision rules, legal-hold behavior, backup treatment, deletion authority and verifiable deletion evidence.

**Impact:** the project cannot yet demonstrate the PH-00 security entry requirement for a retention/deletion policy outline. NCVES-SYS-297 contains the detailed lifecycle requirement, with later-phase implementation work.

**Required action:** prepare a per-class policy decision matrix. If exact periods cannot responsibly be set yet, record an owner-approved decision rule or explicit deferral and keep real-source intake disabled.

**Status:** OPEN / OWNER DECISION REQUIRED.

### PH00-F-004 — Threat model has no completed risk scoring or accountable treatment assignments

**Evidence:** the initial threat model identifies 15 threat scenarios, 9 trust boundaries and 6 data classes. It is explicitly preliminary. Threat rows do not yet provide a complete likelihood/severity method, accountable treatment owner, residual-risk decision record or review trigger for each item.

**Impact:** the threat model is useful as a starting inventory but is not a complete risk assessment or security acceptance.

**Required action:** define a proportionate risk assessment method and complete threat-to-control-to-owner-to-residual-risk trace. High-consequence residual risk remains subject to authorized human acceptance.

**Status:** OPEN / SECURITY REVIEW REQUIRED.

### PH00-F-005 — Untrusted-input boundary is stated but not challenged

**Evidence:** TM-001 and the ConOps state that source content is untrusted and cannot grant authority. The original PH-00 suite did not test this boundary.

**Required action:** retain FND-011 as a design-level negative test. Runtime isolation and enforcement remain later-phase implementation work; no real-source connector is authorized by this design review.

**Status:** TEST DEFINITION ADDED / NOT_EXECUTED.

### PH00-F-006 — Human-factors and accessibility decisions remain open

**Evidence:** the stakeholder register asks which accessibility and language needs apply to intended users. SYS-309 requires applicable accessibility targets to be selected and tested.

**Required action:** record intended user profiles, language/accessibility needs, applicable target selection or an owner-approved deferral. Actual platform conformance tests occur when the platform and UI are selected.

**Status:** OPEN / OWNER DECISION REQUIRED.

### PH00-F-007 — Session lifecycle behavior is not yet fully specified

**Evidence:** the ConOps identifies complete, pause, cancel and reopen states, but does not yet define all transition guards and append-only event behavior for start, resume, interruption, scope change, exclusion and completion reconciliation.

**Required action:** refine the session lifecycle specification and retain FND-014 as the review scenario. Do not claim runtime behavior before implementation.

**Status:** OPEN / DESIGN REMEDIATION REQUIRED.

### PH00-F-008 — Independence is described but not established

**Evidence:** the Oracle model lists independence dimensions, and the ConOps describes a read-only reviewer. No independent audit of this foundation or independent custody/signing boundary has been performed.

**Required action:** retain FND-021 and obtain an actual independent review. Plugin names, separate prompts or agreement between AI systems are not evidence of independence.

**Status:** OPEN / INDEPENDENT REVIEW PENDING.

## 6. Method discipline adopted

The review follows public, inspectable methods rather than claiming access to proprietary internal processes:

- NASA systems engineering: iterate stakeholder expectations, ConOps, technical requirements and architecture; validate consistency against intended outcomes.
- Microsoft SDL: make security/privacy requirements and threat modeling part of design, then carry them through implementation, verification, release and response; use reviewer separation.
- Apple public security guidance: emphasize authentication, authorization, data protection, code validity and layered platform controls; prefer established high-level security mechanisms over custom security primitives where applicable.
- NIST SSDF: use secure-development practices as a lifecycle overlay. NIST SP 800-218 v1.1 is final; SP 800-218 Rev.1 v1.2 was a draft as of its 2025-12-17 publication and is not treated as a final normative standard.

These references inform tailoring only. They do not imply endorsement, certification, or reproduction of confidential organizational processes.

## 7. Current PH-00 disposition

| Item | Status |
|---|---|
| Product identity as new standalone NCVES | DOCUMENTED / OWNER REVIEW REQUIRED |
| Mission and problem statement | DRAFTED |
| ConOps | DRAFTED / OWNER REVIEW REQUIRED |
| Stakeholder needs | 12 PROPOSED |
| Stakeholder crosswalk | CANDIDATE DRAFT |
| Threat model | PRELIMINARY / SECURITY REVIEW REQUIRED |
| Data classification | DRAFTED / OWNER REVIEW REQUIRED |
| Retention/deletion entry policy | INCOMPLETE |
| Requirement quality attributes | INCOMPLETE |
| PH-00 acceptance definitions | 21 DEFINED |
| Total foundation acceptance definitions | 55 DEFINED |
| Executed acceptance tests | 0 |
| Independent review | PENDING |
| Owner approval | NOT RECORDED |
| NCVES-GATE-00 | OPEN / NOT ACCEPTED |

**Engineering verdict:** CONDITIONAL. The foundation has progressed, but PH-00 remains OPEN. The next safe work is to complete the stakeholder crosswalk, requirement record attributes, retention/deletion decision matrix, threat-risk treatment, accessibility decision and lifecycle rules; then conduct the PH-00 design review and request independent review and owner acceptance.

## 8. Public methodology references

- NASA, Systems Engineering Handbook, §4.0 System Design Processes: https://www.nasa.gov/reference/4-0-system-design-processes/
- NASA, Systems Modeling Handbook for Systems Engineering (2025): https://standards.nasa.gov/node/3111
- Microsoft, Security Development Lifecycle: https://learn.microsoft.com/en-us/windows/security/security-foundations/msft-security-dev-lifecycle
- Microsoft, SDL Practices: https://www.microsoft.com/en-us/securityengineering/sdl/practices
- Apple, Platform Security (August 2026 edition): https://support.apple.com/guide/security/welcome/1/web
- Apple Developer, Security: https://developer.apple.com/documentation/security/
- NIST SP 800-218, SSDF v1.1 Final: https://csrc.nist.gov/Pubs/sp/800/218/Final
- NIST SSDF Publications, including Rev.1 v1.2 Draft status: https://csrc.nist.gov/Projects/ssdf/publications

**Final status:** Engineering design review only. No PH-00 acceptance test has been executed by this report. No runtime, production, connector, penetration or security control effectiveness test is claimed.
