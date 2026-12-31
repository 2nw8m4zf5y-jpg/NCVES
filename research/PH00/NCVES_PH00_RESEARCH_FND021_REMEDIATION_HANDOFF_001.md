# NCVES Engineering-to-Auditor Handoff — FND-021

Handoff ID: NCVES-FND021-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-021
Scope: B12 SYS-146 NIST AI RMF source/status traceability
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL SOURCE ATTRIBUTION UNKNOWN / PENDING AUDITOR RETEST
Verification baseline HEADs: NCVES 581308917bbb57387248998639bab6490b6577e1; Documents 274023b44ea78cca3d09ef3ca43d472b40012ec4.
Normative effect: NONE

## Original finding
B12 SYS-146 cited AI RMF lifecycle guidance without a corresponding original bibliography/source-register record.

## Root cause
The AI RMF reference and its later draft successor status were not recorded in the original B12 bibliography.

## Corrective artifacts and SHA
- B12 source register SYS140-SYS147: 313670dcf00acdc804a2f0b086b3c16e14bd5c5.
- B12 review matrix Rev0.1.1: 66ab9356998b7d5b57745d336a5c85a71cef6129.
- Review-only IDs: B12-S-11-REVIEW (AI RMF 1.0), B12-S-12-REVIEW (SI RMF 2.0 Initial Public Draft), B12-S-13-REVIEW (NIST status page).

## Remediation
The source register separately pins AI RMF 1.0 and the SI RMF 2.0 Initial Public Draft. The matrix SYS-146 references the final 1.0 record and draft 2.0 record distinctly. No draft is represented as final or as the source originally consulted.

## Tests executed / actual results
NCVES-B12-AIRMF-TRACE-021: PASS (manual source/status traceability).
- NIST AI RMF 1.0 page confirms publication 2023-01-26 and voluntary framework status.
- NIST SI RMF Development page confirms initial public draft released 2026-12-09, comment deadline 2027-02-08, and its status as first update to AI RMF 1.0.
- SYS-146 source IDs resolve to B12-S-11-REVIEW and B12-S-12-REVIEW; B12-S-13-REVIEW separately records NIST status.
- B12 source register and review matrix exact-match across NCVES and Documents.

No software test, validator, CI or product test is claimed.

## Limitations
Original B12 source attribution remains UNKNOWN. SI RMF 2.0 is a draft, not final guidance. SYS-146 freshness thresholds and revalidation semantics remain underspecified. Auditor must decide closure.

Evidence: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10 ; https://www.nist.gov/itl/si-risk-management-framework/si-ai-rmf-development ; source blobs above.

Exact verification baseline commit: NCVES 581308917bbb57387248998639bab6490b6577e1; Documents 274023b44ea78cca3d09ef3ca43d472b40012ec4.
Handoff publication commit: Sync Manifest Addendum 127.

End of FND-021 handoff.
