# NCVES Incident 002 — Unintended main-branch write

**Incident ID:** NCVES-INC-002  
**Date:** 2027-01-01  
**Status:** OPEN / OWNER DECISION REQUIRED / REVERT NOT AUTHORIZED  
**Severity:** HIGH — protected-branch process violation  
**Repository:** `2nw8m4zf5y-jpg/NCVES`

## 1. Incident summary

During publication of Audit-032 Remediation Checkpoint 040, an Engineering Assistant GitHub `create_file` call omitted the explicit `branch` argument. The GitHub operation therefore targeted the repository default branch `main`, not the authorized engineering working branch.

The write created one commit on NCVES main. This was an Engineering process failure and a breach of the manually enforced MCP-GATE-13 write protocol.

## 2. Exact Git evidence

- Previous NCVES main SHA: `b380fb6ce776f5df094e1275cdeef5dfc84c9b5a`.
- New NCVES main SHA: `bdd1f4382de6eed0aa59cd49da86034c414691ca`.
- New commit parent: `b380fb6ce776f5df094e1275cdeef5dfc84c9b5a`.
- Commit message: `NCVES: checkpoint REPORT-040 RDX publication and auditor handoff`.
- Commit tree SHA: `38ce3b3459aa2979b32599f1192fd2ee3a7c7672`.
- Exactly one changed file: `research/PH00/NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040.md`.
- File status: ADDED; 80 lines; 0 deletions.
- File blob SHA: `b82af6581541c73f2186fb5ab49c87ac332141c1`.
- File read back from NCVES main; exact blob SHA and content verified.
- NCVES working branch at incident detection: `engineering/ncves-ph00-layer00-rev050-20261226`, SHA `237268bbc01b3260406ddf9c706ced9acc75df6f`; unchanged by the accidental main commit.
- Documents main at incident detection: `3963e3963a031dccd9deacf180dfe2d572087fd2`; unchanged.

## 3. Cause and impact

**Confirmed direct cause:** the write call omitted the explicit branch argument. The tool defaulted to main.

**Impact:** one non-normative checkpoint file was added to NCVES main. No other path changed in the commit. The checkpoint content incorrectly states that main remained unchanged, because the file was committed to main itself. That statement must not be relied on without this correction record.

No source code, Requirements Register, Roadmap, Contract, Owner Decision, frozen Auditor test, PR, release or deployment was changed by this incident.

## 4. Immediate containment

- No further write to NCVES main was performed.
- No force-push, deletion, revert, branch reset or cleanup was attempted.
- Documents main was checked and remains at its prior observed SHA.
- All subsequent engineering writes must use an explicit authorized working-branch argument, an exact pre-write branch/main read, an expected-head lease where available, and post-write checks of parent SHA and changed-file list.
- The accidental file remains immutable incident evidence until the Owner decides how to handle it.

## 5. Authority and required Owner decision

**No revert is authorized by this incident record.**

The Owner previously authorized a specific rollback for NCVES-INC-001. That authorization does not automatically extend to NCVES-INC-002.

Required Owner decision:
1. Authorize a forward revert of the single accidental checkpoint file from NCVES main; or
2. Explicitly direct that the commit/file remain on main.

Until explicit direction is received, Engineering must not change NCVES main. If a revert is authorized, it must be a new forward commit with exact expected-head protection and independent post-write verification; no history rewrite or force-push.

## 6. Related records

- NCVES-REPORT-040 canonical RDX report: blob `465e2217871995d060e6fe0c9b8065f2c903e405`; its publication occurred on Documents working branch and did not modify main.
- Intended Checkpoint 040 content: blob `b82af6581541c73f2186fb5ab49c87ac332141c1`; its publication location is the incident.
- Correction addendum: `NCVES_AUDIT032_REMEDIATION_CHECKPOINT_040_CORRECTION_ADDENDUM_001.md`.
- EDIT NCVES issue: NCVES-EDIT-0096.

**End of NCVES-INC-002.**
