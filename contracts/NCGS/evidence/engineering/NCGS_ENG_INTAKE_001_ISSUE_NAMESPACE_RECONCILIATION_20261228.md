# NCGS Engineering Intake 001 — cross-repository issue and ID-namespace reconciliation

**Date:** 2026-12-28  
**Mode:** Mandatory Engineering startup intake / non-normative reconciliation  
**Status:** 39 OPEN NCGS issue records located / 34 legacy finding issues individually comment-checked / 5 AUDIT-064 issues comment-checked / 24 ID COLLISIONS / OWNER DECISION REQUIRED  
**Engineering branch:** `engineering/ncgs-rev040-audit064-remediation-20261227`  
**Baseline HEAD:** `ac149bc560b095a5e467c84d952893ba72645cde`

## 1. Governing sources inspected

- Engineering mandate: `Documents/Prompts/001_engineering_ncgs_promt.md`, main blob `aa0c398496508b1f2a5d2d2001ebdb6609cff9bd`. Sections 4.1–4.3 require retrieval and reconciliation of all open NCGS audit Issues, not only one repository.
- Canonical NCGS source: Rev0.3.2, `Documents/contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.3.2.md`, main blob `2eab2b84e087d60aba96e736aa000d7ae119d95d`.
- Current remediation subject: Rev0.4.0 draft candidate, exact candidate blob `5a3544cf3f10610918408ff9a04a1eabfc525657`; it is not the accepted canonical source.
- Current 757-ID engineering matrix: `contracts/NCGS/records/engineering/NCGS_ENGINEERING_FINDING_MATRIX_20261227.csv`.
- Engineering intake mirror in NCVES: `registers/NCGS/NCGS_AUDIT_FINDING_REGISTER.md`, blob `ccb2ab10ef98ca26e428af819cb84d7e8ce80f73`. This is explicitly NON-NORMATIVE and not the Auditor's source register.

## 2. Live GitHub issue intake

Searches used repository-qualified GitHub issue queries with `is:issue is:open`.

| Repository | Open NCGS issue records | Read-back |
|---|---:|---|
| `2nw8m4zf5y-jpg/NAGAPLAS-EAX` | 34 exact `[NCGS-F-001]` through `[NCGS-F-034]` issues | 34/34 comment threads fetched; each has at least one explicit Engineering `ACKNOWLEDGED` comment |
| `2nw8m4zf5y-jpg/Documents` | 5 issues, `NCGS-AUD-2026-003` through `NCGS-AUD-2026-007`, Issues #35–#39 | 5/5 comment threads fetched; each has an explicit Engineering `ACKNOWLEDGED` comment |
| `2nw8m4zf5y-jpg/NCVES` | 0 | Search returned no open NCGS issues |

**Exact current intake: 39 open NCGS finding/audit issue records.** Four additional EAX search results (#164, #167, #170, #213) mention NCGS but are NCVES/GigaChat audit work, not members of the `NCGS-F-001..034` finding set; they are excluded from the 34-count.

No issue was closed, renamed, merged, reassigned or edited during this intake.

## 3. Material conflict: 24 reused finding identifiers

The 34 EAX issues are the older Rev0.3.2 finding namespace. The current Rev0.4.0 757-ID engineering matrix independently uses `NCGS-F-011` through `NCGS-F-034`, but for different defects. Exact title/problem comparison proves 24 same-string IDs with distinct finding meanings.

| ID | Existing EAX Issue / legacy Rev0.3.2 finding | Current Rev0.4.0 757-matrix finding |
|---|---|---|
| NCGS-F-011 | #138 — Approval decision artifact has no dedicated schema | Contract-index schema and instance omit §11.2 minimum fields and relationship model |
| NCGS-F-012 | #139 — Referenced lifecycle metadata and event artifacts are absent | SEC-001 external identifier has no verified mapping to canonical artifact |
| NCGS-F-013 | #140 — AC-018/AC-022 bootstrap and revision-binding ambiguity | No dedicated requirement lifecycle status record model |
| NCGS-F-014 | #141 — Reject transition lacks required owner-decision reference | Candidate does not demonstrate self-conformance to §9 |
| NCGS-F-015 | #142 — Graph-governance research oracle coverage and policy gaps | Per-requirement traceability chain and verification method/rationale are not represented |
| NCGS-F-016 | #143 — Event hash-chain integrity not covered by lifecycle oracle | Risk/complexity trigger for required review roles is underspecified |
| NCGS-F-017 | #144 — Append-only event-store integrity / implementation evidence | Independent-review boundary is only minimally specified |
| NCGS-F-018 | #145 — Trusted checkpoint custody / crash-consistency evidence | Candidate repository layout violates its own per-contract directory requirement |
| NCGS-F-019 | #146 — Evidence authorship does not guarantee human attestation | Immutable baseline source locator does not unambiguously require commit SHA |
| NCGS-F-020 | #147 — Revocation schema cannot express full affected impact scope | Repository folder cardinality rules contradict each other |
| NCGS-F-021 | #148 — Delegation validity interval has no non-empty ordering rule | AI/automation delegation exception contradicts explicit prohibition |
| NCGS-F-022 | #149 — Evidence bundle cannot link a correction to its replaced record | Mandatory schema files referenced by NCGS are absent from candidate tree |
| NCGS-F-023 | #150 — No independent executable model for evidence-revocation recomputation | NCGS-specific PROPOSED-only clause conflicts with lifecycle state machine |
| NCGS-F-024 | #151 — Human-attestation reference is not resolved and bound to exact evidence | Legacy migration prioritization lacks auditable risk/priority criteria |
| NCGS-F-025 | #152 — Owner-decision research oracles accepted duplicate JSON properties | Required contract template referenced by adoption plan is absent |
| NCGS-F-026 | #153 — §24.6 baseline provenance is not representable in source baseline schema | Parent/child reciprocity scope is not defined consistently |
| NCGS-F-027 | #154 — Initial bootstrap candidate did not bind exact Rev0.2.0 approval | Git blob/commit SHA is incorrectly labeled repository identity |
| NCGS-F-028 | #155 — Reviewer authority accepted whitespace-only identity/key/scope values | Revocation recovery uses undefined UNVERIFIED verification state |
| NCGS-F-029 | #156 — Revision lineage oracle could raise on malformed input | Baseline manifest ID generation/reuse rule is undefined |
| NCGS-F-030 | #157 — Event-store address has no normative canonical resolution/persistence contract | AI provenance hash fields lack algorithm and canonical input definition |
| NCGS-F-031 | #158 — transition_head representation differs between EAX candidate oracles | Bootstrap exception does not define AC-022 independence from AC-018 manifest |
| NCGS-F-032 | #126 — Authenticate conditional lifecycle guard context provenance | Rev0.4.0 candidate lacks a current schema test suite and CI validation workflow |
| NCGS-F-033 | #159 — General review-record lifecycle has no source schema | ADR-006 lacks canonical NCGS contract identity and complete metadata |
| NCGS-F-034 | #160 — Initiator, decision-maker, record author, writer and signer are not fully separated | 120 product function records remain BASELINE_ONLY without detailed subordinate contract evidence |

The current matrix's first ten findings are not all prefixed identically; the direct collision set is specifically `NCGS-F-011..034`. The current matrix rows 11–34 trace to the 757-ID Researcher handoff, while the EAX Issues preserve older finding histories. The same identifier must not be used to imply these are the same defect.

## 4. Prior intake mirror is incomplete

The NCVES engineering intake mirror states that zero pre-existing NCGS GitHub issues were found and that five new tracking Issues were created. That statement reflects the narrower repositories searched at that time; it did not include NAGAPLAS-EAX. The live cross-repository search now finds the 34 older EAX issues.

This report supersedes the zero-issue statement for current startup intake only. The original mirror is preserved unchanged; no Auditor-owned register or report is edited.

The mandate's prescribed path `docs/audits/NCGS/NCGS_AUDIT_FINDING_REGISTER.md` was not found in the inspected Documents, Bimob, NCVES and EAX branches. The accessible NCVES register remains an Engineering mirror, not a canonical Auditor source.

## 5. Owner decision ODR-033

**Decision required:** approve, reject or amend a collision-free identity namespace for the Rev0.4.0 757-ID Researcher findings.

**Recommended option:** preserve legacy EAX `NCGS-F-001..034` identifiers and their Issues unchanged; give the Rev0.4.0 757-ID Researcher findings a separate revision-scoped namespace, provisionally `NCGS-REV040-RF-001..049`. Keep original Researcher row IDs `F-001..F-049` as immutable source aliases and publish an explicit crosswalk after approval.

Alternative: Owner specifies another unique namespace or a composite identity rule. No new ID is allocated by this report.

Until Owner decision:
- do not rename, close, merge or rewrite any of the 34 EAX Issues;
- do not remap any 757 Researcher finding to an old EAX Issue;
- do not create replacement Issues for the 757 findings;
- treat current matrix identifiers `NCGS-F-011..034` as collision-conflicted and not safe for cross-repository linkage;
- preserve all prior evidence and statuses.

## 6. Current status

- 34/34 legacy EAX finding Issues: OPEN; explicit Engineering acknowledgement present.
- 5/5 AUDIT-064 Issues: OPEN; explicit Engineering acknowledgement present.
- ID namespace: CONFLICTED / OWNER DECISION REQUIRED.
- Canonical Rev0.3.2 source: inspected; unchanged.
- Rev0.4.0 candidate: remains a draft candidate; no normative change made.
- PR #40: remains DRAFT / OPEN / NOT MERGED.
- main: unchanged.
- No Independent Auditor closure and no Owner acceptance are claimed.
