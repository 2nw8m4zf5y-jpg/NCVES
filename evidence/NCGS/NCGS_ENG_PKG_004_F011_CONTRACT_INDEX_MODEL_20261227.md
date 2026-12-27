# NCGS-ENG-PKG-004 — F-011 §11.2 Contract Index Model

**Status:** IMPLEMENTED IN CANDIDATE / RETEST PENDING / FINDING OPEN  
**Branch:** engineering/ncgs-rev040-audit064-remediation-20261227  
**Base:** 1d1401e9ddbaef75f6c138217c5a277e

## Normative source checked
NCGS Rev0.4.0 candidate §11.2 (IDs NCGS-000267–000278), §11.3 (NCGS-000279–000281), §5.1, §6, §8.1–§8.2 and §24.4–§24.5. No normative contract text changed.

## Implemented in this package
- Strict Draft 2020-12 entry schema now requires all §11.2 minimum fields: contract identity/title/revision; subject-family and refinement classification; derived cross_cutting; lifecycle; owner/approver; canonical source and exact Git/spec identity; parent/child links; typed relationships; dependencies; implementation authorization; verification/integration/delivery/acceptance states; open conflicts/deviations/unresolved blockers.
- Additional properties are rejected by the entry schema.
- Top-level index schema requires explicit generation status/method and source metadata, transition-event and evidence input lists.
- Semantic validator checks canonical taxonomy ordering, derived cross_cutting, duplicate exact contract identity, parent/child reciprocity, relation source identity, target resolution and generation-source consistency.
- Added a synthetic complete fixture and seven tests.
- Existing SEC-001 example is explicitly marked NOT_GENERATED / partial and intentionally remains invalid under the complete §11.2 model until approver, spec_hash and other fields are supported by authoritative records.

## Limitations
- Implementation authorization uses the §8.2 implementation-state vocabulary; no additional authorization state was invented.
- UNVERIFIED is admitted in verification_state because §24.5 explicitly requires this projection after evidence revocation.
- Full graph cycle detection, cross-contract dependency cycle adjudication, index generation from real metadata, event/evidence projection, and all record schemas remain separate work.
- F-011 remains OPEN pending a full authoritative index instance, full graph validator, execution on exact SHA and Independent Auditor retest.
- Tests and schema validation are NOT EXECUTED in CI due the previously observed runner-allocation failure. No PASS or closure is claimed.
