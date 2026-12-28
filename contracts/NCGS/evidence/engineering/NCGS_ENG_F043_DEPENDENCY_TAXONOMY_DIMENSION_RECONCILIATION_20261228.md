# NCGS-F-043 — Dependency taxonomy dimension reconciliation

**Date:** 2026-12-28  
**Finding:** NCGS-F-043 (Researcher-owned; OPEN)  
**Affected IDs:** NCGS-000148–000155; NCGS-000457–000458; NCGS-000584; NCGS-000587  
**Status:** BOUNDED RESEARCH COMPLETE / OWNER DECISION REQUIRED / NOT IMPLEMENTED  
**Normative effect:** NONE

## 1. Bounded scope

Inspected only candidate §§6, 24.2 and 26.4, NCGS-000690, the current contract-record and traceability-edge schemas, the existing graph validators/fixtures, and prior F-011/F-015/F-036 engineering packages. No general graph redesign and no production-data inference.

## 2. Verified findings

1. §6 (NCGS-000148–000155) lists six dependency values: HARD_PREREQUISITE, API_OR_DATA_CONTRACT, RUNTIME_DEPENDENCY, INTEGRATION_DEPENDENCY, VERIFICATION_DEPENDENCY and OPTIONAL_RELATIONSHIP.
2. §24.2 (NCGS-000457–000458) calls these values a separate dependency-ordering attribute and states that only HARD_PREREQUISITE edges must form a DAG. It permits other relation cycles, subject to the stated controls.
3. The six values mix different dimensions:
   - API_OR_DATA_CONTRACT, RUNTIME_DEPENDENCY, INTEGRATION_DEPENDENCY and VERIFICATION_DEPENDENCY primarily describe the mechanism/domain of a dependency.
   - HARD_PREREQUISITE and OPTIONAL_RELATIONSHIP primarily describe whether the edge is blocking/required.
4. Consequently, a single-valued enum cannot unambiguously represent common overlaps. An API/data dependency can also be a hard prerequisite; a runtime dependency can be optional; an integration dependency can be required only before a named release gate.
5. The inspected `contract-record.schema.json` contains a typed `relationships` array but no dependency-edge property or dependency type/requiredness model.
6. The inspected `traceability-edge.schema.json` models evidence/traceability node transitions. Its allowed endpoint pairs do not encode the six §6 dependency values and must not be repurposed as a dependency schema.
7. The F-015 traceability validator checks declared evidence paths and per-requirement applicability. It does not classify dependency mechanisms, requiredness, or dependency ordering. F-011/F-036 work covers parent hierarchy and graph-walk integrity, not this taxonomy.
8. No dedicated dependency-edge schema or dependency taxonomy validator was found in the inspected candidate tree. This is a bounded tree inspection, not a claim about uninspected external systems.

## 3. Root issue

**CONFIRMED:** the current taxonomy conflates at least two independent axes: dependency mechanism and blocking/requiredness.

**CONFIRMED:** current inspected schemas and validators do not encode or enforce this taxonomy.

**NOT CONFIRMED:** that any existing production dependency edge is misclassified. No authoritative production dependency graph was supplied, so no instance-level violation is asserted.

## 4. Proposed model for Owner decision

Replace the single mixed enum with two orthogonal fields:

- `dependency_kind`: API_OR_DATA_CONTRACT | RUNTIME_DEPENDENCY | INTEGRATION_DEPENDENCY | VERIFICATION_DEPENDENCY.
- `requiredness`: HARD_PREREQUISITE | OPTIONAL.

A hard prerequisite must identify the exact dependent transition/gate it blocks (for example implementation start, integration completion, verification acceptance or release eligibility). An optional edge must not block that declared transition. Do not infer a universal gate from the word “hard”.

One edge represents one mechanism. If two independently meaningful mechanisms exist, record two edges. If a source cannot be classified without inventing facts, retain an explicit unresolved classification for Owner review; do not silently select a value.

Keep inter-contract relation type (GOVERNS, DERIVES_FROM, REFINES, etc.) separate from dependency mechanism and requiredness. Keep traceability-stage edges separate from both.

**Compatibility recommendation:** no legacy aliasing or automatic migration until Owner chooses the model. Existing six-value data, if later discovered, must be migrated with explicit evidence and must not be silently reinterpreted.

## 5. Deterministic classification rules proposed

1. Published API/schema/data semantics consumed by another contract → API_OR_DATA_CONTRACT.
2. Execution requires an identified service, process, runtime or library to be available → RUNTIME_DEPENDENCY.
3. Correctness depends on coordinated behavior/configuration/deployment across components beyond mere interface conformance or provider availability → INTEGRATION_DEPENDENCY.
4. Acceptance depends on a specified test, proof, review or evidence result → VERIFICATION_DEPENDENCY.
5. Independently determine requiredness and the exact blocked transition. If absence prevents that transition → HARD_PREREQUISITE; otherwise → OPTIONAL.
6. A contextual or informative link with no dependency effect is not a dependency edge; use the appropriate non-normative relation, such as INFORMS, if justified.
7. Do not encode multiple mechanisms in one edge. Split independently verifiable dependencies; otherwise mark unresolved.
8. Only hard-prerequisite edges participate in the release-baseline DAG/SCC rule. Optional edges do not impose topological order.

These are proposed rules, not current normative semantics.

## 6. Finite classification test model

| Case | Scenario | Expected classification | Boundary being tested |
|---|---|---|---|
| F043-T01 | Consumer relies on a published request/response schema; provider uptime is separately managed | API_OR_DATA_CONTRACT + HARD or OPTIONAL by named gate | Interface contract is not runtime availability |
| F043-T02 | Feature execution requires a named service to be running | RUNTIME_DEPENDENCY + requiredness by gate | Runtime availability |
| F043-T03 | Two deployable components require coordinated configuration and handshake for end-to-end behavior | INTEGRATION_DEPENDENCY + requiredness by gate | Integration is more than interface compatibility |
| F043-T04 | Release acceptance requires a named security review/proof | VERIFICATION_DEPENDENCY + HARD_PREREQUISITE at release gate | Verification is not runtime |
| F043-T05 | Optional telemetry consumer uses an API but does not block product release | API_OR_DATA_CONTRACT + OPTIONAL | Mechanism and requiredness overlap |
| F043-T06 | Required runtime service may be unavailable during implementation but must exist before integration test | RUNTIME_DEPENDENCY + HARD_PREREQUISITE at integration-test gate | Hardness must name the blocked transition |
| F043-T07 | Integration test is optional for a local prototype but mandatory for production release | INTEGRATION_DEPENDENCY with explicit scope/gate; separate environment-specific edge if needed | Applicability and gate scope |
| F043-T08 | A test report is required for acceptance, while the tested service is also a runtime dependency | Separate VERIFICATION and RUNTIME edges | Multiple mechanisms must not be collapsed |
| F043-T09 | A documentation page merely provides context and imposes no constraint | No dependency edge; possibly INFORMS | Relation versus dependency |
| F043-T10 | Two hard prerequisites form a directed cycle | Hard-prerequisite SCC; reject unresolved cycle or require owner-approved bootstrap strategy | Existing §24.2 cycle rule |
| F043-T11 | Two optional contextual links form a cycle | No hard-prerequisite DAG violation | Optional cycle boundary |
| F043-T12 | One edge is labelled both API_OR_DATA_CONTRACT and RUNTIME_DEPENDENCY without separable evidence | UNRESOLVED or split into two evidenced edges | No invented single class |

The expected labels above form an Engineering test oracle proposal only. They require Owner approval and later independent review before becoming normative.

## 7. Minimal post-approval implementation and tests

1. Add a dedicated dependency-edge schema with orthogonal mechanism and requiredness fields, exact source/target revisions, owner, rationale, exit condition and blocked transition where required.
2. Keep relation-type schema and traceability-edge schema separate.
3. Add validator checks for enum membership, exact endpoint resolution, unique edge IDs, requiredness/gate consistency, no mixed mechanism values, and hard-prerequisite DAG/SCC behavior.
4. Add positive and negative fixtures for all 12 cases, including overlap, gate scoping, cycles and unresolved classification.
5. Execute the exact test suite on a pinned SHA; preserve raw output. Obtain Independent Auditor retest.

## 8. Status and exclusions

- Candidate clause and schema inspection: **VERIFIED** for the exact pinned artifacts.
- Taxonomy dimension conflict: **CONFIRMED**.
- Production edge misclassification: **UNKNOWN / NOT ASSERTED**; no authoritative production dependency graph inspected.
- Schema/validator implementation: **NOT IMPLEMENTED**.
- Tests/CI: **NOT EXECUTED**.
- Independent Auditor retest: **NOT RETESTED**.
- No contract, schema, registry, fixture, validator or protected branch changed.

See ODR-041.