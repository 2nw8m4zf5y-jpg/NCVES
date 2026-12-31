# NCVES Engineering-to-Auditor Handoff — FND-016

Handoff ID: NCVES-FND016-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-016
Scope: NIST SP 800-53 Rev.5 minor-release and FedRAMP catalog version attribution
Engineering status: SOURCE VERSION METADATA VERIFIED / ORIGINAL RELEASE ATTRIBUTION UNKNOWN / PENDING INDEPENDENT AUDITOR RETEST
Verification baseline HEADs: NCVES e914a1b902b4fa736841842484f14fa0c57816d5; Documents 315785668fe9b254b4ff5fe5ec71c73d1dee32e9.
Normative effect: NONE

## Original finding
B09/B10/B12 cite NIST SP 800-53 Rev.5 generically without identifying the minor release or distinguishing the NIST publication from the later FedRAMP catalog.

## Root cause
The original source bibliography used a broad “Rev.5” label without the minor-release metadata, and the later FedRAMP catalog version was not distinguished from the underlying NIST publication.

## Preserved and corrective artifacts
- B09 original report Rev0.1.0: a2ef6e66bf8ec69bb10f95b20beaebee9286ab7e (unchanged).
- B09 source register: 1c26deae95a4d6436b15d1d1c0661ac8e8ed3a71.
- B09 review matrix Rev0.1.1: cffc695ef578b5d6ed9c650c9d09b7f2acfe8d96.
- B10 original report Rev0.1.0: 5cadabbb63589a455ade40661bf2fbe55417731d (unchanged).
- B10 source register: 4389b44020d1214be7c0e17e090089c10ac7ab52.
- B10 review matrix: 3337c629dcb52de38aa1dd565e5b157e38c060c6.
- B12 original report Rev0.1.0: 9d05a58687b30740e9023d202e20e66e41dd8312 (unchanged).
- B12 source register: 313670dcf00acdc804a2f0b086b3c16e14bd5c5f.
- B12 review matrix Rev0.1.1: 66ab9356998b7d5b57745d336a5c85a71cef6129.

## Remediation
- B09-S-02-REPORTED and B12-S-05-REPORTED preserve the original generic citation and mark exact version UNKNOWN.
- B09-S-02-5.2.0 and B12-S-09-REVIEW separately pin NIST SP 800-53 Rev.5 Release 5.2.0.
- B09-S-03/S-04 and B10-S-09-REVIEW pin FedRAMP 2026 catalog metadata as a distinct contextual source.
- Original release attribution remains UNKNOWN; review sources are not retroactively assigned to original researchers.

## Tests executed / actual results
NCVES-NIST-REV5-TRACE-016: PASS (manual source identity and traceability check).
- NIST official release notice confirms Release 5.2.0 issued 2025-08-27.
- FedRAMP 2026 catalog confirms version 5.2.0, OSCAL 1.2.2, last modified 2026-05-11.
- B09 locators include AU-03/AU-08/AU-09/AU-11/AU-12 and AC-05.
- B10 locators include AU-09/AU-11/AU-12.
- B12 reported citation remains version-unknown; supplemental 5.2.0 record is distinct.
- B09/B10/B12 source registers, review matrices and original reports fetched from NCVES and Documents; exact blob SHA and complete content match.

No software test, validator, CI or product test is claimed.

## Remaining limitations / Owner dependencies
- The exact NIST minor release originally consulted by B09/B10/B12 remains UNKNOWN.
- FedRAMP catalog applicability is FedRAMP-specific and is not universal NCVES policy.
- Research requirements remain draft/conditional/underspecified.
- Independent Auditor must decide closure. Owner approval is required before normative promotion.

Evidence:
- https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls
- https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- https://www.fedramp.gov/2026/reference/rev5-control-guidance/
- source register and matrix blobs above.

Exact verification baseline commit: NCVES e914a1b902b4fa736841842484f14fa0c57816d5; Documents 315785668fe9b254b4ff5fe5ec71c73d1dee32e9.
Handoff publication commit: Sync Manifest Addendum 130.

End of FND-016 handoff.
