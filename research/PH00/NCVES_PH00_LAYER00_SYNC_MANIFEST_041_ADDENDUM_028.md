# NCVES PH-00 Layer00 — Sync Manifest 041 Addendum 028

**Applies to:** Sync Manifest 041 and Addenda 001–027  
**Date:** 2026-12-29  
**Status:** SYNCHRONIZED / EXACT READ-BACK VERIFIED  
**Normative effect:** NONE  
**Working branch:** `engineering/ncves-ph00-layer00-rev050-20261226`.

## 1. Package 070 synchronized artifacts

| Artifact | NCVES path | Documents path | Shared Git blob SHA | NCVES commit | Documents commit |
|---|---|---|---|---|---|
| SYS-002 Fixture Proposal 001 | `research/PH00/NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURE_PROPOSAL_001.md` | `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURE_PROPOSAL_001.md` | `1f59db98b87a62735d413df1905091ed49f6f54d` | `69d531263cd9f4bdb8a17a2e0a971f99b5a15601` | `260680de2016fafd6bb727e79ae694b4985e3531` |
| SYS-002 Synthetic Fixtures 001 | `research/PH00/NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURES_001.csv` | `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURES_001.csv` | `5e5bad7edb1ff6628be239bc48e77af8337d6c04` | `bf02ff48f8bb828ccea15bde1523897ac233c231` | `93f1b686be1d0428598f2ce138c00e2115eeb0e5` |
| Evidence Package Index Addendum 016 | `research/PH00/NCVES_SYS288_BATCH001_EVIDENCE_PACKAGE_INDEX_ADDENDUM_016.md` | `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_EVIDENCE_PACKAGE_INDEX_ADDENDUM_016.md` | `8b43728dcea60bc68ce9313406a3d8afa83385fb` | `bf02ff48f8bb828ccea15bde1523897ac233c231` | `93f1b686be1d0428598f2ce138c00e2115eeb0e5` |
| Session Log 041 Addendum 028 | `research/PH00/NCVES_PH00_LAYER00_SESSION_LOG_041_ADDENDUM_028.md` | `ncves отчеты/исследования/PH00/NCVES_PH00_LAYER00_SESSION_LOG_041_ADDENDUM_028.md` | `45a2d744bae9fd238cb84d853c26a08c1ab4e1dd` | `5cd4e6c4ed5763863298e89c35ab6faa7e962765` | `be5b071c322e7425235a9f4cd7df60035a1c99dc` |

All four final artifact pairs were fetched back from both repositories. Exact content and Git blob SHA matched.

## 2. Fixture status

- Synthetic cases: 8.
- CSV columns: 21.
- Original source content and immutable reference are separate fields.
- CASE-05: immutable reference present; authorization and retention UNKNOWN.
- CASE-07: lineage review eligible; authenticity/custody UNKNOWN.
- CASE-08: real-source placeholder not loaded.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.
- Real source bytes loaded: NONE.

## 3. Governing status and EAX

- Engineering Mandate Rev0.7.1: shared blob `12be92c852e46095a00e106316177a1d6b88675b`, APPROVED / ACTIVE.
- Continuous Execution Directive Rev0.1.0: shared blob `780c3f33b8fcf63bd663d45de5f7e44e3e2e59fa`, APPROVED / ACTIVE / NON-NORMATIVE.
- Pre-turn EAX HEAD: `61c0b727dfa91e356987b960925a21de44268639`, branch `conversation-archive/bootstrap`; seq126/127 were the latest verified records.
- Current turn's EAX pair is a separate required archive operation; no archive success is claimed here.

No tests, CI, Independent Audit, Owner acceptance, merge, release or deployment are claimed. No protected or normative baseline was modified.

## 4. Repository heads after artifact and session-log commits

- NCVES: `5cd4e6c4ed5763863298e89c35ab6faa7e962765`.
- Documents: `be5b071c322e7425235a9f4cd7df60035a1c99dc`.

This manifest is added in a subsequent commit; its own commit is reported by the verified branch ref and final session report rather than self-referenced here.

**End of Sync Manifest 041 Addendum 028.**
