# NCGS-F-006 / F-008 / F-010 — Legacy disposition versus missing-row reconciliation 003

Date: 2026-12-31
Status: CONFLICTED CROSS-VERSION DISPOSITION / RESEARCHER-AUDITOR ADJUDICATION REQUIRED
Authority: Engineering evidence reconciliation only.

## 1. Conflicting mapping sources

### 1.1 Earlier Engineering mapping (2026-12-27)

Repository: `2nw8m4zf5y-jpg/NCVES`
Branch: `engineering/ncgs-rev040-audit064-evidence-20261227`
Path: `evidence/NCGS/NCGS_AUD_006_FINDING_REFERENCE_MAPPING_20261227.csv`
Blob: `f06e5749728d2edc75d0e4f9ffeb8ccf369baef0`

It explicitly classified:
- F-006 → `LEGACY_VERIFIED_REMEDIATED` for the candidate SHA, with revision-specific retest required;
- F-008 → `LEGACY_OWNER_ADOPTION_PENDING`, candidate retest passed, Owner Adoption pending;
- F-010 → `LEGACY_DISPOSITION_ONLY`, candidate retest passed, Owner Adoption pending.

The associated report `evidence/NCGS/NCGS_AUD_006_FINDING_REFERENCE_RECONCILIATION_20261227.md`, blob `1f071bfc5da05e51e61c43477854c49ce02274cf`, states that the mapping resolves all 19 occurrences but requires Independent Auditor retest and does not claim Owner Adoption.

### 1.2 Later Engineering mapping (2026-12-31)

Repository: `2nw8m4zf5y-jpg/Documents`
Branch: `engineering/ncgs-level2-audit065-remediation-20261231`
Path: `contracts/NCGS/remediation/evidence/NCGS_AUD_006_FINDING_REFERENCE_DISPOSITION.csv`
Blob: `b9a4935191d0d8d553f8582f8393cbabbc91d035`

It classifies the F-006, F-008 and F-010 references as `MISSING_CANONICAL_RECORD`, with `RESEARCHER/AUDITOR MUST RESTORE`, because those rows are absent from the pinned 43-row Audit 064 Findings Register blob `5289dd9c22fd03ead5d1b20511e5665ff5b5eb9e`.

## 2. New primary-source evidence

A historical NCGS Findings Register snapshot was located in Documents PR #4 branch:
- commit: `6400f3a699eaf22bbdda492a0d254a5d7a7cc3de`;
- path: `contracts/NCGS/research/eax-snapshot/docs/ncgs/NCGS_FINDINGS_REGISTER.md`;
- blob: `f9c58b571b55f22703c463cd6d7451e7e3d83e39`.

EAX issue records:
- F-006: NAGAPLAS-EAX issue #132;
- F-008: NAGAPLAS-EAX issue #134;
- F-010: NAGAPLAS-EAX issue #136.

The snapshot and issues recover stable identities, titles, severity, historical source excerpts and candidate disposition history. They do not prove which of the two later Engineering mapping dispositions should govern the current 43-row register.

## 3. Finding-specific status reconciliation

| Finding | Earlier mapping | Later mapping | Recovered source | Current engineering conclusion |
|---|---|---|---|---|
| F-006 | Legacy verified remediated for prior candidate SHA; revision-specific retest required | Missing canonical row | Issue #132 and historical snapshot row | Source identity recovered; prior retest status is candidate-specific; current canonical/legacy disposition needs Researcher/Auditor decision |
| F-008 | Legacy candidate retest passed; Owner Adoption pending | Missing canonical row | Issue #134 and historical snapshot row | Source identity recovered; Owner Adoption remains unproven; current canonical/legacy disposition needs Researcher/Auditor decision |
| F-010 | Legacy candidate retest passed; Owner Adoption pending | Missing canonical row; Audit 065 closeout says split-rubric issues remain open | Issue #136 and detailed research updates in historical snapshot | Source identity and technical issue recovered; current acceptance rubric/status is unresolved and must not be inferred from old retest |

## 4. Why Engineering does not select one mapping

The 2026-12-27 and 2026-12-31 maps are Engineering artifacts, not two independent Auditor decisions. The pinned 43-row register's absence is a fact, but absence alone does not determine whether an old finding should be restored as a current row or retained as a legacy disposition. The EAX source records provide additional provenance but do not grant Owner Adoption or Independent Auditor acceptance.

F-010 is especially sensitive: Audit 065 closeout explicitly says F-010 and split-rubric issues remain open, while the earlier mapping labels it a legacy candidate retest with Owner Adoption pending. OD-006 has since implemented the unified edge model in the engineering candidate, but it does not supply the missing canonical acceptance rubric or close F-010.

## 5. Required next action

Researcher/Auditor must:
1. compare the original Researcher LATEST/master report, Changelog, EAX issue bodies and historical Findings Register snapshot;
2. determine whether each finding remains a legacy disposition or must be restored as a canonical current row;
3. preserve the prior candidate-specific retest and Owner Adoption distinctions;
4. supply exact current acceptance criteria, especially the F-010 split-rubric;
5. publish an append-only correction to the 19-occurrence mapping and 43-row register reference state;
6. allow Independent Auditor to verify the exact current candidate SHA.

## 6. Non-claims

- No finding status was changed.
- No row was inserted into the pinned 43-row register.
- No previous legacy disposition was silently discarded.
- No Owner Adoption, Independent Auditor acceptance or closure is claimed.
