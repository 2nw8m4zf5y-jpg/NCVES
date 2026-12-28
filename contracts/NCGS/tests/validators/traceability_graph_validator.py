"""Fail-closed semantic validator for NCGS §11.1 traceability graphs.

The validator checks only declared graph facts and explicit per-requirement
required_paths. It does not infer applicability of implementation, testing,
integration, delivery, or acceptance stages.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

NODE_TYPES = {
    "SOURCE", "OWNER_DECISION", "REQUIREMENT", "CONTRACT",
    "IMPLEMENTATION", "TEST", "PROOF", "EVIDENCE",
    "INTEGRATION", "DELIVERY", "OWNER_ACCEPTANCE",
}
GRAPH_KEYS = {"nodes", "edges", "evidence_ids", "in_scope_requirements", "required_paths"}
REQUIRED_VERIFICATION_PATHS = (
    ("SOURCE_OR_OWNER_DECISION", "REQUIREMENT", "CONTRACT", "IMPLEMENTATION", "TEST", "EVIDENCE"),
    ("SOURCE_OR_OWNER_DECISION", "REQUIREMENT", "CONTRACT", "IMPLEMENTATION", "PROOF", "EVIDENCE"),
    ("SOURCE_OR_OWNER_DECISION", "REQUIREMENT", "CONTRACT", "PROOF", "EVIDENCE"),
)
NODE_KEYS = {"node_type", "node_id", "revision", "source_identity"}


def _node_key(node: dict[str, Any]) -> tuple[str, str, str | None, str | None]:
    return (
        node.get("node_type"),
        node.get("node_id"),
        node.get("revision"),
        node.get("source_identity"),
    )


def _endpoint_key(endpoint: dict[str, Any]) -> tuple[str, str, str | None, str | None]:
    return (
        endpoint.get("node_type"),
        endpoint.get("node_id"),
        endpoint.get("revision"),
        endpoint.get("source_identity"),
    )


def _path_exists(
    sequence: list[str],
    requirement_id: str,
    edges: list[dict[str, Any]],
) -> bool:
    """Return whether a path exists for the declared node-type sequence."""
    if len(sequence) < 3 or sequence[1] != "REQUIREMENT":
        return False

    candidates = [
        edge for edge in edges
        if edge.get("target", {}).get("node_type") == "REQUIREMENT"
        and edge.get("target", {}).get("node_id") == requirement_id
        and edge.get("source", {}).get("node_type") in {"SOURCE", "OWNER_DECISION"}
    ]
    frontier = [edge["target"] for edge in candidates]
    if not frontier:
        return False

    for expected_type in sequence[2:]:
        next_frontier = []
        for current in frontier:
            for edge in edges:
                if (
                    edge.get("source") == current
                    and edge.get("target", {}).get("node_type") == expected_type
                ):
                    next_frontier.append(edge["target"])
        frontier = next_frontier
        if not frontier:
            return False
    return bool(frontier)


def validate_traceability_graph(
    graph: Any,
    edge_schema_path: Path,
    expected_requirement_ids: Any = None,
) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []
    if not isinstance(graph, dict):
        return [{"code": "GRAPH_SHAPE_INVALID", "path": "$", "message": "graph must be an object"}]

    for key in sorted(set(graph) - GRAPH_KEYS):
        errors.append({"code": "GRAPH_PROPERTY_UNKNOWN", "path": f"$.{key}", "message": f"unknown graph property: {key}"})

    nodes = graph.get("nodes")
    edges = graph.get("edges")
    evidence = graph.get("evidence_ids")
    in_scope = graph.get("in_scope_requirements")
    required_paths = graph.get("required_paths", {})

    if not isinstance(nodes, list):
        errors.append({"code": "NODES_NOT_ARRAY", "path": "$.nodes", "message": "nodes must be an array"})
        nodes = []
    if not isinstance(edges, list):
        errors.append({"code": "EDGES_NOT_ARRAY", "path": "$.edges", "message": "edges must be an array"})
        edges = []
    if not isinstance(evidence, list) or any(not isinstance(item, str) or not item for item in evidence):
        errors.append({"code": "EVIDENCE_IDS_INVALID", "path": "$.evidence_ids", "message": "evidence_ids must be an array of non-empty strings"})
        evidence = []
    elif len(evidence) != len(set(evidence)):
        errors.append({"code": "DUPLICATE_EVIDENCE_ID", "path": "$.evidence_ids", "message": "evidence IDs must be unique"})
    if not isinstance(in_scope, list) or any(not isinstance(item, str) or not item for item in in_scope):
        errors.append({"code": "IN_SCOPE_REQUIREMENTS_INVALID", "path": "$.in_scope_requirements", "message": "in_scope_requirements must be an array of non-empty IDs"})
        in_scope = []
    if not isinstance(required_paths, dict):
        errors.append({"code": "REQUIRED_PATHS_INVALID", "path": "$.required_paths", "message": "required_paths must be an object keyed by requirement ID"})
        required_paths = {}

    node_index: dict[tuple[str, str, str | None, str | None], dict[str, Any]] = {}
    node_candidates: dict[tuple[str, str], list[tuple[str, str, str | None, str | None]]] = {}
    for index, node in enumerate(nodes):
        path = f"$.nodes[{index}]"
        if not isinstance(node, dict):
            errors.append({"code": "NODE_NOT_OBJECT", "path": path, "message": "node must be an object"})
            continue
        node_type = node.get("node_type")
        node_id = node.get("node_id")
        invalid = False
        unknown_node_keys = set(node) - NODE_KEYS
        if unknown_node_keys:
            errors.append({"code": "NODE_PROPERTY_UNKNOWN", "path": path, "message": f"unknown node properties: {sorted(unknown_node_keys)}"})
            invalid = True
        if not isinstance(node_type, str) or node_type not in NODE_TYPES:
            errors.append({"code": "NODE_TYPE_INVALID", "path": f"{path}.node_type", "message": f"node_type must be one of {sorted(NODE_TYPES)}"})
            invalid = True
        if not isinstance(node_id, str) or not node_id:
            errors.append({"code": "NODE_IDENTITY_INVALID", "path": f"{path}.node_id", "message": "node_id is required as a non-empty string"})
            invalid = True
        for optional_field in ("revision", "source_identity"):
            if optional_field in node and (not isinstance(node[optional_field], str) or not node[optional_field]):
                errors.append({"code": "NODE_FIELD_INVALID", "path": f"{path}.{optional_field}", "message": f"{optional_field} must be a non-empty string when present"})
                invalid = True
        if invalid:
            continue
        if node_type == "EVIDENCE" and node_id not in evidence:
            errors.append({"code": "EVIDENCE_NODE_UNRESOLVED", "path": f"{path}.node_id", "message": f"evidence node is not declared in evidence_ids: {node_id}"})
        key = _node_key(node)
        if key in node_index:
            errors.append({"code": "DUPLICATE_NODE_IDENTITY", "path": path, "message": f"duplicate node identity {key}"})
        else:
            node_index[key] = node
        short_key = (node_type, node_id)
        node_candidates.setdefault(short_key, []).append(key)

    try:
        schema = json.loads(edge_schema_path.read_bytes().decode("utf-8", "strict"))
        Draft202012Validator.check_schema(schema)
        edge_validator = Draft202012Validator(schema)
    except Exception as exc:
        return errors + [{"code": "EDGE_SCHEMA_UNAVAILABLE", "path": str(edge_schema_path), "message": str(exc)}]

    edge_ids: set[str] = set()
    edge_signatures: set[tuple[Any, ...]] = set()
    valid_edges: list[dict[str, Any]] = []
    for index, edge in enumerate(edges):
        path = f"$.edges[{index}]"
        if not isinstance(edge, dict):
            errors.append({"code": "EDGE_NOT_OBJECT", "path": path, "message": "edge must be an object"})
            continue
        schema_errors = list(edge_validator.iter_errors(edge))
        for schema_error in schema_errors:
            errors.append({"code": "EDGE_SCHEMA_ERROR", "path": path, "message": schema_error.message})
        if schema_errors:
            continue
        edge_id = edge.get("edge_id")
        if isinstance(edge_id, str) and edge_id:
            if edge_id in edge_ids:
                errors.append({"code": "DUPLICATE_EDGE_ID", "path": f"{path}.edge_id", "message": f"duplicate edge ID {edge_id}"})
            edge_ids.add(edge_id)
        source = edge.get("source")
        target = edge.get("target")
        if not isinstance(source, dict) or not isinstance(target, dict):
            continue
        signature = (_endpoint_key(source), _endpoint_key(target))
        if signature in edge_signatures:
            errors.append({"code": "DUPLICATE_EDGE", "path": path, "message": "duplicate source/target edge"})
        edge_signatures.add(signature)
        source_key = _endpoint_key(source)
        target_key = _endpoint_key(target)
        if source_key not in node_index:
            candidates = node_candidates.get((source_key[0], source_key[1]), [])
            code = "AMBIGUOUS_EDGE_SOURCE" if candidates and source_key[2:] == (None, None) else "EDGE_SOURCE_UNRESOLVED"
            errors.append({"code": code, "path": f"{path}.source", "message": f"source endpoint is not uniquely declared: {source_key}"})
        if target_key not in node_index:
            candidates = node_candidates.get((target_key[0], target_key[1]), [])
            code = "AMBIGUOUS_EDGE_TARGET" if candidates and target_key[2:] == (None, None) else "EDGE_TARGET_UNRESOLVED"
            errors.append({"code": code, "path": f"{path}.target", "message": f"target endpoint is not uniquely declared: {target_key}"})
        refs = edge.get("evidence_refs", [])
        if isinstance(refs, list):
            for ref in refs:
                if ref not in evidence:
                    errors.append({"code": "EVIDENCE_REFERENCE_UNRESOLVED", "path": f"{path}.evidence_refs", "message": f"evidence reference is not declared: {ref}"})
        valid_edges.append(edge)

    if len(in_scope) != len(set(in_scope)):
        errors.append({"code": "DUPLICATE_IN_SCOPE_REQUIREMENT", "path": "$.in_scope_requirements", "message": "in-scope requirement IDs must be unique"})

    if expected_requirement_ids is None:
        errors.append({"code": "EXPECTED_REQUIREMENT_SET_MISSING", "path": "$.expected_requirement_ids", "message": "an externally supplied authoritative requirement-ID list is required"})
    elif not isinstance(expected_requirement_ids, list) or any(not isinstance(item, str) or not item for item in expected_requirement_ids):
        errors.append({"code": "EXPECTED_REQUIREMENT_SET_INVALID", "path": "$.expected_requirement_ids", "message": "expected requirement IDs must be an array of non-empty strings"})
    elif not expected_requirement_ids:
        errors.append({"code": "EXPECTED_REQUIREMENT_SET_EMPTY", "path": "$.expected_requirement_ids", "message": "expected requirement-ID list must not be empty"})
    else:
        if len(expected_requirement_ids) != len(set(expected_requirement_ids)):
            errors.append({"code": "DUPLICATE_EXPECTED_REQUIREMENT_ID", "path": "$.expected_requirement_ids", "message": "expected requirement IDs must be unique"})
        missing_from_graph = sorted(set(expected_requirement_ids) - set(in_scope))
        unexpected_in_graph = sorted(set(in_scope) - set(expected_requirement_ids))
        if missing_from_graph or unexpected_in_graph:
            errors.append({
                "code": "IN_SCOPE_REQUIREMENT_SET_MISMATCH",
                "path": "$.in_scope_requirements",
                "message": f"scope differs from external expected set; missing={missing_from_graph}; unexpected={unexpected_in_graph}",
            })

    unknown_required_path_ids = set(required_paths) - set(in_scope)
    for requirement_id in sorted(unknown_required_path_ids):
        errors.append({"code": "REQUIRED_PATH_FOR_OUT_OF_SCOPE_ID", "path": f"$.required_paths.{requirement_id}", "message": "required path is declared for a requirement not listed as in-scope"})

    for requirement_id in in_scope:
        req_nodes = [
            node for node in nodes
            if isinstance(node, dict)
            and node.get("node_type") == "REQUIREMENT"
            and node.get("node_id") == requirement_id
        ]
        if len(req_nodes) != 1:
            errors.append({"code": "REQUIREMENT_NODE_CARDINALITY", "path": "$.nodes", "message": f"{requirement_id} must resolve to exactly one REQUIREMENT node; found {len(req_nodes)}"})
            continue
        incoming_source = [
            edge for edge in valid_edges
            if edge.get("target", {}).get("node_type") == "REQUIREMENT"
            and edge.get("target", {}).get("node_id") == requirement_id
            and edge.get("source", {}).get("node_type") in {"SOURCE", "OWNER_DECISION"}
        ]
        outgoing_contract = [
            edge for edge in valid_edges
            if edge.get("source", {}).get("node_type") == "REQUIREMENT"
            and edge.get("source", {}).get("node_id") == requirement_id
            and edge.get("target", {}).get("node_type") == "CONTRACT"
        ]
        if not incoming_source:
            errors.append({"code": "REQUIREMENT_SOURCE_LINK_MISSING", "path": "$.edges", "message": f"{requirement_id} has no SOURCE/OWNER_DECISION predecessor"})
        if not outgoing_contract:
            errors.append({"code": "REQUIREMENT_CONTRACT_LINK_MISSING", "path": "$.edges", "message": f"{requirement_id} has no CONTRACT successor"})
        has_verification_path = any(
            _path_exists(list(sequence), requirement_id, valid_edges)
            for sequence in REQUIRED_VERIFICATION_PATHS
        )
        if not has_verification_path:
            errors.append({
                "code": "REQUIRED_VERIFICATION_PATH_MISSING",
                "path": f"$.required_paths.{requirement_id}",
                "message": "every in-scope normative requirement needs a SOURCE/OWNER_DECISION → REQUIREMENT → CONTRACT → (IMPLEMENTATION → TEST/PROOF or PROOF) → EVIDENCE path",
            })
        declared_path = required_paths.get(requirement_id)
        if declared_path is not None:
            allowed_after_requirement = {
                "CONTRACT", "IMPLEMENTATION", "TEST", "PROOF",
                "EVIDENCE", "INTEGRATION", "DELIVERY", "OWNER_ACCEPTANCE"
            }
            valid_sequence = (
                isinstance(declared_path, list)
                and len(declared_path) >= 3
                and declared_path[0] == "SOURCE_OR_OWNER_DECISION"
                and declared_path[1] == "REQUIREMENT"
                and declared_path[2] == "CONTRACT"
                and all(isinstance(item, str) for item in declared_path)
                and all(item in allowed_after_requirement for item in declared_path[2:])
                and len(declared_path) == len(set(declared_path))
            )
            if not valid_sequence:
                errors.append({"code": "REQUIRED_PATH_POLICY_INVALID", "path": f"$.required_paths.{requirement_id}", "message": "required path must start SOURCE_OR_OWNER_DECISION, REQUIREMENT and contain only §11.1 node types"})
            else:
                expanded = ["SOURCE", "REQUIREMENT"] + declared_path[2:]
                if not _path_exists(expanded, requirement_id, valid_edges):
                    expanded = ["OWNER_DECISION", "REQUIREMENT"] + declared_path[2:]
                    if not _path_exists(expanded, requirement_id, valid_edges):
                        errors.append({"code": "REQUIRED_TRACEABILITY_PATH_MISSING", "path": f"$.required_paths.{requirement_id}", "message": f"declared applicable path not present: {declared_path}"})

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--graph", required=True, type=Path)
    parser.add_argument("--edge-schema", required=True, type=Path)
    parser.add_argument("--expected-requirements", required=True, type=Path, help="JSON array from an authoritative, separately pinned requirement inventory")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    graph = json.loads(args.graph.read_bytes().decode("utf-8", "strict"))
    expected_requirement_ids = json.loads(args.expected_requirements.read_bytes().decode("utf-8", "strict"))
    errors = validate_traceability_graph(graph, args.edge_schema, expected_requirement_ids)
    report = {
        "validator": "NCGS §11.1 traceability graph validator v1",
        "node_count": len(graph.get("nodes", [])) if isinstance(graph, dict) and isinstance(graph.get("nodes"), list) else None,
        "edge_count": len(graph.get("edges", [])) if isinstance(graph, dict) and isinstance(graph.get("edges"), list) else None,
        "in_scope_requirement_count": len(graph.get("in_scope_requirements", [])) if isinstance(graph, dict) and isinstance(graph.get("in_scope_requirements"), list) else None,
        "error_count": len(errors),
        "errors": errors,
        "valid": not errors,
    }
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.write_text(output, encoding="utf-8", newline="\n")
    print(output, end="")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
