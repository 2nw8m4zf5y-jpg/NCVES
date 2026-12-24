# NCVES PH-00 Consolidated Research Synthesis — Rev0.1.0

**Document ID:** NCVES-RES-PH00-SYNTHESIS-001  
**Revision:** 0.1.0  
**Status:** PRELIMINARY RESEARCH SYNTHESIS / DRAFT / INDEPENDENT REVIEW REQUIRED  
**Normative effect:** NONE  
**Date:** 2026-12-24  
**Product:** NCVES Universal Research Platform  
**Scope:** 38 candidate PH-00 requirements from System Contract Rev0.3.0  
**Canonical repository:** 2nw8m4zf5y-jpg/NCVES  
**Companion repository:** 2nw8m4zf5y-jpg/Documents

---

## 1. Purpose and decision boundary

This document consolidates the six existing PH-00 research batches into one navigable synthesis. It does not replace the source reports, evidence matrices, addenda, or source artifacts. It does not rewrite requirements, approve the contract, validate stakeholder intent, close audit findings, execute acceptance tests, or authorize implementation.

The word **RESEARCHED** in the coverage matrix means that a preliminary report and evidence matrix exist for the requirement. It does not mean that the requirement is fully specified, accepted, implemented, verified, validated, independently accepted, or owner-approved.

## 2. Pinned inputs and provenance

### 2.1 Contract and roadmap baselines

- System Contract Rev0.3.0: blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, source commit `4e2a210d86d871ab4e97d713afb9a2762ad9b9bd`; DRAFT / normative effect NONE.
- Roadmap Rev1.2.0: Documents branch `docs/ncves-universal-roadmap-rev1.2.0-20261224`, blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`, commit `4ad2fb9d7e1e7cc57a27bf7851fbb30c4ebdc80d`; DRAFT / Owner review required.
- Requirement register Rev0.1.0 DRAFT: 310 records; blob `48ba9c818ce27ba001fef303e790782f726b39fe`. All requirements remain proposed draft inputs.

### 2.2 Research batch identities

| Batch | Requirement set | Report blob | Evidence matrix blob | Supplemental evidence |
|---|---|---|---|---|
| B01 | SYS-001–SYS-007 | `600ada4483f351c918130cbefe5c3586e1d7e558` | `8683dc030772b37a9c495447badfc5c04610241a` | None |
| B02 | SYS-008–SYS-018 | `bdf9a6a200de9741df29c7b25e1d6893c9c8dccb` | `244b7de1d116a8ba222995dcfdc8d54e51c0e830` | SYS-017 addendum blob `12348711e6f7c8014e5f50e1528638726fe72e35` |
| B03 | SYS-019–SYS-025 | `0f704a9fb6a06e1c2b81ce0cf85da90a6b9219d9` | `12ee0a786267b3dbd80363ade190a195b18e853e` | SYS-023 addendum blob `b43447623de2d55a4ab395e6ab2ae35f6f405dfb` |
| B04 | SYS-026–SYS-034 | `4c4e1834bb961096d459472dcf6ccb2e715e2283` | `404f56ed7ac093648bfb1c68d6e79f4aaa36e5d7` | None |
| B15 | SYS-287–SYS-289 | `764026c6ab223e261078baeeb2883af617a056e3` | `9e9dd0872f444a93b2138cd363a7734776b4c52e` | None |
| B16 | SYS-309 | `6aff7d4c48818bb634c28db29de7d474eebbef69` | `5ccb2b42f7de300066cb46d1609170e5bb43b88a` | Exact read-back addendum blob `3729b97d333fef78e05420053c0deb5f5bbb493a` |

Batch 02 has a base report/matrix and a distinct expanded Documents working-copy variant. The variants are intentionally preserved and described in `RECONCILIATION_NOTE_001.md`; they must not be silently merged or substituted. The base pair is byte-identical across the NCVES and Documents group02 branches. The expanded Documents pair remains supplementary until explicit reconciliation.

## 3. PH-00 research scope

The pinned requirement register yields exactly 38 PH-00 candidate requirements:

- SYS-001–SYS-034: 34 requirements.
- SYS-287–SYS-289: 3 requirements.
- SYS-309: 1 requirement.

The research reports and batch evidence matrices cover all 38 candidate requirements. Batches 05–14 cover other cross-phase requirement groups and are not PH-00 research batches. Sequential requirement numbering must not be used as a substitute for the register's candidate phase mapping.

## 4. Requirement-level preliminary synthesis

| Requirement | Research topic | Preliminary verdict | Main unresolved issue |
|---|---|---|---|
| SYS-001 | Evidence before conclusion | RECOMMEND / CONDITIONAL ON OPERATIONAL DEFINITION | Define material conclusion, inspected evidence and minimum evidence fields. |
| SYS-002 | Source fidelity | RECOMMEND / WITH RETENTION AND AUTHORIZATION BOUNDARIES | Define source identity, drift, retrieval, derivative lineage, lawful retention and deletion. |
| SYS-003 | Separation of epistemic classes | CONDITIONAL | Replace one flat list with multidimensional claim, observation, source, reasoning, value and uncertainty dimensions. |
| SYS-004 | Explicit uncertainty | RECOMMEND / WITH EXPLICIT TYPES AND LIFECYCLE | Define uncertainty types, freshness, resolution criteria and state transitions. |
| SYS-005 | Traceability | RECOMMEND / WITH TYPED RELATIONS AND SCOPE CONTROL | Define relation types, applicability, orphan handling and materiality thresholds. |
| SYS-006 | Bounded work | RECOMMEND / WITH FINITE STOP CONDITIONS AND AUTHORIZATION | Define work-package boundaries, dependency and retry limits, stopping budgets and extension authority. |
| SYS-007 | No false completion | RECOMMEND / WITH MULTI-DIMENSIONAL STATUS AND EVIDENCE-GATED TRANSITIONS | Separate execution, verification, validation, independent acceptance and owner acceptance. |
| SYS-008 | Domain neutrality | CONDITIONAL | Define a minimal typed universal core and prove it with materially different subject families. |
| SYS-009 | Controlled specialization | CONDITIONAL | Method packs need capabilities, permissions, isolation, provenance, compatibility, revocation and failure containment. |
| SYS-010 | Human authority | CONDITIONAL | Define decision classes, roles, competence, delegation, scope, expiry and conflicts. |
| SYS-011 | Independent challenge | CONDITIONAL | Ensure effective read access to source, method, evidence and limitations; preserve challenge and response. |
| SYS-012 | Reproducibility | CONDITIONAL | Distinguish replayable procedure, reproducible process and independently reproduced result. |
| SYS-013 | Append-only decision history | CONDITIONAL | Separate logical append-only events from tamper-evident storage, signatures, checkpoints and lawful deletion. |
| SYS-014 | Least complexity | UNDERSPECIFIED / SOUND DESIGN INTENT | Define comparison criteria; fewer services or components alone do not prove simplicity. |
| SYS-015 | Fail visibly | CONDITIONAL | Distinguish safe user-facing failure from protected diagnostics; define partial, interrupted and outcome-unknown states. |
| SYS-016 | No fabricated independence | CONDITIONAL | Assess authorship, data, method, model, tools, environment, custody and authority common modes. |
| SYS-017 | Reversible evolution | CONDITIONAL | Define versioning, migration, rollback where feasible and compensating recovery for irreversible changes. |
| SYS-018 | Privacy and IP by design | UNDERSPECIFIED / IMPORTANT BUT OVER-BROAD | Separate privacy, confidentiality, retention, copyright, licensing and jurisdiction-specific applicability. |
| SYS-019 | Stable actor identity | CONDITIONAL | Define identity assurance, actor lifecycle and minimum privileged-action record. |
| SYS-020 | Permission model | CONDITIONAL | Define resource scope, policy evaluation, deny, revocation, delegation and enforcement boundary. |
| SYS-021 | Separation of acceptance authority | CONDITIONAL | Enforce role/state transitions and prevent self-approval, including service identities and combined roles. |
| SYS-022 | Read-only independent review | CONDITIONAL | Establish technical read-only boundary, exact baseline and evidence/challenge access. |
| SYS-023 | Owner decisions | CONDITIONAL | Bind each decision to immutable target revision, scope, type, rationale, conditions and effective status. |
| SYS-024 | Reviewer availability / practical independence | UNDERSPECIFIED | “Where practical” needs bounded applicability, duration, exception and escalation criteria. |
| SYS-025 | Conflict and independence disclosure | CONDITIONAL | Disclosure alone is insufficient; assess threats, safeguards, recusal and residual risk. |
| SYS-026 | Projects and active subjects | CONDITIONAL | One active subject per standard session; do not infer a global single-session lock. |
| SYS-027 | Session baseline pinning | CONDITIONAL | Pin scope revision, source baseline, methods, configuration, actors and start event. |
| SYS-028 | Cross-subject comparison | CONDITIONAL | Model comparison as a distinct session with explicit subject/source scope. |
| SYS-029 | Finding reuse | CONDITIONAL | Require applicability review and explicit provenance; prevent silent cross-subject reuse. |
| SYS-030 | Session lifecycle | CONDITIONAL | Define state machine and distinguish execution lifecycle from archival/retention lifecycle. |
| SYS-031 | Interruption recovery | CONDITIONAL | Preserve durable evidence and uncertain outcomes; make retries idempotent and reconcilable. |
| SYS-032 | Scope change | CONDITIONAL | Append scope-change events and impact assessments; never rewrite prior scope retroactively. |
| SYS-033 | Coverage accounting | CONDITIONAL | Preserve exclusions, denominator, unresolved and unaccounted items; prevent false completion. |
| SYS-034 | User-declared exclusions | UNDERSPECIFIED | Define authority, reasons, evidence, coverage impact and review of exclusions. |
| SYS-287 | Atomic and verifiable requirements | CONDITIONAL | Establish atomicity rubric based on independent disposition and verification, not sentence length. |
| SYS-288 | Requirement record attributes | CONDITIONAL | Approve field schema/enums and substantively complete owner, priority, risk, applicability, acceptance, verification, validation and change history. |
| SYS-289 | Stakeholder needs and ConOps | CONDITIONAL | Approve stakeholder model, ConOps template, scenario coverage and baseline-entry gate. |
| SYS-309 | Human factors and accessibility validation | CONDITIONAL | Approve critical workflows, user profiles, measurable usability criteria and platform-specific accessibility targets. |

The table is a synthesis of preliminary batch findings. It is not a revised requirement register and does not change any controlled status.

## 5. Cross-cutting research conclusions

### 5.1 The core must be universal but typed

A universal system is not an empty JSON container. It needs a small stable core for identity, source, scope, work, status, evidence, provenance, authority and traceability. Domain-specific semantics belong in versioned, permissioned method packs or extensions. The three-family test must show that distinct subjects can be represented without subject-specific fields leaking into the core.

### 5.2 Provenance, evidence and truth are different

A source locator, hash, provenance edge, extracted representation or test output is not by itself proof that a claim is true. Preserve source identity, retrieval event, transformations, actors, evidence relations, counterevidence and uncertainty. Hashes detect byte changes relative to a known digest; they do not prove authenticity, authorship, custody or continued availability.

### 5.3 Epistemic representation must be multidimensional

A direct observation, source-reported claim, inference, hypothesis, unknown state and value judgment are not mutually exclusive peers. NCVES should separate at least:
- claim/evaluation state;
- observation or evidence mode;
- source attribution;
- reasoning/derivation relation;
- normative/value status;
- uncertainty and limitations.

### 5.4 Authority and independence are separate controls

Human authority, independent challenge and actual independence are different properties. A second model, plugin, chat or organization label is not sufficient. Independence should be assessed across authorship, data, method, model/provider, tools, execution environment, evidence custody and decision authority, with common-mode limitations disclosed.

### 5.5 Sessions need immutable scope and recoverable event history

Project, subject, session, comparison session, scope revision, source baseline, finding, queue entry and coverage reconciliation should be distinct concepts. Session start pins the applicable baseline. Scope changes append events and impact assessments. Interruption with uncertain side effects remains UNKNOWN until reconciled. A completed session can later be archived; archival does not mean work was accepted.

### 5.6 Status and coverage must not be compressed into one number

Execution, observation, testing, verification, validation, independent acceptance and owner acceptance are separate states. Coverage must disclose exclusions and unresolved units. A report, test definition, green static CI or populated field cannot silently promote a requirement to accepted.

### 5.7 Retention, privacy and IP constrain evidence preservation

Append-only logical history does not authorize unlimited retention. Privacy, confidentiality, copyright, licensing, trade secrets, deletion, backups and jurisdictional obligations require explicit policy and data classification. Unknown rights or legal applicability must block the affected use rather than be treated as permission.

### 5.8 Human factors are part of system correctness

Usability and accessibility must be measured in context of use. Users must understand uncertainty, status, evidence limits, human/automation boundaries and recovery options. Automated accessibility checks alone are insufficient; platform-specific standards, manual inspection, assistive technology and representative-user evaluation may be required.

## 6. Cross-batch risks and contradictions to resolve

1. **Requirement authority:** all 310 register rows remain proposed. Research recommendations must not be copied into the controlled register as if approved.
2. **Stakeholder origin:** 35/310 candidate links exist; 275/310 remain unmapped. Lexical similarity is a search aid, not proof of stakeholder intent.
3. **SYS-288:** the current register remains incomplete. Rationale 66/310, verification method 83/310 and evidence expectation 66/310; owner, priority, risk, applicability, acceptance, validation and change-history values remain unresolved.
4. **Owner authority:** 15/15 Owner Decision records remain pending. A proposal does not answer an Owner question.
5. **Risk:** threat/data-flow analysis is preliminary; no residual risk is accepted.
6. **Oracle:** schema and instantiation plan exist, but no Oracle instances are registered and independence is NOT ESTABLISHED.
7. **Acceptance:** 55 foundation test definitions exist, including 21 PH-00 definitions; 0/55 have been executed.
8. **Audit:** NCVES-AUDIT-028 returned AUDIT FAILED with nine findings. Structural remediation for F-001/F-002/F-009 has exact-SHA CI evidence but awaits Auditor retest. F-003–F-008 remain open.
9. **Batch 02 variants:** base and expanded report/matrix variants remain distinct. Any reconciliation must preserve both source versions and record the disposition.
10. **Mandate baseline pointers:** the unified mandate Rev0.2.0 still points to Roadmap Rev1.0.0 and Contract Rev0.1.0, while later draft references Rev1.2.0 and Rev0.3.0 exist. This is a mandate defect requiring a successor revision before approval.

## 7. Current PH-00 disposition

**PH-00: IN_PROGRESS / NOT ACCEPTED.**  
**NCVES-GATE-00: OPEN / NOT ACCEPTED.**

The research-artifact coverage is 38/38. This does not satisfy phase exit criteria. The current phase status tracker records:
- 15 Owner Decisions pending;
- 0/55 foundation acceptance tests executed;
- SYS-288 not satisfied;
- stakeholder semantic mappings still candidate-only;
- threat/risk review preliminary;
- independent audit findings not closed;
- Owner acceptance not recorded.

Engineering remediation:
- PR #1: OPEN / DRAFT / NOT MERGED.
- PR #2: OPEN / DRAFT / NOT MERGED.
- Current audit-remediation branch HEAD: `7472bd4c53aeaf36f95f11e13165027d44414563`.
- Exact-HEAD CI runs #66 and #67 both SUCCESS on that SHA. These are configured static validation checks, not execution of the 55 acceptance tests and not independent audit closure.
- Runtime engine is NOT IMPLEMENTED; real-source connectors are NOT ENABLED; production persistence/deployment is NOT IMPLEMENTED.

## 8. Recommended continuation order

1. Keep the 38-row PH-00 coverage matrix and repository synchronization records current.
2. Resolve the mandate's stale baseline references in a successor draft before requesting mandate approval.
3. Continue F-003/F-004 by assessing requirement origin and SYS-288 attributes from attributable source evidence. Leave unknown fields explicitly unknown; do not invent owner, priority, risk, applicability or acceptance values.
4. Complete the F-005 threat/data-flow assessment as a proposal; do not accept residual risk.
5. Keep F-006 tests NOT_EXECUTED until a valid test environment and authority exist.
6. Instantiate Oracle records only when source authority, independence dimensions, custody and common-mode risks are established.
7. Prepare F-008 Owner Decision changes as proposals; do not modify the controlled register without Owner authorization.
8. Submit exact-SHA remediation and this synthesis to the Independent Auditor for read-only review and retest.
9. Keep PH-00 and Gate-00 open until all exit criteria, independent review and Owner decision are satisfied.

## 9. Source and method limitations

This synthesis inherits the source limitations of the underlying batches. Public standards and organization publications are used only within their stated scope. NASA, NIST, W3C, ISO, OMG and other references do not automatically bind NCVES. Publicly documented practices do not prove access to proprietary internal methods, certification, endorsement or conformance. The synthesis does not claim that all 50 organizations in the unified mandate's method catalog have been individually researched for PH-00.

## 10. Preservation and authority

The six batch reports and evidence matrices remain the primary research artifacts. This synthesis is derived and non-normative. It does not overwrite the source batches, scope reconciliation, contract, roadmap, register, Owner Decision records, audit report or previous status snapshots.
