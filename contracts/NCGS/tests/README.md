# NCGS Rev0.4.0 candidate validation package

This is an Engineering-owned, non-normative validation package for the exact NCGS Rev0.4.0 draft candidate. It does not amend the contract's normative text, approve the candidate, or close any Auditor finding.

## Pinned sources

- Contract path: contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md
- Contract Git blob: 5a3544cf3f10610918408ff9a04a1eabfc525657
- Pre-correction registry Git blob: 5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b
- Independent preview expectation source: NCVES-AUDIT-064 file 20261227_NCGS_REV040_275_PREVIEW_MISMATCHES_AUDIT_064.csv
- Independent preview expectation source blob: e121f7dd35d298a2ea4c7bb4b76560adea15563b
- Baseline preview snapshot: all 757 excerpts copied from the exact pre-correction registry before changing the 275 mismatched values.

## What is checked

- 757 unique object IDs and exactly one in-document identity marker per ID.
- Kind-aware preview reconstruction for DOCUMENT, HEADING, PARAGRAPH, LIST_ITEM, TABLE_ROW, CODE_BLOCK and CODE_TREE_NODE.
- Line-ending conversion CRLF/CR to LF only. All other code points and whitespace are preserved.
- The 275 corrected previews match the Independent Auditor's literal reconstructed_preview column.
- The other 482 previews remain identical to the exact baseline registry.
- Draft 2020-12 schema meta-validation and registry instance validation using jsonschema==4.23.0.
- Negative tests for duplicate/missing markers, invalid source lines, invalid schema fields, and malformed IDs.

## Marker grammar limitation

The validator implements the observed source convention: inline HTML marker tokens are removed without trimming adjacent whitespace; bracket suffix markers remove one preceding ASCII-space delimiter; paragraph markers may be standalone on source_line or inline in its content; CODE_BLOCK markers occupy the preceding line while source_line identifies the opening fence. This is a reproducible implementation of the pinned candidate's observed encoding, not an Owner-approved normative grammar. In particular, F-005 and NCGS-AUD-2026-003 remain OPEN for normative CODE_BLOCK/CODE_TREE_NODE marker grammar and locator convention until the Owner resolves the ambiguity and the Independent Auditor retests.

## Execution

    python -m pip install -r contracts/NCGS/tests/requirements-test.txt
    python -m unittest discover -s contracts/NCGS/tests -p "test_*.py" -v
    python contracts/NCGS/tests/validators/preview_validator.py --contract contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md --registry contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json --report ncgs-preview-validation.json


## Applicability cross-field validation (F-001)

The registry schema and an independent semantic validator enforce the pinned status_applicability_model:

- Seven always-applicable dimensions must remain APPLICABLE.
- implementation_status, integration_status and delivery_status are role-assessment dimensions and may be APPLICABLE, NOT_APPLICABLE or UNASSESSED.
- NOT_APPLICABLE requires the corresponding status value and a non-empty field-specific rationale.
- A NOT_APPLICABLE status without NOT_APPLICABLE applicability is rejected.
- UNASSESSED role applicability requires NOT_ASSESSED status.
- Orphan/unknown rationale keys are rejected.
- The current 757-entry registry remains unchanged: all three role dimensions remain UNASSESSED pending object-role review. No N/A conclusions are inferred from Markdown kind alone.

The role-assessment criteria needed to adjudicate all 757 objects are not fully defined by the current candidate. The schema gap is implemented, but F-001 remains OPEN until object-role review is evidence-based and the Independent Auditor retests the exact SHA.


## Contract-index validation (F-009)

The contract-index entry schema now executable-enforces primary_subject_family membership in applicable_subject_families. The top-level Draft 2020-12 schema defines the index as a non-empty array of entries. The entry schema requires contract_id, title, the classification fields and canonical_source (repository, branch and path; exact commit/blob SHAs are optional provenance).

Canonical order of subject families and refinement levels is enforced by the deterministic semantic validator, because the generic entry schema cannot compare the relative order of arbitrary array members. cross_cutting remains derived and is enforced by the existing schema conditional plus the semantic validator.

The committed contract-index.json is intentionally a PARTIAL validation instance containing SEC-001, whose family and L1-L4 classification is explicitly stated in NCGS Rev0.4.0. It is not represented as a complete repository-wide index. Five other canonical Documents contracts remain in the coverage register awaiting Owner-approved classification and a decision on whether draft candidate revisions belong in the index.

## Traceability graph validation (F-015)

The §11.1 semantic validator checks declared node identities, exact source/target endpoint resolution, duplicate node/edge identities, duplicate source-target edges, declared evidence-reference resolution, a mandatory SOURCE/OWNER_DECISION → REQUIREMENT → CONTRACT → (IMPLEMENTATION → TEST/PROOF or PROOF) → EVIDENCE verification path for every explicitly in-scope requirement, and any additional per-requirement downstream paths. The edge schema supports both code-bearing paths (CONTRACT → IMPLEMENTATION → TEST/PROOF → EVIDENCE) and the §11.1 non-executable verification case (CONTRACT → PROOF → EVIDENCE), where review, inspection or formal analysis is the verification method.

Optional `required_paths` are explicit per-requirement applicability declarations. The validator does not infer that IMPLEMENTATION, TEST/PROOF, INTEGRATION, DELIVERY or OWNER_ACCEPTANCE is applicable to every requirement. A declared path is checked exactly against the graph. The validator does not establish source authenticity, evidence truth, Owner authority or acceptance.

Twenty-five synthetic positive/negative boundary tests are provided. The validator rejects unknown graph/node properties and node types, duplicate evidence IDs, malformed edge endpoint types, unknown edge-level properties, non-string required-path elements, absent/empty external expected-ID inventories, and any mismatch between the graph's in-scope IDs and the separately supplied expected-ID set. The CLI requires an explicit JSON array of expected requirement IDs from an authoritative, independently pinned inventory. No authoritative production traceability graph or approved normative-requirement scope inventory for all 757 registry objects is currently included; therefore this validator is infrastructure, not proof of 757/757 traceability completeness. F-015 remains OPEN until the Owner/authoritative source establishes the in-scope requirement set, a complete graph is assembled and checked, tests execute on an exact SHA, and the Independent Auditor retests.

## Object graph and split/merge lineage validation (F-036)

The object-graph validator checks exactly one document root, one parent pointer for every non-root object, parent resolution, acyclicity and root reachability for the exact 757-entry registry. The lineage validator checks the SPLIT and MERGE event schema, resolves source/target object IDs, verifies split-child parent links, and requires one unique alias/supersession preservation link for every merge predecessor. Schema-invalid events are rejected before semantic extraction; malformed registries return structured errors instead of raising.

Thirteen synthetic positive/negative test methods cover the current 757 parent graph, root/orphan/cycle boundaries, SPLIT parent preservation, valid MERGE, duplicate and missing predecessor links, malformed split/merge inputs and malformed registry shape. The MERGE fixture is synthetic and is not asserted to be a historical event. No production lineage events are invented.

The CI workflow now runs the object-graph validator against the exact 757-entry registry and retains its JSON report. Actual execution remains subject to runner availability.
