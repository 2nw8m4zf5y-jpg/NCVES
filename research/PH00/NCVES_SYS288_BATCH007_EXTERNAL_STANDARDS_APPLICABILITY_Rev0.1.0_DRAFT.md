# SYS-288 Batch 007 — External Standards Applicability Review

**Document ID:** NCVES-RES-SYS288-B007-EXT-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / PARTIAL / NOT ACCEPTED

## 1. Verdict and scope

**CONDITIONAL.** Official NIST and OWASP sources provide useful methods for assessing requirements SYS-151–175. They do not prove historical origin, NCVES conformance, legal applicability, or satisfaction of any requirement. This pass inspected official publication pages, abstracts and selected excerpts, not every full standard clause. Exact clause-level crosswalk is still open.

## 2. Source ledger

| Ref | Official source / observed status | Permitted relevance |
|---|---|---|
| EXT-01 | NIST SP 800-30 Rev.1, *Guide for Conducting Risk Assessments*, final, Sep 2012. https://csrc.nist.gov/pubs/sp/800/30/r1/final | Risk assessment process, explicit risk model, impact/likelihood, residual risk and reassessment |
| EXT-02 | NIST SP 800-53 Rev.5, Release 5.2.0 issued 27 Aug 2025. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final | Security/privacy control catalogue: access, audit, incident response, assessment, privacy, supply chain |
| EXT-03 | NIST SP 800-218 SSDF v1.1, final Feb 2022. https://csrc.nist.gov/Pubs/sp/800/218/Final | Secure development practices: prepare, protect, produce, respond |
| EXT-04 | NIST SSDF publication index identifies SP 800-218 Rev.1 / v1.2 as DRAFT dated 17 Dec 2025. https://csrc.nist.gov/Projects/ssdf/publications | Version-control warning: do not silently substitute draft v1.2 for final v1.1 |
| EXT-05 | NIST Privacy Framework v1.0. https://www.nist.gov/privacy-framework | Privacy governance, processing control, communication and safeguards |
| EXT-06 | OWASP ASVS 5.0.0, stable release dated 30 May 2025. https://asvs.owasp.org/ | Testable technical requirements for web applications and services only |

NIST guidance is not automatically binding law for NCVES. ASVS applicability is limited to relevant web/API surfaces. NIST frameworks do not decide jurisdiction-specific legal applicability. No clause-by-clause conformance assessment is claimed.

## 3. Candidate applicability by requirement

| IDs | Candidate sources | Engineering interpretation / candidate evidence |
|---|---|---|
| SYS-151–152 | EXT-01, EXT-02, EXT-03 | Risk model, decision authority, residual-risk review; separate typed incident/defect/CAPA/lesson lifecycles. Evidence: approved risk policy, threshold tests, typed state-transition tests. |
| SYS-153–154 | EXT-01, EXT-02, EXT-05 | Threat model and data classification must be tied to assets, flows, processing purpose and risk. Evidence: versioned threat/data-flow model; fail-closed synthetic intake tests. |
| SYS-155–156 | EXT-02, EXT-03 | Explicit principal/action/resource/scope, default-deny and revocation; secrets protected across source/build/log/runtime/evidence. Evidence: deny/expiry/revocation tests and synthetic secret-canary/redaction tests. |
| SYS-157–162 | EXT-02, EXT-03, EXT-06 (web/API only) | Security testing scope, evidence integrity, untrusted-input boundaries, dependency inventory and incident response. Evidence: pinned security test plan, tamper tests, adversarial synthetic inputs, dependency inventory, tabletop exercise. |
| SYS-163–168 | EXT-02, EXT-05 | Classification, disclosure approval, service processing, purpose/minimization, retention and deletion propagation. Evidence: stale-approval denial, purpose-drift, retention-expiry and replica-deletion tests. |
| SYS-169–171 | EXT-02, EXT-03, EXT-05 | Provenance/licensing, redistribution review and cross-border/processor context. External frameworks do not decide ownership or applicable law. Evidence: release-scoped rights review, processor/data-flow inventory, qualified legal review. |
| SYS-172–175 | EXT-01, EXT-02, EXT-05, EXT-06 (where web/API applies) | External sources do not mandate a modular monolith or define NCVES data ownership. These remain architecture decisions requiring module catalogue, interface compatibility and system-of-record tests. |

## 4. Cross-cutting findings

- **EXT-007-01 / Conditional applicability:** select standards by actual deployment, data, user, processor, threat and interface context; do not map every clause indiscriminately.
- **EXT-007-02 / Risk authority:** SP 800-30 supports a risk-assessment process but does not set NCVES thresholds or authorize an AI/engineer to accept residual risk.
- **EXT-007-03 / Version pinning:** SSDF v1.1 is final; v1.2 is draft per NIST's publication index. The selected baseline must be explicit.
- **EXT-007-04 / Privacy vs law:** NIST Privacy Framework structures privacy outcomes but does not replace jurisdiction-specific legal review.
- **EXT-007-05 / Architecture evidence:** SYS-172–175 need NCVES-specific decisions; framework references are contextual only.

## 5. Candidate glossary and tests — NOT APPROVED / NOT EXECUTED

Candidate definitions needing controlled approval: risk, sensitive data, privileged operation, approved service, deletion complete, system of record.

Candidate scenarios: (1) risk threshold boundary tests; (2) default-deny and revocation; (3) synthetic secret detection/redaction; (4) evidence tamper detection; (5) untrusted-source instruction isolation; (6) stale/unknown dependency disposition; (7) unknown/mixed classification and purpose drift; (8) retention/deletion propagation; (9) API security checks selected from pinned ASVS scope; (10) incident tabletop with evidence custody.

All scenarios are design proposals. **TESTS NOT EXECUTED. INDEPENDENT ORACLE NOT ESTABLISHED.**

## 6. Open items

- Root origin of SYS-151–175 remains UNKNOWN / NOT ESTABLISHED. External applicability is not historical origin.
- Stakeholder links remain UNMAPPED / NOT VALIDATED.
- Owner, priority, risk tolerance, applicability, acceptance, validation, change history and atomicity remain unresolved.
- Exact NIST SP 800-53 control IDs and ASVS requirement IDs are not mapped.
- Full primary-source text inspection, page/section pinning and qualified legal/security review remain incomplete.
- No contract, roadmap, mandate, register, worksheet or traceability source was modified.

**Disposition:** Batch 007 remains OPEN / INCOMPLETE_DRAFT. No test, CI, independent audit, retest or Owner acceptance is claimed.
