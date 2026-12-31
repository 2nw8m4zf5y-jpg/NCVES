# NCVES-AUDIT-032 — Owner Disposition Record 001

**Record ID:** NCVES-AUDIT032-OWNER-DISPOSITION-001  
**Date:** 2026-12-31  
**Authority source:** Explicit Owner instruction in the current conversation turn  
**Decision status:** OWNER DIRECTIONS RECORDED / CONTROLLED SUCCESSOR WORK AUTHORIZED  
**Normative effect:** NONE  
**Governing documents:** Engineering Mandate Rev0.7.1 (APPROVED / ACTIVE); System Contract Rev0.3.0 (DRAFT / NOT EFFECTIVE); Roadmap Rev1.2.0 (DRAFT / OWNER REVIEW REQUIRED)

## 1. Owner authorization

The Owner expressly instructed Engineering to select the necessary dispositions on the Owner's behalf, using best judgment, and then prepare the work for Independent Auditor review.

Engineering interprets this authorization narrowly and conservatively: it authorizes the selections and bounded follow-on work recorded below. It does not authorize false acceptance, waive evidence requirements, approve the draft System Contract or Roadmap as normative, appoint an unqualified person as an independent Oracle, accept residual risks without evidence, close PH-00/Gate-00, or authorize PH-01.

## 2. Selected dispositions — NCVES-AUDIT032 Owner Decision Bundle 001

| Decision | Selected disposition | Authorization boundary |
|---|---|---|
| ODR-REQ-001 / Gate-08 | **Option A.** Canonical name remains **Independent review**. Oracle/evaluation readiness is part of its acceptance criteria, not a competing gate name. Authorize immutable successor updates to tracker/README/validator on the working branch only. | No Gate pass; no Roadmap/Contract normative change; independent review and exact-head CI still required. |
| ODR-REQ-002 / FND-003 | **Option B.** Reject the current six-WI mapping as semantically insufficient for the complete risk-register taxonomy/schema. Prepare a dedicated PH-11 risk taxonomy/schema/lifecycle work-item proposal; retain existing WIs only for their actual scopes. | Candidate only until controlled Roadmap successor review; no mapping promotion. |
| ODR-REQ-003 / FND-012 | **Option B.** Reject the additional PH-03-WI-003 mapping for SYS-056/SYS-059 in the B06 successor report/matrix because it is absent from the Requirements Register candidate mapping. Prepare a successor correction removing the unsupported extra mapping. | Do not modify the Requirements Register or Roadmap; preserve historical B06 reports. |
| ODR-REQ-004 / SYS-180 | **Option A.** Authorize a dedicated PH-09 architecture/technology decision-record work-item proposal covering evidence inputs, decision criteria, review, and reconsideration triggers. | Do not freeze architecture or stack; assign a final WI ID only through controlled Roadmap governance. |
| ODR-REQ-005 / ORQ-011…014 | Record the four separate directions in §3 below. | All mappings remain proposed until evidence, controlled successor review, and independent challenge. |
| ODR-REQ-006 / Oracle authority | **Option B.** Authorize a documented qualification/selection process for Oracle authority, independent custodian/reviewer, and trust-root/evidence-custody roles. | No person is appointed; no Oracle instance or independence claim is established. |
| ODR-REQ-007 / ODR mapping | **Option A.** Authorize a controlled successor ODR/crosswalk to record candidate SYS-151…SYS-171 relationships, relation types, rationale, evidence needs, and explicit dispositions. | Candidate relationships are not accepted automatically; existing controlled ODR remains unchanged until its governed successor is reviewed. |
| ODR-REQ-008 / Documents mirror | **Option A.** Authorize exact-content mirrors of Owner Decision Register and Owner Decision Reconciliation Proposal under `ncves отчеты/исследования/PH00/`, retaining their original canonical filenames. | Exact source content only; no rewriting, renaming, or main-branch publication. |

## 3. Cross-context decisions — ORQ-011…014

1. **ORQ-011 / SYS-172 — topology:** accept modular monolith only as a provisional research hypothesis for the first bounded slice. It is not an approved architecture. Require measured workload, deployment, security, offline, concurrency, scaling, and cost criteria plus explicit reconsideration triggers before any architecture freeze.
2. **ORQ-012 / SYS-173 — module population:** reject any implied 18-to-13 direct equivalence. Preserve 18 Contract responsibilities and 13 Roadmap top-level modules as distinct source populations until a reviewed responsibility-to-module crosswalk establishes parent/child, many-to-one, and uncovered relations.
3. **ORQ-013 / SYS-174 — module edges:** authorize a dedicated design work package for a generic directed module-edge contract, including ownership, allowed dependency direction, interface compatibility, deprecation, versioning, and hidden-state prohibition/tests.
4. **ORQ-014 / SYS-175 — data ownership:** authorize a field-level data authority map and transaction/consistency/concurrency/idempotency/conflict-resolution design work package. No data owner or consistency model is presumed before evidence and review.

## 4. Existing controlled PH-00 decisions — ODR-PH00-001…015

The following dispositions approve conservative working directions only. They do not constitute PH-00 acceptance or final approval of unreviewed mission text, quantitative targets, named pilot participants, legal retention periods, or a production data architecture.

| ID | Owner disposition | Limits / prerequisites |
|---|---|---|
| ODR-PH00-001 | Retain the current mission/problem statement as the working candidate. | Final mission approval follows review against intended users, exclusions, and measurable outcomes. |
| ODR-PH00-002 | Approve document-centered research as the initial supported boundary; use materially different synthetic subject families for universality testing. | No claim of universal domain support. |
| ODR-PH00-003 | Approve one active subject per standard session; cross-subject comparison requires a separately scoped session. | Preserve source-set separation and explicit comparison scope. |
| ODR-PH00-004 | Approve distinct capability roles for Owner, research lead, operator, domain expert, independent reviewer, security/privacy reviewer, and administrator. | Combined roles must be disclosed; role labels alone do not prove independence. |
| ODR-PH00-005 | Approve public/synthetic-only publication policy for current public repositories; prohibit personal, confidential, internal, restricted, and unknown-classification content. | Applies until a reviewed private-data architecture and publication controls exist. |
| ODR-PH00-006 | Approve design mode limited to synthetic/public material; real-source connectors remain disabled. | Enable only after source authorization, threat/privacy review, retention/export controls, and negative tests. |
| ODR-PH00-007 | Approve per-data-class retention schedules based on purpose, legal/contractual constraints, and triggers; do not invent universal durations. | Exact periods remain unset pending data inventory and competent review. |
| ODR-PH00-008 | Approve separate deletion/expiry rules for primary data, derivatives, exports, caches, backups, logs, Git history, and external copies. | Never promise complete erasure beyond verified control; legal-hold rules require competent review. |
| ODR-PH00-009 | Approve no-self-acceptance: systems/operators cannot accept their own residual risk. Owner risk acceptance must be explicit, scoped, reasoned, and linked to controls. | Numerical thresholds remain pending risk evidence; no blanket risk waiver. |
| ODR-PH00-010 | Approve user/workflow/platform analysis before selecting measurable accessibility, language, and human-factors targets. | No numerical target is invented in this decision. |
| ODR-PH00-011 | Approve metric definitions, formulas, denominators, exclusions, and reporting cadence as a prerequisite to targets. | Numerical target values remain deferred until representative workload/risk evidence exists. |
| ODR-PH00-012 | Approve the synthetic software-interface specification as the preferred first vertical-slice candidate; keep the three-family model exercise as a separate universality check. | Exact source baseline, scope, oracle, and success scenario must be independently reviewed before execution is accepted. |
| ODR-PH00-013 | Approve default-deny transmission of non-public or unclassified data to external model/providers. | Any exception requires provider, region, retention, training-use, access, deletion, contract, and security review. |
| ODR-PH00-014 | Approve preservation of completed durable work/evidence and explicit visible states for incomplete, stale, blocked, cancelled, and reopened work. | Scope changes and reopening require recorded events and impact assessment. |
| ODR-PH00-015 | Approve only the pilot-entry policy: a small named pilot group may be selected after role/access, training, data boundaries, conflict disclosures, and exit criteria are reviewed. | This does not authorize any pilot participant or live pilot now. |

## 5. Proposed successor decisions 016–019

These are not entries in the controlled ODR. The Owner authorizes their preparation as separate successor proposals:

- **ODR-PH00-016:** review exact public methodology revisions and applicability limits; no endorsement or compliance claim.
- **ODR-PH00-017:** define metrics/formulas/denominators separately from target values.
- **ODR-PH00-018:** defer numerical targets until workload, risk, capacity, and cost are characterized.
- **ODR-PH00-019:** retain Gate-08 as Independent review; treat Oracle/evaluation readiness as criteria and dependencies, not a second Gate identity.

## 6. Implementation and review instructions

1. Preserve all original requests, reports, matrices, and controlled registers unchanged.
2. Implement only successor artifacts on the active engineering branch.
3. Keep every successor proposal DRAFT / NON-NORMATIVE until its required independent review and controlled approval.
4. Record exact paths, blob SHAs, commit SHAs, tests, and read-back.
5. Present all changed successor artifacts and the full residual-blocker matrix to the Independent Auditor.
6. The Independent Auditor alone determines independent audit findings/retest outcomes. Owner acceptance remains a later, separate act.

## 7. Explicit non-approvals

This record does **not**:
- approve System Contract Rev0.3.0 or Roadmap Rev1.2.0 as normative;
- accept any PH-00 requirement baseline or charter;
- pass or close Gate-00 or any other Gate;
- authorize PH-01 or PH-09 execution;
- declare Oracle independence, evidence custody, external trust root, or test execution;
- waive FND-007 T02–T06 or any missing evidence;
- authorize main-branch changes, merges, releases, deployments, real-source intake, or production operation.

**Disposition:** OWNER DIRECTIONS RECORDED. Engineering may proceed with bounded successor preparation and remediation. Independent audit and Owner acceptance remain separate.

End of Owner Disposition Record 001.
