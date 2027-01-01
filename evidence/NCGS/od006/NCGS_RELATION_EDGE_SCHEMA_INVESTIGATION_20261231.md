# NCGS Rev0.4.0 — Relation-Edge Schema Investigation

**Date:** 2026-12-31  
**Scope:** NCGS-000456–000458; legacy finding NCGS-F-010; current Contract Index engineering schema.  
**Mode:** INVESTIGATION / DESIGN RECOMMENDATION ONLY. No code or normative contract was changed by this investigation.  
**Baseline:** Documents branch `engineering/ncgs-level2-audit065-remediation-20261231`, source/test SHA `deb0b807a3d9b55c1bff7c2d30211eabfd727f72`.

## 1. Authoritative source requirements

NCGS Rev0.4.0 candidate blob `1394c265f6e4ebcd939c7752772d83b4a3e29a8d`:

- §24.2, NCGS-000456, lines 791–792: the registry is a directed, typed, version-aware graph; inter-contract relations use the defined relation-type vocabulary.
- §24.2, NCGS-000457, lines 794–795: dependency ordering is a separate attribute with its own enum; each edge identifies a stable relation ID, source/target contract and requirement, target revision, owner, rationale and exit condition.
- §24.2, NCGS-000458, lines 797–798: graph validation detects dangling references, duplicate relation IDs, required parent/child reciprocity, supersession cycles and unresolved normative dependencies. Only HARD_PREREQUISITE edges form a DAG; other relation cycles are not automatically defects.
- §24.3, NCGS-000466, lines 810–811: DEPRECATED is a lifecycle state for a contract scheduled for replacement/withdrawal by a declared sunset date.

## 2. Current implementation observations

### 2.1 Contract-index entry schema

Schema blob: `e0e3902172eaa1d486d9e81e88490b84e2e44860`.

- Lines 513–534: `$defs.contract_reference` requires `contract_id` and `revision`, but `requirement_id` is optional.
- Lines 535–568: `$defs.relationship` requires `relation_id`, source, target, relation_type, rationale and control. It does not require dependency_type, owner, version, target_revision or exit_condition at the edge level.
- Lines 858–906: `$defs.dependency` requires dependency_type, owner, version and exit_condition, but source/target use the same reference schema where requirement_id is optional; the object has no relation_type.
- Lines 102–111: lifecycle_state omits DEPRECATED despite NCGS-000466.

### 2.2 Validator

Validator blob: `7456408a47fe81198b0f9bdb441b7dddc7a964b9`.

- Lines 82–127: HARD_PREREQUISITE cycle detection traverses only the separate `dependencies` collection.
- Lines 130–184: graph checks bind source contract/revision and compare target revision; absent targets are errors only when index_status is COMPLETE.
- Lines 215–234: relation_id and dependency_id uniqueness are checked in separate collections.
- No supersession-cycle check or explicit parent/child reciprocity check is present.
- Requirement IDs are not validated against a requirement catalogue; no such catalogue is part of this index package.

### 2.3 Tests and current data

- Test file blob: `cf34ec732dd98bf00f4c50bd632ec01e3167b195`; 13 unittest methods.
- Existing relation test checks VERIFIES control fields, but not mandatory source/target requirement IDs, owner/version/exit_condition, explicit target_revision or both type axes.
- Existing graph tests cover HARD_PREREQUISITE cycles and duplicate IDs, but not supersession cycles or parent/child reciprocity.
- Current index blob: `1443835c389d56939c116ced0456a0132288d206`; five entries currently have empty relationships and dependencies arrays. No existing edge records require migration.

## 3. Confirmed gaps

| Requirement | Current state | Consequence |
|---|---|---|
| Stable relation ID | Present in relationship objects; dependency objects use a different dependency_id | Edge identity is split |
| Relation type + separate dependency type | Stored in separate arrays | The two axes are not represented on one edge |
| Source/target contract and requirement | Contract/revision required; requirement_id optional | §24.2 can be bypassed by omission |
| Target revision | Nested in target reference; no explicit target_revision field | No explicit cross-field binding to target revision |
| Owner/version/rationale/exit_condition | Split across relationship and dependency definitions | A relationship can omit required edge metadata |
| Dangling references | Missing target is tolerated for PARTIAL indexes | Incomplete references can pass silently |
| Supersession cycles | Not checked | §24.2 graph invariant incomplete |
| Parent/child reciprocity | Not checked | One-sided hierarchy can pass |
| DEPRECATED lifecycle projection | Missing from enum | §24.3 state cannot be represented |

These are schema/validator observations, not proof that any current index edge is invalid: all five current entries have empty edge arrays.

## 4. Recommended design

**Recommendation: one `edges` collection per contract entry.** Each edge has:

- `relation_id` — one stable edge identity;
- `relation_type` — relation enum from NCGS-000456;
- `dependency_type` — separate dependency-ordering enum from NCGS-000457;
- `source` and `target` — each binds contract_id, exact revision and requirement_id;
- `target_revision` — explicit field, semantically equal to target.revision;
- `owner`, `version`, `rationale`, `exit_condition`;
- `control` — existing relation-type-specific control requirements;
- optional `cycle_resolution` only for an explicitly authorized staged bootstrap.

The validator should:
1. enforce one globally unique relation_id;
2. require source binding to the containing contract/revision;
3. verify target contract and exact target revision;
4. report unresolved targets even for PARTIAL indexes (as an explicit warning/blocker, not silent success);
5. detect HARD_PREREQUISITE cycles and require an Owner-approved STAGED_BOOTSTRAP on every cycle edge;
6. reject SUPERSEDES cycles while allowing other relation cycles;
7. enforce reciprocity for declared parent/child links;
8. represent DEPRECATED as a lifecycle projection while keeping authoritative lifecycle event chains separate.

### Alternative considered

Keep separate `relationships` and `dependencies` arrays and enrich both. This preserves current shape but continues to split the two attributes of the same normative edge, requires duplicate edge identities or cross-array synchronization, and makes graph invariants harder to enforce.

## 5. Decision verdict

**RECOMMEND — unified `edges` collection.**

Evidence: explicit NCGS-000456–000458 text; current schema/validator/test inspection; five-entry index has no existing edge data, so a candidate migration is bounded.

Risks/unknowns: requirement-ID existence cannot be proven without a requirement catalogue; semantics for unresolved targets in a PARTIAL index need a warning/blocker contract; the exact scope of reciprocal parent/child declarations must be confirmed. The current canonical F-010 acceptance criteria remain missing, so this recommendation does not close NCGS-F-010.

**Implementation status:** NOT STARTED. The unified edge model is a design recommendation, not an approved change. A new Owner decision (OD-006) is required before replacing the current engineering index shape. No canonical NCGS text or schema was changed.


## 6. Historical snapshot superseded by Addendum 002 (2027-01-01)

The statements in this report that the unified edge model was a recommendation only and implementation was NOT STARTED describe the pre-OD-006 snapshot. Owner approved ENG-NCGS-OD-006 on 2026-12-31, and the candidate schema/validator/tests now implement the unified edges[] model. See NCGS_F010_IMPLEMENTATION_STATUS_ADDENDUM_002_20270101.md for exact fields, graph checks, CI evidence and remaining limits. This supersession does not restore the missing canonical Auditor F-010 row or close the finding.
