# NCGS Owner Delegated Decision ENG-NCGS-OD-014

**Date:** 2027-01-02  
**Status:** APPROVED FOR CANDIDATE-IDENTITY ASSIGNMENT ONLY  
**Decision authority:** ENG-NCGS-OD-013  
**Decision maker:** ENGINEERING_ASSISTANT_EXERCISING_DELEGATED_OWNER_AUTHORITY  
**Scope:** NCGS inventory treatment of 18 Bimob/NAGAPLAS candidate artifacts.

## Decision

1. Approve stable NCGS candidate-artifact identifiers NCGS-CAND-001 through NCGS-CAND-018 for traceability of the 18 source artifacts discovered in the 40-branch inventory.
2. These identifiers are inventory references only. They are NOT Contract IDs, do NOT create a contract identity, do NOT establish lifecycle state, do NOT approve the source text, and do NOT authorize implementation.
3. Do NOT promote any of the 18 artifacts into the normative Contract Index at this time. Keep the Contract Index PARTIAL.
4. Record the repository owner/PR author account as 2nw8m4zf5y-jpg at account level only. Do not infer the natural person's identity, legal capacity, approval intent or approval event from account ownership or authorship.
5. Record approval status as NOT_ESTABLISHED for all 18 candidates. PR #1, PR #6 and PR #20 are OPEN / DRAFT / UNMERGED and have zero submitted reviews. Internal document text such as “Approved”, “Accepted” or “implementation contract” is not a substitute for an exact approval record bound to the exact source revision/spec_hash.
6. Treat Bimob main as containing none of the 18 exact candidate paths at the captured main HEAD. The artifacts remain branch candidates, not main-accepted canonical sources.
7. For AI Copilot v1.2, record the exact relationship: the Bimob blob 2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4 and Documents engineering-branch source blob f741574358a746b576890db1592775abeaee55e1 both declare v1.2.0 and the same title, but differ in exactly one field, performance_budgets_v1_2.status. The Documents source says “ЦЕЛЕВЫЕ ПОКАЗАТЕЛИ_НЕ ИЗМЕРЕННЫЕ ГАРАНТИИ”; the Bimob variant says “TARGETS_NOT_MEASURED_GUARANTEES”. The Bimob variant is not the canonical byte source.
8. For the Workspace Grid candidate, record the canonical workbook Эталончик список меню.xlsx as missing from the captured branch trees. Do not reconstruct or invent its region map from the Markdown copy.

## Rationale and evidence

- The exact 40 branch heads recorded in the existing branch-tip register still match the live GitHub branch list: 40/40 unchanged.
- The recursive branch scan was complete and non-truncated for all 40 captured heads.
- The aggregate matrix classifies 18 potential normative/architecture/protocol candidates, 2 explicit proposals, 4 D1 recovery artifacts, 24 audit/source evidence artifacts, 7 status snapshots, 2 prompts, 2 implementation-step records, 6 draft test-registry artifacts and 1 verification record.
- Bimob main HEAD 57d2d3b1ec1db9c9aa23779dad9973a52c6110d4 contains none of the 18 exact candidate paths; the feature branch and architecture branches contain the candidates.
- PR #1 (base main, head feature/model-core-v1), PR #6 (base feature/model-core-v1, head feature/kernel-extension-contracts-v1), and PR #20 (base feature/d1-wall-topology-adapter, head feature/nagaplas-foundation-001) are all OPEN/DRAFT/UNMERGED, authored by 2nw8m4zf5y-jpg, with zero reviews.
- Documents/main has a readable AI Copilot v1.2.0 Markdown wrapper, but the exact source JSON path is absent there; the exact Library source JSON exists on the NCGS engineering branch. Documents/main also has an ADR-006 Rev3.1 candidate, which is not the same artifact as Bimob docs/adr/006-extension-manifest-registry.md.

## Candidate identifier policy

- NCGS-CAND-001..018 are immutable candidate-artifact IDs assigned in the order of the evidence matrix.
- A candidate-artifact ID MUST NOT be substituted for a Contract ID, requirement ID, ADR number, revision or source blob SHA.
- If a candidate is later rejected, merged, superseded or promoted, retain its candidate ID and append the disposition; never recycle it.
- A candidate may be promoted only after exact source identity, canonical revision, accountable source owner, exact approval event/spec_hash, lifecycle and NCGS inclusion basis are verified.

## Required next actions

1. Obtain or locate exact source approval records for each candidate and verify they bind to the exact source blob/spec_hash.
2. Establish canonical revision and Contract ID binding, checking existing Documents contracts before proposing new IDs.
3. Resolve the AI Copilot v1.1/v1.2 lineage and preserve the one-field v1.2 source discrepancy.
4. Recover the canonical Workspace Grid workbook or keep that candidate blocked.
5. Decide candidate-by-candidate whether the artifact is a standalone contract, an ADR, a supporting architecture/specification artifact, a versioned source artifact, or out of normative scope.
6. Update the NCGS normative Contract Index only after the above evidence gates are satisfied; retain PARTIAL status until then.

**Outcome:** candidate traceability APPROVED; normative contract approval NOT GRANTED; implementation authorization NOT GRANTED; independent audit NOT CLAIMED; human acceptance NOT CLAIMED.
