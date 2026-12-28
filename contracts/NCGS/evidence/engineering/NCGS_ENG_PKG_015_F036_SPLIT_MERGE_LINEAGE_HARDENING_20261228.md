# NCGS-ENG-PKG-015 — F-036 split/merge lineage hardening

**Date:** 2026-12-28  
**Mode:** Authorized, non-normative Engineering remediation  
**Status:** IMPLEMENTED / SOURCE READ-BACK VERIFIED / 11 SYNTHETIC TEST METHODS / TESTS NOT EXECUTED / CI BLOCKED / F-036 OPEN

## 1. Normative source and exact baseline

- Candidate: `NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md`, blob `5a3544cf3f10610918408ff9a04a1eabfc525657`.
- §30.2 requires exactly one document root, exactly one parent for every non-root object, preservation of the original ID as a retired/redirected parent during SPLIT, and preservation of every MERGE predecessor ID as an alias or supersession link.
- Engineering branch baseline: `7d044b82bf77ae26f19d55c5f043d63158b2c595`.
- Existing validator: `contracts/NCGS/tests/validators/object_graph_validator.py`.
- Existing event schema: `contracts/NCGS/schemas/object-lineage-event.schema.json`, unchanged.

## 2. Defects established by source inspection

1. `validate_lineage` performed semantic extraction even after JSON Schema errors. Malformed structures such as `source_object: null` or `predecessor_links: null` could raise instead of returning a controlled validation error.
2. MERGE preservation compared `set(source_ids)` with `set(predecessor_link_ids)`. A predecessor repeated twice with different link types collapsed to one set member and could pass the coverage comparison.
3. The test suite exercised SPLIT but had no positive or negative MERGE case.
4. The CI workflow did not invoke the object parent-graph validator against the current 757-entry registry.

## 3. Implemented correction

- Validate registry object/entries shape before building the ID map.
- Reject non-object entries, empty/non-string object IDs and duplicate registry IDs with structured errors.
- If a lineage event fails its Draft 2020-12 schema, report `LINEAGE_SCHEMA_ERROR` and skip semantic extraction for that event.
- Require each MERGE predecessor ID to occur exactly once in `predecessor_links`.
- Require the set of predecessor IDs to equal the set of preservation-link IDs.
- Add a positive synthetic MERGE fixture and positive/negative tests for MERGE, duplicate links, missing coverage, malformed SPLIT/MERGE inputs and malformed registry shape.
- Add a CI step to run `object_graph_validator.py` against the exact 757-entry registry and retain `ncgs-object-graph-validation.json`.

## 4. Exact artifacts

| Artifact | Path | Git blob |
|---|---|---|
| Validator | `contracts/NCGS/tests/validators/object_graph_validator.py` | `7f84da81e23c6a1f6a077e65d61b5417beaf3750` |
| Tests | `contracts/NCGS/tests/test_object_graph.py` | `e3e9dd6e5dbd6fa3869212150ddca26e63b8b573` |
| Positive MERGE fixture | `contracts/NCGS/tests/fixtures/records/valid-merge-lineage-event.json` | `0e915c153b256e246a8e3464befe76ddeb9c78a2` |
| Test README | `contracts/NCGS/tests/README.md` | `3ea7d5a91c6ec5da7c66b0079806a6a0df75b962` |
| CI workflow | `.github/workflows/ncgs-validation.yml` | `d9f1d623676c37b0342bc95245febcae01326216` |
| Current registry input | `contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json` | `cb4e63da7cd4f0790b0bb0198d29d6959cd45535` |

Implementation/test-fix commits: `cc46c7067bd0c8d8500401d08078f05176049dc8` and `7d044b82bf77ae26f19d55c5f043d63158b2c595`.

## 5. Independent structural inspection of the current registry

A separate JavaScript parent-chain walk was applied to the exact registry blob `cb4e63da7cd4f0790b0bb0198d29d6959cd45535`. It observed:

- declared and actual entries: 757 / 757;
- unique IDs: 757;
- document roots: exactly `NCGS-000001`;
- non-root entries missing a parent: 0;
- unresolved parent references: 0;
- parent cycles: 0;
- objects not reaching the unique root: 0.

This is an independent structural inspection of the registry data, not execution of the committed Python validator or its unittest suite.

## 6. Test and CI status

- Test methods in `test_object_graph.py`: 11, verified by source inspection.
- Local repository unittest execution: **NOT EXECUTED**; no checked-out repository workspace is available in this chat.
- Run 24: `52305861176`, superseded implementation SHA `cc46c7067bd0c8d8500401d08078f05176049dc8`; attempt 1 failed before runner allocation, `runner_id=0`, zero steps. It was not retried because the test case was corrected before the final code SHA.
- Run 25: `52306015962`, final implementation SHA `7d044b82bf77ae26f19d55c5f043d63158b2c595`; attempts 1 and 2 both failed before runner allocation, `runner_id=0`, empty runner name, zero steps.
- No Python test, schema validation or CI object-graph step executed in either run.
- Root cause remains UNKNOWN.

## 7. Finding disposition and limitations

F-036 remains **OPEN**. The parent graph of the current 757-entry registry is structurally consistent under an independent inspection, but the committed Python validator and tests have not executed. No production SPLIT/MERGE event history was supplied; the MERGE fixture is explicitly synthetic. The work does not prove event authenticity, historical completeness, correct retirement state, Owner authority or acceptance.

**Package verdict:** IMPLEMENTED / SOURCE READ-BACK VERIFIED / INDEPENDENT REGISTRY STRUCTURE OBSERVED / TEST NOT EXECUTED / CI BLOCKED / NOT ACCEPTED.
