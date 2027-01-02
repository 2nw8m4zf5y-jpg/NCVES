# NCVES Mandate Execution Control Protocol

**Document ID:** NCVES-MCP-001
**Revision:** 0.1.2
**Status:** OWNER-DIRECTED OPERATIONAL CONTROL PROCEDURE / PROPOSED SUCCESSOR / OWNER REVIEW REQUIRED
**Normative effect:** NONE — companion procedure; it does not amend, replace or supersede the active Engineering Mandate.
**Authority basis:** Owner instruction in this workstream; operationalizes approved NCVES Engineering Mandate Rev0.7.1 §47.15 and §47.15.9.
**Active mandate blob:** 12be92c852e46095a00e106316177a1d6b88675b
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226
**Control mode:** EVIDENCE-GATED / MANUAL HOST CHECKS; automated gate validator NOT IMPLEMENTED.

## 1. Binding interpretation and limits

1. This procedure is mandatory for every NCVES Engineering Assistant work package in this workstream from the Owner's instruction onward.
2. It operationalizes existing approved mandate requirements; it does not create product requirements, approve the System Contract, authorize a phase, authorize a merge, change a protected branch, or transfer authority from the Owner or Independent Auditor.
3. Rev0.7.1 remains the active mandate. All later revisions (Rev0.7.2 and above) are successor proposals and remain DRAFT / OWNER APPROVAL REQUIRED unless the exact artifact has been explicitly approved and the canonical/mirror activation evidence is verified. A later draft does not supersede Rev0.7.1 merely by being committed or referenced.
4. Full Independent Auditor reports and their linked findings registers are the authoritative audit-delivery records. Each finding SHALL retain its source ID, exact provenance, evidence, severity, correction criteria and retest criteria in those report artifacts; no separate EDIT coordination register is required.
5. The protocol cannot force the host to continue execution, bypass response/tool limits, create background execution, or guarantee that no model error is possible. Its enforceable response to missing evidence is FAIL/BLOCKED, not a claim of compliance.
6. No gate may be marked PASS solely because the Assistant says it passed. A PASS requires the evidence fields specified below.

## 2. Gate result vocabulary

Each gate instance MUST have exactly one result: PASS, FAIL, BLOCKED, NOT_RUN or NOT_APPLICABLE. NOT_APPLICABLE is allowed only where the gate register defines an explicit applicability rule and the reason is recorded.

A task cannot cross a gate whose result is FAIL, BLOCKED or NOT_RUN. A blocked task is isolated; unrelated authorized READY tasks may continue under mandate §47.15.3. A gate result is scoped to the exact repository/ref/commit and task; it expires when any bound source or target changes.

## 3. Mandatory execution gates

### MCP-GATE-01 — Preflight identity and authority
Before substantive action, retrieve live branch refs and verify repository identity, exact working branch, current HEAD for every repository to be modified, active mandate revision/blob/approval/activation, selected roadmap and contract status, Owner instructions/exclusions, protected-branch boundaries, latest full auditor report/findings register, latest checkpoint and sync manifest. PASS requires all identities and authority boundaries to be verified from live repository records. Historical memory or a previous manifest is not a substitute.

### MCP-GATE-02 — Continuity and checkpoint recovery
Recover the matching EAX logical workstream, latest complete user/assistant record pair, predecessor IDs/blob SHAs, current checkpoint and unresolved queue. Verify sequence continuity and exact record content. Treat gaps as UNKNOWN. If EAX access is unavailable, record RECOVERY BLOCKED and continue only if safe source recovery does not depend on missing history. PASS requires continuity/checkpoint records to be read back, or an explicit bounded recovery limitation with no dependent decision.

### MCP-GATE-03 — Work-package definition
Before acting, define bounded package ID/objective, mode, source authority, exact target scope, task IDs/dependencies/priority, inclusions/exclusions, exit criteria, tests/oracles, evidence, handoff and stop conditions. PASS requires a finite, source-backed, authorized package with measurable exit criteria.

### MCP-GATE-04 — Source and contract investigation
Read exact source records needed for the task: current contracts, roadmap, finding registers, source reports, tests/Oracles, decisions, manifests and relevant history. Record source path/ref/commit/blob/locator. Separate FACT, OBSERVATION, INFERENCE, ASSUMPTION, UNKNOWN and BLOCKER. A summary is a lead, not primary evidence. PASS requires material decisions to be grounded in read-back source evidence; missing sources must be explicit.

### MCP-GATE-05 — Action authorization
Immediately before each write/action, re-check package/mandate scope, authorized working branch, prohibited main/protected/merge/PR/release/deployment/normative actions, exact current HEAD, destination path and actual tool availability. PASS requires the exact action and destination to be authorized against live state. Every write tool call MUST include the explicit authorized branch argument; omission is an unconditional BLOCK. Never rely on a tool's default branch. Use expected-SHA/fast-forward updates; never force-push. Immediately before and after each write, read the target branch ref and repository default/protected branch refs. Verify commit parent and changed-file list; any unexpected default/protected-branch movement is an incident.

### MCP-GATE-06 — Action ledger and failure preservation
Record each material action as an append-only event: event ID/UTC time, task/package ID, action/tool, target, pre-action HEAD/source blobs, outcome/error/interruption, post-action HEAD/blob, verification and next action. Never erase failed attempts or claim an uninvoked tool/test ran. PASS requires every material state-changing action and material failure to have a durable record.

### MCP-GATE-07 — Evidence binding and result verification
Bind each material claim to exact repository/branch/commit/path/blob/source locator and, where applicable, test/run/tool/environment/raw output. Distinguish Git blob SHA, commit SHA and SHA-256 digest. Retrieve artifact bytes before claiming byte-level inspection. Read back every published file and compare full content and blob SHA. PASS requires exact retrievable evidence; unavailable evidence remains UNKNOWN/NOT VERIFIED/BLOCKED.

### MCP-GATE-08 — Test and Oracle validity
Before using test results as acceptance evidence, verify test identity, frozen-register version, fixture authority, expected-result authority, execution identity, environment, tool version, raw output and exact source SHA. Structural CI does not establish semantic correctness, independent Oracle validity, stakeholder acceptance or phase acceptance. Preserve NOT_EXECUTED and NOT_ESTABLISHED. PASS requires valid test authority and execution context for the claim.

### MCP-GATE-09 — Cross-repository publication and read-back
Publish every required mirror artifact to the authorized NCVES and Documents working branches; fetch both exact paths; compare full content and blob SHAs; record both resulting commit SHAs and shared blob SHA; recheck branch heads; publish a manifest snapshot that clearly states publication-time HEADs. A manifest is a historical snapshot, not a permanently current HEAD. Later branch advances require a new live preflight. PASS requires byte-identical copies and complete manifest/read-back evidence.

### MCP-GATE-10 — Independent Auditor boundary
Engineering may record ENGINEERING_FIXED / RETEST_REQUIRED but MUST NOT assign AUDITOR_VERIFIED, CLOSED, independent verdict or Owner acceptance. The Independent Auditor is read-only by default and must inspect the exact remediation SHA using its own authority and Oracle. AI-to-AI agreement or repeated self-review is not proof of independence. PASS requires role separation and correct verification-authority labels.

### MCP-GATE-11 — Queue transition and continuation
At every package boundary, persist the result, reconcile the live queue, classify tasks READY/IN_PROGRESS/WAITING_OWNER/WAITING_AUDITOR/BLOCKED/DEFERRED/COMPLETE, select the highest-priority authorized READY task, and either start it in the same active run or record why it did not start. Do not create artificial tasks or stop at a response boundary while authorized READY work remains and execution capacity is available. PASS requires the next task or proof that no authorized READY task remains, with blockers isolated.

### MCP-GATE-12 — Closure and user report
Before reporting completion, verify package exit criteria, tests, evidence, read-backs, cross-repository sync, Auditor disposition and Owner decisions. Distinguish IMPLEMENTED, BUILD VERIFIED, TEST VERIFIED, CI VERIFIED, EVIDENCE VERIFIED, AUDIT VERIFIED, DELIVERED and HUMAN ACCEPTED. The Assistant cannot author HUMAN ACCEPTED. PASS requires every criterion to have an explicit status and evidence reference. Otherwise report INCOMPLETE/BLOCKED and the next action.



### MCP-GATE-13 — Explicit branch argument and protected-ref guard

Before every create/update/delete/commit/ref action, the Engineer MUST:
- obtain the repository's actual default branch name and current protected/main ref;
- pass the exact authorized working branch as an explicit non-empty argument in the write action itself;
- refuse the action if the tool schema cannot express an explicit branch or if the target branch is ambiguous;
- record pre-write target and protected-branch HEADs;
- after the write, read both refs again, verify the commit is on the authorized working branch, verify its parent/expected SHA and inspect the commit diff for only intended paths;
- stop immediately and open an incident if the default/protected branch moved unexpectedly.

A write with an omitted branch parameter is prohibited even if the caller believes the default is safe. The tool's default branch is never an acceptable implicit target.

PASS requires the explicit branch argument, expected-SHA binding, target-ref read-back, protected-ref non-movement and a verified changed-file list. Otherwise FAIL/BLOCKED.


## 4. Per-package control record

Every package MUST have a control record (a session log addendum may serve as the record) with: CONTROL_RECORD_ID; PACKAGE_ID; UTC start; mode; active mandate revision/blob; Owner authority reference; NCVES and Documents branch/HEAD; EAX conversation ID/latest record; checkpoint; MCP-GATE-01…13 result plus evidence; task IDs/dependencies; source records/blob SHAs; actions/failures; output paths/blob SHAs; tests/oracles/raw results; Auditor disposition; queue after package; next task or stop reason; residual unknowns/blockers.

A control record may reference another immutable artifact; it must not paraphrase an original audit finding as if it were the original source.

## 5. Mandatory fail-closed rules

- Missing active mandate or uncertain authority: BLOCKED before writes.
- Stale/mismatched HEAD: re-read and rebuild the plan; do not write against stale assumptions.
- Missing/empty explicit branch argument or ambiguous target branch: BLOCK the write. Never rely on the tool default; verify default/protected refs before and after every write.
- Missing source evidence: UNKNOWN/BLOCKED; no invented replacement.
- Missing expected-result authority: NOT_ESTABLISHED; no semantic PASS.
- Failed read-back or mirror mismatch: publication FAILED; do not claim sync.
- Unverified test/CI binding: NOT VERIFIED; do not attribute results to another SHA.
- Proposed normative-baseline/protected-branch/merge/release/deployment/phase-authorization change: STOP and require specific Owner authority.
- Host/tool/context limit: persist checkpoint and stop honestly; no background-work claim.

## 6. Current protocol conformance

The protocol is in use as an Owner-directed execution control procedure. Its existence alone does not prove conformance. Each invocation must produce a gate record with observed results. This revision is manually enforced by evidence checks; an automated validator or GitHub branch-protection integration has NOT been implemented and must not be claimed.

## 7. Relationship to governing artifacts

Active mandate: NCVES Engineering Mandate Rev0.7.1. All successor proposals Rev0.7.2 and later remain draft-only unless exact Owner approval and activation evidence is recorded. Full Independent Auditor reports and linked findings registers are the authoritative audit-delivery records. Session logs/checkpoints are append-only execution history. Sync manifests are time-bounded publication snapshots. Independent Auditor reports retain separate authority. Owner Decision Register and normative baselines remain unchanged absent a separately authorized Owner decision.

## 8. Revision history

- Rev0.1.0: initial evidence-gated control protocol.
- Rev0.1.1: adds MCP-GATE-13 after a documented default-branch targeting incident; requires explicit branch arguments and pre/post protected-ref verification.
- Rev0.1.2: aligns the per-package control record with all 13 mandatory gates and generalizes successor-mandate status references; no new authority or execution capability is created.
- Rev0.1.3: removes the redundant EDIT NCVES coordination register; binds preflight and audit handoff to full Independent Auditor reports and linked findings registers; no new authority or execution capability is created.

**End of NCVES Mandate Execution Control Protocol Rev0.1.2.**
