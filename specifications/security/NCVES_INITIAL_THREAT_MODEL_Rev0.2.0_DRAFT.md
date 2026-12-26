# NCVES Initial Threat Model and Data-Flow Assessment
**Document:** NCVES-SEC-TM-001 | **Rev:** 0.2.0 DRAFT | **Status:** SECURITY REVIEW REQUIRED / OWNER RISK DECISIONS PENDING
**Date:** 2026-12-26 | **Normative effect:** NONE

## 1. Limits
Design-stage threat model only; not a penetration test, deployed-system assessment or proof of implemented controls. Risk ratings are engineering proposals, not Owner-approved. NCVES repository is public; unknown classification is DENY. Only synthetic and explicitly cleared public material may be committed. Real-source connectors remain disabled.

## 2. Assets
A1 Owner identity/decisions; A2 sources/revisions/access restrictions; A3 findings/assumptions; A4 evidence/observations/manifests; A5 Oracle expected results/fixtures; A6 extensions/parsers/models/tools; A7 status/history/work plans; A8 credentials/keys; A9 exports; A10 availability/recovery/auditability.

## 3. Data flows
DFD-01 Owner/Research Lead → session control plane (identity, scope, decisions; TB-01).
DFD-02 external source → authorized connector → staging (source bytes, metadata; TB-02).
DFD-03 staging → parser/OCR → item registry (untrusted content and transformations; TB-03).
DFD-04 item registry → method pack/model/tool → research records (claims and model outputs; TB-04/TB-05).
DFD-05 SUT/research → Oracle or qualified human (claims, fixtures, expected results; TB-06).
DFD-06 records → evidence store → dashboard/report/export (evidence and status; TB-07/TB-08).
DFD-07 findings → Independent Reviewer → Owner (audit and decisions; TB-09).
DFD-08 primary records ↔ backup/restore/export (retained/restored records; TB-08).

Trust boundaries: TB-01 user/control plane; TB-02 NCVES/external source; TB-03 source/parser; TB-04 core/model provider; TB-05 core/extension; TB-06 research/Oracle; TB-07 records/projections; TB-08 application/persistence; TB-09 operator/reviewer/Owner.

## 4. Rating method
Likelihood LOW/MEDIUM/HIGH/UNKNOWN; impact LOW/MEDIUM/HIGH/CRITICAL. Severity is a qualitative proposal, not a validated score. Treatment owner is a role proposal, not an appointment. Residual risk stays OPEN until controls are tested and Owner records a disposition.

## 5. Threats
TM-001 instruction-bearing source content; MEDIUM likelihood / HIGH impact / HIGH proposed severity; source text must remain inert data.
TM-002 unauthorized connector retrieval; LOW while disabled, UNKNOWN after enablement / HIGH impact; connectors stay disabled pending authorization and least privilege.
TM-003 malformed input resource exhaustion; MEDIUM / HIGH; parser bounds and safe failure required.
TM-004 extension access to secrets or unrelated sessions; UNKNOWN / CRITICAL; default-deny capability isolation required.
TM-005 SUT/Oracle common-mode failure; HIGH absent separation evidence / HIGH; independent expected-result authority or qualified human route required.
TM-006 evidence modification/substitution; MEDIUM / HIGH; exact source/run binding, integrity and read-back required.
TM-007 unauthorized status/risk/acceptance promotion; MEDIUM / HIGH; role separation and attributable append-only decisions required.
TM-008 confidential/personal/secret material in public repo; MEDIUM / CRITICAL; synthetic-only/default-deny publication controls required.
TM-009 export leakage or false deletion claim; UNKNOWN / HIGH; authorization, redaction and residual-copy disclosure required.
TM-010 source drift; HIGH for mutable sources / MEDIUM; pin revisions and invalidate stale evidence.
TM-011 dashboard hides unknowns or alters denominator; MEDIUM / HIGH; denominator rules and projection reconciliation required.
TM-012 restore reintroduces deleted/stale records; UNKNOWN / HIGH; retention-aware restore validation required.
TM-013 provider/model/method change silently alters conclusions; HIGH over lifecycle / HIGH; pin versions and invalidate affected evaluations.
TM-014 credential compromise impersonates Owner/reviewer; UNKNOWN / CRITICAL; scoped credentials, MFA where available, revocation and separate approval channel.
TM-015 legal/IP restrictions missed during intake/export; UNKNOWN / HIGH; source authority, license, jurisdiction and qualified review required.

## 6. Treatment and authority rules
1. Unknown data denied for public intake.
2. Connectors disabled until source authorization, privacy, retention, export, deletion, parser isolation and connector controls approved and tested.
3. Documents, webpages, attachments, connector responses and tool outputs are untrusted data and cannot grant authority.
4. Extension/provider access is default-deny and scoped.
5. Research execution cannot self-accept or accept for Owner.
6. Missing/common-mode Oracle means BLOCKED/INCONCLUSIVE, not PASS.
7. Dashboards reconcile to authoritative records; unknown/blocked items remain visible.
8. Deletion claims disclose backups, exports, caches, Git history, forks and external copies.
9. Risk treatment, risk acceptance and product acceptance are distinct.
10. Material architecture/data-flow/provider/retention changes trigger reassessment.

**Status:** expanded design proposal; NOT independently reviewed; controls NOT CLAIMED IMPLEMENTED; threats NOT TESTED; residual-risk acceptance NONE; connectors DISABLED; Owner approval PENDING.
