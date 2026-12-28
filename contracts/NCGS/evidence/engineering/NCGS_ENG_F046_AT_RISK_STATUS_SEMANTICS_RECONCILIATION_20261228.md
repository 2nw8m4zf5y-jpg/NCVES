# NCGS-F-046 — AT_RISK status semantics reconciliation

**Date:** 2026-12-28  
**Finding:** NCGS-F-046  
**Affected source:** NCGS-000321; related NCGS-000174–000176, NCGS-000197–000201, NCGS-000300 and NCGS-000464  
**Disposition:** RESEARCH COMPLETE / MODEL GAP VERIFIED / OWNER DECISION REQUIRED / OPEN  
**Authority:** Non-normative Engineering investigation only. No normative contract, production schema, registry or validator changed.

## 1. Exact baseline

- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-rev040-audit064-remediation-20261227
- Baseline commit: ff196f2fb1b19a9a717b827a6baf92875a29f31a
- Candidate contract blob: 5a3544cf3f10610918408ff9a04a1eabfc525657
- 757-ID registry blob: cb4e63da7cd4f0790b0bb0198d29d6959cd45535
- Registry schema blob: 97fa2a20ed597a05d8d3a1eba9eb64be78438f80

## 2. Direct observations

1. NCGS-000321 (contract line 530) says: if downstream artifacts cannot yet be updated, record them as AT_RISK or BLOCKED; do not imply consistency.
2. NCGS-000300 (line 499) defines BLOCKED for execution/verification contexts: a required source, permission, tool or environment is unavailable.
3. NCGS-000174–000176 (lines 289–291) separately require conflict handling: identify decision owner/evidence, mark affected requirements CONFLICTED, and block implementation or release when the conflict can materially affect correctness, safety, security, data integrity, compatibility or acceptance.
4. NCGS-000464 (line 808) requires linked conflict records, affected requirements marked at risk/conflicted, and activation/release blocked while a BLOCKING conflict remains open.
5. Registry entry NCGS-000321 has ordinary record status fields only. Its status object has no AT_RISK field.
6. The current registry schema defines enums for semantic, review, verification, approval, implementation, integration, delivery and owner-acceptance states. It has no AT_RISK state or separate downstream-impact state model.
7. AT_RISK appears in the normative candidate only at NCGS-000321 and NCGS-000464. The exact candidate does not define the affected entity type, status owner, entry/exit criteria, evidence fields, transitions, or canonical storage location for AT_RISK.

## 3. Finding classification

- CONFIRMED: AT_RISK is used normatively but has no explicit definition or canonical field in the inspected registry schema.
- CONFIRMED: BLOCKED already has at least one defined meaning in execution/verification context and is also used as an implementation/release gate in conflict handling.
- INFERENCE: AT_RISK is intended to express an impact condition that is not identical to execution BLOCKED, but the contract does not state this clearly enough to make it enforceable.
- UNKNOWN: whether AT_RISK should attach to a requirement, contract, artifact, dependency edge, change-impact record, or more than one entity type.
- UNKNOWN: whether AT_RISK is a durable lifecycle state, a temporary impact annotation, or a derived report label.

## 4. Model options for ODR-037

**Option A — Separate impact-assessment record (recommended).** Keep existing lifecycle/status enums unchanged. Introduce a typed, linked downstream-impact assessment record with exact affected artifact identity, originating change, dependency/traceability path, impact rationale, accountable owner, evidence, creation time, review trigger and resolution event. Its impact classification can distinguish AT_RISK from BLOCKED without adding AT_RISK to unrelated global status enums.

**Option B — Add AT_RISK to selected existing status dimensions.** Owner must identify exactly which entity and status dimension(s) accept AT_RISK, and define cross-field consistency and transitions. This carries a larger risk of mixing impact assessment with verification, implementation or delivery state.

**Option C — Remove AT_RISK as a distinct normative state.** Require the contract to use existing typed states (for example CONFLICTED or BLOCKED) and a separate rationale/evidence record. This simplifies status vocabularies but may lose a useful distinction between known downstream impact and an actual stop condition.

**Recommendation:** Option A. It avoids contaminating unrelated status dimensions and allows impact to be recorded without falsely claiming that the affected artifact itself has entered a new lifecycle state. This is not Owner approval.

## 5. Proposed semantic boundary for Owner review

A possible distinction for evaluation, not an adopted definition:

- AT_RISK: a change has a known, traceable potential or pending downstream effect; the affected artifact has not yet been updated or verified against the change, and the record must prevent any claim of full consistency.
- BLOCKED: a required prerequisite, authority, source, permission, tool or environment is unavailable, or a material conflict prevents the affected action from proceeding.
- CONFLICTED: authoritative inputs or requirements materially disagree and require an identified decision owner and resolution evidence.

The Owner must decide whether this boundary is correct, and whether AT_RISK may coexist with a separate implementation/verification/delivery state. No semantics are imposed by this report.

## 6. Proposed acceptance tests after approval

1. AT_RISK attaches only to Owner-approved entity types and requires exact entity identity, originating change, dependency path, rationale, accountable owner and evidence.
2. An AT_RISK record cannot cause an unchanged or unverified artifact to be reported as consistent, verified or accepted.
3. BLOCKED is not silently downgraded to AT_RISK when a required source, authority, permission, tool or environment is unavailable.
4. CONFLICTED and BLOCKED consequences remain consistent with NCGS-000174–000176 and NCGS-000464.
5. Resolution requires an append-only event, explicit evidence and authorized reviewer; clearing the impact marker does not itself imply implementation or acceptance.
6. Invalid entity types, missing owner/evidence, unsupported transitions and stale source bindings are rejected.

These are proposed test obligations only. No production schema or validator implementation has been authorized.

## 7. Status and exclusions

- Contract change: NOT MADE.
- Registry change: NOT MADE.
- Schema change: NOT MADE.
- Production validator: NOT CHANGED.
- Tests: NOT EXECUTED.
- CI: NOT RUN for this package.
- Independent Auditor retest: PENDING Owner decision and any authorized implementation.
- Owner acceptance: NOT RECORDED.

**Finding verdict:** RESEARCH COMPLETE / OWNER DECISION REQUIRED / OPEN / NOT ACCEPTED.
