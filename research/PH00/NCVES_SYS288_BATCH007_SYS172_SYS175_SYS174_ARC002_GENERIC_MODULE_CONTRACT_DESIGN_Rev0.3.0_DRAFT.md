# SYS-174 / F-B007-ARC-002 — Generic Module-to-Module Contract Boundary Design

**Artifact ID:** NCVES-RES-SYS288-B007-SYS174-ARC002-DESIGN-001  
**Revision:** Rev0.3.0 DRAFT  
**Status:** ENGINEERING DESIGN / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Primary source:** NCVES Universal System Contract Rev0.3.0, SYS-173 and SYS-174 (DRAFT / OWNER REVIEW REQUIRED)  
**Related source:** NCVES Extension and Capability Model Rev0.1.0 DRAFT  
**Related finding:** F-B007-ARC-002 OPEN

## 1. Purpose

Define the boundary of the generic module-contract gap without mistaking specialized function/extension contracts for complete core-module communication contracts.

SYS-173 requires each logical module to document responsibilities, owned data, public interfaces, dependencies and failure behavior. SYS-174 requires cross-module communication to use versioned contracts and not rely on undocumented internal state.

Neither clause specifies a single universal request/response/event envelope, a central registry, a compatibility algorithm, or runtime behavior for unknown versions. This draft therefore proposes a per-interaction contract model for review, not a universal schema.

## 2. Evidence-led current state

- The Module Descriptor Gap Crosswalk has 18 Contract §14.1 item rows. These are candidate contract items/responsibilities, not 18 accepted module IDs or Owner assignments.
- All 18 rows report public-interface coverage as partial specialized interfaces only; generic module-to-module contract is not established.
- All 18 rows report SYS-174 versioned generic contract coverage as NOT ESTABLISHED.
- The Operation Contract Boundary Matrix has 33 candidate operations. All 33 retain unresolved generic request/response/event schema or module-contract identity boundaries. OP-021/022/023 describe specialized function/extension revisions; OP-033 separately records no generic module contract identity.
- The Negative Oracle Decomposition Matrix has 99 operation-specific assertions. NEG-021/022/023 include specialized function/extension contract checks, but they do not establish a complete generic module-to-module contract or interaction-edge inventory.
- Extension Model Rev0.1.0 §§1–3 defines versioned executable functions, immutable function revisions, function contract fields and a registry lifecycle. This is a specialized function/extension contract model, not proof that every core-module interaction is covered.

## 3. Candidate interaction-contract model

A cross-module interaction should be resolvable to an applicable versioned public contract. The contract may be stored in a module specification, a dedicated contract artifact or another Owner-approved source. SYS-174 does not require one central registry.

A candidate evidence tuple for each discovered interaction is:

1. Interaction identity and source location.
2. Provider and consumer identities, only where established by approved evidence.
3. Interaction kind and direction (for example, call, event, callback or shared-state/data path).
4. Exact public contract identity and version/revision.
5. Interface and input/output/event schema references where applicable.
6. Preconditions, postconditions and invariants where defined.
7. Dependencies, side effects and failure behavior.
8. Compatibility declaration or approved compatibility reference, where relevant.
9. Provenance: source/build revision and independent discovery evidence.

These fields are proposed review material, not an approved canonical schema. The absence of an interaction inventory means completeness remains UNKNOWN.

## 4. Static coverage outcomes

| Condition | Candidate static disposition | Limit |
|---|---|---|
| Interaction resolves to an exact applicable versioned public contract | CONTRACT_BINDING_FOUND | Does not prove runtime conformance |
| Interaction exists but no applicable versioned contract can be resolved | UNDECLARED_VERSIONED_CONTRACT_EDGE / ARCHITECTURE_GAP | Do not require a central registry as the only source |
| Contract artifact exists but version/revision cannot be pinned | VERSION_BINDING_UNVERIFIED | Runtime rejection/fallback unknown |
| Provider/consumer versions known but no approved compatibility rule applies | COMPATIBILITY_UNKNOWN | Do not invent compatible/incompatible result |
| Source/build inventory is incomplete or unavailable | INTERACTION_INVENTORY_UNKNOWN | No completeness claim |
| Only specialized function/extension contract exists | SPECIALIZED_CONTRACT_ONLY | Does not close generic module-contract gap |

## 5. Specialized function/extension boundary

Extension Model §§1–3 require versioned function revisions and define function-contract fields including input/output schema and compatibility, pre/postconditions, grants, data scope, dependencies, side effects, failure behavior, idempotency, evidence and deprecation/rollback.

Those requirements apply to the function/extension model. They do not automatically define:
- a generic module-to-module contract;
- every module's provider/consumer graph;
- a universal event envelope;
- cross-module compatibility rules;
- a central contract registry.

No extension/function contract should be promoted into a generic module contract without explicit scope and source authority.

## 6. Owner decisions and unresolved boundaries

The following remain design decisions, not assumptions:
- whether a central interaction/contract index is needed;
- minimum metadata for each interaction contract;
- contract identity and version syntax;
- compatibility policy and supported-version declaration;
- how contract deprecation and migration are represented;
- how the complete actual interaction inventory is independently established.

No ODR decisions are created here. No new module IDs, owners, provider/consumer edges or WIs are assigned.

## 7. Non-goals

This draft does not specify runtime rejection, fallback, negotiation, downgrade, retries, transaction boundaries, atomicity, access-control enforcement or diagnostics. It does not close F-B007-ARC-002 or establish implementation coverage.

**Current verdict:** GENERIC MODULE CONTRACT GAP CONFIRMED IN DOCUMENTARY EVIDENCE; DESIGN OPTIONS READY FOR OWNER REVIEW; NO NORMATIVE EFFECT.

**End of design.**


## 8. Full-source reconciliation addendum — existing candidate field register

The earlier Rev0.1.0 design did not explicitly reconcile the already-existing field candidate artifacts. This successor corrects that omission. It does not create a second contract schema.

### 8.1 Existing candidate field artifacts

- Versioned Module Contract Field Candidates Rev0.1.0, blob 6fe02cd24b27b4b6868257c48e221e9ad82e0dba: 22 candidate fields, CF-001…CF-022. Every row has evidence_state CANDIDATE; the requiredness labels are candidates, not approved requirements.
- Versioned Contract Field Reconciliation Rev0.1.0, blob 5afe6fa81886d46c26d3fdb6f60e7a3b45ad9891: 9 PARTIAL_CANDIDATE, 12 GAP_NOT_EXPLICIT, 1 GAP_NOT_DESCRIPTOR_FIELD.
- The 22-field candidate set includes identity/version (CF-001/002), provider/consumer (CF-003/004), operation identity (CF-005), request/response schemas (CF-006/007), pre/postconditions (CF-008), invariants (CF-009), actor/grant/scope (CF-010), data classification (CF-011), side effects/authoritative records (CF-012), transaction/concurrency/idempotency/timeout (CF-013…016), error/failure (CF-017), event envelope (CF-018), evidence/audit (CF-019), compatibility/deprecation/revocation (CF-020), observability (CF-021), and independent Oracle/acceptance (CF-022).
- CF-022 is explicitly a verification/acceptance control, not a module descriptor field.

### 8.2 Relationship to this design

The candidate evidence tuple in §3 of Rev0.1.0 is a high-level grouping of existing candidate fields, not a new canonical field list. This successor maps the design back to CF-001…CF-022 and requires reuse/reconciliation rather than creating duplicate field IDs.

No per-module assignment of CF fields is established. The 18 Contract §14.1 responsibility rows are not 18 approved modules, and the global candidate field register does not prove that every field is required for every interaction kind. Conditional requiredness remains a candidate.

### 8.3 Module population distinction

Architecture Module Inventory Matrix Rev0.1.0, blob c4a5bb24cb47e20b45f8e895a028e40eb1aa237e, and 13-to-18 Crosswalk Rev0.2.0, blob ed998f45f84f7e7dbcb192ebd11e7fab476e43a7, classify:
- items 01–13: matched to Roadmap §7 initial logical modules;
- items 14–18: five additional logical responsibilities, UNCLASSIFIED; no parent/child relationship established.

Do not describe all 18 as approved modules or assign the global CF field set to them.

### 8.4 Existing Owner decision input

Architecture Decision Input Matrix Rev0.1.0, blob 8818a592dc0ccb9d610084a79d85b95d7166d05f, already contains one SYS-174 decision-input row. Its status is NO SCOPED OWNER DECISION; PENDING, verdict NOT ESTABLISHED.

ODQ-ARC002-01…07 in the companion Owner Brief are a detailed decomposition of that existing SYS-174 question. They are not seven new ODR decisions, do not alter the controlled decision matrix and do not imply Owner acceptance.

### 8.5 Corrected interpretation

The generic module-contract gap remains real in the inspected draft evidence, but there is already a substantial 22-field candidate register. The correct next action is to reconcile and obtain Owner decisions on that existing candidate set, not invent another field schema. Central-registry optionality and generic contract shape remain unresolved.


## 9. Canonical Owner-question identity and governance correction

The existing Owner Review Question Pack Rev0.3.0 (blob 7db2d3537f1e2a57c75bc1a6b190af6ee7e60800) already contains ORQ-013, “Generic module-to-module contracts,” covering the complete edge inventory, generic contract schema, version/compatibility, enforcement and negative-test expectations, and exception authority.

The existing Owner Review Question Crosswalk Rev0.2.0 (blob a4fe88263cf265c0d97f40db6c90bf437cff3981) maps ORQ-013 directly to SYS-174 and records NO DECISION; CANDIDATE ONLY. The Architecture Decision Input Matrix Rev0.1.0 (blob 8818a592dc0ccb9d610084a79d85b95d7166d05f) independently records the SYS-174 decision row as NO SCOPED OWNER DECISION; PENDING.

Accordingly:
- ORQ-013 is the existing canonical Owner-question identifier for this subject.
- The seven dimensions in the supporting note are explanatory subtopics under ORQ-013, not new ODQ IDs or separate decisions.
- ORQ-012 is the existing question for the 13-to-18 population and hierarchy; it remains separate from ORQ-013.
- No new Owner-question ID, ODR row or controlled decision record is created.
- The earlier ARC-002 Owner Decision Brief Rev0.1.0/Rev0.2.0 is superseded for current navigation by the ORQ-013 Decision Support Note. The prior files remain immutable historical drafts.

This correction avoids a parallel Owner-question namespace and preserves the existing Owner governance chain.
