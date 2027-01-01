# NCGS Level 2 Engineering Continuity Index

**Status:** IN PROGRESS / NOT ACCEPTED / NOT VALIDATED  
**Last verified:** 2027-01-01  
**Purpose:** Navigational index for NCGS Level 2 Engineering remediation. This file does not replace raw conversation records, source files, CI logs, Auditor reports, or Owner decisions.

## 1. Authority and scope

- Operating mandate: canonical NCGS Researcher/Engineering mandate in Documents repository; EDIT NCGS was checked against it before execution.
- Owner decisions: OD-005 defines the five-identity expected inventory; OD-006 authorizes the typed relation-edge candidate. OD-007 is a proposal only and is NOT APPROVED.
- Normative boundary: NCGS Rev0.3.2 and main are unchanged; no Auditor-owned canonical register was edited; no merge or Owner acceptance is claimed.
- Roadmap alignment: BLOCKED / NOT VERIFIED. No current canonical product roadmap artifact was located in the live target sources. This is contract-governance remediation, not product feature selection; no Function ID is inferred.

## 2. Live repositories and exact revisions

| Repository | Branch | Current HEAD / evidence SHA | Role |
|---|---|---|---|
| Documents | engineering/ncgs-level2-audit065-remediation-20261231 | bb828c2c0424e5a24482be119eeea3a2648fa119 | Canonical Engineering work branch |
| Documents code candidate | same branch | 0c20682e3c871078f1d8a30359c8bb4fa2dc2513 | Exact code SHA verified by CI run #102 |
| NCVES | engineering/ncgs-level2-audit065-continuation-20261231 | 9cb43b8778325ece7c56d7ce05549874cc7fe947 | Synchronized evidence mirror |
| Bimob | feature/nagaplas-foundation-001 | A-Z ledger update commit aea08576721d9bf175e024d2ca2c4f64a1863ded | Plugin completion ledger observation only |

Main was not modified. The current Engineering branch has no PR. PR #18 is a separate OPEN/DRAFT/UNMERGED Researcher candidate on branch research/ncgs-id-normalization-rev040-20261224, SHA 90f59b5c32bd91c0be9d9affc705083af056160e; it is not this Engineering branch.

## 3. Core contract and decision sources

- Rev0.4.0 candidate contract: contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md, blob 1394c265f6e4ebcd939c7752772d83b4a3e29a8d.
- Rev0.4.0 registry: contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json, blob fe1f97ade8c0eb77a9b8138fa17e70d7a46beb96.
- OD-005 Owner Decision Register and expected inventory: expected inventory blob e82766df5331b45aff38f19ee7d2911d16ca2686; Owner Decision Register blob b61d79406a33a5181c14a28d8a2585d9e81e0bf8.
- OD-006 typed relation-edge candidate: contract-index-entry schema and validator in the Engineering branch; candidate only, no normative acceptance.
- EDIT queue: contracts/NCGS/remediation/EDIT NCGS.md.
- Remediation register: contracts/NCGS/remediation/NCGS_LEVEL2_AUDIT065_REMEDIATION_REGISTER.md.
- Evidence register: contracts/NCGS/remediation/NCGS_LEVEL2_EVIDENCE_REGISTER.csv.
- Master test register: contracts/NCGS/remediation/NCGS_LEVEL2_MASTER_TEST_REGISTER.csv.
- Engineering response register: contracts/NCGS/remediation/NCGS_LEVEL2_ENGINEERING_RESPONSE_REGISTER.csv.
- Latest checkpoint: NCGS_AUD_065_ENGINEERING_CONTINUATION_CHECKPOINT_016_20270101.md.

## 4. Finding and defect map

| Finding | Current Engineering state | Remaining authority gate |
|---|---|---|
| F-006 | Rev0.4.0 §29.1 proposal amendment exists; original §9 item 1 remains visible | Canonical Auditor row restoration and Owner approval |
| F-008 | Seven core schemas plus jsonschema[format]==4.23.0; FormatChecker tests all 12 date/date-time fields; CI #102 pass | Canonical Auditor row restoration, Owner approval, Auditor retest |
| F-010 | Typed relation edges include source_requirement_id, target_requirement_id, exit_condition; graph/cycle tests pass | Canonical Auditor row, full split/merge rubric, Owner policy, Auditor retest |
| F-011 | OD-005 expected inventory and source blob checks pass for five identities | Global scope, Bimob/other repository authorization, Auditor retest |
| F-049 | Researcher retraction source verified at 757-ID baseline | Auditor contradiction remains; current 758-ID candidate requires independent retest |
| F-037 / historical tail | 000751–000757 remain UNPROVEN | Authoritative source chronology and Auditor review |

Relevant EAX issues: #132 (F-006), #134 (F-008), #136 (F-010). Their comments are intake acknowledgements, not Owner/Auditor closure.

F-049 Researcher source: Documents issue #36 comment 8258870925; Researcher branch research/ncgs-full-registry-20261224 HEAD 605243fc8ca62136f9eef1a5e6a5afc9780cc464; checkpoint 057 blob 6a2352294cefe92c5dd270e0557e058871d78368; final report blob 8a3eede521f01775a9b89f9cb57149e0eb41b19b; 757-ID handoff blob e1b5daa1303a6c94f09872416edca32b40d62000. This does not establish Auditor acceptance of the 758-ID candidate.

## 5. Engineering work packages

- EDIT-001…005: configured Engineering fixes and CI verified; Auditor retest pending.
- EDIT-006: policy enforcement CI verified; historical chronology for 000751–000757 unresolved.
- EDIT-007: F-008 technical fix CI verified; F-006 proposal amendment and F-010 typed-edge candidate verified; canonical rows and Owner/Auditor policy gates remain.
- EDIT-008: Researcher F-049 retraction source verified; Auditor conflict open.
- EDIT-009: known scope 5/5 and six source blobs verified; global scope PARTIAL; Owner confirmation pending.
- EDIT-010: NOT STARTED; requires resolution of external dependencies and final integrated audit.

## 6. Tests and CI evidence

- Master test register contains NCGS-ENG-TST-001…035.
- CI run #102: run ID 53083365326, job 164378059860, exact code SHA 0c20682e3c871078f1d8a30359c8bb4fa2dc2513, SUCCESS.
- 50 unittest methods passed: 33 contract-index, 15 registry-preview, 2 core-schema format methods.
- Seven core schemas validated as Draft 2020-12; all 12 date/date-time fields tested with valid and invalid samples using FormatChecker.
- Expected inventory: 5/5 identities, scope PARTIAL; all five canonical source blobs plus OD-005 register blob verified.
- Registry preview: 758/758 matches; zero mismatches; 434 raw/disposition rows; seven historical UNPROVEN IDs 000751–000757.
- Artifact ID 18378633092; size 1346; GitHub-reported ZIP SHA-256 45dab46409835d416b7334700bbf92fb1859c43841455b5f546d9840cc120edf. Metadata only; archive not retrieved.
- Raw log: NCGS_OD006_CI_RUN_102_SUCCESS_LOG_20270101.txt, blob b91e0c266a8ef9cfb74b45ba7bfac2c45cf58b24.

## 7. Synchronization and recovery

Documents and NCVES mirror files were read back and matched by Git blob SHA for:
- seven core schemas, requirements, FormatChecker test, workflow;
- EDIT NCGS, remediation/evidence/test/response registers, readiness, checkpoints, raw CI log;
- F-006/F-008/F-010 source recheck, F-049 conflict evidence, source recovery addendum.

Resume from EDIT-007/008 evidence and authority reconciliation. Do not mark the global index COMPLETE. Do not implement OD-007 or add Bimob to the global inventory without explicit Owner authorization. Do not change Rev0.3.2, main, Auditor-owned records, or normative status.
