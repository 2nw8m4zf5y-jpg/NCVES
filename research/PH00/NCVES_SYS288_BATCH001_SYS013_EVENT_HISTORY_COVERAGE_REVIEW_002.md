# NCVES PH-00 / FND-008 Batch001 — SYS-013 Event-History Coverage and Integrity Limits Review 002

**Artifact:** NCVES_SYS288_BATCH001_SYS013_EVENT_HISTORY_COVERAGE_REVIEW_002  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE EVENT-HISTORY DESIGN REVIEW / SOURCE-BLOB REFERENCE CORRECTED / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Related draft case:** FND-018 (referenced, not modified)  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-013 only.

## 1. Objective and exact clause

System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`) declares:

“Material status, source, evidence, requirement, and decision changes MUST create attributable history events. Corrections MUST NOT silently erase prior states.”

Existing verification text: “event-history and tamper tests.”

Decision Evidence Request Map 002 authorizes continued event-history model work but forbids inventing cryptographic guarantees, split-view prevention or deletion rules.

## 2. Source-support limits

Claim-Support Reassessment 005 (blob `ca70f07755968c5edb341bd9d567d4b62fccac54`) reviewed:
- RFC 9162 Certificate Transparency v2.0: experimental Merkle transparency-log protocol with signed tree heads, inclusion and consistency proofs, scoped to CT.
- RFC 8785 JSON Canonicalization Scheme: deterministic JSON representation for hashing/signing; it does not itself hash, sign, append or authenticate data.
- W3C PROV-DM: entities, activities, agents, attribution, derivation and time.

Together these provide complementary patterns, not a complete NCVES event store. They do not prove truthful events, authenticated authorship, lawful retention, independent custody or absence of split-view behavior.

## 3. Inspected draft event model

Lifecycle and State Machine Rev0.1.0 DRAFT, blob `a1320ec57cd117e58fafd9edb472f6f5f704d9c3`, defines a transition event with:
- event ID and idempotency key;
- object ID and status dimension;
- previous/requested next state;
- actor ID, role and authorization context;
- UTC timestamp and monotonic ordering token;
- reason and transition-rule version;
- source revision, work item, run and evidence references;
- correlation ID and causation ID.

It also proposes append-only transition semantics, guards for unauthorized/out-of-order events, duplicate handling, and current-state projections with event watermark and projection version.

This is a draft transition-event contract, not a universal event schema for every source/evidence/requirement/decision change. It does not specify an event registry, physical event store, immutable storage enforcement, cross-writer ordering authority, key/trust model, witness policy, split-view controls or retention/deletion policy.

## 4. Related operation and test evidence

- Batch007 candidate operation/event catalogue, blob `6e9ed2edf401a661c7f9477547064d10b5860af4`, lists candidate operations and event concepts but declares zero accepted API operations, zero accepted generic event schemas and no event-store implementation. It explicitly warns that Lifecycle §3 describes transition events, not necessarily every event family.
- Catalogue review, blob `c93fa471e396b63759ac4a305808c01404846fb4`, states that no universal event envelope/schema registry, partition key, delivery semantics, replay contract, retention policy or event-store implementation is established.
- FND-018 in Acceptance Test Protocol Rev0.1.0 DRAFT, blob `9fa27f7bc195454c697bb77c35f79d6491cf551e`, specifies a synthetic trace chain and append correction preserving its predecessor. Its specification status is `BLOCKED_EVIDENCE_STORE`; execution status is `NOT_EXECUTED`.
- Source Integrity Verification 001, blob `0b8821fd2571a6b062b9cbf242f58c744ada8fb3`, verifies selected repository input blobs and CI consistency. It is not evidence of an append-only event ledger or tamper-resistant operational history.

## 5. Coverage result

The companion matrix separates 20 dimensions:
- append-only semantics;
- event identity/idempotency;
- target object/state dimension;
- material-change coverage;
- event type/schema version;
- actor/role and authority context;
- timestamp and ordering;
- prior/new state and reason/rule version;
- source/work/run/evidence references;
- correction/supersession linkage;
- correlation/causation;
- canonicalization/integrity checkpoint;
- authorship/trust root;
- split-view/witness/independent custody;
- projection watermark;
- retention/deletion;
- combined verification status.

### Bounded result

The Lifecycle draft already contains a useful transition-event envelope and several negative guards. However:
1. It is scoped to status transitions; a common event contract for all five material change categories is not established.
2. Explicit correction/supersession event linkage is not defined.
3. Monotonic ordering token issuer and cross-writer semantics are unknown.
4. Event schema/type version and registry are absent.
5. Canonicalization, hash/signature, trusted key, custody and witness policy are not approved.
6. RFC 9162's Merkle consistency proof is not a universal no-split-view guarantee.
7. RFC 8785 canonicalization is not an authenticity or integrity proof.
8. Retention/deletion rules remain unknown and must respect lawful access/privacy/confidentiality constraints.
9. FND-018 remains blocked and unexecuted.

## 6. Explicit non-goals

This review does not:
- select an event-store architecture or immutable storage provider;
- promise cryptographic tamper resistance;
- define a hash chain, signature scheme, Merkle tree or witness quorum;
- assert split-view prevention or trusted root origin;
- define a universal event schema or delivery/replay guarantee;
- authorize deletion or retention exceptions;
- execute FND-018 or any tamper test;
- modify the Lifecycle specification, Batch007 catalogue, ODR, test protocol, gate or normative contract.

## 7. Artifacts

- NCVES matrix: `research/PH00/NCVES_SYS288_BATCH001_SYS013_EVENT_HISTORY_COVERAGE_MATRIX_001.csv`
- Documents matrix: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS013_EVENT_HISTORY_COVERAGE_MATRIX_001.csv`
- Shared Git blob SHA: `eb38c18bf26b8f13a76f68a1b1daa06340ee88c9`
- Data rows: 20.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

**Result:** draft transition-event fields are present; universal event history, trust, integrity, split-view, correction and retention semantics remain unresolved / FND-018 blocked / no test executed.

**End of SYS-013 Event-History Coverage and Integrity Limits Review 001.**
