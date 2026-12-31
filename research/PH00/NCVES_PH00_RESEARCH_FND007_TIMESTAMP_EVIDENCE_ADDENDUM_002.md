# NCVES PH-00 — FND-007 / SYS-036 Source-Specific Timestamp Evidence Addendum 002

**Artifact ID:** NCVES-PH00-RESEARCH-FND007-ADD-002
**Date:** 2026-12-31
**Status:** SOURCE-BASED VECTOR T01 EXECUTED / PASS WITH LIMITATIONS / REMAINING VECTORS NOT EXECUTED
**Normative effect:** NONE
**Affected finding:** NCVES-ENG-RESEARCH-FND-007
**Affected requirement:** NCVES-SYS-036
**Predecessor:** NCVES-PH00-RESEARCH-FND007-ADD-001 (blob `ee92f3bd5db563fe0eb904a92203745d69778017`)

## 1. Purpose and scope

This append-only addendum executes the previously designed FND007-T01 against one concrete publisher-defined version-identification scheme. It does not alter the Contract, requirement status, source register, original B05 report, or Owner decisions.

The check distinguishes:
- source-revision identification;
- the timestamp component used by a publisher-defined identifier;
- exact captured-byte identity.

A source-issued publication date may participate in a valid revision identifier without being sufficient as a standalone identifier and without proving the exact bytes captured by NCVES.

## 2. Pinned primary-source evidence

**Publisher:** World Wide Web Consortium (W3C).

**Concrete source revision:** *PROV-O: The PROV Ontology*, W3C Recommendation, 30 April 2013.

**Exact “This version” URI:** https://www.w3.org/TR/2013/REC-prov-o-20130430/

**Observed directly on the source document (accessed 2026-12-31):**
- The document title is “PROV-O: The PROV Ontology”.
- Its status line identifies it as a W3C Recommendation dated 30 April 2013.
- Its “This version” URI is the dated URI above.
- The same document separately exposes a “Latest published version” URI and a “Previous version” URI.
- Its status section calls it a stable document.

**W3C version-management policy:** https://www.w3.org/guide/editor/versioning.html
- The policy states that W3C persistence policy ensures a superseded document remains identifiable by its “This version URL”.
- It distinguishes dated “This version” URLs from mutable “Latest version” URLs.
- It recommends the “This version” URL when a reference must identify a particular technical-report revision.

**W3C Process Document, 18 August 2025:** https://www.w3.org/policies/process/20250818/
- §6.2.1 states that W3C strives to keep archival documents available at their original address in their original form. This is recorded as a policy commitment expressed as “strives”, not upgraded here into an absolute byte-immutability guarantee.

## 3. T01 execution record

**Test ID:** FND007-T01
**Input:** A W3C-published Recommendation with a publisher-issued publication date encoded in its dated “This version” URI.
**Method:** Direct inspection of the exact source document and W3C version-management policy; comparison of the “This version” URI with the document title, status and publication date.
**Expected classification:** SOURCE_REVISION_REFERENCE_VALID; BYTE_IDENTITY_NOT_PROVEN unless separately bound.
**Observed:** The publisher, technical-report namespace, status, short name and publication-date component form a source-defined dated version URI. The exact document identifies that URI as “This version”; W3C policy distinguishes it from the changing “Latest published version” URI and preserves identification of superseded revisions.
**Result:** PASS_WITH_LIMITATIONS.

### 3.1 Criterion assessment

| Criterion | Result | Basis |
|---|---|---|
| Publisher/custodian controls the publication date and URI scheme | SUPPORTED | W3C document header and W3C versioning policy |
| Source binds the date-bearing identifier to a specific revision | SUPPORTED | Exact “This version” URI and publication-date/status header |
| Uniqueness is scoped to the publisher namespace and document series | SUPPORTED WITH SCOPE | The composite identifier includes W3C TR namespace, year, status, short name and date; the bare date is not unique |
| Stable revision identification | SUPPORTED WITH LIMITATION | W3C persistence policy preserves “This version” identification; the current Process Document uses “strives” for original-form archival |
| Exact captured-byte identity | NOT ESTABLISHED | No digest over bytes captured by NCVES was produced in this check |

**Decision:** This concrete composite source reference is valid for identifying the W3C PROV-O 2013 Recommendation revision. The date component is not a standalone immutable reference. No claim is made that the date alone proves the bytes returned on a later retrieval are identical.

### 3.2 Required negative assertions

- Do not classify the bare string `2013-04-30` as a globally unique revision identifier.
- Do not substitute a retrieval timestamp for the W3C publication date.
- Do not treat the mutable “Latest published version” URI as the pinned revision.
- Do not claim exact-byte identity, authenticity, authorship, legal authority or custody from the date-bearing URI.
- Preserve the exact “This version” URI alongside publisher, title, status and date.

## 4. Remaining vector status

| Test ID | Status | Reason |
|---|---|---|
| FND007-T01 | PASS_WITH_LIMITATIONS | One source-specific publisher scheme inspected directly; composite revision reference established, byte identity not established |
| FND007-T02 | NOT_EXECUTED | No approved acquisition-event classifier/harness was available for an executable negative test |
| FND007-T03 | NOT_EXECUTED | No source-specific HTTP Last-Modified semantics or response-header evidence was captured |
| FND007-T04 | NOT_EXECUTED | No executable classifier was available to test unknown issuer/uniqueness semantics |
| FND007-T05 | NOT_EXECUTED | No captured-byte fixture and approved digest test route were used |
| FND007-T06 | NOT_EXECUTED | No executable classifier was available to test the no-reference boundary |

No code test, validator test, product test or CI run is claimed. T01 is a source-evidence inspection, not software execution.

## 5. Impact and disposition

- SYS-036 remains unchanged and PROPOSED / DRAFT_INPUT_ONLY / NOT_RECORDED.
- The original B05 report remains immutable. Its broad statement that a timestamp alone is not a content-identity reference is not contradicted: this check validates a publisher-defined composite revision URI, not a bare timestamp and not byte identity.
- The earlier clarification rule remains: a publisher timestamp may support revision identity only where the source-specific scheme binds it to a particular revision; a separate digest is required when exact captured-byte identity is needed and capture is possible.
- FND-007 remains PARTIALLY REMEDIATED / OPEN / NOT ACCEPTED.
- Independent Auditor review and Owner acceptance remain separate.

## 6. Evidence references

- W3C PROV-O exact “This version”: https://www.w3.org/TR/2013/REC-prov-o-20130430/
- W3C Version Management in Technical Reports: https://www.w3.org/guide/editor/versioning.html
- W3C Process Document, 18 August 2025: https://www.w3.org/policies/process/20250818/
- NCVES Contract Rev0.3.0, SYS-036: blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Prior clarification Addendum 001: blob `ee92f3bd5db563fe0eb904a92203745d69778017`.
- Audit032 report: blob `be8335e700aa57d6df4e2d329989aca1c996ec78`.

**End of FND-007 / SYS-036 Source-Specific Timestamp Evidence Addendum 002.**
