# NCVES PH-00 — FND-016 / SYS-083 & SYS-143 NIST SP 800-53 Release Verification Addendum 002

**Artifact ID:** NCVES-PH00-RESEARCH-FND016-ADD-002
**Date:** 2026-12-31
**Status:** OFFICIAL SOURCE METADATA RE-VERIFIED / ORIGINAL RESEARCHER ATTRIBUTION UNKNOWN / OPEN
**Normative effect:** NONE
**Affected finding:** NCVES-ENG-RESEARCH-FND-016
**Affected requirements:** NCVES-SYS-083; NCVES-SYS-143
**Predecessors:** B09 Source Identity Addendum 001; B12 Source Identity Addendum 001

## 1. Scope

This addendum independently re-checks the current official NIST and FedRAMP source metadata supporting the existing review-only NIST SP 800-53 Release 5.2.0 records in the B09 and B12 source registers.

It does not establish which minor release the original B09 or B12 researcher consulted. It does not rewrite either original research report, promote the NIST controls to NCVES requirements, or alter any normative document.

## 2. Directly inspected official sources

### 2.1 NIST publication page

**URL:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

Direct inspection shows:
- The publication page title remains “SP 800-53 Rev. 5”.
- Its page metadata says Date Published: September 2020, including updates as of 10 December 2020.
- Its Planning Note dated 27 August 2025 states that NIST issued a minor release of SP 800-53, Release 5.2.0, on that date.
- The page links to the Release 5.2.0 supplemental material.

This distinction matters: the publication landing page is the Rev.5 series page; it separately identifies the later minor release. A generic “Rev.5” citation does not, by itself, prove that the researcher used Release 5.2.0.

### 2.2 NIST release announcement

**URL:** https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls

The NIST announcement is dated 27 August 2025 and explicitly states that NIST issued SP 800-53 Release 5.2.0. This independently corroborates the release identifier and issue date.

### 2.3 FedRAMP 2026 control catalog

**URL:** https://www.fedramp.gov/2026/reference/rev5-control-guidance/

Direct inspection shows:
- The page identifies the electronic NIST SP 800-53 Rev.5.2.0 controls.
- Catalog version: 5.2.0.
- OSCAL version: 1.2.2.
- Catalog last modified: 11 May 2026.

The following control entries were individually located and their page-level metadata checked:

| Control | B09/B12 relevance | Catalog metadata |
|---|---|---|
| AC-05 | B09 review source | 5.2.0 / OSCAL 1.2.2 / 2026-05-11 |
| AU-03 | B09 review source | 5.2.0 / OSCAL 1.2.2 / 2026-05-11 |
| AU-08 | B09 review source | 5.2.0 / OSCAL 1.2.2 / 2026-05-11 |
| AU-09 | B09 and B12 review sources | 5.2.0 / OSCAL 1.2.2 / 2026-05-11 |
| AU-11 | B09 and B12 review sources | 5.2.0 / OSCAL 1.2.2 / 2026-05-11 |
| AU-12 | B09 review source | 5.2.0 / OSCAL 1.2.2 / 2026-05-11 |

This verifies the current review locators against the FedRAMP 2026 page. It does not imply that every listed control was modified in Release 5.2.0, nor that FedRAMP-specific parameterization is universally applicable to NCVES.

## 3. Repository source-register read-back

The existing supplemental records were fetched from both working repositories and exact-matched:

- B09 source register: `NCVES_PH00_RESEARCH_SOURCE_REGISTER_SYS082_SYS097_Rev0.1.0_DRAFT.csv`, shared blob `1c26deae95a4d6436b15d1d1c0661ac8e8ed3a71`.
  - `B09-S-02-REPORTED` preserves the original generic citation and UNKNOWN attribution.
  - `B09-S-02-5.2.0` is a distinct review-only record.
- B12 source register: `NCVES_PH00_RESEARCH_SOURCE_REGISTER_SYS140_SYS147_Rev0.1.0_DRAFT.csv`, shared blob `313670dcf00acdc804a2f0b086b3c16e14bd5c5f`.
  - `B12-S-05-REPORTED` preserves the original generic citation and UNKNOWN attribution.
  - `B12-S-09-REVIEW` is a distinct review-only record.

Both source-register copies were read back from NCVES and Documents working branches; their blob SHAs and complete contents match.

## 4. Verification result

**Source metadata verification:** PASS for the current review-only Release 5.2.0 reference and the listed control locators.

**Historical attribution:** UNKNOWN. Neither the NIST publication page nor the later FedRAMP catalog can establish which exact minor release the original B09/B12 researcher actually consulted on 2026-12-24. The present review reference must not be retroactively attributed to the original researcher.

**Finding disposition:** PARTIALLY REMEDIATED / ORIGINAL RESEARCHER VERSION ATTRIBUTION UNKNOWN / OPEN / NOT ACCEPTED.

The original reports remain unchanged. No requirement, mapping, Owner decision, Gate, or normative status is changed. No software test, validator test, CI run or product test is claimed.

## 5. Remaining closure boundary

FND-016 cannot be fully closed by current public-source metadata alone. Historical attribution requires original researcher notes, captured source files, session evidence, or an authorized explicit disposition that the original version is permanently UNKNOWN. Until then, preserve the original generic citations and the separate review-only 5.2.0 records.

**End of FND-016 / SYS-083 & SYS-143 Release Verification Addendum 002.**
