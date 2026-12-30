# NCVES PH-00 — B06 Source and Mapping Traceability Correction Addendum 002

**Date:** 2026-12-30
**Status:** CORRECTION / PARTIAL REMEDIATION / NON-NORMATIVE
**Normative effect:** NONE

## 1. FND-011 — Unpinned NIST reference in SYS-060

B06 Rev0.2.1 stated “NIST/SHACL validation” as support for repeatability, but B06 §9 and the source register contain no NIST source record. The NIST reference is removed in B06 Rev0.2.2 and matrix Rev0.2.1. No NIST standard is claimed as evidence for SYS-060. Repeatability must be specified and verified through NCVES-specific pinned-input manifests and comparison rules.

## 2. FND-012 — Candidate mapping mismatch

B06 report cites RM-NCVES-PH-03-WI-003 for SYS-056 and SYS-059. Roadmap Rev1.2.0 defines WI-003 as split, merge, supersede and duplicate handling. However, Requirements Register Rev0.1.0 candidate_wi_ids for SYS-056/SYS-059 omit WI-003 and list PH-02-WI-001…005 plus PH-03-WI-004.

Both artifacts remain unchanged in authority. The review matrix records the register candidates separately from the additional B06 report claim. WI-003 remains a proposed mapping only; Owner/auditor reconciliation is required. No register mapping is silently promoted or edited.

## 3. Corrected B06 artifacts

- B06 report Rev0.2.2 removes the unpinned NIST claim and uses exact roadmap IDs for SYS-057.
- B06 evidence matrix Rev0.2.1 adds exact source IDs, corrects the SYS-060 evidence statement, fixes source-locator gaps and records the SYS-056/SYS-059 mapping discrepancy.
- Original B06 Rev0.1.0 and Rev0.2.1 remain immutable historical artifacts.

## 4. Boundaries

B06 remains DRAFT / NOT ACCEPTED / NOT AUDITED / NOT TESTED. FND-011 is partially remediated; FND-012 remains open. No Owner mapping approval, FND-008 acceptance test, product test or normative promotion is claimed.

**End of B06 Source and Mapping Traceability Correction Addendum 002.**
