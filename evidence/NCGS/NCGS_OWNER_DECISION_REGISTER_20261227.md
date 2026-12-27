# NCGS Rev0.4.0 — Consolidated Owner Decision Register

**Status:** OWNER REVIEW REQUIRED / NO NORMATIVE EFFECT  
**Prepared:** 2026-12-27  
**Candidate:** NCGS Rev0.4.0 ID-normalized draft  
**Purpose:** isolate decisions that Engineering must not make by inference. This register does not amend NCGS or authorize implementation beyond existing Owner authorization.

## A. Critical authority and safety decisions

| Decision ID | Finding | Source IDs / clauses | Required Owner decision | Engineering recommendation |
|---|---|---|---|---|
| ODR-001 | F-007 CRITICAL | NCGS-000074, 000604, 000613 | Identify the exact approved architecture authority source, revision, repository, commit/blob and scope. | Do not infer authority from ADR-006 candidate or repository location. |
| ODR-002 | F-021 CRITICAL | NCGS-000390, 000514, 000518 | Approve a role split that removes the “unless separately delegated” exception for AI/automation and distinguishes a human Engineering Agent from AI assistance. | Human roles may receive scoped delegation; AI/automation must never receive owner approval, implementation authorization, delivery acceptance, waiver or owner-conflict authority. |
| ODR-003 | F-001 HIGH | §30.3; NCGS-000679, 000686 | Approve objective criteria for assessing implementation/integration/delivery applicability for each of the 757 objects. | Keep all unresolved values UNASSESSED / NOT_ASSESSED; no mass inference. |
| ODR-004 | F-012 BLOCKED | NCGS-000132, 000577, 000585, 000605, 000613 | Confirm whether SEC-001 and NAGAPLAS-SEC-001 are one canonical identity and provide authoritative alias mapping. | Do not rename or merge identities without the exact Owner mapping. |
| ODR-005 | F-033 | NCGS-000571, 000576, 000578, 000604, 000613 | Confirm ADR-006 canonical Contract ID, revision, owner, approver and canonical source identity. | Do not invent a NAGAPLAS-prefixed ID. |

## B. Contract model and lifecycle decisions

| Decision ID | Finding | Source IDs / clauses | Required Owner decision | Engineering recommendation |
|---|---|---|---|---|
| ODR-006 | F-013 / F-039 | §10.3; NCGS-000251–000260 | Define allowed transitions, guards, authority and evidence for the seven requirement statuses; define deterministic requirement-gap classification. | Keep the seven existing statuses unchanged; add an append-only status-event model only after the transition matrix is approved. |
| ODR-007 | F-014 HIGH | §9; NCGS-000212–000230 | Authorize a candidate-only self-conformance amendment. Select Option A (dedicated self-conformance profile), Option B (restructure), or Option C (evidence-backed N/A only). | Option A; add all 16 mappings and missing NCGS-specific assumptions, interfaces/ownership, postconditions and failure semantics without expanding role authority. |
| ODR-008 | F-020 HIGH | §15; NCGS-000350–000353, 000362 | Select one directory cardinality rule: one directory per contract, one per family, or a scoped exception. | Prefer one canonical directory per independently governed contract; document any family grouping explicitly. |
| ODR-009 | F-023 HIGH | NCGS-000411 and §24.3 state machine | Reconcile “NCGS MUST remain PROPOSED until owner approval” with DRAFT/PROPOSED/IN_REVIEW/APPROVED lifecycle transitions. | Use the event-derived lifecycle as the sole current-state source; no approval before exact Owner decision. |
| ODR-010 | F-026 | NCGS-000399, 000458, 000615, 000625 | Decide whether all declared parent/child links require universal reciprocity or whether exceptions exist by relation type/context. | Universal reciprocity for actual parent/child edges; keep other typed relations separate. |
| ODR-011 | F-027 HIGH | NCGS-000493, 000612 | Clarify repository identity versus commit SHA, blob SHA, spec_hash and meta_hash. | Separate repository locator, commit identity, artifact blob identity and normative content hash as distinct typed fields. |
| ODR-012 | F-028 HIGH | NCGS-000503; §12.2 | Resolve use of UNVERIFIED in §24.5 when the §12.2 verification vocabulary does not list it. | Add UNVERIFIED as a distinct verification state with explicit semantics; do not silently map it to NOT_ASSESSED. |
| ODR-013 | F-029 | NCGS-000507–000508, 000616 | Define manifest_id creation/reuse and revision policy. | Stable unique ID per immutable baseline; no reuse; allocate only under an authorized baseline-generation event. |
| ODR-014 | F-030 HIGH | NCGS-000515, 000612 | Define prompt_hash canonical input package, algorithm, domain separation and secret-redaction boundary. | Use SHA-256 over RFC 8785 JCS bytes of a versioned secret-free input package; publish vectors before enforcement. |
| ODR-015 | F-031 | NCGS-000528, 000531, 000533, 000616 | Decide whether AC-022 pilot baseline validation is a separate artifact independent of AC-018 manifest. | Separate per-pilot baseline validation evidence so bootstrap does not depend on a manifest that cannot yet exist. |
| ODR-016 | F-037 | NCGS-000672–000675 | Define allocation epoch and future ID assignment across revisions/batches. | Preserve all existing IDs; assign new IDs in source order after the highest reserved sequence within each explicitly authorized allocation epoch; never reuse IDs. |

## C. Taxonomy, traceability and evidence semantics

| Decision ID | Finding | Source IDs / clauses | Required Owner decision | Engineering recommendation |
|---|---|---|---|---|
| ODR-017 | F-016 | NCGS-000302–000307 | Define risk/complexity triggers for specialist review and selection authority. | Qualitative trigger matrix first; quantitative thresholds only with evidence. |
| ODR-018 | F-017 | NCGS-000307–000308 | Define levels of independent review and common-mode/conflict criteria. | Distinguish technical independence, organizational independence and custody independence; never claim cryptographic independence without evidence. |
| ODR-019 | F-034 HIGH | NCGS-000583, 000590, 000598, 000602 | Choose individual child contracts for F001–F120 or a consolidated detailed package, and approve ownership boundaries. | Do not fabricate 120 child contracts; require evidence and materiality analysis for the selected package model. |
| ODR-020 | F-039 | NCGS-000016 | Define mapping from gap evidence to requirement status. | Keep status and implementation state separate; status must be justified by source evidence. |
| ODR-021 | F-040 | NCGS-000007 | Decide whether normative keywords are case-sensitive. | Canonical uppercase tokens in normative statements; lowercase occurrences in ordinary prose are not normative. |
| ODR-022 | F-041 | NCGS-000049 | Define statement-classification vocabulary, syntax, granularity and mixed-statement precedence. | Require one primary classification per atomic statement; split mixed statements rather than guessing precedence. |
| ODR-023 | F-042 | NCGS-000110–000126 | Approve canonical serialized refinement-level tokens and display-label mapping. | Store L0–L5 as canonical enum values; map labels such as GOVERNANCE/PRODUCT separately. |
| ODR-024 | F-043 | NCGS-000148–000155, 000457–000458 | Define dependency class semantics, selection tree, overlap and ordering effects. | Publish deterministic decision matrix with hard prerequisite versus optional relationship examples. |
| ODR-025 | F-044 | NCGS-000169–000175, 000460–000462, 000472, 000477 | Define conflict ID allocation and severity classification. | Stable non-reusable conflict IDs and an evidence-based severity matrix with escalation/closure rules. |
| ODR-026 | F-045 | NCGS-000235–000236 | Confirm whether the example is a requirement ID or lifecycle-event ID and correct the example. | Replace with a verified requirement identifier or label it explicitly as a lifecycle-event example. |
| ODR-027 | F-046 | NCGS-000321 | Define AT_RISK semantics, scope, assignment authority, evidence, transitions and exit rules. | Keep AT_RISK distinct from BLOCKED; require rationale and authorized assignment. |
| ODR-028 | F-047 | NCGS-000365 | Define IP-UNRESOLVED quarantine enforcement, release authority, evidence and immutable events. | Fail-closed release gate; no protected release until provenance is resolved and an authorized release event exists. |
| ODR-029 | F-048 | NCGS-000449–000451 | Clarify whether the Rev0.2.0 end marker closes the base text only or the entire amendment register. | Mark the boundary explicitly while preserving historical bytes and ID traceability. |
| ODR-030 | F-049 | NCGS-000741–000743 | Decide whether SEC-001 Rev0.5 must appear in the observed tree or whether an explicit selection rule excludes it. | Reconcile tree against all five pinned branch trees and preserve exact revision identity; do not infer ACTIVE/APPROVED. |

## D. Already implemented or under independent retest

- F-005: 275 preview mismatches corrected; marker grammar remains an Owner/normative blocker.
- F-009 and F-011: schemas and validators added; full index remains partial.
- F-022: six record/event schemas added; semantic verifiers and executed tests remain outstanding.
- F-025: canonical template added at the exact referenced path.
- F-032: schema-set CI meta-validation added; runner remains unavailable before test steps.
- F-036: root/parent graph validator and split/merge lineage schema added; no lineage events invented.
- F-018/F-038: directory README and symlink pointer added; Auditor must decide if this satisfies layout/identity requirements.
- F-019: exact candidate source snapshot manifest added.

## E. Approval semantics

This register is a decision aid only. No row is approved by being present here. A normative edit may proceed only after an explicit Owner decision identifying the selected option and scope. Engineering must preserve all previous evidence and create a new candidate commit; Independent Auditor must retest the exact resulting SHA.
