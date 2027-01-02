# NCGS Mandatory Execution Protocol
Version: 1.3.0
Status: ENGINEERING OPERATING CONTROL / ACTIVE FOR THIS WORKSTREAM
Normative effect: NONE
Owner authority: expanded Owner delegation ENG-NCGS-OD-013 is active for NCGS and NCGS-scoped Documents work; all other authority boundaries remain unchanged
Effective scope: NAGAPLAS Engineering Assistant work on NCGS Level 2 using role-owned reports

## 1. Purpose and authority boundary

This protocol converts the NCGS mandates and Engineering operating rules into a repeatable, evidence-backed execution gate. It is an operational control, not a replacement or amendment to any mandate, NCGS contract, Owner decision, Auditor finding, or protected baseline.

The three role-owned report channels are separate and authoritative for their own work:
1. **Independent Auditor report/finding register:** authoritative record of audit findings, severity, evidence, verdicts, requested corrections and independent retest outcomes. Engineering MUST NOT edit it.
2. **Engineering Report:** `contracts/NCGS/remediation/NCGS_LEVEL2_ENGINEERING_REPORT.md`; authoritative Engineering record of observations, responses, decisions, implementations, tests, CI outcomes, evidence, limitations and next Engineering actions.
3. **Researcher master report:** `ncves отчеты/исследователь/RESEARCH_MASTER_REPORT.md` and linked research artifacts; authoritative Researcher record of research observations, individual verdicts, findings, sources, dependencies and revalidation.

The Owner Decision Register records explicit Owner decisions. Supporting test/evidence records may exist for distinct verification purposes; they do not form a duplicate findings queue. This protocol adds no authority. In a conflict, the higher-authority source governs. Record the conflict and stop only the affected action; continue independent authorized work.

The former standalone duplicate EDIT register is retired. No current gate, validator, state record, queue-selection rule, handoff manifest or checkpoint may require it. Historical checkpoints may retain immutable references as historical context only.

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

### G1 — Load authority and role reports
- Read the current NCGS Researcher Mandate.
- Read the current NCGS Engineering Assistant mandate/prompt and applicable installed Engineering skills.
- Read the latest Auditor-owned report/finding register and current independent-audit status.
- Read the Researcher master report and latest research checkpoint.
- Read the current Engineering Report and latest Engineering checkpoint.
- Read the Owner Decision Register.
- Identify role boundaries and protected sources.
- Record exact branch/ref and blob SHA for each authority/report source.
- Never treat the Researcher mandate as Engineering authority or vice versa.

### G2 — Restore live project state
- Read current Documents, NCVES and relevant NAGAPLAS product branch HEADs.
- Read canonical NCGS baseline and current candidate separately; never mix their SHAs.
- Read the Engineering Report, relevant Evidence/Remediation/Engineering Response/Master Test records, Continuity Index and latest numbered checkpoint.
- Read the Auditor-owned findings/report channel and all relevant open GitHub Issues/PRs; reconcile duplicate IDs and conflicting statuses without changing Auditor-owned conclusions.
- Read the Researcher report and linked findings/handoffs relevant to the Engineering scope.
- Read latest test/CI run metadata and bind it to its exact source SHA.
- Treat archived summaries as navigation, not proof of current state.

### G3 — Select the next Engineering action deterministically
- Derive the next Engineering action from the earliest unresolved, authorized Engineering obligation documented in the Engineering Report.
- Cross-check its dependencies and source evidence against current Auditor and Researcher reports and applicable Owner decisions.
- Select only an Engineering-actionable task; do not take over Auditor or Researcher conclusions.
- If the first task is locally blocked, record the exact blocker and the independent actions still possible. Continue the earliest independent authorized action without pretending the blocked task is complete.
- Do not pass an unresolved item simply because it is waiting on the Owner, Researcher or Auditor.
- Persist the selected Engineering work-package ID, rationale, next action, blockers and evidence references in the execution record.

No new implementation work begins until G0–G3 have been evaluated. Recovery and evidence-gathering actions needed to satisfy the gate are themselves permitted.

## 4. Continuous execution loop (G4)

For each selected Engineering work package, execute:

`INSPECT → TRACE DEPENDENCIES → DEFINE ACCEPTANCE → IMPLEMENT (if authorized) → TEST → BUILD/CI (if available) → VERIFY EXACT SHA → RECORD IN ENGINEERING REPORT → UPDATE EVIDENCE → READ BACK → SELECT NEXT`

Mandatory rules:
1. Complete all authorized work in the current package; do not stop after producing a plan or report.
2. When one package reaches its Engineering exit criteria, update the Engineering Report with evidence and immediately select the next Engineering-actionable obligation.
3. A local blocker blocks only dependent actions. Record it and continue independent work.
4. Keep Auditor findings in Auditor-owned records and Researcher conclusions in Researcher-owned records. The Engineering Report may cite their stable IDs but must not overwrite their records or present their conclusions as Engineering-authored.
5. Never fabricate missing criteria, IDs, source history, Owner approval, Auditor acceptance, test execution or CI results.
6. Preserve failed attempts and create linked corrective evidence; do not rewrite history.
7. Re-test after every correction. A green check proves only the exact configured checks on the exact SHA.
8. Do not mark an Auditor finding closed based on Engineering's own tests or review.
9. Keep IMPLEMENTED, TEST VERIFIED, CI VERIFIED, EVIDENCE VERIFIED, AUDIT VERIFIED and OWNER ACCEPTED as distinct states.
10. Do not ask the Owner to repeat a decision already present in the verified Owner Decision Register/EAX record.
11. Do not invent separate agents, background execution or uninterrupted work beyond available tools/session.

## 5. Blocker classification and continuation

Every blocker must be classified as one of:
- LOCAL — affects one task or bounded set.
- DEPENDENCY — affects explicitly dependent tasks.
- AUTHORITY — requires an Owner/Researcher/Auditor decision.
- EVIDENCE — required primary source or evidence is missing.
- TOOL — required tool/access/runtime is unavailable.
- GLOBAL — demonstrably prevents all remaining authorized work.

A blocker record must include: affected Engineering work-package ID and relevant Auditor/Researcher IDs, exact missing item, source checked, impact, actions still possible, responsible authority, and exact resume trigger.

GLOBAL is permitted only with evidence that no independent authorized action remains. Tool limits or session interruption are checkpoint conditions, not reasons to claim task completion.

## 6. Synchronization gate (G5)

After every measurable change:
1. Update the Engineering Report.
2. Update the relevant Evidence Register row(s) and distinct test/verification artifacts when affected.
3. Update other Engineering supporting records only when they serve a distinct purpose; do not create a duplicate findings queue.
4. Update the Continuity Index and create a new uniquely numbered checkpoint when a checkpoint is due.
5. Mirror required files from Documents to NCVES.
6. Read back each exact path from both repositories.
7. Compare full content and Git blob SHA; record both repository commit SHAs.
8. If any file is absent or mismatched, mark SYNC BLOCKED/FAILED. Do not claim synchronized.
9. Never update main, Rev0.3.2, Frozen F001–F120, Auditor-owned records or merge/retarget a PR without the required authority.

A successful write/commit response without read-back is not verification.

## 7. Session interruption and checkpoint

Before a genuine tool/session limit or interruption:
- Finish and verify any in-flight atomic operation, or record it as incomplete.
- Write a new numbered checkpoint with exact baseline HEADs, completed actions, failed attempts, unresolved blockers, unsynchronized paths, last verified test/CI identity, and one exact next action.
- Update the Engineering Report and Continuity Index.
- Verify Documents ↔ NCVES mirror.
- Archive the exact visible user message and final assistant response in EAX, following the EAX schema and raw transcript fidelity policy.
- Report only the verified checkpoint and precise remaining state.

Do not create a checkpoint number unless the distinct checkpoint file exists and has been read back.

## 8. Completion and acceptance gates

An Engineering work package is Engineering-complete only when its item-specific exit criteria are met and evidence is read back. An Auditor finding remains open until the Independent Auditor verifies it. Normative approval and final acceptance remain Owner decisions.

The overall NCGS Level 2 workstream is not complete while any required Engineering obligation, Auditor finding, Researcher dependency, evidence, Auditor retest or Owner gate remains unresolved. Never infer acceptance from CI, static analysis, a complete inventory scan, or a successful mirror.

## 9. Machine enforcement

- Schema: `ncgs-execution-record.schema.json`
- Validator: `validate_execution_gate.py`
- Tests: `test_validate_execution_gate.py`
- Current session record: `NCGS_EXECUTION_STATE.json`
- CI workflow: `.github/workflows/ncgs-validation.yml`

The validator rejects malformed records, missing mandatory startup checks, missing evidence bindings, and selection of a later actionable Engineering work package while an earlier actionable package exists. The CI job validates the protocol record on matching branch changes.

CI enforcement validates record structure and deterministic Engineering work-package selection. It cannot independently prove that a human-readable source was genuinely read, that a GitHub action occurred, or that a reported evidence reference is truthful. Those claims still require exact source/read-back evidence and independent review. This limitation must never be hidden.

## 10. Current resumption rule

Current resumption is derived from the latest Engineering Report and cross-checked against the Auditor and Researcher reports. As of the current Engineering continuation, the integration package is prepared; the remaining immediate dependency is Independent Auditor access/review. The Auditor must independently review F-006/F-008/F-010 canonical rows and retests, F-049 contradiction and 758-ID candidate, IDs 751–757 provenance, and 18 candidate contract/source-owner bindings. Engineering must not claim submission or receipt until observed. NCGS Level 2 remains IN PROGRESS / NOT ACCEPTED / NOT VALIDATED; Contract Index remains PARTIAL.

## 11. Explicit Owner delegation — ENG-NCGS-OD-013

The Owner has expanded the prior ENG-NCGS-OD-009 delegation to cover all Owner-level decisions necessary for NCGS and NCGS-scoped work in the Documents repository, including normative contract decisions and normal repository integration. The controlling mandate is Prompts/001_engineering_ncgs_promt.md, §§1.1.1 and 26; the append-only decision is ENG-NCGS-OD-013 in NCGS_LEVEL2_OWNER_DECISION_REGISTER.md and NCGS_OWNER_DELEGATION_OD013_20270102.md.

Engineering must decide and execute NCGS-scoped matters without requesting repeated Owner confirmation. This includes contract changes, technical choices, branch/PR management and merging verified changes to Documents/main through normal repository controls. Every material decision must be recorded with stable ID, evidence, alternatives, rationale, impact, tests and exact SHA/read-back provenance.

This does not extend to unrelated Documents projects or independent contracts; editing Auditor/Researcher-owned records; bypassing branch protection; force-push or destructive history changes; secrets, credentials, access controls, billing or external commitments; or HUMAN ACCEPTED / OWNER ACCEPTED. Rev0.3.2 and Frozen F001–F120 remain immutable historical baselines and may be superseded only by new revisions or append-only addenda. The Independent Auditor retains independent verdict and closure authority.

If one action is blocked by external evidence, role authority, repository policy or unavailable tooling, classify it precisely and continue all independent authorized work. Do not ask the Owner to repeat this delegation. The Owner may revoke or narrow it at any time.

## 12. Revision 1.3.0 metadata alignment

This revision corrects the header metadata to match the already-recorded ENG-NCGS-OD-013 delegation and the operative delegation text in §11. The prior header incorrectly retained Version 1.2.0 and OD-009 after OD-013 had been approved and implemented. No execution gate, role boundary, acceptance criterion or permission is weakened by this metadata correction.
