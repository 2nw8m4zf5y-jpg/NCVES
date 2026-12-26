# Batch 007 External Standards Applicability — Addendum 001

**Document ID:** NCVES-RES-SYS288-B007-EXT-ADD-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / NOT ACCEPTED

## New primary-source finding

The prior Batch007 review cited NIST Privacy Framework v1.0. NIST has published **NIST Privacy Framework 1.1 (NIST CSWP 40), dated 2026-12-08**:

- https://doi.org/10.6028/NIST.CSWP.40
- https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.pdf

It is a voluntary tool to identify and manage privacy risk. It includes privacy-risk management practices, data maps, privacy requirements/traceability and change monitoring. It is not a prescriptive legal instrument and is not tied to one jurisdiction. Use v1.1 as the latest reviewed NIST Privacy Framework reference going forward. The earlier review remains immutable.

## Candidate applicability

| IDs | Relevance | Limitation |
|---|---|---|
| SYS-153–154 | Data maps, processing context and privacy risk inform threat/data-flow models and intake gates. | Does not define NCVES sensitive-data classes or approve intake. |
| SYS-163 | Data maps and processing context inform data-element inventory/classification. | Does not assign NCVES classification authority or precedence. |
| SYS-164–165 | Governance, communication and protection outcomes inform disclosure/external-service controls. | Does not approve repositories, models, providers or services. |
| SYS-166 | Privacy risk assessment and requirements traceability inform purpose/necessity review. | Does not decide lawful basis or necessary fields for NCVES. |
| SYS-167–168 | Lifecycle/monitoring concepts inform retention/deletion design. | Does not establish retention periods or guarantee deletion in all backups/processors. |
| SYS-169–171 | Governance and processing context support rights, processor and jurisdiction review. | Does not determine IP ownership, license compatibility or cross-border legal applicability. |

## Other pinned primary sources

1. NIST SP 800-30 Rev.1, final 2012: https://csrc.nist.gov/pubs/sp/800/30/r1/final — risk-assessment guidance, not NCVES thresholds.
2. NIST SP 800-53 Rev.5, Release 5.2.0 update issued 2025-08-27: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — flexible controls; mappings are contextual, not equivalence.
3. NIST SP 800-218 SSDF v1.1, final 2022-02: https://csrc.nist.gov/Pubs/sp/800/218/Final — secure-development practice framework.
4. OWASP ASVS 5.0.0, stable 2025-05-30: https://asvs.owasp.org/ — only relevant web applications/services.
5. GDPR 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/ — jurisdiction-specific example; applicability depends on actual processing/deployment.

A new publication is not automatically an NCVES requirement or legal obligation. NIST frameworks are guidance; GDPR applies only where its territorial/material scope is met. No clause-level crosswalk, legal opinion, conformance or historical-origin proof is claimed. External research remains PARTIAL. No test, CI, audit, retest or Owner acceptance performed.
