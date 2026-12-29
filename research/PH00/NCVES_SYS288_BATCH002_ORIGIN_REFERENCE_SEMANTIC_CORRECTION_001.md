# NCVES PH-00 Batch002 — Origin-Reference Semantic Correction 001

**Finding ID:** NCVES-ENG-RESEARCH-FND-001
**Finding type:** Engineering research / evidence-provenance consistency
**Severity:** MEDIUM
**Status:** RETESTED / OPEN — CORRECTED DRAFT PREPARED; INDEPENDENT REVIEW AND OWNER DISPOSITION PENDING
**Date:** 2026-12-29
**Normative effect:** NONE
**Affected scope:** FND-008 Batch002, SYS-026…SYS-050
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226
**Baseline before correction:** NCVES HEAD cd619392536cc8e6335e5b836cb8386e69e1b425; Documents HEAD 4f6a0c7305eb52b3a0c199bc87b2e19c7866bbf8.

## 1. Finding

The Batch002 reconciliation draft stores research-assessment artifacts in the field named `origin_source_reference`. The active Requirement Origin / SYS-288 Completion Method defines that field as the exact authoritative source location for the requirement origin, or `NOT_RECORDED` when no such source has been established.

The B04 research report, B04 evidence matrix and AUDIT028 stakeholder-mapping review are not the originating authoritative source for SYS-026…SYS-034. They are research/review artifacts used to assess the absence or status of origin evidence. Placing their blob references in `origin_source_reference` conflates the evidence used to conduct an origin assessment with the origin source itself.

This is an evidence-field semantic defect in a non-normative reconciliation artifact. It does not mean that the file asserts the requirement origin is established: the existing `origin_evidence_status` remains NOT_ESTABLISHED_AS_REQUIREMENT_ORIGIN. The field mismatch nevertheless creates an avoidable provenance ambiguity.

## 2. Required field semantics

The controlling method is:

- Path: `specifications/verification/NCVES_REQUIREMENT_ORIGIN_AND_SYS288_COMPLETION_METHOD_Rev0.1.0_DRAFT.md`
- Git blob: `a21db54b580039f13c160c0711aae112a9fc6058`

Its current worksheet semantics state that all 310 rows retain:
- `origin_class_disposition=UNASSESSED`;
- `origin_source_reference=NOT_RECORDED`;
- `origin_evidence_status=NOT_ESTABLISHED`.

It also states that a non-empty placeholder is not substantive completion and that change-history references must resolve to actual controlled change records.

Accordingly:
- `origin_source_reference` must identify the actual authoritative origin source, or remain `NOT_RECORDED`.
- Research reports, research evidence matrices, audit mapping reviews, and reconciliation artifacts belong in separate assessment-evidence fields.
- A research artifact can document that the origin was not found; it cannot become the requirement's origin source by being cited in the assessment.

## 3. Exact reproduction

### 3.1 Affected original file

- Path: `research/PH00/NCVES_SYS288_RECONCILIATION_BATCH002_SYS026_SYS050.csv`
- Blob: `d3a978537d952f247f337d0343a0a484b669311e`
- First/only inspected file commit: `f1246cd74d0aec271d024f4811955377d6477a6a`
- Commit time: 2026-12-26T07:20:07Z.

Observed values:
- SYS-026…SYS-029 and SYS-034: B04 report and matrix blob references in `origin_source_reference`.
- SYS-030…SYS-033: B04 report and matrix plus AUDIT028 mapping-review CSV blob reference in `origin_source_reference`.
- SYS-035…SYS-050: `NOT_RECORDED`.
- The first nine rows use `origin_evidence_status=NOT_ESTABLISHED_AS_REQUIREMENT_ORIGIN`; the remaining sixteen use `NOT_ESTABLISHED`.

### 3.2 Why the populated references are not origin sources

- B04 report: `NCVES_PH00_RESEARCH_BATCH_04_SYS026_SYS034_Rev0.1.0_DRAFT.md`, blob `4c4e1834bb961096d459472dcf6ccb2e715e2283`, scope SYS-026…SYS-034, preliminary research DRAFT / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
- B04 matrix: `NCVES_PH00_RESEARCH_BATCH_04_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv`, blob `404f56ed7ac093648bfb1c68d6e79f4aaa36e5d7`, nine research-evidence rows. Its columns are Evidence_ID, Requirement_ID, Claim_or_Question, Source_and_Locator, Source_Type, Evidence_Summary, Applicability, Limitations_or_Gaps, Proposed_Verification and Status. It is an assessment matrix, not a requirement-origin register.
- AUDIT028 mapping review: `ncves отчеты/аудитор-для-инженера/reports/20261224T092000Z-028_NCVES_PH00_STAKEHOLDER_MAPPING_REVIEW.csv`, blob `29dfff52bf46657378483e513eb4291a74365b59`. It is a stakeholder-mapping review; its rows say PRELIMINARY_ANALYST_REVIEW_ONLY and CANDIDATE_ONLY_NO_CONTROLLED_REGISTER_CHANGE. It does not establish SYS-030…SYS-033 requirement origin.

The B04 report itself distinguishes exact contract/register declarations from directly retrieved authoritative sources and retains UNKNOWN where origin is not established.

## 4. Research evidence available for all 25 Batch002 rows

The original Batch002 reconciliation file was also incomplete as an index of the research assessment artifacts available on the separate research branches. The following research artifacts were fetched and their exact Git blob identities verified in both repositories:

| Requirement scope | Research report blob | Evidence matrix blob | Branch heads |
|---|---|---|---|
| SYS-026…SYS-034 | 4c4e1834bb961096d459472dcf6ccb2e715e2283 | 404f56ed7ac093648bfb1c68d6e79f4aaa36e5d7 | NCVES engineering branch @ cd619392536cc8e6335e5b836cb8386e69e1b425; Documents engineering branch @ 4f6a0c7305eb52b3a0c199bc87b2e19c7866bbf8 |
| SYS-035…SYS-048 | 1c93207571d8097ad64c137ccd594e0aad2bcc48 | 2568e7e2a5d8f04559f213097f92b6e188379fd5 | NCVES Group05 @ 38e5b967e92dd8a7413b1025f7c99fb220da80fa; Documents Group05 @ 9a6ab8cbabbb7cab8dc2d674351e68b0f051c71d |
| SYS-049…SYS-062 | 86a76c3869a8cedd0d8316cd4b202e3e7b52ebbd | 41aaf6970e89b8998423d96d664422b26ab4eb7b | NCVES Group06 @ f8bd8f7bc954a5e21e28fc633c982604a2827dc7; Documents Group06 @ 23e4de44e8f9be0f6629ead8393dd59b49bc2ba1 |

The B05 report/matrix cover exactly SYS-035…SYS-048 (14 rows). The B06 report/matrix cover exactly SYS-049…SYS-062 (14 rows); only SYS-049 and SYS-050 are within Batch002. Both research branches contain exact cross-repository read-back verification records. The B05 and B06 reports remain DRAFT / PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED. Their existence does not establish requirement origin.

## 5. Proposed correction

A new non-normative draft revision was prepared:

- Path: `research/PH00/NCVES_SYS288_RECONCILIATION_BATCH002_SYS026_SYS050_Rev0.2.0_DRAFT.csv`
- Shared Git blob SHA: `c4941e5c2981716b25b9117f58a194446dc4577f`.

The corrected draft:
1. Sets `origin_source_reference=NOT_RECORDED` for all 25 Batch002 requirements.
2. Preserves each previous value in `prior_origin_source_reference`.
3. Separates research report and matrix references into `research_assessment_report_reference` and `research_assessment_matrix_reference`.
4. Separates the AUDIT028 mapping-review reference into `independent_review_reference` for SYS-030…SYS-033 only.
5. Records exact repository branch/HEAD references and DRAFT research-artifact status.
6. Preserves all original columns and values other than the corrected `origin_source_reference` field. Existing `origin_evidence_status` values are preserved without normalization in this correction.
7. Adds the stable finding ID `NCVES-ENG-RESEARCH-FND-001` to each corrected row.

The original Rev0.1.0 reconciliation file remains unchanged as historical evidence. Rev0.2.0 is a proposed corrected DRAFT, not an accepted or normative register.

## 6. Verification

Static test ID: `NCVES-ENG-RESEARCH-FND-001-CSV-REF-CHECK`.

Executed against the exact generated corrected CSV content before publication:

- Rows: 25 — PASS.
- Unique requirement IDs: 25 — PASS.
- Requirement scope SYS-026…SYS-050: PASS.
- `origin_source_reference=NOT_RECORDED`: 25/25 — PASS.
- Prior origin-source values preserved: 25/25 — PASS.
- All other original columns preserved exactly: PASS.
- Research report references: B04 9, B05 14, B06 2 — PASS.
- Research matrix references: B04 9, B05 14, B06 2 — PASS.
- Independent AUDIT028 mapping-review references: SYS-030…SYS-033 only (4 rows) — PASS.

Exact corrected CSV blob: `c4941e5c2981716b25b9117f58a194446dc4577f`.

This is a static data-integrity check, not an executable product test, Independent Audit, Owner acceptance or FND-008 completion.

## 7. Finding lifecycle

- **First seen:** 2026-12-29.
- **Expected:** exact authoritative origin locator or NOT_RECORDED; assessment artifacts in separate fields.
- **Actual:** research report/matrix/audit-review references were placed in `origin_source_reference` for SYS-026…SYS-034.
- **Root-cause confidence:** HIGH — direct mismatch with the active method and the referenced artifacts' own types/scopes.
- **Affected versions:** original Batch002 reconciliation file blob `d3a978537d952f247f337d0343a0a484b669311e`; corrected DRAFT blob `c4941e5c2981716b25b9117f58a194446dc4577f`.
- **Linked defects:** none identified in the inspected branch; no existing duplicate for this Engineering research finding ID was found.
- **Remediation:** corrected DRAFT revision created; original preserved.
- **Status:** FIXED IN DRAFT / RETESTED / OPEN — adoption and independent review pending.
- **Closure authority:** Engineering may maintain the non-normative draft; final PH-00 acceptance and any normative disposition remain Owner-controlled and subject to the required independent review.

This is an Engineering research finding, not an NCVES-AUDIT F-0xx finding. It does not close or alter any Independent Auditor finding.

## 8. Boundaries

- No protected branch, main branch or research branch was merged or modified.
- No contract, Requirements Register, Origin Worksheet, Origin Matrix, Owner Decision Register or roadmap was changed.
- No requirement origin, stakeholder link, priority, risk, applicability, acceptance or validation status was promoted.
- No product tests were executed.
- No Independent Audit or Owner acceptance is claimed.

**End of Origin-Reference Semantic Correction 001.**
