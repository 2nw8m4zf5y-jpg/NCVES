# NCVES — Layered ID Universe Development Plan

**Document ID:** NCVES-PLAN-ID-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Mandate basis:** NCVES Engineering Mandate Rev0.4.0 (DRAFT)  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Prepared:** 2026-12-25

## 1. Objective
Discover and develop the complete NCVES identifier universe without losing native IDs, silently merging distinct objects, inventing production IDs, or counting references as separate objects. Process the entire frozen baseline in deterministic groups of 25 through eight sequential layers. Each layer must complete Engineering, independent Auditor review, Engineering remediation, Auditor retest and layer freeze before the next layer starts.

## 2. Current baseline evidence
Research target: 2nw8m4zf5y-jpg/NCVES, ref engineering/ncves-audit031-remediation-20261225-v2, commit 85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb.
- NCVES-SYS: 310; blob 48ba9c818ce27ba001fef303e790782f726b39fe.
- PHASE: 15; WORK_ITEM: 94; GATE: 11; combined catalog 120; blob fca850ea86d2925b52462286c36350ec3cd8db66.
- FND acceptance tests: 55; blob ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075.
- ODR owner decisions: 15; blob 62b984a8d950c4e67fbe8ae4ff39af6be4614fda.
- SN stakeholder needs: 12; blob 18757f851eeac672415671c5b7dcf812e1007eca.
Known subtotal: 512 registered records across seven types. Not a complete NCVES-wide total. Document IDs, contract/ADR IDs, research/source/session IDs, defects, audit findings, EAX/RDX records, CI/run/build IDs, Oracle instances, historical aliases and further families remain to be inventoried.

UITS Identity and Traceability Standard Rev0.1.0 blob 5ca3a95ba7580137b4f82b253d20e55d916691f0 is DRAFT / OWNER REVIEW REQUIRED. It proposes 31 distinct prefix tokens, not 31 approved/populated namespaces. Historical NCVES-AUDIT-021 reported a prototype with 13 namespaces; this is a historical report claim and must be reconciled against exact prototype source/current head.

## 3. Known baseline inventory

| Object family | Native ID pattern | Count | Status |
|---|---|---:|---|
| System requirements | NCVES-SYS-* | 310 | Source register observed |
| Roadmap phases | PH-* | 15 | Catalog observed; roadmap version conflict open |
| Roadmap work items | RM-NCVES-PH-*-WI-* | 94 | Catalog observed; roadmap version conflict open |
| Roadmap gates | NCVES-GATE-* | 11 | Catalog observed |
| Foundation tests | FND-* | 55 | Definitions observed; execution not implied |
| Owner decisions | ODR-PH00-* | 15 | Register observed; owner-controlled |
| Stakeholder needs | SN-* | 12 | Source document observed |
| **Known subtotal** | | **512** | **Not complete universe** |

## 4. Source conflicts and risks
- R-ID-001 HIGH: ROADMAP.md says Rev1.0.0, reference catalog pins Rev1.2.0. Reconcile source lineage and authority before baseline freeze.
- R-ID-002 HIGH: UITS standard is draft. No production IDs or migration.
- R-ID-003 HIGH: 512 excludes likely object families and historical records.
- R-ID-004 HIGH: references/examples/schema fields are not automatically distinct objects.
- R-ID-005 MEDIUM: historical audit reports prototype with 13 namespaces; current source/head must be recovered.

## 5. Stage 0 — source discovery and baseline freeze
Recover EAX and exact HEADs; enumerate NCVES, Documents and NAGAPLAS-EAX paths/branches; identify canonical/historical documents, registers, schemas, source, tests and artifacts; extract ID occurrences with context/provenance; classify OBJECT, REFERENCE, EXAMPLE, TEMPLATE, ALIAS, EXTERNAL_ID, DOCUMENT_ID or UNKNOWN; reconcile versions; produce complete source inventory and candidate object list; obtain Auditor challenge of source coverage; freeze baseline only when coverage, conflicts and exclusions are explicit. No production ID allocation.

## 6. Deterministic batching
Batch size 25; final batch may be smaller. Sort by namespace, native ID, source repository, path, source location. Freeze membership before work. Batch IDs identify work packages, not objects. Newly discovered IDs append a baseline delta; never renumber historical records.

## 7. Eight sequential layers
1. SOURCE IDENTITY AND INVENTORY — existence, exact native ID, type candidate, source, version, path, blob SHA, location; separate objects from references.
2. SEMANTIC CLASSIFICATION — object meaning, boundaries, namespace ownership, stability and lifecycle.
3. UNIQUENESS AND COLLISION — duplicates, collisions, normalization hazards, namespace overlap and reuse.
4. RELATIONSHIP AND TRACEABILITY GRAPH — typed edges, endpoints, provenance, bidirectionality, orphans, dangling references and cycles.
5. LIFECYCLE, HISTORY AND MIGRATION — create/revise/split/merge/duplicate/supersede/retire, aliases, tombstones, crosswalk; preserve native IDs.
6. REGISTRY, ALLOCATION AND ROUND-TRIP VALIDATION — schema, atomic allocation, idempotency, concurrency, export/import, round-trip, migration, access control, append-only and fail-closed; production allocation disabled.
7. INTEGRATION AND OPERATIONAL READINESS — roadmap, requirements, Oracle, evidence, defects, EAX/RDX, APIs/UI, recovery, backup/restore, observability and performance.
8. FINAL INDEPENDENT AUDIT AND OWNER ACCEPTANCE — auditor verifies all layers; owner decides normative approval, baseline, production activation and migration.

## 8. Mandatory layer cycle
Engineering completes all batches → publishes immutable Layer Package → Independent Auditor READ-ONLY review → Engineering remediation → Auditor retest → layer closure record with exact commits/manifests/evidence → next layer. Statuses: ENGINEERING_IN_PROGRESS, ENGINEERING_COMPLETE, AUDIT_PENDING, AUDIT_FINDINGS_OPEN, REMEDIATION_IN_PROGRESS, RETEST_PENDING, AUDIT_VERIFIED, OWNER_DECISION_PENDING, BLOCKED.

## 9. Layer package
Batch manifest; per-ID assessment; source/provenance ledger; occurrence classification; namespace/type matrix; duplicate/collision ledger; relationship graph; uncertainty/exclusion register; defects/findings; remediation delta; retest evidence; exact commit/blob identities and read-back report.

## 10. Role boundaries
Engineering researches, implements and remediates. Auditor independently inspects and verifies, READ-ONLY by default. Owner approves normative changes, baseline, namespaces, migration, production allocation and final acceptance. The assistant does not impersonate a separate auditor.

## 11. Initial work order
- WP-ID-000: Stage 0 source discovery and baseline reconciliation.
- WP-ID-001: Layer 1, Batch 001, native IDs NCVES-SYS-001 through NCVES-SYS-025.
- WP-ID-002 onward: deterministic groups of 25 from frozen baseline.
- Auditor review starts only after all Layer 1 batches are complete.
- No Layer 2 work before Layer 1 audit/remediation/retest closure.
WP-ID-001 is ENGINEERING_IN_PROGRESS until all 25 records have exact source verification and read-back.

## 12. Acceptance and stop conditions
Block if source authority/revision unresolved; ID lacks source; object/reference distinction unclear; collision needs owner decision; production issuance/source migration lacks approval; Oracle/evidence absent; protected baseline would change; audit/read-back unavailable. No layer closes from a report alone; no test PASS without execution; no owner decision is inferred.

## 13. Initial decision
**Verdict: CONDITIONAL.** The 25-object batch cycle is suitable if Stage 0 resolves source coverage and roadmap revision conflict before full baseline freeze. Immediate production ID issuance is not recommended.
