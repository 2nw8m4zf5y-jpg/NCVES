# NCVES Initial Threat Model and Data Classification Baseline

**Document ID:** NCVES-SEC-TM-001  
**Revision:** 0.1.0  
**Status:** DRAFT / SECURITY REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Purpose and scope

This initial threat model supports PH-00. It is a preliminary design artifact, not a penetration-test report or proof that controls exist. It covers the proposed universal research platform and its source, extension, evaluation, evidence and reporting boundaries.

The repository is public. Until an approved data-handling policy exists, only synthetic fixtures, public methodology and explicitly publishable design artifacts may be committed. Real contracts, personal data, customer information, confidential/proprietary material, credentials and unknown-origin attachments are prohibited.

## 2. Assets

- A1: owner identity, role grants and approval decisions.
- A2: source artifacts, revisions, source locations and access restrictions.
- A3: research findings, assumptions, hypotheses and decisions.
- A4: evidence records, raw observations, manifests and integrity references.
- A5: Oracle expected results, fixtures and held-out evaluation datasets.
- A6: extension packages, parsers, models, prompts and tool configurations.
- A7: status/event history, work plans and execution records.
- A8: credentials, signing keys and connector tokens.
- A9: exported reports and reproducibility packages.
- A10: system availability, recoverability and auditability.

## 3. Trust boundaries

- TB-01: user/owner interface ↔ NCVES core.
- TB-02: NCVES core ↔ external sources and repositories.
- TB-03: source files/web content ↔ parsers/OCR/extractors.
- TB-04: core ↔ AI/model/tool providers.
- TB-05: core ↔ extensions/method packs.
- TB-06: research execution ↔ Oracle/evaluation authority.
- TB-07: authoritative records ↔ dashboards/reports/exports.
- TB-08: application ↔ persistence/backup/restore.
- TB-09: operator/researcher ↔ independent reviewer/owner decision.

## 4. Preliminary threat register

| Threat ID | Threat scenario | Assets / boundary | Initial mitigation requirement | Residual risk / status |
|---|---|---|---|---|
| TM-001 | Malicious document embeds instructions to redirect tools or reveal data | A2/A6; TB-03/TB-04 | Treat all source content as untrusted data; instruction/data separation; no source-granted authority | Parser and runtime controls not implemented |
| TM-002 | Connector retrieves unauthorized or excessive data | A2/A8; TB-02 | Explicit authorization, allowlists, least privilege, purpose limitation and data minimization | Connector-specific policy pending |
| TM-003 | Malformed archive/document causes resource exhaustion | A2/A10; TB-03 | Parser limits for size, nesting, decompression, CPU, memory and time; safe failure | Limits not selected/tested |
| TM-004 | Extension reads secrets or unrelated session data | A6/A8; TB-05 | Default-deny permissions, isolation, explicit grants and per-session boundaries | Isolation architecture pending |
| TM-005 | SUT and Oracle share the same flawed source/parser/model | A5/A6; TB-06 | Common-mode matrix, independent expected-result authority, held-out challenge and human route | Oracle independence unproven |
| TM-006 | Evidence is modified, truncated, substituted or detached from claim | A4/A7; TB-07/TB-08 | Content digests, exact read-back, immutable history, claim binding and reconciliation | Evidence store not implemented |
| TM-007 | Unauthorized actor promotes status or accepts risk | A1/A7; TB-01/TB-09 | Role separation, explicit authorization checks and append-only decision events | Authorization model draft only |
| TM-008 | Public repository receives confidential source or secrets | A2/A8/A9 | Synthetic-only default, secret scanning, data classification and human publication review | Repository remains public |
| TM-009 | Export leaks restricted data or residual copies are misrepresented | A2/A9 | Export authorization, redaction, retention/deletion semantics and residual-copy disclosure | Export workflow not implemented |
| TM-010 | Source drift makes old evidence appear current | A2/A4 | Pin source revision; detect changes; append invalidation event and rerun affected work | Drift mechanism not implemented |
| TM-011 | Dashboard hides blocked/unknown work or denominator changes | A7/A9 | Explicit denominators, event watermark, drill-down and projection reconciliation | Dashboard not implemented |
| TM-012 | Backup restore reintroduces deleted or stale records | A4/A7/A8 | Retention-aware backup policy, restore validation and post-restore reconciliation | Backup model pending |
| TM-013 | Model/provider changes alter conclusions without visible impact | A3/A5/A6 | Pin provider/model/configuration and invalidate affected evaluations | Provider inventory pending |
| TM-014 | Compromised credentials impersonate reviewer or owner | A1/A8 | Credential lifecycle, MFA where available, scoped grants, revocation and audit | Identity provider not selected |
| TM-015 | Legal/IP restrictions are missed during ingestion or export | A2/A9 | Source authority, license, jurisdiction, purpose and retention assessment | Qualified review required |

## 5. Initial data classification

| Class | Description | Default handling in public NCVES repository |
|---|---|---|
| PUBLIC | Explicitly public and approved for publication | Allowed after source and license review |
| SYNTHETIC | Fabricated test material with no real personal/confidential data | Allowed |
| INTERNAL | Non-public project information | Prohibited pending private storage and policy |
| CONFIDENTIAL | Contractual/customer/business confidential data | Prohibited |
| PERSONAL | Data relating to an identifiable person | Prohibited |
| RESTRICTED | Credentials, secrets, regulated or specially restricted data | Prohibited |

Unknown classification is treated as prohibited for public-repository intake.

## 6. Initial security requirements before real-source intake

Before enabling a real connector, require:
- approved data classification and permitted-purpose policy;
- connector-specific authorization and source allowlist;
- least-privilege credentials and revocation path;
- safe parser limits and untrusted-content isolation;
- SSRF/path traversal and archive handling controls where applicable;
- retention, export, deletion and legal-hold rules;
- prompt-injection-as-data tests and tool authorization boundary tests;
- publication review and secret scanning;
- incident reporting and recovery procedures.

## 7. Risk acceptance

The platform cannot accept its own residual risk. High-consequence residual risks require an authorized human decision with scope, rationale, compensating controls, expiry/review date and monitoring trigger.

## 8. Requirement and roadmap trace

Primary requirements: NCVES-SYS-018–025, 035–048, 292, 295–298, 300, 304–308, 310.  
Primary work items: PH-00-WI-005, PH-01-WI-005, PH-11-WI-001 through PH-11-WI-006.  
Related gates: NCVES-GATE-00, NCVES-GATE-01 and NCVES-GATE-10.

**Status:** DRAFT / NOT TESTED / SECURITY REVIEW REQUIRED.