# NCGS-ENG-PKG-015 Addendum 001 — fail-closed, depth-safe object graph validation

**Date:** 2026-12-28  
**Finding:** NCGS-F-036  
**Mode:** Authorized non-normative Engineering remediation  
**Status:** IMPLEMENTED / SOURCE READ-BACK PENDING / 13 SYNTHETIC TEST METHODS / TESTS NOT EXECUTED / F-036 OPEN

## 1. Exact baseline and governing requirement

- Documents Engineering branch: engineering/ncgs-rev040-audit064-remediation-20261227
- Baseline commit: 063e8c6c1b918e0cf6911c066a2bbd8976d6d3ce
- Baseline tree: b974a1b13f4804594a9b72876430bf0f6c6842d5
- Candidate contract: contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md
- Candidate contract blob: 5a3544cf3f10610918408ff9a04a1eabfc525657
- Governing clause: §30.2 / NCGS-000674
- Registry schema blob: 97fa2a20ed597a05d8d3a1eba9eb64be78438f80
- Previous object graph validator blob: 7f84da81e23c6a1f6a077e65d61b5417beaf3750
- Previous test blob: e3e9dd6e5dbd6fa3869212150ddca26e63b8b573
- Previous test README blob: 3ea7d5a91c6ec5da7c66b0079806a6a0df75b962

NCGS-000674 requires exactly one parent ID for every object except the document root. The registry schema requires the parent_id property for every entry; the document root represents the exception explicitly as null.

## 2. Defects found in the prior validator

1. Root-field ambiguity: validate_graph used entry.get("parent_id") to detect roots. A document entry with no parent_id property was therefore indistinguishable from an explicit parent_id: null and could pass the parent-graph validator. The separate JSON Schema test catches the missing property in the full suite, but the semantic graph validator itself was not fail-closed at this boundary.
2. Recursion-depth failure: cycle detection used recursive DFS. The registry schema has no maximum entry count or parent-depth bound. A structurally valid chain longer than Python's recursion limit could raise RecursionError instead of returning a validation result. The subsequent root-reachability check also repeated a parent walk for every node, creating avoidable quadratic work on deep chains.

## 3. Bounded correction

- Explicitly reject a missing parent_id property, including on the document root. The root must declare parent_id: null.
- Replace recursive DFS with iterative functional-graph cycle detection.
- Replace repeated per-node root walks with iterative path compression/memoized reachability.
- Preserve existing root cardinality, document-root kind, parent resolution, self-parent, cycle and root-reachability checks.
- Add two regression methods:
  - root parent_id must be explicitly present and null;
  - a 1,505-node valid parent chain is accepted, while a deep cyclic chain is rejected without recursion failure.
- Update the test README from 11 to 13 synthetic methods.

No normative contract, registry, ID allocation, production graph or lineage event was changed. No historical SPLIT/MERGE event was invented.

## 4. Expected verification

- Test method inventory: 13, source-inspected.
- Missing-root-parent negative case: added.
- Deep valid chain (1,505 entries): added as a positive boundary case.
- Deep cyclic chain: added as a negative boundary case.
- Python unittest execution: NOT EXECUTED.
- CI execution: pending observation on the exact new commit; historical runner allocation blocker remains.
- Independent Auditor retest: PENDING.
- Owner acceptance: NOT RECORDED.

## 5. Finding disposition

F-036 remains OPEN. This addendum addresses two validator-boundary defects only. It does not prove production lineage-event completeness, authoritative registry authenticity, actual execution, independent verification or Owner acceptance.

**Package verdict:** IMPLEMENTED / NOT TEST VERIFIED / CI PENDING / INDEPENDENT RETEST PENDING / NOT ACCEPTED.
