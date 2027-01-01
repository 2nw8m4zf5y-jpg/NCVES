import unittest

from validate_registry_previews import reconstruct_excerpt, validate_continuation_edges, validate_allocation_batches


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
        self.assertTrue(any("physical source order" in error for error in validate_allocation_batches(entries)))

    def test_unproven_historical_allocation_does_not_claim_epoch(self):
        entries = [{"id": "NCGS-000751", "source_line": 119, "allocation_batch_id": None, "allocation_status": "UNPROVEN"}]
        self.assertEqual(validate_allocation_batches(entries), [])

    def test_unproven_allocation_cannot_claim_batch(self):
        entries = [{"id": "NCGS-000751", "source_line": 119, "allocation_batch_id": "INVENTED", "allocation_status": "UNPROVEN"}]
        self.assertTrue(any("UNPROVEN allocation must not claim an allocation_batch_id" in error for error in validate_allocation_batches(entries)))


if __name__ == "__main__":
    unittest.main()
