# NCVES Engineering-to-Auditor Handoff — FND-014

Handoff ID: NCVES-FND014-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-014
Scope: B08/B13 source bibliography metadata and NIST locators
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL REPORTS UNCHANGED / PENDING INDEPENDENT AUDITOR RETEST
Verification baseline HEADs: NCVES 09344a628ac63c96712978be5fb8c08b86d846b8; Documents 7f3bd59fa690e70ec01d7bae4047d377c0ba95cc.
Normative effect: NONE

## Original finding
B08 source bibliography did not consistently include per-source access dates and claim-level locators; B13 NIST risk publications lacked review-only source records with exact task locators.

## Root cause
Source lists were recorded as bibliographies rather than reproducible claim-level evidence records.

## Corrective artifacts and SHA
- B08 report Rev0.1.0: 6c875483273336c2533ab94024de1881244f4a35 (unchanged).
- B08 source register SYS072-SYS075: 18d51f0fd8222c6c1a601c3144b5e25366d0a490.
- B08 review matrix SYS072-SYS075: 8ec1b300ee2651a5777c40e6f656fa9169f7a737.
- B08 source register SYS076-SYS081: de4f0869ce061757c67835d66a03daa9011f11ce.
- B08 review matrix SYS076-SYS081: e9597321acfbaf9c7b1159c78f74a386e50db6dd.
- B13 report Rev0.1.0: 0ea1f12f92574b941a9fd2c14eae57a5480e0ce1 (unchanged).
- B13 evidence matrix: f9211ae4ca1657877daf4f2de473dde1737c193a.
- B13 source register: 3bb834d7df6d2b3fbbb2c7d5474a7f9ed61aa948.
- B13 review matrix: 86cf8ed95c62db388c648d11ee45cf93f22fa99f.

## Remediation
B08 and B13 review source registers provide exact titles, publication/version metadata, official URLs, access dates, locators, authority class and applicability caveats. Original reports remain unchanged.

## Tests executed / actual results
NCVES-B08-B13-SOURCE-COMPLETE-014: PASS (manual source traceability).
- B08 SYS072-SYS075: 10 records, 4 rows, 0 unresolved IDs; 6 direct sources with complete date/URL/locator.
- B08 SYS076-SYS081: 9 records, 6 rows, 0 unresolved IDs; 6 direct sources complete.
- B13 SYS148-SYS150: 8 records, 3 rows, 0 unresolved IDs; 2 direct NIST sources complete.
- NIST SP 800-30 Rev.1 page confirms September 2012; official PDF Appendix L confirms §3.4 Tasks 4-1 and 4-2.
- NIST SP 800-37 Rev.2 page confirms December 2018; official NIST PDF source confirms Task S-5 and §3.7 Monitor.
- B08/B13 source registers and review matrices fetched from both repositories; exact blob SHA and complete content match.

No software test, validator, CI or product test is claimed.

## Remaining limitations / Owner dependencies
B08/B13 research requirements remain preliminary, conditional or underspecified. Source traceability does not prove requirement semantics or acceptance. Independent Auditor must decide closure. Owner approval is required before normative promotion.

Evidence:
- https://csrc.nist.gov/pubs/sp/800/30/r1/final
- https://csrc.nist.gov/pubs/sp/800/37/r2/final
- https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf
- https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-37r2.pdf
- repository artifact blobs above.

Exact verification baseline commit: NCVES 09344a628ac63c96712978be5fb8c08b86d846b8; Documents 7f3bd59fa690e70ec01d7bae4047d377c0ba95cc.
Handoff publication commit: Sync Manifest Addendum 128.

End of FND-014 handoff.
