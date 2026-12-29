# NCVES PH-00 / FND-008 Batch001 — Cross-Row Consistency Reassessment 001

**Artifact:** NCVES_SYS288_BATCH001_CROSS_ROW_CONSISTENCY_REASSESSMENT_001  
**Date:** 2026-12-29  
**Status:** CROSS-ROW CHECK COMPLETED / NON-NORMATIVE CORRECTION REGISTER PREPARED  
**Normative effect:** NONE  
**Scope:** Proposal 004, Unresolved Field Index 003, source matrices B01/B02/B03/B03-A2 and Direct-Gap Semantic Coverage 001.

## 1. Inputs and exact revisions

- Proposal 004 blob: `6904172d85478fb6349a42a26f9d7ec9f1c74113`.
- Unresolved Field Index 003 blob: `ca94aeaab460bccbe816ac3c6fb9c48516eae066`.
- Direct-Gap Semantic Coverage 001 blob: `189537e2f233b39fed8af271869f4992b79261d2`.
- Source-Scope Reassessment 001 blob: `7f68354e6350947e91ef6409297b3e55e047533d`.
- Claim-Support Reassessments 001–007 are linked by Evidence Package Index Addenda 004–012.

## 2. Structural consistency results

<badge color="success">PASS — STRUCTURAL CHECKS</badge>

| Check | Result |
|---|---:|
| Proposal 004 data rows | 25 |
| Unresolved Field Index 003 data rows | 25 |
| Requirement IDs and order | Exact match |
| Candidate approval statuses | 25/25 NOT_APPROVED |
| Proposal statuses | 24 DRAFT_CANDIDATE_NOT_APPROVED; 1 EXISTING_SOURCE_TEXT_ONLY_NO_NEW_CANDIDATE |
| Missing-field candidate slots | 55 |
| Existing source-text slots retained | 20 |
| Raw source-reference tokens | 95 |
| Unique source IDs after qualifier normalization | 46 |
| Source IDs resolving in B01/B02/B03/B03-A2 matrices | 46/46 |
| Matrix-declared requirement-scope matches | 44/46 |
| Confirmed matrix-scope mismatches | 2 |
| Direct-gap semantic records | 18 |
| Requirements represented in direct-gap matrix | 5 |

The initial raw token count has 51 unique strings because five source references include parenthetical context qualifiers; after removing only the parenthetical qualifier for source-ID matching, there are 46 unique source IDs. The original qualifier text is preserved in Proposal 004.

## 3. Field-state and index consistency

The cross-row validator confirms that:
- each non-empty candidate field has `MISSING_FIELD_CANDIDATE_ONLY`;
- each retained existing source field has `EXISTING_SOURCE_TEXT_RETAINED`;
- the six added index columns point to Proposal 004 and its exact blob SHA;
- source-disposition fields in Index 003 match Proposal 004's field dispositions;
- every candidate remains NOT_APPROVED.

The 20 existing source-text slots are the verification fields for SYS-001…SYS-018 plus the three existing fields for SYS-001. The 55 candidate slots are rationale/evidence for SYS-002…SYS-018 and all three fields for SYS-019…SYS-025. No field was silently converted from candidate to approved.

## 4. Source-mapping and qualification consistency

Two and only two matrix-scope mismatches remain identified:
1. SYS-004 / B01:E-02; the B01 matrix scopes E-02 to SYS-001 and SYS-007.
2. SYS-006 / B01:E-01; the B01 matrix scopes E-01 to SYS-001 and SYS-005.

The correction register records removal from canonical mapping or explicit contextual-only reclassification. Proposal 004 itself remains unchanged.

The four parenthetical context-only qualifiers in Proposal 004 are preserved and consistent with their row-level relevance qualifications:
- SYS-003: B01:E-04 and B01:E-06.
- SYS-009: B02:E-22.
- SYS-010: B02:E-14.
- SYS-016: B02:E-26.

The 44 other matrix-scope matches are not thereby certified as substantively sufficient; the row-level claim-support reassessments record the actual limitations.

## 5. Direct-gap consistency

Direct-Gap Semantic Coverage 001 contains 18 draft negative dimensions across five requirements:
- SYS-001: 3 dimensions; FND-001 is indirect only.
- SYS-009: 3 dimensions; FND-003 is adjacent and does not test method-pack attributes.
- SYS-015: 4 failure/interruption/partial/unavailable dimensions; FND-014 is partial lifecycle coverage.
- SYS-022: 3 read-only inspection/challenge/baseline-protection dimensions; FND-015 is partial.
- SYS-023: 5 Owner-disposition dimensions; FND-015/FND-002 have no direct Owner-decision test.

These are draft semantic dimensions, not approved test cases, formal test IDs, acceptance criteria or Oracles. Absence of a SYS ID from this matrix does not prove that the requirement has no other gap.

## 6. Unresolved status preservation

Across all 25 rows, root-origin class/reference/evidence, accountable owner, priority, risk criticality, applicability, acceptance criteria, validation method, change-history disposition and approval authority remain unassessed, unrecorded, not established or pending as recorded in Index 003.

No source evidence in this pass authorizes changing these values. No Owner identity, authority assignment, priority, risk tier, applicability or acceptance threshold is inferred.

## 7. Non-normative candidate correction register

Created:
- NCVES: `research/PH00/NCVES_SYS288_BATCH001_FIELD_EVIDENCE_CANDIDATE_CORRECTION_REGISTER_001.csv`
- Documents: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_FIELD_EVIDENCE_CANDIDATE_CORRECTION_REGISTER_001.csv`
- Shared Git blob SHA: `829303ddeaa958c31c9495b983de97040e06a398`

The register contains exactly 25 requirement rows and preserves:
- field states (existing text versus missing-field candidate);
- candidate approval and proposal status;
- source-mapping review status;
- direct-gap references;
- proposed non-normative corrections;
- unresolved Owner/authority values;
- supporting reassessment references.

It is a review aid only. It does not change Proposal 004, approve any candidate, create formal defects/tests, or amend normative records.

## 8. Disposition and next action

**Cross-row result:** STRUCTURAL CHECKS PASS WITH TWO KNOWN SOURCE-MAPPING MISMATCHES AND OPEN SEMANTIC/OWNER DEPENDENCIES.

- Proposal 004 remains unchanged and NOT_APPROVED.
- Index 003 remains the current unresolved-field index.
- No normative register, contract, ODR, test register, gate or frozen baseline was modified.
- No tests or CI were executed.
- No Independent Audit or Owner acceptance is claimed.
- Batch001 remains PARTIAL / OPEN; FND-008 remains DRAFT / NOT_EXECUTED.
- PH-00 remains ENGINEERING IN PROGRESS / NOT ACCEPTED; GATE-00 OPEN; PH-01 NOT AUTHORIZED.

Next action: use the correction register to prepare a separately versioned Proposal 005 draft only after the Owner authorizes candidate-text revision. Until then, retain Proposal 004 as the current unapproved research candidate and continue with the next authorized FND-008 dependency.

**End of Cross-Row Consistency Reassessment 001.**
