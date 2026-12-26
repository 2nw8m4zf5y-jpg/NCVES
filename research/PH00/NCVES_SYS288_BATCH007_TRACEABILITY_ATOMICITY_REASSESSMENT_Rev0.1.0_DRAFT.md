# FND-008 Batch 007 — Traceability, Atomicity and Prior-Research Reconciliation

**Document ID:** NCVES-RES-SYS288-B007-TRACE-ATOM-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / PARTIAL / NOT ACCEPTED  
**Scope:** SYS-151–SYS-175; FND-008 global 310-record review. No source requirement or roadmap item is changed.

## 1. Executive finding

This pass found material pre-existing research that was not incorporated into the first FND-008 Batch007 deep-review report, and a traceability-quality issue requiring correction.

1. Earlier PH-00 research Batch 13 already examined SYS-148–SYS-159. Its report is preserved on branch `research/ncves-ph00-group13-sys148-sys159-20261224`, blob `0ea1f12f92574b941a9fd2c14eae57a5480e0ce1`; its evidence matrix is blob `f9211ae4ca1657877daf4f2de473dde1737c193a`. It includes detailed analysis and candidate verification for SYS-151–159.
2. Earlier PH-00 research Batch 14 already examined SYS-160–SYS-171. Its report is preserved on branch `research/ncves-ph00-group14-sys160-sys171-20261224`, blob `ccc790e93a679e544a8890d57d20c67fba056afd`; its evidence matrix is blob `87af23cd8970343a665cd4e24cd61fa3dcfb6d53`. It includes supply-chain, security testing, incident response, classification, disclosure, minimization, retention/deletion, licensing and transfer analysis.
3. These earlier PH-00 research batch numbers are not the same thing as FND-008's Batch007. They are reusable prior research, not FND-008 execution, not independent audit and not Owner acceptance.
4. The current requirement register and traceability explicitly mark mappings `PROPOSED_CANDIDATE` and state that they were derived from section-level scope and WI titles, with semantic owner/auditor review required. Therefore the earlier claim that the phase/WI/GATE mappings were “verified” must be narrowed: field values were reconciled for consistency, but semantic applicability was NOT validated. This is a correction of claim precision, not a change to the mapping data.
5. The current traceability assigns all six PH-11 work items to each of SYS-151–171 and all five PH-07 work items plus PH-09-WI-001 to each of SYS-172–175. The broad uniform mapping is a candidate association, not proof that every listed work item implements or verifies every requirement. A narrower proposed mapping is in the companion matrix.
6. The roadmap explicitly states that security is cross-cutting from PH-00 and that specified controls must precede any real-source connector or ingestion. PH-11's later deep-assurance phase must not be used to defer these PH-00 prerequisites. This does not reclassify all 25 requirements as direct PH-00 phase-mapped requirements.

## 2. Baseline and source identity

- Current working branch: `engineering/ncves-ph00-layer00-rev050-20261226`.
- NCVES HEAD before this write: `33d16f8dc7ded98bf3d59bdc4939614f76e87e97`.
- Documents HEAD before this write: `9d66223b3e0ea1053fe0a27e1f6cbab3bf57d778`.
- Engineering Mandate Rev0.6.0 DRAFT blob: `97164e63c4e3da160e917a7ad3d03955699b2489`; normative effect NONE until Owner approval.
- System Contract Rev0.3.0 blob: `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Requirements register blob: `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Origin/completion worksheet blob: `f65bf6a862276eeeee594095f145db82c3320009`.
- Origin/completion method blob: `a21db54b580039f13c160c0711aae112a9fc6058`.
- Traceability Rev0.3.0 blob: `05ba18d3297d5ca7704c451868cb8a361de22b81`.
- Roadmap Rev1.2.0 blob: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.
- Prior Batch007 deep review blob: `11753376b981d91e7ba8efd221204d9cffe8c9d5`; prior 25-row quality matrix blob: `3f776f0e9d9f9e07c99c1a4895faa84f91ab46f7`.

## 3. Correction: consistency is not semantic validation

**FACT:** For SYS-151–175, the current register rows and traceability rows show `PROPOSED_CANDIDATE`. Their rationale says: “Derived from section-level scope and WI titles; semantic owner/auditor review required.” The register's stakeholder links are candidate-only; owner assignment is pending; origin fields remain `UNASSESSED`, `NOT_RECORDED`, `NOT_ESTABLISHED`; decomposition and validation remain pending; overall status is `INCOMPLETE_DRAFT`.

**OBSERVATION:** SYS-151–171 each carry the same six PH-11 work-item IDs, although the roadmap titles distinguish threat model/classification, least privilege, capability separation, evidence integrity, secrets/retention/export/deletion, and unauthorized-change tests. SYS-172–175 each carry all five PH-07 WIs plus PH-09-WI-001, despite different architectural topics.

**INFERENCE:** The broad mapping appears to be generated from section-level grouping and work-item titles, not a demonstrated per-requirement dependency analysis. It risks false traceability coverage and overstates which work item owns the acceptance evidence.

**CORRECTED VERDICT:** Mapping identity/consistency = OBSERVED; semantic applicability = NOT VERIFIED / PROPOSED. Do not count the current links as validated coverage. No register or traceability edits are authorized in this work package.

## 4. Prior research reconciliation

### Batch 13 — SYS-148–159

The preserved report already identifies for SYS-151: undefined HIGH threshold, affected release scope, authorized-owner role, residual-risk conditions and expiry/reopen triggers; preliminary verdict UNDERSPECIFIED. SYS-154 is also UNDERSPECIFIED because sensitive-data classes, jurisdiction decision rules and required approvals are not defined. SYS-152 and SYS-153, SYS-155–159 are CONDITIONAL with lifecycle, methodology, role, exception, coverage, recovery and trust-boundary details still open.

The report's candidate test families include high-impact release-gate cases; incident-to-defect-to-CAPA-to-lessons trace; threat-model change triggers; multi-class pre-ingestion gate; allowed/denied/expired/ambiguous privilege tests; synthetic secret canaries; auth/session/privilege matrix; evidence/status/role/audit tamper attempts; and benign embedded-instruction fixtures. None was executed.

### Batch 14 — SYS-160–171

The preserved report covers SBOM and final-package reconciliation; risk-proportionate security test plans; incident lifecycle; multi-axis data classification; exact-artifact disclosure approval; approved-service matrix and egress controls; purpose/minimization; per-object retention; deletion propagation; typed license/provenance; release license gate; and storage/processing/support/telemetry/subprocessor jurisdiction maps. All verdicts are CONDITIONAL; tests/scans/audits were not executed.

These earlier research reports are substantive inputs to the current global review, but their earlier PH-00 framing does not override the current roadmap and traceability status. Reuse must retain source revision, branch, blob SHA and original limitations.

## 5. Work-item mapping assessment

The companion matrix contains one row per SYS-151–175 and distinguishes current candidate links from a proposed narrower mapping. Key gaps:

- SYS-151 risk acceptance gate and SYS-152 incident/CAPA lifecycle do not have clearly dedicated PH-11 work-item titles.
- SYS-156 secret lifecycle is only partly covered by WI-005.
- SYS-159 untrusted-document/prompt-injection-as-data handling is an explicit PH-00 roadmap prerequisite but not clearly a dedicated PH-11 WI.
- SYS-160 supply-chain/SBOM inventory, SYS-161 full security testing, SYS-162 incident response, SYS-164 public disclosure approval, SYS-166 purpose limitation, SYS-169 provenance/IP and SYS-170 license compatibility have no one-to-one dedicated work-item title among the six PH-11 WIs.
- SYS-171 jurisdiction/processor assessment is only partly represented by WI-005.
- SYS-172–175 are not all equivalent to extension interfaces; PH-09-WI-001 is the most direct common candidate, with selected PH-07 WIs only where the actual interface/extension boundary is involved.

These are candidate coverage gaps, not proof that the roadmap is defective. Before proposing a roadmap change, inspect the complete PH-11/PH-07/PH-09 task hierarchy and determine whether the obligations are covered by other work packages or should remain explicit cross-cutting controls.

## 6. PH-00 security prerequisites: do not defer

Roadmap Rev1.2.0 states that security is cross-cutting from PH-00. Before enabling any real source connector or ingestion, it requires, at minimum:
- threat model and abuse cases;
- data classification and allowed storage;
- least-privilege access and credential handling;
- retention/export/deletion/incident rules;
- untrusted-document and prompt-injection-as-data handling;
- parser/archive resource limits;
- safe URL/SSRF and path handling;
- malformed-input tests;
- explicit connector authorization.

The roadmap also states that PH-00 establishes the baseline, PH-01 requires connector-specific approval before real intake, PH-11 deepens assurance, and PH-14 runs production regression. Therefore PH-11 mapping does not permit deferring the above PH-00 prerequisites. Conversely, the 25 SYS records are not automatically direct PH-00 mapped requirements; prerequisite coverage must be traced to the actual PH-00 requirement/work package and Gate-00 evidence.

**Current evidence status:** this review has inspected the roadmap statement but has not verified that each prerequisite is implemented, tested or accepted. Real-source connector authorization remains NOT ESTABLISHED by this report.

## 7. Atomicity and decomposition assessment

The companion CSV proposes decomposition without changing stable parent IDs or source wording. Main compound areas are SYS-152, SYS-157, SYS-158, SYS-160–162, SYS-163, SYS-165, SYS-167–170, and SYS-173–175. SYS-151, SYS-154, SYS-155, SYS-159, SYS-164, SYS-166, SYS-171 and SYS-172 also contain linked policy, scope or decision sub-obligations. A decomposition proposal must preserve parent/child links, rationale and traceability; it must not silently renumber, rewrite or create normative child requirements.

## 8. Provenance status

The three preserved contract revisions Rev0.1.0, Rev0.2.0 and Rev0.3.0 contain byte-identical declaration lines for SYS-151–175. Earliest preserved canonical declaration source: Rev0.1.0. The Batch 13/14 research reports are later analyses, not original authorship or authority evidence. Root origin before Rev0.1.0 remains UNKNOWN / NOT ESTABLISHED. The owner-decision register did not yield an identified decision authorizing or originating these 25 requirements in this pass. Do not infer source class from subject, section, phase or external standard.

## 9. Evidence classes and decision verdict

- **FACT:** prior PH-00 Batch13/14 reports and evidence matrices exist at the exact pinned branch/blob identities above; current register/traceability mark links PROPOSED_CANDIDATE; roadmap explicitly states security cross-cutting from PH-00 and prerequisites before real intake.
- **OBSERVATION:** all six PH-11 work items are attached to every SYS-151–171 row and all PH-07 work items plus PH-09-WI-001 to every SYS-172–175 row.
- **INFERENCE:** current broad traceability is not semantically validated and needs row-specific review; some PH-11 WIs do not directly describe several mapped obligations.
- **UNKNOWN:** whether obligations are covered elsewhere in full roadmap hierarchy; exact root origin before Rev0.1.0; whether PH-00 security prerequisites have already been implemented/verified; Owner role model, risk scale, service approvals, retention schedule and legal applicability.
- **Primary verdict: CONDITIONAL.** Continue bounded research and mapping review; do not edit the normative/controlled source registers or roadmap without explicit authorization.

## 10. Disposition

Batch007 OPEN / INCOMPLETE_DRAFT; 25/25 have candidate atomicity/mapping reassessment; prior research reused; semantic traceability NOT VERIFIED; root origin NOT ESTABLISHED; FND-008 NOT EXECUTED; independent oracle NOT ESTABLISHED; independent audit NOT STARTED; PH-00 ENGINEERING IN PROGRESS / NOT ACCEPTED; GATE-00 OPEN; PH-01 NOT AUTHORIZED. No requirement, register, worksheet, traceability, roadmap, mandate or Owner Decision changed. No acceptance tests, CI, security scans, SBOM, privacy assessment, legal review, audit, merge, release or deployment performed.

**Next bounded work:** inspect the prior non-PH00 SYS-172–187 traceability reconciliation and full PH-07/PH-09 task hierarchy; then perform source-origin search against earlier repository branches and owner-authored records. Continue Batch007 only.
