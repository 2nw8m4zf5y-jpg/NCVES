# NCVES Engineering-to-Auditor Handoff — FND-017

Handoff ID: NCVES-FND017-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-017
Scope: PROV-O source traceability across B09-B12
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL SOURCE ATTRIBUTION UNKNOWN / PENDING INDEPENDENT AUDITOR RETEST
Verification baseline HEADs: NCVES fe3c05f687f00275d0d0fdad4e63d17752addfb8; Documents 9d11125ae761402d1b572159272efb6dd0cf80af.
Normative effect: NONE

## Original finding
B09/B10/B11/B12 use PROV-O provenance terms without corresponding original bibliography/source-register entries. Supplemental review references were added, but source-ID mismatches remained in two review matrices.

## Root cause
Original research source attribution for PROV-O was not recorded. Later review-only sources were added, but B09 SYS-087 and B12 SYS-143 retained stale IDs not present in their source registers.

## Corrective artifacts and SHA
- B09 source register: 0b954f628217347d5d5444293d3539e1d6ddd609.
- B09 corrected review matrix Rev0.1.1: cffc695ef578b5d6ed9c650c9d09b7f2acfe8d96.
- B10 source register: 4389b44020d1214be7c0e17e090089c10ac7ab52.
- B10 review matrix: 3337c629dcb52de38aa1dd565e5b157e38c060c6.
- B11 source register: d5f1242c7fc0260d830c573f9fb847fb30aae53a.
- B11 review matrix: 40655507dc27e874c8bf4f7c429d2a48f369234a.
- B12 source register: 313670dcf00acdc804a2f0b086b3c16e14bd5c5f.
- B12 corrected review matrix Rev0.1.1: 66ab9356998b7d5b57745d336a5c85a71cef6129.

## Remediation
- B09 uses B09-S-08-REVIEW for PROV-O; B09 SYS-087 stale ID corrected from B09-S-05-REVIEW to B09-S-09-REVIEW.
- B10 uses B10-S-08-REVIEW for PROV-O.
- B11 uses B11-S-10-REVIEW for PROV-O.
- B12 uses B12-S-08-REVIEW for PROV-O; SYS-143 stale B12-S-05 corrected to B12-S-05-REPORTED while retaining B12-S-09-REVIEW as the supplemental Release 5.2.0 record.
- Each PROV-O record is clearly REVIEW_ONLY and identifies W3C Recommendation 2013-04-30, official URI and access date 2026-12-30. Original attribution remains UNKNOWN.

## Tests executed / actual results
NCVES-PROV-O-TRACE-017: PASS (manual repository/source traceability check).
- B09 review matrix: 12 unique IDs, 0 unresolved after correction.
- B10: 9 unique IDs, 0 unresolved.
- B11: 13 unique IDs, 0 unresolved.
- B12: 14 unique IDs, 0 unresolved after correction.
- All four matrices cite their corresponding PROV-O REVIEW_ONLY source record.
- W3C PROV-O Recommendation directly inspected.
- Corrected B09/B12 matrix successors and all four source-register/review-matrix pairs fetched from both repositories; exact blob SHA and complete content match.

No software test, validator, CI or product test is claimed.

## Remaining limitations / Owner dependencies
- Original PROV-O attribution in B09-B12 remains UNKNOWN; supplemental sources must not be retroactively assigned to original researchers.
- All underlying SYS-083/SYS-103/SYS-138/SYS-140 semantics and candidate work-item mappings remain preliminary/underspecified.
- Independent Auditor must decide closure. Owner approval is required before normative promotion.

Evidence: Audit032 Findings Register blob 21adf3ed783ea5457be36d28ac9319a8b6772e27; W3C PROV-O https://www.w3.org/TR/prov-o/; source-register and matrix blobs above.

Exact verification baseline commit: NCVES fe3c05f687f00275d0d0fdad4e63d17752addfb8; Documents 9d11125ae761402d1b572159272efb6dd0cf80af.
Handoff publication commit: see Sync Manifest Addendum 126.

End of FND-017 handoff.
