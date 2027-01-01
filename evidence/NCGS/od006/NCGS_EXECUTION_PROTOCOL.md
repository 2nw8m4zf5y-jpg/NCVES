# NCGS Mandatory Execution Protocol
Version: 1.1.0
Status: ENGINEERING OPERATING CONTROL / ACTIVE FOR THIS WORKSTREAM
Normative effect: NONE
Owner authority: bounded Owner delegation ENG-NCGS-OD-009 is active for NCGS-only contract decisions; all other authority boundaries remain unchanged
Effective scope: NAGAPLAS Engineering Assistant work on NCGS Level 2 EDIT queue

## 1. Purpose and authority boundary

This protocol converts the existing NCGS mandates and Engineering operating rules into a repeatable, evidence-backed execution gate. It is an operational control, not a replacement or amendment to any mandate, NCGS contract, Owner decision, Auditor finding, or protected baseline.

The governing sources remain separate:
1. Owner-approved NCGS Researcher Mandate — governs the Researcher role and the full 757-ID research/audit cycle. It does not grant Researcher authority to implement.
2. NCGS Engineering Assistant mandate/prompt — governs Engineering authority, startup restoration, audit finding intake, continuous engineering, correction, tests, synchronization and delivery.
3. NCGS Level 2 EDIT NCGS — governs the ordered engineering remediation queue and its explicit Resume rule.
4. Owner Decision Register — only explicit approved decisions authorize their stated bounded changes.
5. Canonical NCGS source, protected baseline and Auditor-owned records — remain protected according to their existing authority.

This protocol adds no authority. In a conflict, the higher-authority source governs. Record the conflict and stop only the affected action; continue independent authorized work.

## 2. Fail-closed execution states

Every session must produce a machine-readable execution record validated against `ncgs-execution-record.schema.json` and by `validate_execution_gate.py`.

Allowed gate states:
- READY — mandatory recovery and startup evidence is complete; work may proceed.
- BLOCKED — a mandatory startup dependency is missing or contradictory; only recovery and independent work not dependent on that missing source may proceed.
- FAILED — a validation or integrity check failed; do not claim readiness.
- IN_PROGRESS — work is underway after READY was established.
- CHECKPOINTED — a verified continuation checkpoint was written before a real interruption/limit.
- CLOSED — only when the workstream's explicit completion and acceptance criteria are met.

A prose statement such as “mandate loaded” is not a gate. The record must identify exact source paths, refs/branches, commit or blob SHAs, check status, and evidence.

## 3. Mandatory startup gate (G0–G3)

### G0 — Recover continuity
- Read the live EAX branch head.
- Locate the matching logical conversation/workstream.
- Read the latest user and Engineer records, verify sequence and predecessor blob SHA.
- Read backward far enough to restore current decisions, constraints, blockers and exact next action.
- Check EAX schema and preserve the same conversation_id for a verified continuation.
- If any record is missing or chain continuity fails, record BLOCKED; do not reconstruct raw messages from summaries.

### G1 — Load authority
- Read the current NCGS Researcher Mandate.
- Read the current NCGS Engineering Assistant prompt/authority.
- Read applicable installed Engineering skills.
- Read the current EDIT NCGS and Owner Decision Register.
- Identify role boundaries and protected sources.
- Record exact branch/ref and blob SHA for each authority source.
- Never treat the Researcher mandate as Engineering authority or vice versa.

### G2 — Restore live project state
- Read current Documents, NCVES and relevant NAGAPLAS product branch HEADs.
- Read canonical NCGS baseline and current candidate separately; never mix their SHAs.
- Read EDIT NCGS, Evidence Register, Remediation Register, Engineering Response Register, Master Test Register, Continuity Index and latest numbered checkpoint.
- Read relevant audit finding register and all relevant open GitHub Issues/PRs; reconcile duplicate IDs and conflicting statuses.
- Read latest test/CI run metadata and bind it to its exact source SHA.
- Treat archived summaries as navigation, not proof of current state.

### G3 — Select the next queue item deterministically
- Apply the exact Resume rule in the live EDIT NCGS file.
- Select the first Engineering-actionable open item in the prescribed order.
- Do not select a later or easier item merely because it is convenient.
- If the first item is locally blocked, record the exact blocker and the independent actions still possible. Continue the earliest independent authorized action without changing the order or pretending the blocked item is complete.
- Do not pass an unresolved item simply because it is waiting on the Owner, Researcher or Auditor.
- Persist the selected item, rationale, next action, blockers and evidence references in the execution record.

No new implementation work begins until G0–G3 have been evaluated. Recovery and evidence-gathering actions needed to satisfy the gate are themselves permitted.

## 4. Continuous execution loop (G4)

For each selected EDIT item, execute:

`INSPECT → TRACE DEPENDENCIES → DEFINE ACCEPTANCE → IMPLEMENT (if authorized) → TEST → BUILD/CI (if available) → VERIFY EXACT SHA → RECORD EVIDENCE → UPDATE QUEUE → READ BACK → SELECT NEXT`

Mandatory rules:
1. Complete all authorized work in the current item; do not stop after producing a plan or report.
2. When one item reaches its engineering exit criteria, update its status with evidence and immediately select the next Engineering-actionable item.
3. A local blocker blocks only dependent actions. Record it and continue independent work in the same EDIT queue.
4. Never fabricate missing criteria, IDs, source history, Owner approval, Auditor acceptance, test execution or CI results.
5. Preserve failed attempts and create linked corrective evidence; do not rewrite history.
6. Re-test after every correction. A green check proves only the exact configured checks on the exact SHA.
7. Do not mark an Auditor finding closed based on Engineering's own tests or review.
8. Keep IMPLEMENTED, TEST VERIFIED, CI VERIFIED, EVIDENCE VERIFIED, AUDIT VERIFIED and OWNER ACCEPTED as distinct states.
9. Do not ask the Owner to repeat a decision already present in the verified Owner Decision Register/EAX record.
10. Do not invent separate agents, background execution or uninterrupted work beyond available tools/session.

## 5. Blocker classification and continuation

Every blocker must be classified as one of:
- LOCAL — affects one item or bounded set.
- DEPENDENCY — affects explicitly dependent items.
- AUTHORITY — requires an Owner/Researcher/Auditor decision.
- EVIDENCE — required primary source or evidence is missing.
- TOOL — required tool/access/runtime is unavailable.
- GLOBAL — demonstrably prevents all remaining authorized work.

A blocker record must include: affected EDIT/Finding IDs, exact missing item, source checked, impact, actions still possible, responsible authority, and exact resume trigger.

GLOBAL is permitted only with evidence that no independent authorized action remains. Tool limits or session interruption are checkpoint conditions, not reasons to claim task completion.

## 6. Synchronization gate (G5)

After every measurable change:
1. Update EDIT NCGS.
2. Update the relevant Evidence Register row(s).
3. Update Remediation Register and Engineering Response Register when affected.
4. Update Continuity Index and create a new uniquely numbered checkpoint when a checkpoint is due.
5. Mirror the required files from Documents to NCVES.
6. Read back each exact path from both repositories.
7. Compare full content and Git blob SHA; record both repository commit SHAs.
8. If any file is absent or mismatched, mark SYNC BLOCKED/FAILED. Do not claim synchronized.
9. Never update main, Rev0.3.2, Frozen F001–F120, Auditor-owned records or merge/retarget a PR without the required authority.

A successful write/commit response without read-back is not verification.

## 7. Session interruption and checkpoint

Before a genuine tool/session limit or interruption:
- Finish and verify any in-flight atomic operation, or record it as incomplete.
- Write a new numbered checkpoint with exact baseline HEADs, completed actions, failed attempts, unresolved blockers, unsynchronized paths, last verified test/CI identity, and one exact next action.
- Update EDIT and Continuity Index.
- Verify Documents ↔ NCVES mirror.
- Archive the exact visible user message and final assistant response in EAX, following the EAX schema and raw transcript fidelity policy.
- Report only the verified checkpoint and precise remaining state.

Do not create a checkpoint number unless the distinct checkpoint file exists and has been read back.

## 8. Completion and acceptance gates

An EDIT item is Engineering-complete only when its item-specific exit criteria are met and evidence is read back. An Auditor finding remains open until the Independent Auditor verifies it. Normative approval and final acceptance remain Owner decisions.

The overall NCGS Level 2 workstream is not complete while any required EDIT item, finding, evidence, dependency, Auditor retest or Owner gate remains unresolved. Never infer acceptance from CI, static analysis, a complete inventory scan, or a successful mirror.

## 9. Machine enforcement

- Schema: `ncgs-execution-record.schema.json`
- Validator: `validate_execution_gate.py`
- Tests: `test_validate_execution_gate.py`
- Current session record: `NCGS_EXECUTION_STATE.json`
- CI workflow: `.github/workflows/ncgs-validation.yml`

The validator rejects malformed records, missing mandatory startup checks, missing evidence bindings, and selection of a later actionable EDIT item while an earlier actionable item exists. The CI job validates the protocol record on matching branch changes.

CI enforcement validates the record's structure and queue-selection invariants. It cannot independently prove that a human-readable source was genuinely read, that a GitHub action occurred, or that a reported evidence reference is truthful. Those claims still require exact source/read-back evidence and independent review. This limitation must never be hidden.

## 10. Current resumption rule

For the current live EDIT NCGS v1.3, the explicit Resume rule points first to EDIT-007/008 evidence reconciliation. EDIT-007 has unresolved canonical F-006/F-008/F-010 source rows and the F-010 split/merge rubric; EDIT-008 has the F-049 contradiction and current 758-ID retest. EDIT-009 remains lower in the queue and must not be selected merely because it is easier. If a specific EDIT-007 action is blocked by external authority/evidence, record that blocker and continue the earliest independent action allowed by the same queue and mandate.

Current status remains IN PROGRESS / NOT ACCEPTED / NOT VALIDATED. This protocol has no normative effect and does not accept NCGS Rev0.4.0.


## 11. Explicit Owner delegation — ENG-NCGS-OD-009

The Owner has expressly delegated to Engineering the Owner-level decisions necessary to amend and complete the NCGS contract itself. The controlling text is Prompts/001_engineering_ncgs_promt.md, §1.1.1 and §26; the append-only decision record is Section I of NCGS_LEVEL2_OWNER_DECISION_REGISTER.md.

For each NCGS-only normative decision, Engineering may approve, reject, revise or defer the proposal, then apply the result to the NCGS candidate and directly supporting NCGS artifacts. Every decision must be separately recorded with stable ID, delegation reference, exact evidence, rationale, alternatives, affected requirements, implementation criteria and exact SHA provenance.

This supersedes a requirement for separate Owner approval only where the proposed action is clearly inside the NCGS delegation. It does not authorize changes to independent contracts (including ADR-006), protected/frozen baselines (including NCGS Rev0.3.2 on main and Frozen F001–F120), protected branch operations, merges, releases, deployments, settings, credentials or Auditor-owned records. It does not transfer independent audit authority or final Owner/human acceptance.

The delegation is not a presumption that earlier proposals are approved. Each remains at its existing state until Engineering records a reasoned decision under the delegation. Insufficient evidence requires DEFER / INSUFFICIENT EVIDENCE. The Owner may revoke or narrow the delegation at any time.
