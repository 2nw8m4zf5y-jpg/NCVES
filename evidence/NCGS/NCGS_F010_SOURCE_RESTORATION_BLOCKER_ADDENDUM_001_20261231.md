# F-010 Source Restoration Blocker — Addendum 001

**Date:** 2026-12-31  
**Status:** BLOCKED / PARTIAL SOURCE RECOVERED / ACCEPTANCE CRITERIA NOT RESTORED.  
**Original blocker:** `NCGS_F010_SOURCE_RESTORATION_BLOCKER.md` (blob `5a2bd6bd25b183fb4dbbda8b0563dd43763b2469`).

## New source evidence

The stable legacy issue record is now recovered directly from NAGAPLAS-EAX issue [#136](https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/136):

- Stable identity: `NCGS-F-010`.
- Severity: HIGH.
- Title: Relation schema cannot represent every normative dependency-edge field.
- Reported source contract: NCGS Rev0.3.2 proposal.
- Reported source clause: §24.2.
- Recorded disposition in the issue: `INTEGRATED CANDIDATE TESTS PASS / OWNER POLICY OPEN / NOT NORMATIVE`.
- The issue body identifies the missing fields in the then-current relation item: `source_requirement_id`, `target_requirement_id`, and `exit_condition`; it also states that a proposed schema/data-model correction and compatibility analysis are required.

This recovers the stable issue identity and its source excerpt. It does **not** restore the missing canonical Findings Register row or complete finding-specific acceptance criteria.

## Current Rev0.4.0 source and schema observation

The current NCGS Rev0.4.0 candidate states at §24.2 (IDs NCGS-000456–000458) that every edge must carry a stable relation ID, source/target contract and requirement, target revision, owner, rationale and exit condition. It separately defines relation-type and dependency-type vocabularies and requires detection of dangling references, duplicate relation IDs, parent/child reciprocity where required, supersession cycles, unresolved normative dependencies and HARD_PREREQUISITE cycles.

The current engineering branch's `contract-index-entry.schema.json` contains relation and dependency definitions, but their fields are split across separate arrays. The source/target reference schema allows `requirement_id` to be omitted. The relation definition lacks required owner/version/exit-condition and a dependency-type field; the dependency definition contains owner/version/exit-condition but lacks relation type. This is recorded in the separate investigation report `NCGS_RELATION_EDGE_SCHEMA_INVESTIGATION_20261231.md`.

## What remains blocked

1. The pinned 43-row Findings Register still lacks a canonical F-010 row.
2. The exact complete Auditor acceptance criteria are still unavailable.
3. No F-010 implementation, independent retest or closure is claimed.
4. The recommended unified edge model is a proposal only; it is not an Owner-approved schema change.

This addendum supersedes only the earlier statement that no stable F-010 source issue record was located. It does not supersede the canonical register, original finding, Auditor evidence or blocker status. The finding remains OPEN.
