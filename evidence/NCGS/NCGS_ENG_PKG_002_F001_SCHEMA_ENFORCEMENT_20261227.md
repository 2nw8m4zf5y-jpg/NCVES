# NCGS-ENG-PKG-002 — F-001 Applicability Cross-Field Schema Enforcement

**Package status:** IMPLEMENTED / RETEST PENDING / FINDING OPEN  
**Implementation commit:** 8f61ba01906bff8214ed47ef2b97e40dd7c990a5  
**Branch:** engineering/ncgs-rev040-audit064-remediation-20261227  
**Date:** 2026-12-27  
**Source candidate:** 90f59b5c32bd91c0be9d9affc705083af056160e

## 1. Finding and source basis

Stable finding: F-001 — Applicability completeness and cross-field schema enforcement. Severity HIGH / OPEN.

Primary source: RESEARCH_FINDINGS_REGISTER.csv, F-001 row. Corroboration:
- Group12 deep research report: blob 19ce736f972011848678308791b188f964f7c59b; evidence ledger f06437f94668d108cab90c59fcb8736f46ff4bdb; crosswalk f9b9a40f8a8f741f30bc90a13f5987dcb6da8e5e.
- Group28 deep research report: blob 4c4b0072f47923be164bb25e9276bcf96422c3d0; evidence ledger 6f42960bec0e14f0884836f3550c32ce088cd29b; crosswalk cf07086af3da67858a5e9648e67fd2c2fccbf614.
- Candidate contract blob: 5a3544cf3f10610918408ff9a04e1aabfc525657.
- Original registry blob: 5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b.

The machine-readable status_applicability_model defines exactly seven always-applicable dimensions:
record_status, content_status, semantic_status, review_status, verification_status, approval_status, owner_acceptance_status.

It defines exactly three role-assessment dimensions:
implementation_status, integration_status, delivery_status.

## 2. Implemented changes

Schema: contracts/NCGS/schemas/ncgs-id-registry.schema.json  
New schema blob: 2bbab28c541cbcb72420a65953e156f33af62779  
Previous schema blob: 76f4c5f2b7dfb00890c42808f730d2f520fbce2f

The Draft 2020-12 schema now:
1. Pins the status_applicability_model version, allowed values and exact ten/seven/three dimension arrays.
2. Requires all seven always-applicable dimensions to remain APPLICABLE.
3. Restricts N/A rationale keys to implementation/integration/delivery.
4. Requires the matching status value NOT_APPLICABLE whenever one of those three applicability values is NOT_APPLICABLE.
5. Requires a non-empty, non-whitespace, field-specific rationale for every N/A role dimension.
6. Rejects NOT_APPLICABLE status without matching applicability.
7. Rejects orphan rationale fields.
8. Requires NOT_ASSESSED status when role applicability is UNASSESSED.
9. Rejects unknown rationale dimensions and model-array drift.

Added an independent semantic validator:
- contracts/NCGS/tests/validators/applicability_validator.py
- blob d2d0587b37f4636e245afb2904c1f0529d283cf4

Added positive/negative/boundary tests:
- contracts/NCGS/tests/test_applicability_validator.py
- blob 10b6560901da7d76054ec184cf4e95fa2f63589d

Updated test documentation and CI to run the applicability validator and retain its JSON report.

## 3. Current 757-entry instance

Engineering inspected the pinned status model and all 757 current registry entries.

- Entries: 757.
- Exact status/applicability key sets: 757/757.
- Seven always-applicable dimensions: APPLICABLE for 757/757.
- implementation/integration/delivery: UNASSESSED applicability and NOT_ASSESSED status for 757/757.
- NOT_APPLICABLE values: 0.
- Populated N/A rationale objects: 0.
- Session-side independent cross-field check: 0 violations across 757 entries.

No registry status values were changed. No N/A conclusions were inferred from Markdown kind alone. The 757 role-dependent assessments remain outstanding.

The session-side check is an Engineering observation, not a Python test run, Draft 2020-12 execution or CI result.

## 4. CI and test status

Workflow: NCGS Rev0.4.0 Draft Validation  
Run ID: 52128973176  
Head SHA: 8f61ba01906bff8214ed47ef2b97e40dd7c990a5  
GitHub conclusion: FAILURE. The job has no step records, no log URL and no artifacts. No test command ran.

Therefore:
- Draft 2020-12 meta-schema validation: NOT EXECUTED.
- Registry schema instance validation: NOT EXECUTED.
- Python applicability tests: NOT EXECUTED.
- Applicability CLI: NOT EXECUTED.

This is an execution-infrastructure blocker, not evidence that the implementation tests failed. Root cause of runner allocation remains UNKNOWN.

## 5. Remaining F-001 work and Owner decision

F-001 acceptance requires the three role-dependent applicability dimensions to be assessed per object, without guessing. The current model explicitly states that no execution obligation or N/A conclusion is inferred from Markdown kind alone. The 757 current entries therefore remain UNASSESSED / NOT_ASSESSED for implementation, integration and delivery.

The schema gap is implemented, but F-001 remains OPEN until:
1. Evidence-based per-object applicability criteria and evidence thresholds are approved or supplied by Owner.
2. Each of the 757 objects is reviewed in semantic context for implementation, integration and delivery.
3. Every NOT_APPLICABLE decision carries a field-specific rationale and evidence; ambiguous objects remain explicitly UNASSESSED until adjudicated.
4. Full tests run on the exact candidate SHA.
5. Independent Auditor retests the exact implementation SHA.

Owner decision proposal: NCGS_F001_OWNER_DECISION_PROPOSAL_20261227.md.

No normative contract text was changed. No finding was closed. No human acceptance is claimed.
