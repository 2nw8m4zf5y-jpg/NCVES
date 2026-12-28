# NCGS-F-048 — Rev0.2.0 base-text / amendment-register boundary reconciliation

**Date:** 2026-12-28  
**Mode:** bounded source investigation and Owner-decision preparation  
**Finding:** NCGS-F-048 (Researcher-owned; original status OPEN)  
**Affected IDs:** NCGS-000449, NCGS-000450, NCGS-000451  
**Engineering disposition:** RESEARCH COMPLETE / OWNER DECISION REQUIRED / NOT IMPLEMENTED  
**Normative effect:** NONE

## 1. Question and bounded scope

Determine whether the marker immediately before §24 incorrectly appears to terminate the complete NCGS Rev0.2.0 document, even though §24 is subsequently declared part of that same revision. Inspect only the candidate, its immediately preceding Engineering baseline, the retained Rev0.3.2 contract, the existing finding row, and the Owner decision record. No open-ended historical reconstruction is authorized by this package.

## 2. Evidence inspected

| Artifact | Exact identity | Observation |
|---|---|---|
| Documents candidate branch | `engineering/ncgs-rev040-audit064-remediation-20261227`, HEAD before this package `05dcc6639046131731dbb3bd657886bf7ada8392` | Live branch baseline |
| Rev0.4.0 candidate contract | `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md`, blob `5a3544cf3f10610918408ff9a04a1eabfc525657` | Lines 770–779 contain the conflicting boundary signals |
| Immediately preceding candidate | Commit `a7f23f3e6691d64be7084606f5ebad18509f5392`, same path, blob `d1983a983ff990945a1f584d8500b99d34e9824f` | Same end-marker / §24 sequence already existed before the current remediation branch package |
| Retained Rev0.3.2 contract | `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.3.2.md`, blob `2eab2b84e087d60aba96e736aa000d7ae119d95d` | Lines 659–666 preserve the same wording |
| Engineering Finding Matrix | `contracts/NCGS/records/engineering/NCGS_ENGINEERING_FINDING_MATRIX_20261227.csv`, pre-package blob `b4342a5444aa0d9bce65c3107d9954b74f772558` | NCGS-F-048 row 43; original Researcher classification and evidence references |
| Owner Decision Register | `contracts/NCGS/evidence/engineering/NCGS_OWNER_DECISION_REGISTER_20261227.md`, pre-package blob `454c19be1d1528dfcf04d2f0ad4e9849b58053f3` | ODR-001–038; no prior decision for F-048 |

## 3. Direct source observations

1. NCGS-000449 states: **“End of NAGAPLAS Contract Governance Standard (NCGS), Rev0.2.0.”**
2. The next numbered section is §24, titled **“Rev0.2.0 normative amendment register”** (NCGS-000450).
3. NCGS-000451 expressly states: **“This section is part of NCGS Rev0.2.0.”** It further says the section preserves Rev0.1 wording for historical traceability and that its clauses are normative replacements or additions.
4. The same three-part sequence appears in the immediately preceding Rev0.4.0 draft blob and in the retained Rev0.3.2 contract. This is inherited document wording, not a new regression introduced by the latest Engineering package.
5. The explicit NCGS-000451 statement supports the interpretation that §24 belongs to Rev0.2.0. However, the preceding “End of ... Rev0.2.0” marker still reads as a complete-document terminator and does not say that it ends only the retained base text.

## 4. Finding and disposition

**CONFIRMED:** There is a document-boundary wording ambiguity between NCGS-000449 and NCGS-000450/000451.

**NOT CONFIRMED:** A substantive conflict between the amendment clauses and the retained base clauses. The source expressly provides amendment precedence in §24. The present defect is the placement/wording of the end marker.

**INFERENCE:** The likely intent is to mark the end of the retained Rev0.1 base text before the Rev0.2.0 amendment register. This interpretation is plausible and consistent with NCGS-000451, but it is not stated by NCGS-000449 itself.

**UNKNOWN:** A separately preserved, authoritative Rev0.2.0 source artifact and its approval/acceptance record were not established by this bounded inspection. The current composite contract and retained Rev0.3.2 file are evidence of the wording, not proof of a separate historical Rev0.2.0 release or its acceptance.

## 5. Bounded remediation proposal

Subject to explicit Owner approval, replace the misleading end marker with wording that identifies the end of the retained Rev0.1 base text and makes clear that the Rev0.2.0 amendment register follows as part of the same revision. Example wording for Owner review:

> **End of retained NCGS Rev0.1 base text. The Rev0.2.0 normative amendment register follows and forms part of NCGS Rev0.2.0.**

This is a proposal, not approved contract text. Do not silently adopt it, change historical revision labels, create a new revision artifact, or infer approval status.

## 6. Minimal acceptance checks after approval

1. The end marker no longer claims that the complete Rev0.2.0 standard ends before §24.
2. §24 remains explicitly included in the normative extent of Rev0.2.0.
3. Amendment precedence and Rev0.1 historical traceability remain unchanged unless separately approved.
4. A source-order fixture contains §§23, the corrected boundary marker, §24 and NCGS-000451; the fixture rejects a parser or consumer that truncates the document at NCGS-000449.
5. The change is checked on an exact candidate commit; Independent Auditor re-audit remains separate.

No schema, registry, ID, CI workflow, or production validator change is indicated by this finding.

## 7. Impact and exclusions

- **Direct impact:** one paragraph/marker at NCGS-000449 and its adjacency to §24.
- **Traceability impact:** NCGS-000450 and NCGS-000451 must remain intact and linked.
- **Potential consumers:** contract readers, document parsers, revision extractors and source-to-registry reconciliation. No specific production consumer was demonstrated in this bounded package.
- **Excluded:** re-audit of all 757 IDs; reconstruction of every historical revision; approval or acceptance of Rev0.2.0; changes to Rev0.3.2, Rev0.4.0 normative content, Frozen Master Test Register, or protected branches.

## 8. Status

- Source inspection: **VERIFIED** for the exact artifacts and lines listed above.
- Boundary ambiguity: **CONFIRMED**.
- Authorial intent: **INFERRED**, not proven.
- Standalone Rev0.2.0 artifact / approval: **UNKNOWN**.
- Remediation: **NOT IMPLEMENTED** pending ODR-039.
- Tests: **NOT EXECUTED**. No CI or runtime test claim is made.
- Independent Auditor: **NOT RETESTED**.
- Owner acceptance: **PENDING**.

## 9. Decision record

See **ODR-039** in the Owner Decision Register. No normative contract change is authorized by this report.
