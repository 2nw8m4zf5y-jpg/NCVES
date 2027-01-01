# NCGS-AUD-2026-004 / F-049 — Auditor record contradiction

Date: 2026-12-31
Status: CONFLICTED AUDITOR RECORDS / CLARIFICATION REQUIRED
Mode: Evidence reconciliation only; Engineering does not amend Auditor-owned reports.

## Exact Auditor sources

1. **Auditor Addendum 004-001**
   - Path: `ncves отчеты/аудитор-для-инженера/reports/20261231_NCGS_LEVEL2_AUDITOR_FINDINGS_ADDENDUM_AUDIT_065_004.csv`
   - Blob: `94750249ca32303432cff6d984e62bd641699a9c`
   - Introducing commit: `8d46f8825392525a75cc489b95a1d09ea17d4eb0`
   - Commit time: 2026-12-31T05:33:45Z
   - Row `NCGS-AUD-2026-004-ADD-001` states that the claim of Rev0.5 omission is false and that this verifies the Researcher F-049 retraction. It keeps a separate ID-granularity question open.

2. **Auditor Remediation Verification Register**
   - Path: `ncves отчеты/аудитор-для-инженера/reports/20261231_NCGS_LEVEL2_REMEDIATION_VERIFICATION_REGISTER_AUDIT_065.csv`
   - Blob: `51a923d7d2dbbf2f39768567791efdbbda2b592d`
   - Introducing commit: `ebcde2ea915f2133624418873b7171aefac5e2be`
   - Commit time: 2026-12-31T04:42:36Z
   - Row `NCGS-AUD-2026-004` status: `RETRACTION VERIFIED; SEPARATE ID-GRANULARITY QUESTION OPEN`.

3. **Auditor Final Closeout**
   - Path: `ncves отчеты/аудитор-для-инженера/reports/20261231_NCGS_LEVEL2_AUDIT_065_CLOSEOUT.md`
   - Blob: `ecb8388677be7f3312960498fa0a142a2cfd95fe`
   - Introducing commit: `711908f2e3dcf4032214052bd134ac17106ef1f6`
   - Commit time: 2026-12-31T05:40:02Z
   - Section 2 states: `F-049 retraction: independent verification remains outstanding; no retraction acceptance is claimed.`

4. **Auditor Final Continuation Checkpoint 011**
   - Path: `ncves отчеты/аудитор-для-инженера/reports/20261231_NCGS_LEVEL2_CONTINUATION_CHECKPOINT_AUDIT_065_011.md`
   - Blob: `67f5866d60f09787df225ca589f721382c73db6d`
   - Introducing commit: `ad4c8e70d98e4fbff53a5ae93121270c43902b12`
   - Commit time: 2026-12-31T05:39:50Z
   - Open-findings section says F-049 retraction verification remains open/unresolved.

## Contradiction

The earlier Auditor addendum and remediation verification register explicitly mark the retraction VERIFIED, while the later closeout and final checkpoint state that independent retraction verification remains outstanding. The closeout/checkpoint were committed after the addendum. The Auditor records therefore conflict within the same Audit 065 stream.

Engineering cannot choose which Auditor-owned record is authoritative or silently overwrite the Auditor's closeout. The status is recorded as CONFLICTED pending Auditor clarification.

## Separate Owner decision

Owner Decision ENG-NCGS-OD-004 separately approved representing SEC-001 Rev0.5 as NCGS-000758 while retaining Rev0.4 under NAGAPLAS-SEC-001. This decision resolves the Owner-controlled object-boundary choice in the Engineering candidate. It does not itself settle the Auditor record contradiction or constitute an Independent Auditor retest of the new ID.

## Required Auditor clarification

The Independent Auditor should issue an append-only correction or clarification that:
1. states whether NCGS-AUD-2026-004-ADD-001 and the remediation register's `RETRACTION VERIFIED` disposition remain valid;
2. corrects or supersedes the contradictory closeout/checkpoint wording without deleting historical records;
3. distinguishes the false omission claim from the separate Rev0.5 ID-granularity question;
4. retests NCGS-000758 and OD-004 on the exact current candidate SHA.

## Non-claims

- Engineering does not mark F-049 closed.
- Engineering does not invalidate the Auditor's verified-retraction addendum.
- No Auditor-owned file was modified.
- No Owner acceptance or overall NCGS conformance is inferred.


## 5. Researcher retraction source verified — Auditor conflict remains open

A precise source for the Researcher retraction was recovered. It is Documents issue #36, comment 8258870925 (2026-12-31T15:57:29Z), not NAGAPLAS-EAX issue #36:
https://github.com/2nw8m4zf5y-jpg/Documents/issues/36#issuecomment-8258870925

The comment identifies the latest Researcher package NCGS-RESEARCH-175 and records F-049 as RETRACTED after exact-source recheck because Rev0.4 and Rev0.5 both appear in §26.2 and the pinned security tree. The cited Researcher evidence was independently read from branch research/ncgs-full-registry-20261224 at HEAD 605243fc8ca62136f9eef1a5e6a5afc9780cc464:
- Checkpoint 057: blob 6a2352294cefe92c5dd270e0557e058871d78368.
- Final reconciliation report: blob 8a3eede521f01775a9b89f9cb57149e0eb41b19b.
- Corrected 757-ID Auditor handoff: blob e1b5daa1303a6c94f09872416edca32b40d62000.

This is verified Researcher evidence, not Independent Auditor acceptance. The Researcher handoff is pinned to candidate SHA 90f59b5c32bd91c0be9d9affc705083af056160e with 757 IDs. The current Engineering candidate is a different 758-ID baseline containing NCGS-000758 under OD-004; current candidate code SHA at this recheck is 0c20682e3c871078f1d8a30359c8bb4fa2dc2513. Therefore the 757-ID retraction evidence cannot be transferred as Auditor acceptance of the 758-ID candidate.

NCGS-AUD-2026-004 remains OPEN until the Independent Auditor verifies the exact 758-ID candidate, the Researcher retraction evidence and the OD-004 object-boundary correction. No retraction acceptance or Auditor closure is claimed.


## 6. Current 758-ID candidate CI result

The current Engineering candidate SHA 0c20682e3c871078f1d8a30359c8bb4fa2dc2513 passed CI run #102 (53083365326), including 50 tests, all 12 date/date-time format assertions, expected inventory 5/5 (scope PARTIAL), and 758/758 registry preview matches. This is not a F-049-specific independent test and does not resolve the Auditor record conflict. The Researcher retraction remains tied to the 757-ID SHA 90f59b5c32bd91c0be9d9affc705083af056160e. Auditor retest of the exact 758-ID candidate remains required.


## 7. Exact 758-ID candidate after ENG-NCGS-OD-010 — 2027-01-01

The current Engineering branch still contains 758 registered IDs, including NCGS-000758 under OD-004. The F-006 document-identity correction changed only the wording of NCGS-000214 and preserved its ID; it did not alter the 758-ID object boundary.

- Documents engineering branch HEAD at checkpoint 028: 42c77942df98ab204b7b184115e30b3282adcaa2.
- Candidate contract blob: f9bffd2a824b6ad648c4d35696147dcc4dfe0ac5.
- Candidate registry blob: 38f1e30d69b58a931a9001484b42e2690052d52a.
- Contract Index blob: bb80d18a51744f5dc3722d294f6a48f82a0d7b40; expected-inventory blob: 78e2249a8aae414dd0e4ede7c2262ae17942c1ba.
- Registry entries: 758; NCGS-000758 present: true.
- Expected inventory includes SEC-001 Rev0.5: true.

The Researcher retraction evidence remains tied to the 757-ID candidate commit 90f59b5c32bd91c0be9d9affc705083af056160e. The 758-ID candidate requires an Independent Auditor retest against the exact source and registry blobs above. The Auditor record contradiction remains unresolved; Engineering does not amend the Auditor closeout or claim F-049 closed.
