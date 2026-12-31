# NCGS-000758 — Static Source-Binding and Allocation Verification

Date: 2026-12-31
Mode: ENGINEERING STATIC VERIFICATION ONLY
Status: PASS WITH LIMITATIONS

## Exact baseline
- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-level2-audit065-remediation-20261231
- Registry blob: fe1f97ade8c0eb77a9b8138fa17e70d7a46beb96
- Candidate contract blob: 1394c265f6e4ebcd939c7752772d83b4a3e29a8d
- Owner Decision Register blob: b61d79406a33a5181c14a28d8a2585d9e81e0bf8
- Registry revision: 0.3.0
- Registry entry_count / actual entries: 758 / 758

## Checks executed
- PASS — entry_count_matches
- PASS — id_count_758
- PASS — ids_unique
- PASS — ids_contiguous
- PASS — target_blob_binding
- PASS — source_line_1057
- PASS — source_line_exact_after_id_strip
- PASS — parent_exists
- PASS — parent_source_line
- PASS — external_contract_identity
- PASS — allocation_batch
- PASS — decision_ref
- PASS — source_before_allocation
- PASS — introduced_commit
- PASS — unproven_tail
- PASS — tail_nonmonotonic
- PASS — semantic_not_assessed

## Exact object
- ID: NCGS-000758
- Kind: CODE_TREE_NODE
- Parent: NCGS-000742 (parent object source line 1056)
- Target source line: 1057
- Target line after removing only the exact inline marker: |       +-- SEC-001 SHIELD Rev0.5 (latest observed proposal; distinct revision snapshot under NAGAPLAS-SEC-001) 
- Registry excerpt: |       +-- SEC-001 SHIELD Rev0.5 (latest observed proposal; distinct revision snapshot under NAGAPLAS-SEC-001) 
- External contract identity: NAGAPLAS-SEC-001
- Allocation batch: NCGS-ALLOC-BATCH-001
- Allocation status: OWNER_AUTHORIZED
- Pre-allocation source blob: 5a3544cf3f10610918408ff9a04a1eabfc525657
- Introducing commit: 3b9b78ed49ed2704cb062df0e84385111f2d279b
- Owner decision reference: ENG-NCGS-OD-002; OD-004 separately approves the Rev0.5 object boundary.

## Historical tail boundary
IDs NCGS-000751–NCGS-000757 remain explicitly UNPROVEN under the registry allocation policy. Their source-line sequence is 119, 120, 660, 666, 448, 449, 450, which is non-monotonic. This report does not assign fictional sub-batches, renumber IDs, or transfer the NCGS-000758 batch authorization backward to those seven IDs.

## Limits
- This is not a Researcher semantic review or Independent Auditor verdict.
- NCGS-000758 retains semantic_status=NOT_ASSESSED and review_status=NOT_REVIEWED.
- No full 758-ID Level 2 semantic revalidation was performed.
- No Python/JSON Schema runtime or repository CI result is implied.
- No normative approval or Owner acceptance is inferred.
