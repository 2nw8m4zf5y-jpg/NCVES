# NCVES Engineering-to-Auditor Handoff — FND-018

Handoff ID: NCVES-FND018-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-018
Scope: B10 SYS-117 NIST audit-control references
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL SOURCE ATTRIBUTION UNKNOWN / PENDING AUDITOR RETEST
Verification baseline HEADs: NCVES 581308917bbb57387248998639bab6490b6577e1; Documents 274023b44ea78cca3d09ef3ca43d472b40012ec4.
Normative effect: NONE

## Original finding
B10 SYS-117 cited NIST AU-09/AU-11/AU-12 controls without corresponding source-register entries.

## Root cause
NIST control references were used in B10 evidence without a source record that pins the release and catalog version.

## Corrective artifacts and SHA
- B10 source register SYS101-SYS119: 4389b44020d1214be7c0e17e090089c10ac7ab52.
- B10 review matrix SYS101-SYS119: 3337c629dcb52de38aa1dd565e5b157e38c060c6.
- Review-only record: B10-S-09-REVIEW.

## Remediation
B10-S-09-REVIEW identifies NIST SP 800-53 Rev5 Release 5.2.0 and FedRAMP 2026 Rev5 control catalog. SYS-117 links this review-only record. Original researcher release attribution remains UNKNOWN.

## Tests executed / actual results
NCVES-B10-NIST-TRACE-018: PASS (manual source traceability).
- NIST release notice confirms 5.2.0 issued 2025-08-27.
- FedRAMP catalog confirms 5.2.0, OSCAL 1.2.2, last modified 2026-05-11.
- AU-09, AU-11 and AU-12 individually located.
- SYS-117 references B10-S-09-REVIEW.
- B10 source register and review matrix are exact mirrors across NCVES and Documents.

No software test, validator, CI or product test is claimed.

## Limitations
Original B10 attribution remains UNKNOWN. The FedRAMP catalog is contextual, not a universal NCVES requirement. SYS-117 semantics remain draft/underspecified. Auditor must decide closure.

Evidence: NIST https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls ; FedRAMP https://www.fedramp.gov/2026/reference/rev5-control-guidance/ ; source blobs above.

Exact verification baseline commit: NCVES 581308917bbb57387248998639bab6490b6577e1; Documents 274023b44ea78cca3d09ef3ca43d472b40012ec4.
Handoff publication commit: Sync Manifest Addendum 127.

End of FND-018 handoff.
