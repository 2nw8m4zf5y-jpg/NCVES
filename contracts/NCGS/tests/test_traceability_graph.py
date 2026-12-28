from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE / "validators"))
from traceability_graph_validator import validate_traceability_graph


class TraceabilityGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = ROOT / "contracts/NCGS/schemas/traceability-edge.schema.json"
        cls.valid = json.loads(
            (HERE / "fixtures/traceability-graph/valid-full-chain.json").read_text(encoding="utf-8")
        )
        cls.non_executable = json.loads(
            (HERE / "fixtures/traceability-graph/valid-non-executable-proof-path.json").read_text(encoding="utf-8")
        )

    def codes(self, graph, expected_requirement_ids=None):
        if expected_requirement_ids is None:
            expected_requirement_ids = ["REQ-001"]
        return {error["code"] for error in validate_traceability_graph(graph, self.schema, expected_requirement_ids)}

    def test_declared_full_chain_resolves(self):
        self.assertEqual(validate_traceability_graph(self.valid, self.schema, ["REQ-001"]), [])

    def test_unresolved_source_endpoint_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"][0]["source"]["node_id"] = "SRC-MISSING"
        self.assertIn("EDGE_SOURCE_UNRESOLVED", self.codes(graph))

    def test_unresolved_evidence_reference_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"][4]["evidence_refs"] = ["EVID-MISSING"]
        self.assertIn("EVIDENCE_REFERENCE_UNRESOLVED", self.codes(graph))

    def test_duplicate_edge_id_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"][1]["edge_id"] = graph["edges"][0]["edge_id"]
        self.assertIn("DUPLICATE_EDGE_ID", self.codes(graph))

    def test_duplicate_source_target_edge_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"].append(copy.deepcopy(graph["edges"][0]))
        self.assertIn("DUPLICATE_EDGE", self.codes(graph))

    def test_missing_source_link_for_in_scope_requirement_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"] = graph["edges"][1:]
        self.assertIn("REQUIREMENT_SOURCE_LINK_MISSING", self.codes(graph))

    def test_missing_contract_link_for_in_scope_requirement_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"] = [edge for edge in graph["edges"] if edge["edge_id"] != "E-002"]
        self.assertIn("REQUIREMENT_CONTRACT_LINK_MISSING", self.codes(graph))

    def test_missing_declared_applicable_stage_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"] = graph["edges"][:-1]
        self.assertIn("REQUIRED_TRACEABILITY_PATH_MISSING", self.codes(graph))

    def test_ambiguous_endpoint_without_revision_binding_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["nodes"].append({
            "node_type": "SOURCE",
            "node_id": "SRC-001",
            "revision": "Rev2",
            "source_identity": "another-repository@commit:path#locator",
        })
        graph["edges"][0]["source"].pop("revision")
        graph["edges"][0]["source"].pop("source_identity")
        self.assertIn("AMBIGUOUS_EDGE_SOURCE", self.codes(graph))

    def test_declared_path_must_include_contract_stage(self):
        graph = copy.deepcopy(self.valid)
        graph["required_paths"]["REQ-001"] = [
            "SOURCE_OR_OWNER_DECISION", "REQUIREMENT", "IMPLEMENTATION"
        ]
        self.assertIn("REQUIRED_PATH_POLICY_INVALID", self.codes(graph))

    def test_unresolved_in_scope_requirement_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["in_scope_requirements"] = ["REQ-MISSING"]
        self.assertIn("REQUIREMENT_NODE_CARDINALITY", self.codes(graph, ["REQ-MISSING"]))

    def test_missing_verification_path_is_rejected_even_without_optional_required_paths(self):
        graph = copy.deepcopy(self.valid)
        graph["nodes"] = [
            node for node in graph["nodes"]
            if node["node_type"] in {"SOURCE", "REQUIREMENT", "CONTRACT"}
        ]
        graph["edges"] = graph["edges"][:2]
        graph["evidence_ids"] = []
        graph["required_paths"] = {}
        self.assertIn("REQUIRED_VERIFICATION_PATH_MISSING", self.codes(graph))

    def test_unregistered_evidence_node_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["evidence_ids"] = []
        self.assertIn("EVIDENCE_NODE_UNRESOLVED", self.codes(graph))


    def test_missing_external_expected_set_is_rejected(self):
        errors = validate_traceability_graph(self.valid, self.schema, None)
        self.assertIn("EXPECTED_REQUIREMENT_SET_MISSING", {error["code"] for error in errors})

    def test_empty_external_expected_set_is_rejected(self):
        self.assertIn("EXPECTED_REQUIREMENT_SET_EMPTY", self.codes(self.valid, []))

    def test_external_expected_set_mismatch_is_rejected(self):
        self.assertIn("IN_SCOPE_REQUIREMENT_SET_MISMATCH", self.codes(self.valid, ["REQ-001", "REQ-002"]))

    def test_unknown_graph_property_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["unexpected"] = True
        self.assertIn("GRAPH_PROPERTY_UNKNOWN", self.codes(graph))

    def test_unknown_node_type_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["nodes"][0]["node_type"] = "UNRECOGNIZED"
        self.assertIn("NODE_TYPE_INVALID", self.codes(graph))

    def test_unknown_node_property_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["nodes"][0]["unmodeled"] = "value"
        self.assertIn("NODE_PROPERTY_UNKNOWN", self.codes(graph))

    def test_duplicate_evidence_id_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["evidence_ids"].append("EVID-001")
        self.assertIn("DUPLICATE_EVIDENCE_ID", self.codes(graph))

    def test_non_string_required_path_item_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["required_paths"]["REQ-001"] = [
            "SOURCE_OR_OWNER_DECISION", "REQUIREMENT", {"unexpected": "object"}
        ]
        self.assertIn("REQUIRED_PATH_POLICY_INVALID", self.codes(graph))

    def test_malformed_edge_endpoint_type_is_rejected_without_exception(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"][0]["source"]["node_id"] = []
        self.assertIn("EDGE_SCHEMA_ERROR", self.codes(graph))


    def test_unknown_edge_property_is_rejected(self):
        graph = copy.deepcopy(self.valid)
        graph["edges"][0]["unmodeled"] = "value"
        self.assertIn("EDGE_SCHEMA_ERROR", self.codes(graph))


    def test_non_executable_requirement_can_use_contract_to_proof_path(self):
        self.assertEqual(
            validate_traceability_graph(self.non_executable, self.schema, ["REQ-001"]), []
        )

    def test_non_executable_path_requires_proof_to_evidence_link(self):
        graph = copy.deepcopy(self.non_executable)
        graph["edges"] = [edge for edge in graph["edges"] if edge["edge_id"] != "E-004"]
        self.assertIn("REQUIRED_TRACEABILITY_PATH_MISSING", self.codes(graph))


if __name__ == "__main__":
    unittest.main()
