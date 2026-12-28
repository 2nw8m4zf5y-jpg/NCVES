# NCVES — SYS-174 / F-B007-ARC-002 Owner Decision Brief

**Artifact ID:** NCVES-SYS288-B007-SYS174-ARC002-OWNER-BRIEF-001  
**Revision:** Rev0.2.0 DRAFT  
**Status:** DRAFT / OWNER REVIEW REQUIRED / NON-NORMATIVE  
**Workstream:** PH-00 / Layer00 / FND-008 / Batch007  
**Prepared:** 2026-12-28  
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Decision purpose

This brief converts the current SYS-174 generic module-contract gap into seven bounded Owner questions. It does not select options, create ODR decisions, amend the System Contract, assign module identities/owners, create provider-consumer edges, approve a central registry, or authorize implementation.

The purpose is to establish what evidence and design boundaries are required for cross-module communication to use versioned contracts without relying on undocumented internal state.

## 2. Direct source and limits

### 2.1 Direct clauses

- SYS-173: each logical module MUST have documented responsibilities, owned data, public interfaces, dependencies and failure behavior.
- SYS-174: cross-module communication MUST use versioned contracts and MUST NOT rely on undocumented internal state.

System Contract Rev0.3.0 is DRAFT / OWNER REVIEW REQUIRED. These clauses are the working source basis, not an effective normative approval.

### 2.2 Supporting design source

Extension and Capability Model Rev0.1.0 §§1–3 defines versioned executable functions, immutable function revisions, a function contract with input/output schema and compatibility, preconditions/postconditions, grants, data scope, dependencies, side effects, failure behavior, idempotency, evidence and deprecation/rollback, plus a registry lifecycle.

That model is specialized to executable functions/extensions. It does not establish a generic core-module contract, complete module interaction inventory, central module registry or universal compatibility policy.

### 2.3 Current evidence

- 18 Contract §14.1 descriptor-candidate rows: generic module-to-module contract NOT ESTABLISHED in all 18. These are candidate contract items/responsibilities, not accepted module IDs.
- 33 candidate operation rows: generic request/response/event schema or module-contract identity remains unresolved in all 33.
- OP-021/022/023 describe specialized function/extension contract operations; OP-033 also records no generic module contract identity.
- 99 operation-specific negative-oracle assertions include specialized function/extension checks but do not establish generic module-to-module contract coverage.
- No complete independent source/build inventory of actual cross-module interactions is established.
- No implementation handler, API endpoint or event producer was verified.

## 3. Owner questions and bounded alternatives

The options are decision aids, not source-derived requirements. No option is selected or effective by publication of this brief.

### ODQ-ARC002-01 — Contract scope unit

**Question:** What is the unit that must resolve to a versioned contract?

- **A. Per actual cross-module interaction:** each discovered call/event/callback/shared-state/data path resolves to its applicable contract.
- **B. Per public interface:** each module interface is versioned; individual interactions reference the relevant interface operation.
- **C. Defer scope unit:** preserve CONTRACT_SCOPE_UNKNOWN and do not claim complete coverage.

**Trade-off:** A is precise for edge coverage but requires an independent interaction inventory. B can reduce repetition but requires a stable interface model. C avoids premature structure but blocks completeness claims.

**Non-decision recommendation:** Prefer a per-interaction binding to an applicable versioned public interface/contract, without requiring one universal schema for all interaction kinds.

### ODQ-ARC002-02 — Contract identity and version binding

**Question:** What identifies the exact contract artifact and version used by provider and consumer?

- **A. Stable contract ID plus explicit version/revision**, with immutable revision identity.
- **B. Versioned interface artifact reference**, where the artifact path/revision is the identity.
- **C. Reuse an existing approved identity standard**, if a directly applicable source is identified.
- **D. Defer:** retain CONTRACT_VERSION_UNKNOWN.

**Trade-off:** A is explicit and queryable but adds a contract identity namespace. B reduces extra identifiers but requires reliable artifact identity. C avoids duplication but depends on applicability evidence. D blocks exact binding.

**Non-decision recommendation:** Require exact reproducible contract reference and version; do not create a new global ID namespace before checking existing approved identity rules.

### ODQ-ARC002-03 — Minimum contract content

**Question:** Which fields are required for a versioned cross-module contract?

Candidate fields:
- provider and consumer identity, where established;
- interaction kind and direction;
- public interface/operation identity;
- input/output/event schema references where applicable;
- preconditions, postconditions and invariants where applicable;
- dependencies and side effects;
- failure behavior;
- compatibility statement/reference;
- deprecation/migration reference;
- source provenance and exact revision.

- **A. Minimal SYS-173/174 set:** public interface, dependencies, failure behavior and exact contract version.
- **B. Extended operational set:** include schemas, pre/postconditions, side effects, compatibility and deprecation fields.
- **C. Per-interaction-kind profiles:** minimum fields differ for calls, events, callbacks and data access.
- **D. Defer:** keep CONTRACT_CONTENT_UNKNOWN.

**Trade-off:** A aligns tightly with direct clauses but may be insufficient for execution. B is more complete but could over-prescribe. C is flexible but requires explicit profile definitions.

**Non-decision recommendation:** Use C with a common minimum derived from SYS-173/174; do not require irrelevant request/response fields for interaction kinds where they do not apply.

### ODQ-ARC002-04 — Registry or distributed contract sources

**Question:** Must contracts be stored in one central registry, or may versioned contract artifacts be distributed?

- **A. Central registry is authoritative.**
- **B. Distributed versioned contract artifacts with an optional index/catalogue.**
- **C. Existing approved registry/catalogue**, if a source can be identified and shown applicable.
- **D. Defer:** no registry architecture selected.

**Trade-off:** A improves discoverability but creates a new central authority and lifecycle. B avoids a new source of truth but requires reliable cross-references and independent discovery. C depends on an existing applicable source. D leaves coverage discovery unresolved.

**Non-decision recommendation:** Do not infer a central registry requirement from SYS-174. B is the least-assumptive candidate unless the Owner selects an existing authoritative registry.

### ODQ-ARC002-05 — Compatibility policy

**Question:** How is compatibility between provider and consumer contract versions established?

- **A. Explicit compatibility declaration per contract revision.**
- **B. Approved compatibility matrix for supported provider/consumer version pairs.**
- **C. Explicitly incompatible unless an approved compatibility relation exists.**
- **D. Defer:** preserve COMPATIBILITY_UNKNOWN.

**Trade-off:** A is local and manageable but may be repetitive. B supports systematic checks but needs a controlled matrix. C is conservative but is a policy choice, not stated by SYS-174. D blocks compatibility claims.

**Non-decision recommendation:** Use A or B only after approval. Until then, unknown compatibility remains UNKNOWN; do not invent runtime rejection, fallback or negotiation behavior.

### ODQ-ARC002-06 — Deprecation and migration

**Question:** What evidence is required when a contract version is deprecated or replaced?

- **A. Explicit successor version and migration window.**
- **B. Compatibility/deprecation policy per contract family.**
- **C. Existing approved lifecycle policy**, if applicable.
- **D. Defer:** retain DEPRECATION/MIGRATION_UNKNOWN.

**Trade-off:** A is precise but adds per-contract maintenance. B is scalable but requires family identity. C avoids duplication if applicable. D prevents claims about safe migration.

**Non-decision recommendation:** Do not assume the Extension Model's function lifecycle automatically applies to generic module contracts.

### ODQ-ARC002-07 — Interaction inventory completeness

**Question:** What independently evidenced inventory establishes that all actual cross-module interactions have been found?

- **A. Source/build/import/call/event/callback/shared-state inventory**, with exact source/build revisions and explicit exclusions.
- **B. Approved architecture inventory plus independent source/build reconciliation.**
- **C. Bounded subset only**, with no system-wide completeness claim.
- **D. Defer:** preserve INTERACTION_INVENTORY_UNKNOWN.

**Trade-off:** A is evidence-led but requires source/build availability. B adds architecture control but needs independent reconciliation. C permits bounded work. D blocks completeness claims.

**Non-decision recommendation:** Prefer B when an approved architecture inventory exists; otherwise A for the actual implementation baseline. Do not claim completeness from a catalogue that may share omission bias.

## 4. Conservative outcomes while unresolved

| Unresolved question | Required conservative result | Prohibited claim |
|---|---|---|
| ODQ-01 | CONTRACT_SCOPE_UNKNOWN | Complete edge-to-contract coverage |
| ODQ-02 | CONTRACT_VERSION_UNKNOWN | Exact contract binding |
| ODQ-03 | CONTRACT_CONTENT_UNKNOWN | Complete interface/dependency/failure contract |
| ODQ-04 | CONTRACT_SOURCE_LOCATION_UNKNOWN | Central registry is mandatory or already authoritative |
| ODQ-05 | COMPATIBILITY_UNKNOWN | Versions are compatible/incompatible by assumption |
| ODQ-06 | DEPRECATION/MIGRATION_UNKNOWN | Safe migration or fallback |
| ODQ-07 | INTERACTION_INVENTORY_UNKNOWN | Complete module interaction graph |

A versioned contract found for one interaction does not establish completeness for other interactions. A missing registry row does not prove that no applicable versioned contract exists elsewhere. A generic contract document does not prove runtime conformance.

## 5. Explicit non-decisions and exclusions

This brief does not decide or authorize:
- a universal request/response/event envelope;
- a central registry or new global contract-ID namespace;
- module IDs, module owners, provider/consumer edges or hierarchy;
- runtime rejection, fallback, downgrade, negotiation or retry semantics;
- transaction boundaries, atomicity, isolation or recovery;
- implementation, source/build changes, test execution or release;
- changes to SYS-173/SYS-174, Roadmap, ODR or phase/batch gates.

## 6. Required Owner response record

For each ODQ-ARC002-01…07, a future ODR decision should record:
- selected option or explicit defer/reject;
- rationale and scope;
- exact source revision and evidence reviewed;
- approving authority and any delegation evidence;
- affected artifacts, contract fields, test cases and downstream dependencies;
- whether a new contract template, compatibility matrix or inventory revision is required.

This brief is not an ODR decision and does not itself select any option.

## 7. Current status

- Owner Decision Brief: DRAFT / READY FOR OWNER REVIEW.
- ODQ-ARC002-01…07: OPEN / NOT DECIDED.
- F-B007-ARC-002: OPEN.
- F-B007-ARC-003: OPEN.
- F-B007-ARC-004: OPEN.
- Generic module-contract design: DRAFT / NOT ACCEPTED.
- Independent interaction inventory: NOT ESTABLISHED.
- All candidate operations/assertions: NOT EXECUTED.
- Independent Oracle: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.
- Normative changes, module assignments, ODR decisions, WIs and Gates: NONE.

**End of Owner Decision Brief.**


## 8. Existing candidate field register and prior decision-input reconciliation

This successor adds evidence that was not explicitly referenced in Rev0.1.0. The seven ODQ questions remain the same and retain their IDs; they are not new ODR decisions.

### 8.1 Existing 22-field candidate set

The repository already contains Versioned Module Contract Field Candidates Rev0.1.0 (blob 6fe02cd24b27b4b6868257c48e221e9ad82e0dba) with 22 candidate fields CF-001…CF-022, and Versioned Contract Field Reconciliation Rev0.1.0 (blob 5afe6fa81886d46c26d3fdb6f60e7a3b45ad9891). Reconciliation status: 9 PARTIAL_CANDIDATE, 12 GAP_NOT_EXPLICIT, 1 GAP_NOT_DESCRIPTOR_FIELD. All field evidence states remain CANDIDATE; requiredness is not approved.

The Owner should review this existing set. This brief does not propose a second or competing field namespace. CF-022 (independent oracle/acceptance) is a verification control, not a module descriptor field.

### 8.2 Population boundary

The 18 Contract §14.1 responsibility entries are not 18 approved modules:
- 13 match the initial logical modules in Roadmap §7;
- 5 are additional logical responsibilities with no established parent/child or module classification.

No stable module IDs, owners or field-to-module assignments are established. The 22 candidate fields are global design candidates, not automatically required for every item or interaction.

### 8.3 Existing controlled decision input

Architecture Decision Input Matrix Rev0.1.0 (blob 8818a592dc0ccb9d610084a79d85b95d7166d05f) already contains the SYS-174 decision question, with status NO SCOPED OWNER DECISION; PENDING and verdict NOT ESTABLISHED.

ODQ-ARC002-01…07 are a detailed decomposition of that existing SYS-174 question. They do not create seven ODR entries, do not update the controlled matrix and do not select options. Any eventual decision must be recorded through the approved governance process.

### 8.4 Corrected decision boundary

The seven questions should be reviewed together with CF-001…CF-022 and the 13-to-18 population crosswalk. Do not approve field requiredness, central registry, compatibility policy, module hierarchy or per-module field assignments by accepting this brief alone.
