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


## F. Additional Owner decisions from AUDIT-064 remediation

| Decision ID | Finding | Source IDs / clauses | Required Owner decision | Engineering recommendation |
|---|---|---|---|---|
| ODR-031 | F-005 / NCGS-AUD-2026-003 | §2, §9, §10; all 757 source markers; exact observed marker distribution in `NCGS_AUD_003_F005_FULL_757_PREVIEW_RECONCILIATION_20261227.md` | Approve, reject or amend one normative marker grammar covering bracket-suffix and HTML-comment forms, source_line offsets, CODE_BLOCK preceding-fence markers, CODE_TREE_NODE suffixes, paragraph standalone/inline markers, whitespace preservation and fail-closed duplicate/missing marker handling. | Adopt the evidence-backed grammar proposal in the linked report: exactly one marker per ID; suffix markers remove one delimiter space; HTML markers remove only the token; no trimming; CODE_BLOCK marker immediately precedes opening fence; paragraph extent ends at blank line. No normative edit until explicit approval. |
| ODR-032 | NCGS-F-049 / NCGS-AUD-2026-004 | §26.2 lines 1056–1058; NCGS-000741–000743; NCGS-F-037 | Decide whether SEC-001 SHIELD Rev0.5 is an independently addressable revision object requiring its own stable, revision-bound NCGS ID, or whether existing ID000742 is intended to identify the latest revision. Clarify ID000743's relationship to Rev0.4. | Treat ID000741 as family, ID000742 as contract identity/container and ID000743 as Rev0.4 revision; allocate a separate Rev0.5 ID only if Owner approves the identity boundary and ID-allocation rule. Do not allocate an ID in advance. |

### ODR-030 correction / supersession note

ODR-030 was originally framed as a decision about adding Rev0.5 to a tree from which it was believed omitted. Exact reinspection proves Rev0.5 is already present at candidate source line 1057 and in the pinned security tree. The factual omission premise is withdrawn. ODR-030 is superseded by ODR-032, which narrows the unresolved question to the untagged revision/object identity boundary. No Researcher source file or normative contract text is edited by this note.

### Operational Owner/admin action (not a normative decision)

GitHub Actions has created 12 push-triggered workflow runs on the Engineering branch, but all 12 jobs ended before runner assignment (`runner_id=0`, empty runner name, zero steps). Retry attempt 2 of run 52155756891 also failed before steps. Workflow `workflow_dispatch` is now enabled. A repository Owner/admin must inspect Actions settings/runner availability or authorize an alternate execution environment. Until then all tests and schema validators remain NOT EXECUTED.


## G. ODR-033 — NCGS finding identifier namespace collision

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-033 | 34 legacy NAGAPLAS-EAX issues `NCGS-F-001..034` versus Rev0.4.0 757-ID Researcher matrix `NCGS-F-011..034`; exact reconciliation in `NCGS_ENG_INTAKE_001_ISSUE_NAMESPACE_RECONCILIATION_20261228.md` | Approve, reject or amend a collision-free namespace policy. Preserve the legacy EAX issue identities and decide how the Rev0.4.0 757 findings are uniquely identified before any cross-register remapping or issue creation. | Preserve legacy `NCGS-F-001..034` unchanged; provisionally namespace the 757 research findings as `NCGS-REV040-RF-001..049`, retain source row IDs `F-001..F-049` as aliases, and publish an explicit crosswalk only after approval. No ID is allocated until Owner decision. |

**Status:** PENDING OWNER DECISION. No issue was renamed, merged, closed or reassigned. No normative contract text changed.


## H. ODR-034 — normative keyword capitalization and BCP 14 adoption

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-034 | NCGS §2 Rev0.3.2 and Rev0.4.0; F-040; RFC 2119 / RFC 8174 (BCP 14) | Approve, reject or amend adoption of BCP 14's all-uppercase-only requirement-strength semantics; decide whether to include the full BCP 14 keyword list (including RECOMMENDED and NOT RECOMMENDED); define treatment of existing lowercase modal occurrences and retroactive applicability. | Adopt BCP 14 explicitly. Preserve lowercase forms as ordinary English. Perform a clause-by-clause classification and uppercase/rephrase only statements confirmed as intended formal requirements. Do not globally convert text. |

**Status:** PENDING OWNER DECISION. No normative contract text changed.


## I. ODR-035 — statement classification model for NCGS-000049 (F-041)

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-035 | NCGS §2 / NCGS-000049; F-041; statement classification across NCGS contracts | Approve, reject or amend the six-class interpretation (NORMATIVE, INFORMATIVE, ASSUMPTION, HYPOTHESIS, EXAMPLE, UNRESOLVED); atomic classification granularity; mixed-content split/unresolved handling; class-specific metadata and sidecar model; precedence/conflict rules; production schema/validator authorization; retroactive vs prospective scope; independent-review gold-set acceptance threshold. | Approve the conceptual separation of statement class from normative strength, atomic statement granularity, explicit unresolved handling and non-normative example boundaries. Keep proposed sidecar schema provisional until integration impact and canonical ownership are approved. |

**Status:** PENDING OWNER DECISION. No normative contract or production schema changed.


## J. ODR-036 — §10.1 requirement-ID example type consistency

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-036 | NCGS-F-045; §10.1; NCGS-000235–000238; registry entries NCGS-000236–000238 | Decide whether §10.1 should contain only REQUIREMENT_ID examples, replacing the lifecycle-event example with a verified approved requirement ID (Option A), or retain all values but separate and label the lifecycle-event example (Option B). Decide prospective versus retroactive applicability. | Option B: preserve all existing values, label NCGS-000237/000238 as requirement-ID examples and NCGS-000236 separately as a lifecycle-event ID example. No identifier allocation or normative edit until explicit approval. |

**Status:** PENDING OWNER DECISION. No normative contract, registry or schema change made.


## K. ODR-037 — AT_RISK status and downstream-impact model

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-037 | NCGS-F-046; NCGS-000321, NCGS-000174–000176, NCGS-000197–000201, NCGS-000300 and NCGS-000464; registry status model | Decide whether AT_RISK is a separate typed downstream-impact assessment record (Option A), a value in selected existing status dimensions (Option B), or should be removed as a distinct normative state in favor of existing typed states (Option C). Define entity scope, coexistence with lifecycle states, entry/exit, authority, evidence, review triggers and resolution semantics. | Option A: separate linked impact-assessment record; preserve existing status enums. Define AT_RISK, BLOCKED and CONFLICTED as distinct concepts only after Owner approves exact scope and semantics. |

**Status:** PENDING OWNER DECISION. No normative contract, registry, schema or validator change made.


## L. ODR-038 — IP-UNRESOLVED quarantine and protected-release control

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-038 | NCGS-F-047; NCGS-000365–000366, NCGS-000380, NCGS-000388, NCGS-000515 and NCGS-000627; IP provenance and release gates | Identify the approved IP policy and exact revision/approval record; assign resolution and release authorities; define evidence by source category; define entity scope and protected release paths; select fail-closed enforcement points; define immutable quarantine/resolution/release/revocation events; decide retroactive scope. | Typed IP disposition record bound to exact artifact/source hashes and approved policy revision; keep provenance, rights determination and release authorization separate; unresolved content remains quarantined; separate authorized release approval required. No policy or gate is invented by Engineering. |

**Status:** PENDING OWNER DECISION. No normative contract, policy, schema or release gate changed.

## M. ODR-039 — Rev0.2.0 base-text / amendment-register boundary

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-039 | NCGS-F-048; NCGS-000449–000451; §23/§24 boundary; Rev0.2.0 normative extent | Decide whether NCGS-000449 should be clarified as the end of the retained Rev0.1 base text, with §24 explicitly remaining part of Rev0.2.0 (Option A), or whether a separately versioned Rev0.2.0 source/approval artifact and a different boundary model must first be established (Option B). Confirm whether any separately preserved Rev0.2.0 artifact/approval record is authoritative. | Option A: approve a minimal boundary-marker clarification only; preserve §24, amendment precedence and historical Rev0.1 wording. Do not infer standalone Rev0.2.0 approval or create a new revision artifact. |

**Status:** PENDING OWNER DECISION. No normative contract text, revision history, registry, schema or validator changed.

## N. ODR-040 — Refinement-level canonical token and display-label mapping

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-040 | NCGS-F-042; §5.1; NCGS-000110–000118 and NCGS-000121–000126; contract-index refinement_levels | Approve or amend the six one-to-one mappings in the F-042 report. Confirm whether `L0`–`L5` are the sole canonical serialized values and the expanded forms are display labels only, with no expanded-value aliases. | Approve the existing schema/fixture convention: canonical serialized tokens `L0`–`L5`; expanded forms are display labels only. After approval, add one concise normative mapping to §5.1; keep schema enum unchanged. |

**Status:** PENDING OWNER DECISION. No normative contract, schema, registry, fixture or validator change made.

## O. ODR-041 — Dependency taxonomy dimensions and edge semantics

| Decision ID | Scope | Required Owner decision | Engineering recommendation |
|---|---|---|---|
| ODR-041 | NCGS-F-043; §6; NCGS-000148–000155; §24.2; NCGS-000457–000458; dependency edge schema/validator | Approve or amend the proposed two-axis model: `dependency_kind` (API_OR_DATA_CONTRACT, RUNTIME_DEPENDENCY, INTEGRATION_DEPENDENCY, VERIFICATION_DEPENDENCY) and `requiredness` (HARD_PREREQUISITE, OPTIONAL). Decide the exact blocked-transition/gate semantics, single-mechanism-per-edge rule, treatment of unresolved classification, compatibility/migration of any existing six-value records, and whether implementation of a dedicated schema/validator is authorized. | Approve the two orthogonal axes. Keep inter-contract relation types and traceability-stage edges separate. Only HARD_PREREQUISITE edges participate in the release-baseline DAG/SCC rule. No legacy reinterpretation or migration without evidence. |

**Status:** PENDING OWNER DECISION. No normative contract, schema, registry, fixture or validator change made.
