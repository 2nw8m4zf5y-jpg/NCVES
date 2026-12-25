# NCVES ID Universe — Stage 0 Discovery Addendum 002

**Document ID:** NCVES-ID-STAGE0-ADD-002  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING OBSERVATIONS / NO NORMATIVE EFFECT  
**Prepared:** 2026-12-25  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Parent plan:** NCVES-PLAN-ID-001 Rev0.1.0  
**Purpose:** Correct and extend Stage 0 source discovery. This addendum does not freeze the complete baseline, approve any namespace, allocate production IDs, or close an audit finding.

## 1. Executive result

Stage 0 discovery has recovered the full current source branch used for the previous requirements baseline and resolved one earlier retrieval error. It has also identified a material six-work-item difference between two draft roadmap revisions and a semantic prefix collision risk in the proposed identity standard.

The previously reported 512-record subtotal remains valid only as a **provisional Rev1.2-aligned register subtotal**. It is not a complete NCVES ID universe and is not an approved baseline.

## 2. Exact source pins inspected

### 2.1 NCVES source branch

- Repository: `2nw8m4zf5y-jpg/NCVES`
- Ref: `engineering/ncves-audit031-remediation-20261225-v2`
- Commit: `85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb`
- Recursive tree: `396cfc088859237fce4ed61ff383e4887a492206`
- Tree result: 204 file paths; not truncated.

Relevant source blobs:
- `ROADMAP.md`: `e908783993bedc1ef781f1721a6b0d036ea9d4ab`
- `specifications/traceability/NCVES_ROADMAP_REFERENCE_CATALOG_Rev1.2.0_DRAFT.csv`: `fca850ea86d2925b52462286c36350ec3cd8db66`
- `specifications/architecture/NCVES_IDENTITY_AND_TRACEABILITY_STANDARD_Rev0.1.0_DRAFT.md`: `5ca3a95ba7580137b4f82b253d20e55d916691f0`
- `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md`: `e6a0bf2f11ac32467db93595202566b9e96cc575`
- `specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`: `48ba9c818ce27ba001fef303e790782f726b39fe`
- `specifications/verification/NCVES_FOUNDATION_ACCEPTANCE_TESTS_Rev0.1.0_DRAFT.csv`: `ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075`
- `specifications/governance/NCVES_PH00_OWNER_DECISION_REGISTER_Rev0.1.0_DRAFT.csv`: `62b984a8d950c4e67fbe8ae4ff39af6be4614fda`
- `specifications/requirements/NCVES_STAKEHOLDER_NEEDS_Rev0.1.0_DRAFT.md`: `18757f851eeac672415671c5b7dcf812e1007eca`
- `specifications/architecture/NCVES_CONCEPTUAL_DATA_MODEL_Rev0.1.0_DRAFT.md`: `c1d5bc0baaae3d0bb7562f208e8922754dc82f45`
- `specifications/architecture/NCVES_LIFECYCLE_AND_STATE_MACHINE_Rev0.1.0_DRAFT.md`: `a1320ec57cd117e58fafd9edb472f6f5f704d9c3`
- `specifications/architecture/NCVES_SOURCE_AND_EVIDENCE_PROVENANCE_Rev0.1.0_DRAFT.md`: `8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da`
- `specifications/architecture/NCVES_WORK_PACKAGE_AND_ROADMAP_MODEL_Rev0.1.0_DRAFT.md`: `761c9d3389165778124f9a4cd3436fdc8b1f636a`
- `specifications/verification/NCVES_ORACLE_REGISTRY_SCHEMA_Rev0.1.0_DRAFT.csv`: `12a3bd5b45b1e36d2a21077ad49bf15ff4084b30`
- `specifications/verification/NCVES_ORACLE_REGISTRY_INSTANTIATION_PLAN_Rev0.1.0_DRAFT.md`: `b62cb7c8a92c9a58bdc7e947976bb2560f790b7e`

### 2.2 Roadmap Rev1.2 source

- Repository: `2nw8m4zf5y-jpg/Documents`
- Ref: `docs/ncves-universal-roadmap-rev1.2.0-20261224`
- Branch head observed: `aa3dddb8358e4bca99c5c4003619daccf807d611`
- File: `ncves отчеты/дорожные карты/NCVES_UNIVERSAL_ROADMAP_Rev1.2.0.md`
- Blob: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`

The Rev1.2 file was successfully retrieved and read. The earlier statement that its referenced blob could not be retrieved was incorrect and is corrected by this append-only addendum.

## 3. Roadmap revision reconciliation

Direct unique-ID comparison produced:

| Source | Revision | PHASE IDs | WORK_ITEM IDs | GATE IDs |
|---|---:|---:|---:|---:|
| NCVES `ROADMAP.md` | 1.0.0 | 15 | 88 | 11 |
| NCVES roadmap reference catalogue | 1.2.0 | 15 | 94 | 11 |
| Documents roadmap text | 1.2.0 | 15 | 94 | 11 |

The Rev1.2 catalogue's 94 Work Item IDs match the Rev1.2 roadmap text exactly. Six Work Item IDs exist in Rev1.2 but not in the Rev1.0 roadmap:

- `RM-NCVES-PH-03-WI-007`
- `RM-NCVES-PH-04-WI-006`
- `RM-NCVES-PH-08-WI-007`
- `RM-NCVES-PH-09-WI-008`
- `RM-NCVES-PH-09-WI-009`
- `RM-NCVES-PH-14-WI-008`

No Work Item ID was found in Rev1.0 that is absent from the Rev1.2 catalogue.

The Rev0.3.0 system contract explicitly identifies Roadmap Rev1.2.0 as its alignment target and pins the Documents branch and blob listed above. However:
- Rev1.0.0 remains present as `ROADMAP.md` on the inspected NCVES engineering source branch.
- Rev1.2.0 is present on a separate Documents feature branch.
- Both roadmap revisions state DRAFT / OWNER REVIEW REQUIRED / no normative effect.
- Owner acceptance is not recorded in the inspected Rev1.2.0 document.

**Corrected finding IDU-001 / HIGH:** the Rev1.2 source is not missing. The unresolved issue is the authoritative baseline and branch/revision selection across the NCVES source branch, Documents roadmap branch, reference catalogue and draft system contract. The six Work Item additions make this a real identity-universe membership difference, not merely a title/version-label discrepancy.

## 4. Corrected known register subtotal

The 512 subtotal uses the Rev1.2 catalogue membership:

| Family | Count | Evidence class |
|---|---:|---|
| NCVES-SYS requirements | 310 | OBSERVED register rows |
| PHASE | 15 | OBSERVED Rev1.2 catalogue |
| WORK_ITEM | 94 | OBSERVED Rev1.2 catalogue and roadmap text |
| GATE | 11 | OBSERVED Rev1.2 catalogue |
| FND foundation acceptance tests | 55 | OBSERVED test definitions |
| ODR owner decisions | 15 | OBSERVED decision rows |
| SN stakeholder needs | 12 | OBSERVED named needs |
| **Subtotal** | **512** | **DERIVED; provisional; not complete universe** |

If the Rev1.0 roadmap's 88 Work Items were selected instead, the arithmetic subtotal would be 506. Neither figure is a frozen or owner-approved universe.

Cross-document references are not additional objects. For example, requirements, tests and owner decisions refer to PHASE, WORK_ITEM, GATE, NCVES-SYS and SN IDs. Those references must not be added again to the object count.

Observed cross-reference coverage, not object counts:
- The requirements register contains 82 distinct Work Item references.
- The foundation test register contains 36 distinct Work Item references.
- The owner decision register contains 10 distinct Work Item references.
These subsets do not by themselves prove missing Work Items; they are reference coverage observations requiring semantic review.

## 5. Thirty-one proposed identity-standard prefixes

The draft Identity and Traceability Standard Rev0.1.0 proposes exactly 31 prefix tokens:

`PRJ, RS, SRC, REV, LOC, ITEM, REQ, CAP, FN, FREV, INV, RUN, WPA, Q, ASM, HYP, FND, RSK, DEC, RM, PH, WI, SCN, EVAL, ORC, EVD, REVW, DEF, CHG, EXT, RPT`.

These are proposal tokens and illustrative patterns, not evidence that corresponding objects have been allocated or registered.

The existing UITS implementation catalogue contains 13 proposed namespace entries. The 13-entry catalogue and the 31-token standard are different taxonomies. No approved crosswalk has been established. The 13-entry catalogue also does not visibly provide explicit dedicated entries for the existing NCVES-SYS, PHASE, WORK_ITEM, GATE, FND acceptance-test and SN families.

## 6. Newly identified semantic collision risk

**IDU-007 / HIGH — FND prefix semantic collision.**

The draft Identity and Traceability Standard assigns `FND` to a Finding object. The existing NCVES foundation acceptance-test register uses the same native prefix `FND-001` through `FND-055` for Foundation Acceptance Tests.

These are different object types. Reusing the token without a versioned namespace distinction would make an ID such as `FND-001` semantically ambiguous and could cause incorrect mapping, migration or traceability.

Required treatment:
- preserve all existing FND test IDs as native historical identifiers;
- do not reinterpret or rename them automatically;
- do not allocate new Finding IDs under the same unqualified token;
- require an explicit owner-approved namespace decision and collision/migration analysis before freezing the standard.

No replacement prefix is selected in this addendum.

## 7. Additional observed document-control identities

The following stable-looking identifiers occur as document-control IDs in the inspected draft source documents:

- `NCVES-RM-UNIVERSAL-001` — roadmap
- `NCVES-CON-SYS-001` — system contract
- `NCVES-STD-ID-001` — identity standard
- `NCVES-ARCH-DM-001` — conceptual data model
- `NCVES-STD-LC-001` — lifecycle/state-machine specification
- `NCVES-STD-EVD-001` — source/evidence provenance specification
- `NCVES-STD-WP-001` — work-package/roadmap model
- `NCVES-ORC-REG-001` — Oracle registry instantiation plan
- `NCVES-REQ-STK-001` — stakeholder needs register

These are observed document-control identities, not additional entries in the 512 register subtotal. Their complete population, canonical ownership, revision identity and cross-repository occurrence history remain to be inventoried.

The Oracle registry schema CSV contains column definitions only and zero Oracle instance rows. The instantiation plan states that no Oracle instances are registered. Therefore no Oracle instance count is inferred from the presence of the ORC prefix or schema.

## 8. Source-tree coverage observations

At the inspected refs:
- NCVES source branch `engineering/ncves-audit031-remediation-20261225-v2`: 204 file paths.
- Documents working branch `engineering/ncves-id-universe-layered-20261225`: 151 file paths.
- NAGAPLAS-EAX archive branch tree at the recovered HEAD: 1,006 file paths.

The current ID-universe engineering branch in NCVES contains only 9 paths at its observed HEAD, while the source branch above contains 204. The ID-universe working branch is therefore not itself a complete source corpus. Discovery must continue against explicitly pinned source branches and commits, with each source snapshot recorded separately.

The EAX tree includes many conversation streams and archive records. Those record IDs are archive objects and must be catalogued as such; they must not be conflated with NCVES product requirements or roadmap objects.

## 9. Updated Stage 0 findings

- **IDU-001 / HIGH — REVISED:** source exists; roadmap authority/baseline selection remains unresolved across Rev1.0 and Rev1.2 branches. Six Work Item IDs differ.
- **IDU-002 / HIGH — OPEN:** the 13 proposed UITS namespaces do not explicitly cover all current native register families.
- **IDU-003 / HIGH — OPEN:** production identity, UITS identity, mapping, relationship and revision-binding registries remain empty/inactive in the previously pinned UITS snapshot.
- **IDU-004 / MEDIUM — OPEN:** older source snapshot pins require refresh before any pilot; current source refs must be rebound.
- **IDU-005 / MEDIUM — OPEN:** the 31 proposed prefix tokens and 13 UITS catalogue entries have no approved crosswalk.
- **IDU-006 / MEDIUM — OPEN:** Engineering CI observations do not establish an independent Auditor retest.
- **IDU-007 / HIGH — NEW:** FND is overloaded between Finding in the draft identity standard and Foundation Acceptance Test in the existing native register.
- **IDU-008 / HIGH — NEW:** Rev1.0 and Rev1.2 contain 88 and 94 Work Item IDs respectively; the six additions change candidate universe membership.
- **IDU-009 / HIGH — NEW:** source coverage is distributed across separate repository branches; the current ID-universe branch is not a complete source corpus.

## 10. Decision verdict

**Verdict: CONDITIONAL.**

Continue Stage 0 discovery. Do not freeze the baseline, approve the namespace taxonomy, migrate native IDs or activate production allocation until:
1. the owner selects the governing roadmap revision and exact source baseline;
2. the 31-token standard is reconciled with the 13-entry UITS catalogue and all native ID families;
3. FND semantic collision is resolved by an explicit approved decision;
4. the complete candidate source inventory across NCVES, Documents and NAGAPLAS-EAX is enumerated and deduplicated;
5. historical aliases, examples, references, Git objects and archive records are kept in distinct classes.

Layer 1 batch processing continues only against a declared, versioned candidate baseline. L1-B001 remains source-observed, not layer-complete. Auditor review remains NOT STARTED until every Layer 1 batch is complete. Production UITS allocation remains DISABLED.

## 11. Next bounded work package

**WP-ID-000.2 — Cross-repository ID family discovery and baseline reconciliation**

1. Enumerate candidate ID occurrences from all pinned NCVES source files, Documents records and EAX archive streams.
2. Build a provenance row for every occurrence: repository, ref, commit, path, blob SHA, line/record, exact token, context and classification.
3. Deduplicate by canonical object identity, not by text occurrence.
4. Separate OBJECT, DOCUMENT_ID, REFERENCE, ALIAS, EXAMPLE, TEMPLATE, EXTERNAL_ID, GIT_OBJECT, ARCHIVE_RECORD and UNKNOWN.
5. Produce candidate-family and collision registers without allocating new IDs.
6. Reconcile all source branches and revision pins.
7. Expand Layer 1 batches only after candidate membership is deterministic.

**Status:** IN PROGRESS.  
**Layer 1:** IN PROGRESS.  
**Auditor:** NOT STARTED.  
**Owner approval:** REQUIRED for baseline and namespace decisions.  
**Production allocation:** DISABLED.
