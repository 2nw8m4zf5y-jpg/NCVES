# NCVES Capability, Function Registry and Extension Model

**Document ID:** NCVES-STD-EXT-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Separate concepts

- **Capability:** user-visible or system-level ability with a defined outcome.
- **Executable function:** bounded operation exposed through a versioned contract.
- **Function revision:** immutable executable contract/version.
- **Invocation:** one actual call with actor, grants, inputs, budget, output and evidence.
- **Extension / method pack:** versioned package that contributes domain-specific parsers, taxonomies, methods or validators.
- **Work package:** finite planned work; not itself a function invocation.

Function count is derived from verified decomposition and does not have a target number. Capability and function registries are separate. A function may support multiple capabilities; a capability may require multiple functions.

## 2. Function contract

Every function revision must declare:
- stable function ID and immutable revision;
- purpose, owner and supported capability;
- input/output schema and compatibility;
- preconditions, postconditions and invariants;
- authorization/capability grants;
- data classification and access scope;
- dependencies and side effects;
- timeout, budget, retry and cancellation semantics;
- error taxonomy and failure behavior;
- idempotency behavior;
- evidence emitted and audit events;
- Oracle/scenario coverage;
- deprecation and rollback policy.

## 3. Registry lifecycle

PROPOSED → REVIEWED → APPROVED → ENABLED → DEPRECATED → RETIRED, with REJECTED and SUSPENDED branches. Only an authorized owner/registry authority can approve or enable. A code artifact existing does not enable a function. Registry status is distinct from test status and release status.

## 4. Invocation control

Every invocation binds exact function revision, caller, role, authorization grant, input digest, output digest, run ID, budget, environment, start/end events, retry lineage and evidence references. Invocation is denied when the function is not enabled, grant is missing, schema is invalid, budget is exceeded or dependency policy fails.

## 5. Extension trust

Each extension declares:
- extension ID/version/maintainer;
- supported core schema/API range;
- capabilities and functions contributed;
- dependencies and provenance;
- requested permissions and data classes;
- network/filesystem/secret access requirements;
- isolation model and resource limits;
- method-pack competence assumptions, intended applicability and excluded claims;
- compatibility tests and conformance suite;
- update, revocation and deprecation policy.

Extensions cannot bypass source identity, status, evidence, review, authorization or owner-acceptance controls. Default deny. Failure must not corrupt other sessions or immutable evidence.

## 6. Architecture constraint

The first runtime architecture is not selected here. The logical decomposition may be implemented as a modular monolith if supported by measured requirements. Distributed services, autonomous agents and unrestricted plugins are not assumed.

## 7. Requirement and roadmap trace

Primary requirements: NCVES-SYS-172–187 and NCVES-SYS-266–270.  
Primary work items: RM-NCVES-PH-03-WI-007 and RM-NCVES-PH-07-WI-001 through RM-NCVES-PH-07-WI-005; RM-NCVES-PH-09-WI-008.  
Related work items: RM-NCVES-PH-08-WI-001 and RM-NCVES-PH-08-WI-006 for competence/claim criteria and qualified-human calibration.  
Related gates: NCVES-GATE-03, NCVES-GATE-06, NCVES-GATE-07 and NCVES-GATE-08.

SYS-186 and SYS-187 are included in this model's primary requirement scope because §5 already defines default-deny extension trust and the method-pack boundary; competence assumptions and applicability limits are now explicit extension metadata. PH-08 work items and GATE-08 are related review/calibration candidates, not an approved transfer of implementation ownership. All phase/work-item/gate relationships remain draft candidates pending Owner review.

**Status:** DRAFT / NOT VERIFIED / OWNER REVIEW REQUIRED.