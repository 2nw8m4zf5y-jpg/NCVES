import unittest

from validate_registry_previews import reconstruct_excerpt, validate_continuation_edges, validate_allocation_batches, _is_od012_content_correction


class RegistryPreviewReconstructionTests(unittest.TestCase):
    def test_inline_list_marker_preserves_preceding_source_space(self):
        object_id = "NCGS-000010"
        lines = [f"1. requirement; <!-- NCGS-ID: {object_id} -->"]
        entry = {"id": object_id, "kind": "LIST_ITEM", "source_line": 1}
        self.assertEqual(reconstruct_excerpt(entry, lines), "1. requirement; ")

    def test_table_row_marker_preserves_whitespace_on_both_sides(self):
        object_id = "NCGS-000078"
        lines = [f"| Term | Definition  <!-- NCGS-ID: {object_id} --> |"]
        entry = {"id": object_id, "kind": "TABLE_ROW", "source_line": 1}
        self.assertEqual(reconstruct_excerpt(entry, lines), "| Term | Definition   |")

    def test_standalone_paragraph_marker_is_omitted_and_blank_separator_excluded(self):
        object_id = "NCGS-000002"
        lines = [
            f"<!-- NCGS-ID: {object_id} -->",
            "Paragraph first line.",
            "Paragraph second line.",
            "",
            "Next paragraph.",
        ]
        entry = {"id": object_id, "kind": "PARAGRAPH", "source_line": 1}
        self.assertEqual(
            reconstruct_excerpt(entry, lines),
            "Paragraph first line.\nParagraph second line.",
        )

    def test_inline_paragraph_marker_preserves_preceding_source_space(self):
        object_id = "NCGS-000110"
        lines = [
            f"Paragraph text. <!-- NCGS-ID: {object_id} -->",
            "",
            "Next paragraph.",
        ]
        entry = {"id": object_id, "kind": "PARAGRAPH", "source_line": 1}
        self.assertEqual(reconstruct_excerpt(entry, lines), "Paragraph text. ")

    def test_code_block_marker_precedes_opening_fence(self):
        object_id = "NCGS-000351"
        fence = chr(96) * 3 + "text"
        lines = [f"<!-- NCGS-ID: {object_id} -->", fence, "content", chr(96) * 3]
        entry = {"id": object_id, "kind": "CODE_BLOCK", "source_line": 2}
        self.assertEqual(reconstruct_excerpt(entry, lines), fence)

    def test_suffix_marker_preceding_space_is_preserved_in_candidate_interpretation(self):
        object_id = "NCGS-000742"
        lines = [f"|   +-- node [{object_id}]"]
        entry = {"id": object_id, "kind": "CODE_TREE_NODE", "source_line": 1}
        self.assertEqual(reconstruct_excerpt(entry, lines), "|   +-- node ")

    def test_continuation_edges_bind_to_first_logical_node(self):
        entries = [
            {"id": "NCGS-000747", "kind": "CODE_TREE_NODE", "parent_id": "NCGS-000746", "source_line": 1067},
            {"id": "NCGS-000748", "kind": "CODE_TREE_NODE", "parent_id": "NCGS-000747", "source_line": 1068},
            {"id": "NCGS-000749", "kind": "CODE_TREE_NODE", "parent_id": "NCGS-000748", "continuation_of": "NCGS-000748", "source_line": 1069},
            {"id": "NCGS-000750", "kind": "CODE_TREE_NODE", "parent_id": "NCGS-000748", "continuation_of": "NCGS-000748", "source_line": 1070},
        ]
        self.assertEqual(validate_continuation_edges(entries), [])

    def test_continuation_parent_must_equal_logical_node(self):
        entries = [
            {"id": "NCGS-000748", "kind": "CODE_TREE_NODE", "parent_id": "NCGS-000747", "source_line": 1068},
            {"id": "NCGS-000749", "kind": "CODE_TREE_NODE", "parent_id": "NCGS-000565", "continuation_of": "NCGS-000748", "source_line": 1069},
        ]
        self.assertTrue(any("parent_id" in error for error in validate_continuation_edges(entries)))

    def test_historical_allocation_batches_require_source_order(self):
        entries = [
            {"id": "NCGS-000001", "source_line": 10, "allocation_batch_id": "B1", "allocation_status": "SOURCE_ORDER_VERIFIED_HISTORICAL"},
            {"id": "NCGS-000002", "source_line": 20, "allocation_batch_id": "B1", "allocation_status": "SOURCE_ORDER_VERIFIED_HISTORICAL"},
            {"id": "NCGS-000003", "source_line": 15, "allocation_batch_id": "B1", "allocation_status": "SOURCE_ORDER_VERIFIED_HISTORICAL"},
        ]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [{"batch_id": "B1", "allocated_range": "NCGS-000001..NCGS-000003"}], "unproven_ranges": [], "authorized_batches": []}
        self.assertTrue(any("physical source order" in error for error in validate_allocation_batches(entries, policy)))

    def test_unproven_historical_allocation_does_not_claim_epoch(self):
        entries = [{"id": "NCGS-000751", "source_line": 119, "allocation_batch_id": None, "allocation_status": "UNPROVEN"}]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [], "unproven_ranges": [{"allocated_range": "NCGS-000751..NCGS-000751"}], "authorized_batches": []}
        self.assertEqual(validate_allocation_batches(entries, policy), [])

    def test_unproven_allocation_cannot_claim_batch(self):
        entries = [{"id": "NCGS-000751", "source_line": 119, "allocation_batch_id": "INVENTED", "allocation_status": "UNPROVEN"}]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [], "unproven_ranges": [{"allocated_range": "NCGS-000751..NCGS-000751"}], "authorized_batches": []}
        self.assertTrue(any("UNPROVEN allocation must not claim an allocation_batch_id" in error for error in validate_allocation_batches(entries, policy)))

    def test_unproven_allocation_must_be_in_declared_range(self):
        entries = [{"id": "NCGS-000001", "source_line": 1, "allocation_batch_id": None, "allocation_status": "UNPROVEN"}]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [], "unproven_ranges": [{"allocated_range": "NCGS-000751..NCGS-000757"}], "authorized_batches": []}
        self.assertTrue(any("outside an Owner-recorded unproven range" in error for error in validate_allocation_batches(entries, policy)))

    def test_allocation_batch_id_must_be_declared(self):
        entries = [{"id": "NCGS-000001", "source_line": 1, "allocation_batch_id": "UNKNOWN", "allocation_status": "SOURCE_ORDER_VERIFIED_HISTORICAL"}]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [{"batch_id": "B1", "allocated_range": "NCGS-000001..NCGS-000001"}], "unproven_ranges": [], "authorized_batches": []}
        self.assertTrue(any("is not declared in allocation_policy" in error for error in validate_allocation_batches(entries, policy)))

    def test_declared_allocation_range_must_match_entries(self):
        entries = [{"id": "NCGS-000001", "source_line": 1, "allocation_batch_id": "B1", "allocation_status": "SOURCE_ORDER_VERIFIED_HISTORICAL"}]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [{"batch_id": "B1", "allocated_range": "NCGS-000001..NCGS-000002"}], "unproven_ranges": [], "authorized_batches": []}
        self.assertTrue(any("entries do not exactly match declared allocation range" in error for error in validate_allocation_batches(entries, policy)))

    def test_authorized_batch_source_order_must_match_registry(self):
        entries = [{"id": "NCGS-000758", "source_line": 1057, "allocation_batch_id": "B2", "allocation_status": "OWNER_AUTHORIZED"}]
        policy = {"owner_decision_ref": "ENG-NCGS-OD-002", "historical_batches": [], "unproven_ranges": [], "authorized_batches": [{"batch_id": "B2", "allocated_range": "NCGS-000758..NCGS-000758", "owner_decision_ref": "ENG-NCGS-OD-002", "source_order": ["NCGS-000759"]}]}
        self.assertTrue(any("source_order must list every allocated ID exactly once" in error for error in validate_allocation_batches(entries, policy)))


    def test_od012_inline_content_correction_requires_explicit_delegation(self):
        row = {
            "id": "NCGS-000214",
            "engineering_differs": "YES",
            "authority_status": "OWNER_DELEGATED_CONTENT_CORRECTION_PENDING_AUDITOR_RETEST",
            "engineering_disposition": "ENG-NCGS-OD-012; preserve exact preceding U+0020",
        }
        self.assertTrue(_is_od012_content_correction(row))
        row["authority_status"] = "ENGINEERING_CORRECTED_PENDING_AUDITOR_RETEST"
        self.assertFalse(_is_od012_content_correction(row))
        row["authority_status"] = "OWNER_DELEGATED_CONTENT_CORRECTION_PENDING_AUDITOR_RETEST"
        row["engineering_disposition"] = "no decision reference"
        self.assertFalse(_is_od012_content_correction(row))


if __name__ == "__main__":
    unittest.main()
