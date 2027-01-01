# NCVES PH-00 Layer 00 — Session Log Addendum 156

**Created UTC:** 2027-01-01T08:35:18.660Z
**Package:** NCVES-PKG-INC-002-CONTAINMENT-001
**Mode:** PROTECTED-BRANCH INCIDENT CONTAINMENT / EVIDENCE PRESERVATION
**Active mandate:** NCVES Engineering Mandate Rev0.7.1 APPROVED / ACTIVE
**Companion mandate draft:** Rev0.7.6 DRAFT / OWNER APPROVAL REQUIRED
**Execution protocol:** NCVES-MCP-001 Rev0.1.2; 13 manual evidence gates
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226
**Owner authority:** Prior explicit approval applied only to the two NCVES-INC-001 revert commits. It does not authorize NCVES-INC-002 cleanup.

## 1. Incident NCVES-INC-002

An unapproved commit appeared on NCVES main after the NCVES-INC-001 forward reverts.

- Previous main HEAD: `b380fb6ce776f5df094e1275cdeef5dfc84c9b5a`.
- New main HEAD: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- Parent: `b380fb6ce776f5df094e1275cdeef5dfc84c9b5a`.
- Commit message: `NCVES: checkpoint REPORT-040 RDX publication and auditor handoff`.
- Exactly one file added: `research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040.md`.
- Added file blob: `b82af6581541c73f2186fb5ab49c87ac332141c1`; 80 additions, 0 deletions.
- Git compare confirms no other path changed.
- The checkpoint's statement that no main write occurred is contradicted by the commit that added the checkpoint itself. Correction Addendum 001 marks that statement void.
- Documents main remained at `3963e3963a031dccd9deacf180dfe2d572087fd2`.
- No revert, deletion, reset, force-push or other cleanup was attempted.

The exact tool-call transcript for the main write is not preserved in the current record. The incident record identifies an omitted explicit branch argument as the direct cause; the Git evidence independently confirms the unintended main-branch result. No further main writes are authorized.

## 2. Incident artifacts and EDIT

- Incident record: `research/PH00/NCVES_INCIDENT_002_MAIN_WRITE.md`; shared blob `f9dd103c7c2de4db0db3b25da60efb48c868d902`.
- Checkpoint 040 correction addendum: `research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040_CORRECTION_ADDENDUM_001.md`; shared blob `3fb540b51ff44aefe275f0e6e6df7aabe3190bf4`.
- EDIT NCVES Rev0.3.4: shared blob `bcf09b63d3e10ff4ca633264513c606013ae22c7`; 96 unique sequential IDs, NCVES-EDIT-0001…0096.
- NCVES-EDIT-0096 records the incident as OPEN / OWNER DECISION REQUIRED / REVERT NOT AUTHORIZED.
- The three artifacts above were read back from NCVES and Documents working branches and matched by exact content/blob SHA.

## 3. RDX REPORT-040 boundary

- REPORT-040 blob: `465e2217871995d060e6fe0c9b8065f2c903e405`.
- Documents working-branch atomic publication commit: `7dc62634b0e09e4cef476b4baf2160e34877b122`.
- INDEX/LATEST metadata correction commit: `d74529c6feb6b0004d16fc08d5a64df94b558569`.
- NCVES working-branch mirror commit: `237268bbc01b3260406ddf9c706ced9acc75df6f`.
- Submitted exact NCVES target: `bb65ccf353ad36e440dc4704eb10d03969257b65`.
- Exact-head CI: Run #601 / ID `53113452676` / Job `164472280801` — SUCCESS, static/structural only.
- RDX default-branch LATEST remains REPORT-035; REPORT-040 is branch-local and not published to Documents main. No main publication was authorized.

## 4. Branch snapshot and write controls

Pre-write working heads for this session-log publication:
- NCVES: `44c06704dc38305d3e261b96f241be0ec1859ab7`.
- Documents: `d3cbe6f091feb317d7d2bf319396ea47b362c1cb`.

Protected refs before write:
- NCVES main: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- Documents main: `3963e3963a031dccd9deacf180dfe2d572087fd2`.

This session log is written only to the exact authorized working branch with an explicit branch argument. Post-write target refs and both protected refs must be read back; protected refs must remain unchanged.

## 5. Control-gate disposition

| Gate | Result | Evidence / boundary |
|---|---|---|
| MCP-GATE-01 | PASS | Active mandate and live refs retrieved |
| MCP-GATE-02 | PASS | EAX continuity and prior checkpoint recovered |
| MCP-GATE-03 | PASS | Bounded incident containment scope |
| MCP-GATE-04 | PASS | Main commit, parent, exact diff and added blob inspected |
| MCP-GATE-05 | FAIL / INCIDENT | NCVES main received an unapproved write; no further main write |
| MCP-GATE-06 | PASS | Incident and correction artifacts preserved |
| MCP-GATE-07 | PASS | EDIT and incident artifacts mirrored/read back |
| MCP-GATE-08 | PASS FOR REPORT-040 TARGET ONLY | Run #601 passed on submitted SHA bb65ccf…; no claim for later SHA |
| MCP-GATE-09 | PASS FOR VERIFIED MIRRORS | Exact shared blobs read back |
| MCP-GATE-10 | PASS | No Auditor/Owner acceptance claimed |
| MCP-GATE-11 | BLOCKED / WAITING_OWNER | Owner decision required for NCVES-INC-002 cleanup |
| MCP-GATE-12 | NOT_RUN | Independent Auditor review not performed |
| MCP-GATE-13 | FAIL / INCIDENT | Unapproved main-branch write demonstrates branch guard failure |

## 6. Required Owner decision and stop condition

Owner must explicitly decide whether to:
1. authorize a forward revert of the single NCVES-INC-002 checkpoint addition; or
2. retain the commit/file on main.

Until explicit direction, NCVES main must not be changed. The earlier NCVES-INC-001 authorization is not reusable for this incident. No force-push, deletion, reset, branch rewrite, merge, PR, release or deployment is authorized.

## 7. Audit state

- NCVES-INC-001: revert implemented; independent Auditor review required.
- NCVES-INC-002: OPEN / OWNER DECISION REQUIRED / REVERT NOT AUTHORIZED.
- FND-003: INCOMPLETE; full 776-pair independent audit remains required.
- FND-012: OPEN / AUDITOR RETEST REQUIRED.
- 38 frozen Audit-032 tests: no Engineering execution or Auditor retest claimed.
- PH-00: IN_PROGRESS / NOT ACCEPTED.
- Gate-00: OPEN / NOT ACCEPTED.
- Gate-08: NOT STARTED / OPEN / NOT ACCEPTED.
- PH-01: NOT AUTHORIZED.

**End of Session Log Addendum 156.**
