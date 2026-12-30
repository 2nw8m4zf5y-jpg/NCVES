# NCVES PH-00 — Research Review SYS-063…SYS-071 Rev0.1.0 DRAFT

**Document ID:** NCVES-PH00-REVIEW-SYS063-SYS071-20261230
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** B07 SYS-063…SYS-071 (9 requirements), within FND-008 Group 03 (SYS-051…SYS-075).
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Purpose and authority

This review examines exact Contract Rev0.3.0 declarations, B07 Research Batch 07 report Rev0.1.0 and evidence matrix Rev0.1.0, Requirements Register Rev0.1.0, and current candidate Roadmap Rev1.2.0 mappings.

The contract and register remain DRAFT inputs. Roadmap Rev1.2.0 remains DRAFT / Owner review required / non-normative. IETF, W3C and IANA sources are comparative evidence only. They do not mandate UUIDs, URIs, PROV, a graph database or a particular NCVES implementation.

## 2. Source lineage and baseline

B07 report, evidence matrix and session log were fetched from:
- original NCVES branch research/ncves-ph00-group07-sys063-sys071-20261224;
- original Documents branch of the same name;
- current NCVES working branch;
- current Documents working branch.

For the report, matrix and session log, all four locations returned identical expected Git blob SHAs and byte-identical content. The original research package remains unchanged.

Pinned internal inputs:
- Contract Rev0.3.0 blob e6a0bf2f11ac32467db93595202566b9e96cc575.
- Requirements Register Rev0.1.0 blob 48ba9c818ce27ba001fef303e790782f726b39fe.
- Historical roadmap at B07 intake Rev1.0.0 blob e908783993bedc1ef781f1721a6b0d036ea9d4ab.
- Current candidate mapping target Roadmap Rev1.2.0 blob dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7.

B07 report source records S-01…S-05 had no per-source access dates and limited claim-level locators. The review source register supplies exact access dates and locators; original B07 report remains unchanged. This is tracked as FND-013.

## 3. Source review

RFC 9562 specifies UUID formats and generation variants, and discusses collision resistance, local/global uniqueness and unguessability. It does not choose NCVES namespaces or guarantee registry-level uniqueness.

RFC 3986 distinguishes URI identification from interaction/locator behavior. URI syntax alone does not guarantee persistence, access or resolver semantics.

PROV-DM and PROV-O provide entity/activity/agent and derivation/provenance models. They do not define the NCVES sidecar, resolver, export crosswalk, operation-specific lineage or bidirectional query contract.

The IANA UUID registry provides UUID subtype and namespace entries. It is a registry reference, not an NCVES identity policy.

## 4. Row-level findings

### SYS-063 — Stable ID assignment
The contract requires stable, non-reusable, namespace-scoped, resolvable IDs. RFC 9562 and IANA provide candidate UUID formats/registries, but do not determine NCVES namespaces, object-type constraints, ID generator, tombstone/non-reuse policy, migration or registry collision handling.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-064 — Original source identifier preservation
The source ID must remain distinct from the NCVES ID. RFC 3986 clarifies URI identification/locator concepts but does not define source-ID preservation. Exact original value, publisher namespace, malformed/ambiguous forms, normalized lookup form and export obligations remain undefined.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-065 — Sidecar mapping for sources without reliable IDs
PROV-DM supports provenance and derivation, but does not prescribe the NCVES sidecar schema. The mapping must bind to source revision and stable location/fingerprint, persist in the canonical registry and expose stale/remapping states. Granularity and authority remain unspecified.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-066 — Resolver contract
RFC 3986 and PROV-DM do not define a resolver API or its state model. NCVES must distinguish current, superseded, tombstoned, unknown, ambiguous, inaccessible and unavailable outcomes, preserve historical metadata and avoid reporting access denial as nonexistence.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-067 — Deterministic and collision-safe assignment
RFC 9562 describes UUID generation and practical uniqueness assumptions, but deterministic assignment needs canonical inputs and namespace rules; collision safety needs registry constraints and concurrency/idempotency behavior. UUID secrecy must not be used as access control.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-068 — Predecessor/successor lineage
PROV-DM/PROV-O support derivation and provenance, but do not define NCVES-specific split, merge, supersession and duplicate-resolution semantics. Distinct cardinalities, source-range mapping, evidence inheritance and operation events remain required.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-069 — Export/import and crosswalk
RFC 3986 and PROV-DM do not define a versioned NCVES export package or crosswalk. The contract needs package schema, cross-system namespaces, mapping cardinality, integrity digest, unresolved states, conflict policy and round-trip oracle.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-070 — Bidirectional traceability
PROV-DM/PROV-O model provenance relationships but do not define the required NCVES forward/reverse path obligations. The “as applicable” phrase requires an entity/workflow applicability matrix and minimum path policy. Bidirectional traversal does not make each relation symmetric.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-071 — Link-integrity diagnostics
The requirement names broken, orphaned, cyclic and ambiguous links, but does not define their classification. Cycle validity must be relation-specific; orphan criteria lifecycle-aware; ambiguity and severity explicit. A retired but resolvable ID is not necessarily a broken link.

**Disposition:** UNDERSPECIFIED.

## 5. Current roadmap mapping

Requirements Register candidate_wi_ids for all nine rows contain:
- RM-NCVES-PH-03-WI-001 — stable ID/namespace rules;
- RM-NCVES-PH-03-WI-002 — sources without IDs;
- RM-NCVES-PH-03-WI-003 — split/merge/supersede/duplicate handling;
- RM-NCVES-PH-03-WI-004 — source-to-requirement-to-finding-to-evidence traceability;
- RM-NCVES-PH-03-WI-005 — roadmap phase/work-item identity;
- RM-NCVES-PH-03-WI-006 — collision, stability and round-trip tests.

All six exact IDs exist in Roadmap Rev1.2.0. Mapping status remains PROPOSED_CANDIDATE and Gate 03 remains a candidate gate; no Owner approval or mapping promotion is claimed.

The B07 report was researched against historical Roadmap Rev1.0.0. Current mapping alignment is supplied by this review against Rev1.2.0, preserving the original baseline history. This extends FND-003 to B07.

## 6. Stable findings

- FND-013: B07 source records lack per-source access dates and exact claim-level locators. The review source register partially remedies this without changing the original report.
- FND-003: B07 is also pinned to historical Roadmap Rev1.0.0; current candidate alignment is mapped to Rev1.2.0.
- Existing FND-006/FND-008/FND-010 retest states remain unchanged.

## 7. Verification direction

Test stable IDs across rename/reorder/status changes; preserve source IDs across namespace collisions; sidecar drift after source revision changes; resolver outcomes for historical/inaccessible/ambiguous IDs; concurrent and repeated ingestion with forced collisions; split/merge/supersession/duplicate lineage; export/import round trips; forward/reverse traceability; and relation-specific broken/orphaned/cycle/ambiguity diagnostics.

No test execution is claimed.

## 8. Boundaries

All nine rows remain preliminary review only. No ID scheme, namespace, resolver schema, mapping, gate, priority, risk, owner, acceptance criterion or validation method is approved by this review. No code, registry migration, product test, FND-008 acceptance test, real-source ingestion, Independent Audit, Owner acceptance, merge or normative promotion is claimed.

**End of Research Review SYS-063…SYS-071 Rev0.1.0 DRAFT.**
