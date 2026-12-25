# NCVES ID Universe — Stage 0 Discovery Addendum 001

**Document ID:** NCVES-ID-STAGE0-ADD-001  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING OBSERVATIONS  
**Prepared:** 2026-12-25  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Parent plan:** NCVES-PLAN-ID-001 Rev0.1.0  
**Authority:** Research addendum only; no normative effect

## 1. Scope
This addendum extends the preliminary ID universe inventory with direct source observations from the current UITS implementation PR and its pinned registry snapshot. It does not accept UITS, activate production allocation, authorize source writeback or close any audit finding.

## 2. Current UITS implementation target
Repository: 2nw8m4zf5y-jpg/NAGAPLAS-EAX  
PR: #220 — OPEN / DRAFT / NOT MERGED  
Head branch: engineering/ncves-uits-core-registry-20261222  
Exact head: f9bf6370ff74982efbdeffd99582edec02223033  
PR body status: ENGINEERING FIXED_PENDING_AUDIT; UITS NOT ACCEPTED; NCVES Level 4 NOT ACCEPTED.

Observed current source blobs at that head:
- ncves/uits/README.md: 213eb29e8851862dd01db16a75357d405b3ceccd
- ncves/uits/core.py: 1de2b986c40c1a0325e1950f4fd4f613feaf0608
- ncves/uits/schemas/core.schema.json: d2ea54759ff7fc94efc98e88ddf68d951ae526af
- ncves/uits/tests/test_core.py: 60fed2f3a1c97989e733800571dde69f65213461
- ncves/uits/tests/test_level4_identity_candidate.py: 59608eb16c1aa5f5e2a018a88bc96a83832517a4
- ncves/uits/tests/fixtures/documents-registry-snapshot-20261222/registry/namespace_catalogue.json: dbcca987036f99dab5fd2a5ff08f588742f39bc6

## 3. Exact CI observations
At exact head f9bf6370ff74982efbdeffd99582edec02223033:
- Push workflow run 51019442802: completed / success.
- Pull-request workflow run 51019453566: completed / success.
- Push job 157515437065: completed / success.
- PR job 157515474914: completed / success.
- Retrieved push-job log reports 28 tests executed in 2.102 seconds; result OK.
- Read-only pilot reports PASS and unchanged input tree digest before/after: 07a1b5ac829935e884c67d46272f00b8b484314a4c24e891085cbd87b2e2867.
- Test identity candidate reports 250 unique UITS TEST IDs.
- Artifact ID 17529971843; uploaded ZIP digest reported by Actions: d409a80687a6b0631563927300b68844f24c1a6c0db46e8955f9573138f578fd.

These are Engineering-authored CI observations on the exact branch head. They are not independent Auditor execution or acceptance.

## 4. Namespace catalogue — 13 proposed entries
Exact source: Documents commit 8de43ebe060ec3a2bcf4ab059b2b78bd7439d93c, path `дорожные карты контрактов/UITS-NCVES-Integration-Rev0.3/NCVES-Core-Registry-Rev0.1/namespace_catalogue.json`, blob dbcca987036f99dab5fd2a5ff08f588742f39bc6. Catalogue status: PROPOSED_NOT_APPROVED.

The 13 entries are:
1. product-function — PRODUCT_FUNCTION
2. ncves-component-mandate-v1 — NCVES_COMPONENT
3. ncves-component-mandate-v2 — NCVES_COMPONENT
4. ncves-rm-test — TEST_CASE
5. ncgs-acceptance-criterion — NORMATIVE_ACCEPTANCE_CRITERION
6. ncves-obligation-candidate — OBLIGATION_CANDIDATE
7. owner-decision — OWNER_DECISION
8. auditor-record — AUDIT_RECORD
9. uits-roadmap-local — UITS_ROADMAP_RECORD
10. git-object — GIT_OBJECT
11. ci-execution — CI_EXECUTION
12. ci-artifact — CI_ARTIFACT
13. eax-archive — EAX_ARCHIVE_RECORD

The 13 catalogue namespaces are not equivalent to the 31 proposed prefix tokens in NCVES Identity and Traceability Standard Rev0.1.0. They are separate classification systems and require explicit reconciliation.

## 5. Production registry state
At the exact pinned Documents source commit 8de43ebe060ec3a2bcf4ab059b2b78bd7439d93c, read-back confirmed:
- native_identity_registry.json blob d3218874b17a6e1cc8444bd096169109617cb698: EMPTY_BOOTSTRAP_NOT_ACTIVE; 0 records; allocation_enabled=false; auto_promotion=false.
- uits_identity_registry.json blob d86b3588704191f25f1fa804bbd983c3fa4b0add: EMPTY_BOOTSTRAP_NOT_ACTIVE; 0 records; allocation_enabled=false; auto_promotion=false.
- identity_mapping_registry.json blob 95f11991c04c196b5da5477db80b795c604eb776: EMPTY_BOOTSTRAP_NOT_ACTIVE; 0 records; allocation_enabled=false; auto_promotion=false.
- relationship_registry.json blob fe7c2b813cec5d9b4909b3e793b3c438a2def68d: EMPTY_BOOTSTRAP_NOT_ACTIVE; 0 records; allocation_enabled=false; auto_promotion=false.
- revision_binding_registry.json blob 86df9a2b121101d50b1434752b7c20077fb45765: EMPTY_BOOTSTRAP_NOT_ACTIVE; 0 records; allocation_enabled=false; auto_promotion=false.
- event_log.jsonl blob 8b137891791fe96927ad78e64b0aad7bded08bdc: empty file.

The pinned registry snapshot therefore contains 13 proposed namespace definitions but zero populated native identities, UITS identities, mappings, relationships, revision bindings or events. The 250 generated identities are a separate TEST-only candidate artifact, not production registry entries.

## 6. Namespace coverage gaps
The 13-entry catalogue does not visibly define dedicated namespaces for several current NCVES register families:
- NCVES-SYS system requirements;
- PH roadmap phases;
- RM-NCVES-PH-*-WI work items;
- NCVES-GATE gates;
- FND acceptance tests;
- SN stakeholder needs.

Owner-decision is represented by owner-decision; NCVES-RM test cases are represented by ncves-rm-test. Whether other families should reuse or receive dedicated namespaces remains OPEN. No new namespace is assigned in this addendum.

## 7. Source snapshot freshness
The source_snapshot_registry.json blob 58083506f4546ab722bcd49c4996fceffdea3138 explicitly has status OBSERVED_BASELINE_REFERENCES_REQUIRING_REFRESH_BEFORE_PILOT. Its EAX and Documents snapshot refs point to older commits, including EAX 258a0b8ea8c6cfb9c4f381e1fe8011033c60e011 and Documents 148d8baeb43230efc7d256e5404e1be8a0800d3d. Its freshness policy requires re-fetch before every pilot. Do not treat those pins as current branch identity.

The separate source_manifest.json pins Documents commit 8de43ebe060ec3a2bcf4ab059b2b78bd7439d93c. The namespace and five registry files were read back at that exact commit with the blob SHAs listed above.

## 8. Layer 1 Batch 001 status
Batch L1-B001 contains NCVES-SYS-001 through NCVES-SYS-025, exactly 25 distinct native IDs, source rows 2–26 of the requirements register. Source register blob: 48ba9c818ce27ba001fef303e790782f726b39fe at NCVES ref engineering/ncves-audit031-remediation-20261225-v2.

Status: SOURCE_OCCURRENCES_OBSERVED / ENGINEERING_IN_PROGRESS. This confirms 25 identifiers appear as distinct register rows. It does not close Layer 1: object/reference classification, all cross-repository occurrences, per-ID semantic type, alias checks, full-source coverage and layer-wide Auditor review remain pending. Auditor status NOT_STARTED.

## 9. Findings opened for Stage 0
- IDU-001 / HIGH: roadmap version conflict: ROADMAP.md declares Rev1.0.0 while reference catalog pins Rev1.2.0; the referenced roadmap blob could not be retrieved from the current repository context. Authority and lineage unresolved.
- IDU-002 / HIGH: the 13 proposed UITS namespaces do not cover all currently inventoried NCVES register families explicitly.
- IDU-003 / HIGH: production identity, UITS identity, mapping, relationship and revision-binding registries are empty and inactive; no live production identity inventory exists in the pinned snapshot.
- IDU-004 / MEDIUM: source_snapshot_registry pins older EAX/Documents commits and requires refresh before pilot.
- IDU-005 / MEDIUM: UITS Standard Rev0.1.0 proposes 31 prefix tokens, while the implementation catalogue has 13 namespace entries; mapping between the two taxonomies is undefined.
- IDU-006 / MEDIUM: current CI executes 28 Engineering tests, but no independent Auditor retest is established by these workflow results.

## 10. Decision and next step
**Verdict: CONDITIONAL.** UITS has a materially advanced research implementation and exact-head CI evidence, but remains an unapproved feature-branch prototype with empty production registries and open source-coverage questions. Do not issue production IDs or migrate native IDs.

Continue Stage 0: recover and reconcile all source registries and roadmap versions, enumerate every candidate ID occurrence across NCVES, Documents and NAGAPLAS-EAX, classify object/reference/alias/example, and freeze the complete baseline only after an independent source-coverage challenge. Layer 1 continues with deterministic 25-object groups. Layer 1 audit begins only after all groups are complete.
