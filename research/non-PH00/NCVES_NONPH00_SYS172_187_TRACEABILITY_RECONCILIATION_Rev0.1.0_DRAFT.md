# NCVES SYS-172–SYS-187 Traceability Reconciliation
**ID:** NCVES-TRC-RECON-001 | **Rev:** 0.1.0 DRAFT | **Date:** 2026-12-25
**Status:** SOURCE-BASED DESK RECONCILIATION COMPLETE / PROPOSAL ONLY
**Normative effect:** NONE | **Work package:** NCVES-NONPH00-TRC-RECON-001
**Branch:** `engineering/ncves-ph00-audit029-remediation-20261224`

## 1. Objective and authority
Resolve OBS-02 by distinguishing design coverage, implementation ownership, supporting dependencies and verification work for SYS-172–SYS-187. This is a read-only proposal. Contract, Register, traceability CSV, architecture models, Roadmap, SYS-288 worksheet and Owner Decisions were not modified. All relevant documents remain drafts; this report creates no normative effect and approves no mapping.

## 2. Exact source baseline
NCVES branch HEAD: `dbda2f3af52bbafe432994550e0d022fb4549b44`.
- Contract Rev0.3.0: `e6a0bf2f11ac32467db93595202566b9e96cc575`
- Register Rev0.1.0: `48ba9c818ce27ba001fef303e790782f726b39fe`
- Contract Traceability Rev0.3.0: `05ba18d3297d5ca7704c451868cb8a361de22b81`
- Conceptual Data Model: `0433012ba164c60fad37d375df53e2e5bc506a3e`
- Extension and Capability Model: `9ee1866d17d038c22f17bcb2bd390d2ca801d950`
- Work Package and Roadmap Model: `761c9d3389165778124f9a4cd3436fdc8b1f636a`
- Identity and Traceability Standard: `5ca3a95ba7580137b4f82b253d20e55d916691f0`
- Roadmap Reference Catalog Rev1.2.0: `fca850ea86d2925b52462286c36350ec3cd8db66`

Documents Roadmap branch `docs/ncves-universal-roadmap-rev1.2.0-20261224`, HEAD `aa3dddb8358e4bca99c5c4003619daccf807d611`; Roadmap Rev1.2.0 blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`, status DRAFT / OWNER REVIEW REQUIRED / NORMATIVE EFFECT NONE.

## 3. Verified observations

### OBS-TRC-01 — Register and companion traceability repeat a broad candidate mapping
For all 16 rows, Register and Contract Traceability list PH-07 and PH-09, PH-07-WI-001..005 plus PH-09-WI-001, and gates GATE-06/GATE-07. Mapping status is PROPOSED_CANDIDATE and notes require semantic Owner/Auditor review. The companion CSV is not independent confirmation of the Register.

### OBS-TRC-02 — Conceptual Data Model claims PH-02 work
Conceptual Data Model §9 lists SYS-172–180 and SYS-181–185 as primary requirements, but lists PH-02-WI-001..005 as primary work items and GATE-02/GATE-03 as related gates. SYS-186/187 are omitted from its primary-requirement range.

### OBS-TRC-03 — Extension Model claims a different primary work set
Extension and Capability Model §7 lists SYS-172–185 and SYS-266–270 as primary requirements. It lists PH-03-WI-007, PH-07-WI-001..005 and PH-09-WI-008 as primary work items, with GATE-03/GATE-06. It omits GATE-07 despite including PH-09-WI-008, assigned by Roadmap to PH-09/GATE-07. SYS-186/187 are omitted.

### OBS-TRC-04 — Roadmap WI scopes are distinct
Roadmap Rev1.2.0 defines:
- PH-02-WI-001..005: domain-neutral entity model, taxonomies, relations/dependencies, uncertainty/conflict/applicability records, cross-family model tests.
- PH-03-WI-007: versioned capability/function registry, stable function IDs, ownership and lifecycle.
- PH-05-WI-005: test dashboard projections against underlying item records.
- PH-06-WI-005: define reproducible research package and export.
- PH-07-WI-001..005: extension interfaces, method packs/manifests, adapters, compatibility/permission/isolation, conformance/version lifecycle.
- PH-08-WI-001/006: claim acceptance criteria and calibration against qualified human review.
- PH-09-WI-001: core service boundaries and APIs.
- PH-09-WI-006/009: bounded execution/retry/recovery and budgets/deadlines/concurrency/backpressure/circuit breakers/safe cancellation.
- PH-09-WI-008: versioned function registration and dispatch, contract validation, capability grants, append-only invocation records.
- PH-10-WI-006: human-readable and machine-readable export.

## 4. Reconciliation verdict
**Primary verdict: CONDITIONAL.** The document-level discrepancy is verified, but it does not prove that one whole model is simply wrong. At least four relationship types are conflated: (1) design-model coverage, (2) implementation responsibility, (3) supporting dependency, and (4) verification responsibility. A single untyped candidate_wi_ids list cannot preserve these distinctions. A requirement may legitimately be covered by several artifacts/phases while having a distinct implementation owner and verification work item.

## 5. Proposed relationship vocabulary
A future controlled traceability revision should distinguish:
- DESIGN_COVERAGE: artifact/work item defines the model or constraint.
- IMPLEMENTATION_OWNER: work item is accountable for realizing the requirement.
- SUPPORTING_DEPENDENCY: work item supplies a prerequisite/shared service.
- VERIFICATION_OWNER: work item defines or executes conformance checks.
- GATE_COVERAGE: gate under which evidence is reviewed.

Do not infer ownership solely from a section heading or broad “primary requirements” range.

## 6. Row-level proposal highlights
- SYS-172–173: PH-09-WI-001 is the nearest core-boundary/API implementation locus; PH-02-WI-001 and PH-07-WI-001 are design dependencies. No dedicated architecture-decision WI was found.
- SYS-174: PH-07-WI-001 is the direct interface-design locus; PH-03-WI-007 and PH-09-WI-008 support registry/runtime enforcement.
- SYS-175: PH-02-WI-001 is the direct data-ownership model locus; PH-09-WI-001 is a service-boundary dependency.
- SYS-176: PH-05-WI-005 directly addresses projection validation; PH-02 model and PH-10 views are supporting.
- SYS-177: PH-06-WI-005 defines export/package requirements; PH-10-WI-006 implements export. Current Register omits these plausible candidates.
- SYS-178: PH-07-WI-003 directly addresses adapters.
- SYS-179: PH-09-WI-006 directly addresses bounded execution/retry/recovery; PH-09-WI-009 adds budgets/cancellation.
- SYS-180: no dedicated Roadmap WI explicitly owns the architecture/technology decision and evaluation record. PH-09-WI-001 is only the nearest candidate; this is a roadmap coverage gap, not permission to invent a WI.
- SYS-181–186: PH-07 owns extension interface, manifest, permission, isolation, compatibility and conformance design; PH-03-WI-007 and PH-09-WI-008 support registry/runtime enforcement.
- SYS-187: PH-07-WI-002 owns method-pack competence declarations; PH-08-WI-001/006 are candidate supporting review/calibration work.

The companion matrix contains proposed primary/supporting/verification work items, candidate phases and gates for each of the 16 requirements. All entries are explicitly unapproved proposals.

## 7. Gate discrepancies
Register lists GATE-06/GATE-07. Architecture models introduce GATE-02/GATE-03. Row-level candidate mappings may also touch GATE-04/GATE-05/GATE-08 for projection, export or human review. These are candidate evidence-review relationships, not a decision to move requirements between gates. Extension Model omits GATE-07 for PH-09-WI-008; Conceptual Model's GATE-03 reference alongside PH-02 work items is unexplained.

## 8. Gaps and risks
1. No typed relation semantics: primary, support and verification are conflated.
2. SYS-180: no dedicated architecture/technology decision-record WI identified.
3. SYS-186/187: omitted from both architecture-model primary requirement ranges.
4. Gate inconsistency: Extension Model omits GATE-07 for PH-09-WI-008; Conceptual Model's GATE-03 relation is unexplained.
5. Overbroad mapping: Register repeats all five PH-07 WIs and PH-09-WI-001 for all 16 requirements, despite different WI scopes.
6. Draft authority: no candidate mapping is Owner-approved.

## 9. Recommended controlled resolution
1. Keep Register and traceability companion unchanged.
2. Ask Owner to approve the typed relationship vocabulary.
3. Submit this proposal to the Independent Auditor for read-only challenge against exact source revisions. This engineering desk review is not an audit.
4. Resolve the SYS-180 missing-WI question through normal roadmap change control.
5. Resolve SYS-186/187 model coverage and gate discrepancies through controlled document revisions.
6. Only after Owner direction, prepare new Register/traceability revisions; preserve historical drafts.

## 10. Scope and non-execution
Requirements examined: 16/16. Register rows rewritten: 0. Contract/architecture/Roadmap changes: 0. Owner Decisions: 0. Auditor review: NOT REQUESTED / NOT EXECUTED. CI and acceptance tests: NOT EXECUTED. Oracle and stakeholder interviews: NOT EXECUTED. Normative approval: NONE.

**Disposition:** OBS-02 is documented and decomposed into row-level candidate relationships. It is not closed as an Owner-approved correction. The proposal is ready for independent challenge, not automatic application.
