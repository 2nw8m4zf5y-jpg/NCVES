# NCGS Researcher / Engineering Baseline Reconciliation — 2026-12-31

**Purpose:** Reconcile the latest completed Researcher Level-2 package with the current Engineering candidate before any Researcher re-verification or Independent Auditor handoff.  
**Status:** RESEARCHER 757-ID PACKAGE COMPLETE FOR ITS PINNED CANDIDATE; CURRENT ENGINEERING 758-ID CANDIDATE NOT RE-VERIFIED; AUDITOR HANDOFF NOT READY.

## 1. Latest Researcher package

Repository: `2nw8m4zf5y-jpg/Documents`  
Research branch: `research/ncgs-full-registry-20261224`  
Research branch HEAD: `605243fc8ca62136f9eef1a5e6a5afc9780cc464`

- Latest checkpoint: `ncves отчеты/исследователь/checkpoints/NCGS-RESEARCH-175_CHECKPOINT_057.md`, blob `6a2352294cefe92c5dd270e0557e058871d78368`.
- Final reconciliation report: `ncves отчеты/исследователь/reports/NCGS-RESEARCH-175_LEVEL2_FINAL_PACKAGE_RECONCILIATION_AND_AUDITOR_HANDOFF_PREPARATION.md`, blob `8a3eede521f01775a9b89f9cb57149e0eb41b19b`.
- Full Auditor handoff: `ncves отчеты/исследователь/handoffs/NCGS-RESEARCH-175_FULL_757_LEVEL2_AUDITOR_HANDOFF.md`, blob `e1b5daa1303a6c94f09872416edca32b40d62000`.
- Current research cover: `ncves отчеты/исследователь/RESEARCH_LATEST.md`, blob `515296e4e48ed94e6f55a6097969abdc526ec54e`.

Researcher candidate baseline:
- Candidate branch: `research/ncgs-id-normalization-rev040-20261224`.
- Candidate SHA: `90f59b5c32bd91c0be9d9affc705083af056160e`.
- Contract blob: `5a3544cf3f10610918408ff9a04e1aabfc525657`.
- Registry blob: `5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b`.
- Registry schema blob: `76f4c5f2b7dfb00890c42808f730d2f520fbce2f`.
- Contract-index schema blob: `9fc40171387162f20a94cbc92e6f22dba6a8ed83`.
- Documents/main at handoff preparation: `1977a862225b41d32d9dad3b95a4f209194fd144`.
- PR #18: OPEN / DRAFT / NOT MERGED; the handoff's candidate head equals the PR head.

Researcher Level-2 totals for that exact 757-ID candidate:
- 757/757 individually investigated; 757 unique; no missing IDs; no duplicates; zero NOT ASSESSED; zero BLOCKED.
- 145 PASS; 583 PASS WITH LIMITATIONS; 13 UNDERSPECIFIED; 16 FAIL.
- Findings register: 43 total; 40 OPEN; 2 BLOCKED; 1 RETRACTED.
- F-005 HIGH / OPEN: 434 raw mismatch records; 386 affected-ID crosswalk entries; 48 discrepancy remains.
- NCGS-F-037 MEDIUM / OPEN: source-order allocation semantics remain unresolved.
- NCGS-F-049: RETRACTED by Researcher after exact-source recheck (Rev0.4 and Rev0.5 both appear in §26.2 and the pinned security tree).

The handoff is PREPARED / NOT SUBMITTED. No Independent Auditor run or acceptance is claimed.

## 2. Current Engineering candidate is a different baseline

Repository: `2nw8m4zf5y-jpg/Documents`  
Engineering branch: `engineering/ncgs-level2-audit065-remediation-20261231`  
Current Engineering HEAD before this reconciliation: `219b5e4ed6dff658ee6c507cb87e4f340c442fc2`.

- Implementation/test-source SHA: `deb0b807a3d9b55c1bff7c2d30211eabfd727f72`.
- NCGS Rev0.4.0 candidate blob: `1394c265f6e4ebcd939c7752772d83b4a3e29a8d`.
- Registry blob: `fe1f97ade8c0eb77a9b8138fa17e70d7a46beb96` (758 IDs).
- Five Owner decisions OD-001–OD-005 are applied to this engineering candidate.
- Documents/main current observed SHA: `a8ad28992b5b7cf0411b389bdfe85da43088ac9c`.
- PR #18 still has recorded base `1977a862225b41d32d9dad3b95a4f209194fd144`, older than current main; Engineering did not rebase or merge it.

**Critical baseline rule:** The Researcher package covers 757 IDs on SHA `90f59...`; it does not cover the current 758-ID Engineering candidate on SHA `deb0...`. Researcher PASS/PWL/FAIL counts and F-049 disposition cannot be transferred to the changed candidate as if independently reverified. The new ID 000758 and the OD-001–OD-005 changes require Researcher re-verification against the exact current candidate SHA before any full Independent Auditor handoff.

## 3. F-049 and AUD-004 status distinction

- Researcher disposition for `NCGS-F-049`: RETRACTED after exact-source recheck.
- Independent Auditor disposition: NOT YET VERIFIED / NOT ACCEPTED.
- Engineering/Audit-065 issue `NCGS-AUD-2026-004` remains OPEN. OD-004 applied the Owner-approved object-boundary decision by allocating NCGS-000758 to SEC-001 Rev0.5 under the existing NAGAPLAS-SEC-001 identity. This does not constitute Auditor acceptance of the Researcher retraction or closure of AUD-004.
- No retraction acceptance is claimed. Independent Auditor must inspect the exact 758-ID candidate and retraction evidence.

## 4. Roadmap, mandate and repository authority

- Dedicated NCGS Contract Roadmap Rev0.1.0: branch `roadmaps/ncgs-contract-roadmap-20261223`, blob `8007fb40a02511ede4f7982f754ce5b2814bdcb6`; status DRAFT / PROPOSED / NOT APPROVED. It has no normative effect and does not authorize implementation.
- NCGS Completion Roadmap: branch `governance/ncgs-researcher-mandate-20261224`, blob `dd7f77fcf7b825e5f90aadc81cce4f080a57c531`; tracking aid only, last updated 2026-12-26. Stage 2 is recorded as NEXT / NOT STARTED / NOT VERIFIED. Engineering has begun Stage-2 work, but does not edit this Researcher-owned tracker.
- NCGS Researcher Mandate: same governance branch, blob `768a8f58abf168ffb80016effcba260b7f2deab5`. Section 47 is ACTIVE / OWNER-APPROVED for Researcher execution only; it explicitly does not transfer Engineering or Auditor authority.
- Continuous Research Trigger blob `2e1ff67ee6c535e7deaa200194b21ea70eebec96` is Researcher-only and does not keep a model running after host execution stops.
- Applicable Engineering operating prompt: `Prompts/001_engineering_ncgs_promt.md`, blob `aa0c398496508b1f2a5d2d2001ebdb6609cff9bd`. It requires all open findings, exact-SHA engineering, actual tests/CI, issue/register updates, independent handoff and continuity.
- The active Researcher mandate uses the existing Documents repository structure. The older Engineering prompt directs research to NAGAPLAS-EAX. Existing Researcher artifacts are not moved or duplicated by Engineering; the repository destination is preserved pending any Owner-directed governance change.

## 5. Function Registry and product roadmap provenance

- Historical Function Registry snapshot: Bimob commit `d7bc5752015162b7674d4a92c52bb139fd0d5a7c`, file `NAGAPLAS_Features_F001_F120.csv`, blob `99f260655d43cbde6d8274053b17bd922e706d9e`, 120 rows.
- The snapshot is not present in current Bimob/main and is not evidence of a current live Function Registry.
- The NAGAPLAS Product 120 contract in Documents/main is PROPOSED, not an accepted current Function Registry.
- No approved current NAGAPLAS product roadmap was located in the inspected Documents, Bimob or NAGAPLAS-EAX main trees. The dedicated NCGS roadmap is itself DRAFT / NOT APPROVED.
- Roadmap/function-registry alignment therefore remains UNKNOWN / NOT VERIFIED; no product-level roadmap inference is made.

## 6. Required sequence

1. Engineering completes authorized corrections and records exact candidate SHAs.
2. Actual runtime tests and CI must execute; current workflow runs #83–#88 expose no steps/logs/artifacts, so required tests remain NOT EXECUTED.
3. Researcher re-verifies the exact 758-ID candidate and all affected IDs/dependencies; the 757-ID handoff must not be submitted as current.
4. Independent Auditor independently audits the exact reverified candidate and verifies the F-049 retraction / AUD-004 object-boundary evidence.
5. Owner acceptance remains a separate final gate.

No Researcher artifact, Auditor-owned record, canonical contract, protected main branch or PR was modified by this reconciliation.
