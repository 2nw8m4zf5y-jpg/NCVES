# NCVES Engineering-to-Auditor Handoff — FND-019

Handoff ID: NCVES-FND019-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-019
Scope: B11/B12 PROV-DM, PROV-O and PREMIS citations
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL SOURCE ATTRIBUTION UNKNOWN / PENDING AUDITOR RETEST
Verification baseline HEADs: NCVES 581308917bbb57387248998639bab6490b6577e1; Documents 274023b44ea78cca3d09ef3ca43d472b40012ec4.
Normative effect: NONE

## Original finding
B11/B12 cited PROV-DM, PROV-O and PREMIS concepts without corresponding original bibliography/source-register records.

## Root cause
Provenance and preservation metadata references were used in B11/B12 research claims but omitted from original source lists.

## Corrective artifacts and SHA
- B11 source register SYS126-SYS139: d5f1242c7fc0260d830c573f9fb847fb30aae53a.
- B11 review matrix SYS126-SYS139: 40655507dc27e874c8bf4f7c429d2a48f369234a.
- B12 source register SYS140-SYS147: 313670dcf00acdc804a2f0b086b3c16e14bd5c5f.
- B12 review matrix Rev0.1.1: 66ab9356998b7d5b57745d336a5c85a71cef6129.
- Review-only IDs: B11-S-09-REVIEW (PROV-DM), B11-S-10-REVIEW (PROV-O), B11-S-11-REVIEW (PREMIS), B12-S-07-REVIEW (PROV-DM), B12-S-08-REVIEW (PROV-O).

## Remediation
Separate review-only records pin the W3C PROV-DM and PROV-O Recommendations (2013-04-30) and Library of Congress PREMIS Data Dictionary v3.0 (updated 2015-11). Review matrices cite the distinct IDs. Original source attribution remains UNKNOWN.

## Tests executed / actual results
NCVES-B11-B12-PROV-PREMIS-TRACE-019: PASS (manual source traceability).
- W3C PROV-DM and PROV-O official Recommendation pages inspected.
- Library of Congress PREMIS v3.0 official page confirms version and November 2015 update.
- B11 SYS-138/139 and B12 SYS-140 source IDs resolve.
- B11/B12 source registers and review matrices exact-match across NCVES and Documents.

No software test, validator, CI or product test is claimed.

## Limitations
PROV-DM/O and PREMIS are supplemental review sources, not original researcher provenance and not complete NCVES evidence/custody policy. Underlying SYS-138…SYS-140 semantics remain draft/underspecified. Auditor must decide closure.

Evidence: https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-o/ ; https://www.loc.gov/standards/premis/v3/ ; source blobs above.

Exact verification baseline commit: NCVES 581308917bbb57387248998639bab6490b6577e1; Documents 274023b44ea78cca3d09ef3ca43d472b40012ec4.
Handoff publication commit: Sync Manifest Addendum 127.

End of FND-019 handoff.
