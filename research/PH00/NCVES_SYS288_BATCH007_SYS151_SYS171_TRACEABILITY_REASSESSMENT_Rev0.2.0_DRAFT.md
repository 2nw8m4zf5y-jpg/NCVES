# FND-008 Batch 007 — SYS-151–SYS-171 Typed Traceability and PH-00 Security-Prerequisite Reassessment

**Document ID:** NCVES-RES-SYS288-B007-TRACE-151-171-002  
**Revision:** 0.2.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / PROPOSAL ONLY / NOT ACCEPTED  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL

## 1. Objective and boundary

This report refines the candidate mapping for SYS-151–SYS-171 by distinguishing five different relationships: design coverage, implementation work-item ownership, supporting dependencies, verification ownership, and gate coverage. It also checks the PH-00 pre-intake security prerequisites in Roadmap Rev1.2.0 §19 without reclassifying the 21 requirements into the 38 direct PH-00 phase-mapped requirements.

This is FND-008 global quality research within Batch007. The 21 requirements are within the 310-record FND-008 review denominator. They remain mapped in the candidate register to PH-11 / GATE-10. This report does not authorize PH-11 implementation or claim PH-11/GATE-10 closure.

## 2. Pinned repository evidence

| Source | Revision / identity | Relevant use |
|---|---|---|
| Universal System Contract | Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575` | Exact SYS-151–171 declarations, §13.1–§13.3 |
| System Requirements Register | Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe` | Current candidate phase/WI/GATE fields and unresolved Owner/origin fields |
| Contract Traceability | Rev0.3.0, Git blob `05ba18d3297d5ca7704c451868cb8a361de22b81` | Broad candidate links; rationale requires semantic Owner/Auditor review |
| Universal Roadmap | Rev1.2.0, Git blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7` | PH-11 WIs, PH-11 role/profile, GATE-10, PH-00 §19 prerequisites |
| PH-00 Research Batch 13 | SYS-148–159, report blob `0ea1f12f92574b941a9fd2c14eae57a5480e0ce1`; evidence matrix blob `f9211ae4ca1657877daf4f2de473dde1737c193a` | Prior risk/security research for SYS-151–159 |
| PH-00 Research Batch 14 | SYS-160–171, report blob `ccc790e93a679e544a8890d57d20c67fba056afd`; evidence matrix blob `87af23cd8970343a665cd4e24cd61fa3dcfb6d53` | Prior supply-chain/privacy/IP research for SYS-160–171 |
| Batch007 deep quality review | Rev0.1.0 DRAFT, blob `11753376b981d91e7ba8efd221204d9cffe8c9d5` | Prior row-level gap synthesis |
| Batch007 semantic review | Rev0.1.0 DRAFT, blob `09451a2f8916fa294ab0b9257d1efc90829c044c` | Prior clarity, atomicity and verification gaps |
| Batch007 traceability/atomicity reassessment | Rev0.1.0 DRAFT, blob `b3ac7255cfbfc31276c248843e1bcc6990e1bedf` | Prior mapping limitations and source-accounting observations |
| Batch007 traceability/atomicity matrix | Rev0.1.0 DRAFT, blob `f6eeaa6c9e1208d4b982f6e6e1c912a278f61684` | Prior row-by-row atomicity proposals |

All listed hashes are Git blob SHAs, not SHA-256 content digests. The earlier Batch13/14 reports and matrices are prior research, not FND-008 test execution, independent audit, or Owner acceptance.

## 3. Established facts and mapping defect

### 3.1 Current register state

The current register assigns every SYS-151–171 row the same six PH-11 candidate WIs:

- RM-NCVES-PH-11-WI-001 — threat model and data classification;
- RM-NCVES-PH-11-WI-002 — least-privilege access model;
- RM-NCVES-PH-11-WI-003 — separate research execution, review, audit, and Owner decision capabilities;
- RM-NCVES-PH-11-WI-004 — protect evidence integrity and status history;
- RM-NCVES-PH-11-WI-005 — define secret handling, data retention, export, and deletion controls;
- RM-NCVES-PH-11-WI-006 — test unauthorized changes, role escalation, and evidence substitution.

The register also assigns PH-11 / NCVES-GATE-10 to all 21 rows. Its rationale explicitly states that the mapping was “Derived from section-level scope and WI titles; semantic owner/auditor review required.” Each row remains PROPOSED_CANDIDATE; owner assignment is pending; origin is unassessed/not recorded/not established; overall status is INCOMPLETE_DRAFT.

**Conclusion:** the identical six-WI set is a broad candidate association, not proof that all six WIs design, implement and verify every requirement. The uniform set obscures material scope gaps and cannot be reported as verified coverage.

### 3.2 Actual PH-11 work-item and Gate definitions

Roadmap Rev1.2.0 §11.1 defines the six WI scopes exactly as listed above. PH-11's stated purpose is to protect source material and prevent unauthorized status/evidence changes. Its exit requires security and audit tests showing that no single research execution path can silently self-certify independent verification or Owner acceptance.

The PH-11 execution profile names the functional roles Security & Privacy Lead and Independent Security Reviewer, and expects a threat/control matrix, permissions, privacy lifecycle, audit and incident controls, and adversarial security/privacy review. These are functional roles only. The Roadmap expressly says they are not claims that separate humans or AI agents have been appointed; the Owner assigns actual people.

GATE-10 is an aggregate production-readiness gate. Its proof includes a complete threat/control matrix, no unresolved critical security finding, verified restore/recovery, exercised continuous operations/incident/rollback/deprecation controls, measured approved operational targets, passing publication controls and explicit residual risks. A PH-11 WI reference or a document's existence does not pass GATE-10.

## 4. Typed mapping result

The companion CSV contains one row for each of SYS-151–171 and separates:
- design coverage candidates;
- implementation work-item candidates;
- supporting dependencies;
- verification work-item candidates;
- dedicated work-item gaps;
- PH-00 pre-intake relationship;
- aggregate GATE-10 scope;
- atomicity and proposed verification;
- human-owner and approval status.

### 4.1 Requirements with a direct or partial PH-11 WI locus

| Requirement | Closest WI locus | Coverage limit |
|---|---|---|
| SYS-151 | WI-001 risk/threat context; WI-003 authority separation | No dedicated risk-acceptance gate WI for threshold, affected scope, exact-baseline decision, expiry/reopen and block/unblock behavior |
| SYS-152 | WI-004 evidence/status history; WI-003 role separation; WI-005 retention | No dedicated incident/defect/CAPA/lessons lifecycle, escalation or corrective-action effectiveness WI |
| SYS-153 | WI-001 | Threat-model update triggers, model ownership, method and residual-risk authority remain underspecified |
| SYS-154 | WI-001; WI-002; WI-005 | No explicit end-to-end sensitive-data intake gate or dedicated test WI |
| SYS-155 | WI-002; WI-003; WI-006 | Break-glass, grant expiry/revocation and full negative coverage need explicit criteria |
| SYS-156 | WI-005; WI-002 | Secret scanning across all named surfaces, redaction, rotation/revocation and exception audit are not explicit in WI titles |
| SYS-157 | WI-002; WI-003; WI-006 | WI-006 names only selected unauthorized-change/role-escalation/evidence-substitution tests; authentication and session lifecycle are not explicit |
| SYS-158 | WI-004; WI-003; WI-006 | Four distinct attack surfaces need separate prevention/detection/recovery evidence |
| SYS-159 | WI-001; WI-002; WI-003 | No explicit prompt-injection-as-data corpus, indirect-instruction test or tool-boundary enforcement WI |
| SYS-163 | WI-001; WI-005 | Classification precedence, unknown/mixed state and derivative propagation lack explicit WI/test ownership |
| SYS-167 | WI-005 | Direct title match, but object-class schedules, triggers, legal holds and expiry proof remain to be defined |
| SYS-168 | WI-005; WI-004 | Replica/cache/processor inventory, propagation confirmation and limitation taxonomy are not explicit |
| SYS-171 | WI-001; WI-005 | Data-flow/storage context is relevant, but no explicit processor/subprocessor and cross-border assessment WI |

### 4.2 Requirements with no dedicated PH-11 WI identified

- **SYS-160:** no explicit SBOM/supply-chain inventory and maintenance-lifecycle WI.
- **SYS-161:** WI-006 is only a partial test locus; no single WI owns dependency analysis, applicable static/dynamic checks, access control and abuse-case testing as a risk-based suite.
- **SYS-162:** WI-004/WI-005 support evidence preservation and retention, but no WI owns incident containment, notification/escalation, recovery and post-incident review procedures.
- **SYS-164:** WI-005 export handling is partial; no WI explicitly owns exact-artifact public-disclosure approval and publication enforcement.
- **SYS-165:** classification and access WIs are dependencies, but no WI owns approved provider/service matrix and egress enforcement.
- **SYS-166:** no WI explicitly owns declared-purpose control, field-level necessity/minimization and purpose-change review.
- **SYS-169:** no WI explicitly owns license/provenance metadata across source materials, datasets, dependencies and generated artifacts.
- **SYS-170:** no WI explicitly owns compatibility analysis, redistribution permission, notices and release-bundle approval.

A nearby WI is not automatically an implementation owner. For example, WI-005's export scope does not by itself prove public-disclosure approval or license compatibility; WI-001's threat model does not itself create an SBOM or license/provenance registry.

## 5. PH-00 security prerequisites: cross-cutting, not phase reclassification

Roadmap Rev1.2.0 §19 states that security is cross-cutting from PH-00 and that PH-11 is detailed assurance, not the first security phase. Before any real source connector or ingestion is enabled, it requires threat model and abuse cases; data classification and allowed storage; least-privilege access and credential handling; retention/export/deletion/incident rules; untrusted-document and prompt-injection-as-data handling; parser/archive resource limits; safe URL/SSRF and path handling; malformed-input tests; and explicit connector authorization.

The relationship to SYS-151–171 is:

- Direct PH-00 prerequisite relationship: SYS-152, 153, 154, 155, 156, 159, 162, 163, 165, 167 and 168.
- Partial or conditional relationship: SYS-151, 157, 160, 161, 164, 166, 169 and 171.
- Not a PH-00 pre-intake control in itself: SYS-170, which applies before third-party materials are bundled into releases.

This classification is an engineering interpretation of Roadmap §19 and the exact requirement declarations. It is not a new phase mapping, not a Gate-00 acceptance result, and not authorization to enable connectors. The 21 requirements remain outside the 38 direct PH-00 phase-mapped set and inside the 310-record FND-008 review. PH-00 prerequisites must still be satisfied where their actual activity is undertaken.

## 6. Atomicity and verification design

The earlier Batch13/14 research and Batch007 semantic review already identify compound obligations. This reassessment retains the parent SYS IDs and does not create normative child requirements.

Notable decomposition candidates:
- SYS-152: four record families with distinct lifecycle and closure/effectiveness evidence.
- SYS-157: authentication, authorization, session management and privileged actions.
- SYS-158: evidence replacement, status manipulation, role escalation and audit-history tampering.
- SYS-160–162: component inventory, security testing and incident response are distinct control lifecycles.
- SYS-163–165: classification, public disclosure and approved service/egress are distinct decisions.
- SYS-167–168: retention schedule and distributed deletion propagation are related but separate capabilities.
- SYS-169–170: recording provenance/license identity and deciding compatibility/redistribution are separate controls.
- SYS-171: applicability trigger, data-location mapping, processor chain and transfer review are distinct obligations.

A child decomposition is justified only if independent ownership, lifecycle, evidence or acceptance criteria materially differ. Any decomposition must preserve the stable parent ID, exact source wording, parent/child relation and change history. No source requirement is rewritten or renumbered here.

Verification proposals in the CSV are test-design candidates only. No test fixture, security test, incident simulation, SBOM reconciliation, deletion propagation test, publication test, legal review or independent Oracle was executed in this session.

## 7. Findings

- **F-B007-TM-001 — Uniform candidate mapping overstates coverage.** The same six WI IDs are attached to every SYS-151–171 row by section/title association. This is not semantic coverage and should not be used as evidence that all six WIs own every requirement.
- **F-B007-TM-002 — Risk acceptance and incident/CAPA lifecycle ownership gaps.** SYS-151 and SYS-152 have no clearly dedicated PH-11 WI for the full gate/record lifecycle, authority, effectiveness and closure.
- **F-B007-TM-003 — Security verification scope gaps.** SYS-156, SYS-157, SYS-159, SYS-160 and SYS-161 require explicit coverage beyond the current WI-006 title and broad WI-001/002/003 associations.
- **F-B007-TM-004 — Incident response and supply-chain inventory gaps.** SYS-160 and SYS-162 have no clearly dedicated WI for SBOM/component inventory lifecycle and security incident response.
- **F-B007-TM-005 — Privacy, disclosure and egress ownership gaps.** SYS-163–168 require explicit classification propagation, public-disclosure approval, service/egress controls, purpose limitation, retention and deletion proof beyond the broad WI titles.
- **F-B007-TM-006 — IP/provenance and jurisdiction ownership gaps.** SYS-169–171 have no explicit WI for license/provenance records, redistribution compatibility and processor/residency/transfer review.
- **F-B007-TM-007 — Aggregate GATE-10 does not prove each SYS row.** Gate criteria are aggregate; row-specific acceptance criteria, evidence and independent review route must be defined before any coverage claim.

## 8. Verdict and alternatives

**Primary verdict: CONDITIONAL.**

The PH-11 roadmap provides meaningful partial loci for threat modeling, access control, role separation, evidence integrity, secrets/retention/export/deletion and selected adversarial tests. It does not provide complete semantic ownership for all SYS-151–171. Several requirements have no dedicated WI, and the same six-WI candidate list for every row is too broad to support verified traceability.

**Alternative considered:** preserve the current uniform six-WI mapping and rely on GATE-10 as a single aggregate assurance gate. Rejected as a coverage claim because the WI titles are materially narrower than many requirement obligations and the Gate is not passed by document existence. The broad list may remain a candidate index pending Owner/Auditor review, but it is not evidence that each WI implements or verifies each SYS item.

No new normative WI, Gate, role assignment, requirement text or acceptance rule is proposed for insertion into the Roadmap by this report. If the Owner elects to close the identified gaps, the remedy must follow the controlled Roadmap change process and preserve the existing IDs.

## 9. Status and non-claims

- Batch007: **OPEN / INCOMPLETE_DRAFT**.
- SYS-151–171 typed mapping: **DRAFT / PROPOSED ONLY / NOT OWNER APPROVED**.
- Semantic applicability: **NOT VERIFIED**.
- Human accountable owners: **NOT ASSIGNED**.
- Root origin before Contract Rev0.1.0: **UNKNOWN / NOT ESTABLISHED**.
- FND-008 execution: **NOT EXECUTED**.
- Independent Audit: **NOT STARTED**.
- PH-00: **ENGINEERING IN PROGRESS / NOT ACCEPTED**.
- GATE-00: **OPEN**.
- PH-01: **NOT AUTHORIZED**.
- PH-11 / GATE-10: **NOT IMPLEMENTED / NOT VERIFIED / NOT ACCEPTED**.

No source contract, register, traceability CSV, roadmap, architecture model, Owner Decision or mandate was modified. No security test, CI, SBOM, penetration test, incident simulation, legal opinion, independent audit, retest, merge, release or deployment was performed.
