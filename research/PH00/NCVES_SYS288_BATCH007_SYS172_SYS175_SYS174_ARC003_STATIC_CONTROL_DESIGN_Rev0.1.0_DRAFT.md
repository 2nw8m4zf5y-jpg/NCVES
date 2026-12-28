# SYS-174 / F-B007-ARC-003 — Undocumented Internal-State Dependency Control Design

**Artifact ID:** NCVES-RES-SYS288-B007-SYS174-ARC003-CONTROL-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** ENGINEERING DESIGN / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Primary source:** NCVES Universal System Contract Rev0.3.0, SYS-174 (DRAFT / OWNER REVIEW REQUIRED)  
**Related findings:** F-B007-ARC-003 OPEN; F-B007-ARC-002 OPEN; F-B007-ARC-004 OPEN  
**Related candidate cases:** test_candidate_id NEG-001…NEG-004 in the Boundary Data Authority Negative Test Candidates artifact

## 1. Purpose and strict source boundary

SYS-174 states: “Cross-module communication MUST use versioned contracts and MUST NOT rely on undocumented internal state.”

This design proposes a static architecture-control interpretation for verifying that requirement. It does not define a production module registry, runtime access-control mechanism, compatibility algorithm, transaction boundary or failure-response policy.

The source is draft and not normative-effective. This artifact is a design candidate only.

## 2. Candidate control rules

These local identifiers are proposed design labels, not approved normative rule IDs.

### SGC-01 — Independent interaction inventory

Build an independently evidenced inventory of cross-module interactions, including calls, events, callbacks, shared-state reads/writes and other discovered data/control paths. Record inventory scope, source/build revision, discovery method, omissions and confidence.

The inventory must not be derived solely from the contract catalogue being checked; that would reproduce the same omission bias.

### SGC-02 — Exact versioned contract binding

For each discovered interaction, identify:
- provider and consumer identities as established by the pinned source;
- interaction direction and kind;
- exact public contract identifier and immutable version/revision;
- input/output or event schema references where the contract defines them;
- dependencies and failure behavior where documented.

SYS-173's responsibility/interface/dependency/failure-behavior requirements provide adjacent context. This design does not create missing module IDs, owners or graph edges.

### SGC-03 — Undocumented internal-state dependency

If an independently verified cross-module interaction reads or writes provider internal state without an applicable documented versioned public contract, classify it as an architecture gap:
- UNDOCUMENTED_INTERNAL_STATE_READ_DEPENDENCY; or
- UNDOCUMENTED_INTERNAL_STATE_WRITE_DEPENDENCY.

This is a static architecture finding. SYS-174 supports the prohibition on reliance; it does not specify whether a runtime call must be rejected, isolated, rolled back or logged.

### SGC-04 — Unresolved contract edge

If a discovered interaction cannot be resolved to any exact versioned public contract, classify UNDECLARED_VERSIONED_CONTRACT_EDGE / ARCHITECTURE_GAP.

Absence from a single central registry is not sufficient proof if a valid applicable versioned contract exists elsewhere. A central registry may be proposed separately, but SYS-174 does not mandate one.

### SGC-05 — Version and compatibility separation

Separate two questions:
1. Is the exact contract ID and version/revision identifiable?
2. Is the provider/consumer version combination compatible under an approved compatibility rule?

If the contract version cannot be resolved, report VERSION_BINDING_UNVERIFIED. If versions are known but no approved compatibility rule exists, report COMPATIBILITY_UNKNOWN. A known incompatibility can be asserted only where an approved compatibility matrix defines it.

SYS-174 requires versioned contracts but does not define runtime reject, fallback, negotiation or downgrade behavior.

### SGC-06 — Unknown and inventory completeness preservation

If source/build inventory, provider/consumer identity, contract reference or compatibility evidence is incomplete, preserve UNKNOWN. Do not claim complete interaction coverage from the contract list alone.

## 3. Source-bounded expected outcomes for candidate cases

| Candidate ID in source register | Static result supported by SYS-174 | Unsupported runtime expectation |
|---|---|---|
| NEG-001 private-state read | UNDOCUMENTED_INTERNAL_STATE_READ_DEPENDENCY when independently evidenced and not covered by a versioned public contract | Rejection, isolation, denial event or disclosure outcome |
| NEG-002 private-state write | UNDOCUMENTED_INTERNAL_STATE_WRITE_DEPENDENCY when independently evidenced and not covered by a versioned public contract | Zero mutation, rollback, unchanged authoritative record or diagnostic event |
| NEG-003 unregistered edge | UNDECLARED_VERSIONED_CONTRACT_EDGE only when no applicable versioned contract can be resolved | Registry-specific enforcement or automatic operation rejection |
| NEG-004 unknown/incompatible version | VERSION_BINDING_UNVERIFIED or COMPATIBILITY_UNKNOWN; known incompatibility only from an approved matrix | Automatic runtime rejection, fallback or negotiation |

## 4. Relationship to existing architecture artifacts

- The Module Descriptor Gap Crosswalk contains 18 contract-item rows. All 18 currently say the SYS-174 private-state prohibition/test is NOT ESTABLISHED; all 18 say generic module contract coverage is NOT ESTABLISHED.
- The Operation Contract Boundary Matrix contains 33 candidate operations. OP-021/022/023 describe specialized function/extension contracts. They do not prove complete generic module-to-module interaction coverage. OP-033 also records no accepted generic request/response schema or module-contract identity.
- The Negative Oracle Decomposition Matrix contains 99 assertions over 33 operation-specific negative-case IDs. None directly tests private-state read/write or a generic undeclared cross-module edge. The matching strings NEG-001…NEG-004 in that matrix belong to a different artifact-local namespace and different conditions.
- The separate Boundary Data Authority Negative Test Candidates artifact uses test_candidate_id NEG-001…NEG-004 for SYS-174 hidden-coupling/contract-version cases. The bare IDs must never be joined across these artifacts.

## 5. Evidence required before execution

1. An independently captured source/build inventory of actual cross-module interaction paths.
2. Exact provider/consumer and state/contract references for each path.
3. A complete applicable contract inventory with immutable IDs and versions.
4. An independently governed compatibility source if compatibility is to be asserted.
5. A future implementation/build/runtime harness only when actual code exists and the expected runtime behavior is explicitly specified.

The current NCVES evidence set does not establish implementation handlers, source/build interaction inventory or runtime access outcomes. All four candidate cases remain PROPOSED_NOT_EXECUTED.

## 6. Non-goals and prohibitions

This design does not:
- approve a central module/contract registry;
- assign module IDs, owners, providers, consumers or hierarchy;
- specify runtime denial, isolation, zero mutation, rollback or diagnostics;
- specify contract negotiation, fallback, compatibility or downgrade behavior;
- infer physical writer count or transaction boundaries;
- close F-B007-ARC-002, F-B007-ARC-003 or F-B007-ARC-004;
- create a normative SYS-174 revision, ODR decision, WI or Gate.

**Current verdict:** SOURCE-BOUNDED STATIC CONTROL DESIGN CANDIDATE; implementation and runtime expectations remain UNKNOWN.

**End of design.**
