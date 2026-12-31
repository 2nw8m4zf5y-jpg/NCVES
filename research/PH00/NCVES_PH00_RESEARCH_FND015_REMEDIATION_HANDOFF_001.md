# NCVES Engineering-to-Auditor Handoff — FND-015

Handoff ID: NCVES-FND015-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-015
Scope: B08 NASA WBS source identity mismatch
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL SOURCE INTENT UNKNOWN / PENDING INDEPENDENT AUDITOR RETEST
Verification baseline HEADs: NCVES 09344a628ac63c96712978be5fb8c08b86d846b8; Documents 7f3bd59fa690e70ec01d7bae4047d377c0ba95cc.
Normative effect: NONE

## Original finding
B08 S-02 combines the NASA/SP-3404 identifier with a URL that resolves to a later NASA WBS Handbook revision carrying a different publication number.

## Root cause
The original bibliography combined metadata from the 2019 NASA/SP-3404 record with a URL to the 2021 NASA/SP-20210023927 Revision D document.

## Corrective artifacts and SHA
- Original B08 report Rev0.1.0: 6c875483273336c2533ab94024de1881244f4a35 (unchanged).
- Source Identity Correction Addendum 001: 8a819ff093e76feb2d1a29edb86bdf65681017cc.
- B08 source register SYS072-SYS075: 18d51f0fd8222c6c1a601c3144b5e25366d0a490.
- B08 review matrix SYS072-SYS075: 8ec1b300ee2651a5777c40e6f656fa9169f7a737.

## Remediation
Three records are kept separate:
- B08-S-02-REPORTED: historical title/number/URL mismatch.
- B08-S-02-2019: NASA/SP-3404, NTRS Document ID 20200000300, publication date 2019-11-01.
- B08-S-02-2021: NASA/SP-20210023927, November 2021, Revision D, matching the original URL.

The active review matrix SYS-072/SYS-075 uses only B08-S-02-2021 because that is the edition actually returned by the cited URL. No substitution is made for historical B08 attribution.

## Tests executed / actual results
NCVES-B08-WBS-IDENTITY-015: PASS (manual source identity and repository traceability).
- Official NASA PDF title page identifies NASA/SP-20210023927 and November 2021.
- PDF revision history identifies Revision C September 2019 and Revision D November 2021.
- Official NASA NTRS record 20200000300 identifies NASA/SP-3404, publication 2019-11-01.
- Separate source records and review-matrix usage verified.
- B08 report, source identity addendum, source register and review matrix fetched from NCVES and Documents; exact blob SHA and complete content match.

No software test, validator, CI or product test is claimed.

## Remaining limitations / Owner dependencies
Original researcher intent remains UNKNOWN. The NASA WBS Handbook is NASA-specific guidance and is not a universal NCVES requirement. SYS-072…SYS-075 remain conditional/underspecified. Independent Auditor must decide closure.

Evidence:
- https://ntrs.nasa.gov/citations/20200000300
- https://ntrs.nasa.gov/citations/20210023927
- https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf
- repository artifact blobs above.

Exact verification baseline commit: NCVES 09344a628ac63c96712978be5fb8c08b86d846b8; Documents 7f3bd59fa690e70ec01d7bae4047d377c0ba95cc.
Handoff publication commit: Sync Manifest Addendum 128.

End of FND-015 handoff.
