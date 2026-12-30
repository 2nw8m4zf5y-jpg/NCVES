# NCVES PH-00 — B06 Source Identity Correction Addendum 001

**Date:** 2026-12-30
**Scope:** B06 SYS-049…SYS-062 source identity for SHACL and SYS-062 NASA analogy
**Status:** CORRECTION / PARTIAL REMEDIATION / NON-NORMATIVE
**Normative effect:** NONE
**Original artifacts preserved:** B06 report Rev0.1.0 and evidence matrix Rev0.1.0 remain unchanged.

## 1. SHACL source identity defect

B06 report Rev0.1.0 lists W3C SHACL 1.2 Core but supplies https://www.w3.org/TR/shacl-core/. That URL identifies the W3C 2017 SHACL Recommendation, not SHACL 1.2 Core. SHACL 1.2 Core is a separate W3C Working Draft dated 2026-12-17 at https://www.w3.org/TR/shacl12-core/.

The original source intent cannot be inferred from the mismatched title/URL alone.

## 2. Source identity disposition

The review Source Register Rev0.2.0 preserves three distinct records:
- B06-S-04-REPORTED: historical record of the title/URL mismatch; status IDENTITY_MISMATCH.
- B06-S-04-STABLE: the 2017 SHACL Recommendation identified by the URL actually printed in B06 Rev0.1.0.
- B06-S-04-WD: SHACL 1.2 Core Working Draft dated 2026-12-17, a separate non-final publication.

The B06 matrix Rev0.2.0 uses B06-S-04-STABLE for SYS-052, SYS-058 and SYS-061 because those rows cite SHACL and the B06 bibliography URL resolves to the 2017 Recommendation. This is URL-based source identification, not proof that the original researcher intended the 2017 Recommendation. The 1.2 Working Draft is not substituted into those rows without evidence of actual use.

## 3. Additional SYS-062 source-traceability defect

B06 matrix E-14 cites a NASA waiver analogy, but B06 §9 lists W3C and NARA sources and no NASA waiver source. The original source cannot be established from the B06 package. The corrected matrix removes reliance on that analogy and retains only the pinned Contract §6.2 / SYS-034 internal basis. No substitute NASA source has been invented.

## 4. Revised evidence matrix

NCVES_PH00_RESEARCH_BATCH_06_EVIDENCE_MATRIX_Rev0.2.0_DRAFT.csv preserves all 14 requirement rows and original evidence IDs. It adds explicit source IDs, corrects the SHACL source identity, uses the exact RM-NCVES-PH-03-WI-003 identifier where applicable, and removes reliance on the unpinned NASA analogy in SYS-062. Requirement verdicts and acceptance status are unchanged.

## 5. Boundaries

- B06 remains DRAFT / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
- SHACL 1.2 Core remains a Working Draft, not a W3C Recommendation.
- No RDF/OWL/SHACL implementation technology is mandated for NCVES.
- No product tests or FND-008 acceptance tests were executed.
- FND-004 and FND-009 remain partially remediated because original source intent is UNKNOWN.

**End of B06 Source Identity Correction Addendum 001.**
