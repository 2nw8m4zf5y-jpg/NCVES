#!/usr/bin/env python3
"""Reconcile NCGS previews while preserving unresolved suffix-marker authority."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def _marker_tokens(object_id: str) -> tuple[str, str]:
    return f"<!-- NCGS-ID: {object_id} -->", f"[{object_id}]"


def _remove_marker(line: str, object_id: str) -> str:
    html, suffix = _marker_tokens(object_id)
    matches = [token for token in (html, suffix) if token in line]
    if len(matches) != 1:
        raise ValueError(f"{object_id}: expected exactly one marker token on locator line")
    token = matches[0]
    index = line.index(token)
    if line.find(token, index + len(token)) != -1:
        raise ValueError(f"{object_id}: duplicate marker token on locator line")
    return line[:index] + line[index + len(token):]


def _marker_occurrences(source: str, object_id: str) -> int:
    html, suffix = _marker_tokens(object_id)
    return source.count(html) + source.count(suffix)


def _truncate_preview(value: str, maximum: int) -> str:
    points = list(value)
    if len(points) > maximum:
        return "".join(points[: maximum - 1]) + "\u2026"
    return value


def reconstruct_excerpt(entry: dict[str, Any], lines: list[str], maximum: int = 400) -> str:
    object_id = entry["id"]
    kind = entry["kind"]
    index = entry["source_line"] - 1
    if index < 0 or index >= len(lines):
        raise ValueError(f"{object_id}: source_line is outside the source")

    line = lines[index]
    html, suffix = _marker_tokens(object_id)
    fence = chr(96) * 3

    if kind == "CODE_BLOCK":
        marker_index = index - 1
        if marker_index < 0 or lines[marker_index].strip() not in (html, suffix):
            raise ValueError(f"{object_id}: CODE_BLOCK marker must occupy the line immediately before its opening fence")
        if not line.startswith(fence):
            raise ValueError(f"{object_id}: CODE_BLOCK source_line is not an opening fence")
        preview = line

    elif kind == "PARAGRAPH":
        if line.strip() in (html, suffix):
            start = index + 1
            if start >= len(lines) or lines[start].strip() == "":
                raise ValueError(f"{object_id}: standalone paragraph marker must be followed immediately by content")
            paragraph: list[str] = []
            while start < len(lines) and lines[start].strip() != "":
                paragraph.append(lines[start])
                start += 1
            preview = "\n".join(paragraph)
        else:
            paragraph = [_remove_marker(line, object_id)]
            start = index + 1
            while start < len(lines) and lines[start].strip() != "":
                paragraph.append(lines[start])
                start += 1
            preview = "\n".join(paragraph)

    elif kind in {"DOCUMENT", "HEADING", "LIST_ITEM", "TABLE_ROW", "CODE_TREE_NODE"}:
        preview = _remove_marker(line, object_id)

    else:
        raise ValueError(f"{object_id}: unsupported registry object kind {kind!r}")

    return _truncate_preview(preview, maximum)


def _read_raw_mismatch_register(path: Path) -> tuple[dict[str, dict[str, str]], set[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    by_id = {row["id"]: row for row in rows}
    if len(rows) != 434 or len(by_id) != 434:
        raise ValueError(f"raw mismatch register must contain 434 unique rows; found {len(rows)} rows / {len(by_id)} unique IDs")
    inline = [row for row in rows if row["classification"] == "CONFIRMED_PREVIEW_DIFFERENCE"]
    suffix = [row for row in rows if row["classification"] == "OWNER_DECISION_REQUIRED"]
    if len(inline) != 275 or len(suffix) != 159:
        raise ValueError(f"expected 275 inline and 159 suffix rows; found {len(inline)} / {len(suffix)}")
    if any(row["mismatch_type"] != "INLINE_MARKER_LIST_ITEM_WHITESPACE" or row["kind"] != "LIST_ITEM" for row in inline):
        raise ValueError("confirmed inline mismatch population is not exactly LIST_ITEM/INLINE_MARKER")
    if any(row["mismatch_type"] != "SUFFIX_MARKER_PRECEDING_U0020_SCOPE_AMBIGUOUS" for row in suffix):
        raise ValueError("owner-decision population contains an unexpected mismatch type")
    return by_id, {row["id"] for row in suffix}


def _is_od012_content_correction(row: dict[str, str]) -> bool:
    return (
        row.get("id") == "NCGS-000214"
        and row.get("engineering_differs") == "YES"
        and row.get("authority_status") == "OWNER_DELEGATED_CONTENT_CORRECTION_PENDING_AUDITOR_RETEST"
        and "ENG-NCGS-OD-012" in row.get("engineering_disposition", "")
    )


def _validate_disposition_map(path: Path, raw_rows: dict[str, dict[str, str]], suffix_ids: set[str], omitted_ids: set[str]) -> dict[str, Any]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    by_id = {row["id"]: row for row in rows}
    if len(rows) != 434 or len(by_id) != 434 or set(by_id) != set(raw_rows):
        raise ValueError("434-row disposition map does not exactly cover the immutable raw mismatch register")
    omitted = {object_id for object_id, row in by_id.items() if row["prior_crosswalk_status"] == "OMITTED_FROM_386_CROSSWALK"}
    included = {object_id for object_id, row in by_id.items() if row["prior_crosswalk_status"] == "INCLUDED_IN_386_CROSSWALK"}
    if omitted != omitted_ids or len(included) != 386 or len(omitted) != 48:
        raise ValueError("disposition map does not reconcile the exact 386/48 crosswalk split")
    if any(not by_id[object_id]["crosswalk_omission_reason"].strip() for object_id in omitted):
        raise ValueError("one or more omitted crosswalk IDs lack an explicit reason")
    if any(by_id[object_id]["authority_status"] != "OWNER_DECISION_REQUIRED" for object_id in suffix_ids):
        raise ValueError("suffix-marker rows must remain Owner-decision controlled")
    od012_ids = {object_id for object_id, row in by_id.items() if _is_od012_content_correction(row)}
    if od012_ids != {"NCGS-000214"}:
        raise ValueError("OD-012 must authorize exactly NCGS-000214 and no other raw mismatch row")
    if any(by_id[object_id]["authority_status"] != "ENGINEERING_CORRECTED_PENDING_AUDITOR_RETEST" for object_id in raw_rows if object_id not in suffix_ids and object_id not in od012_ids):
        raise ValueError("inline marker corrections must remain pending independent retest")
    return {"rows": len(rows), "included": len(included), "omitted": len(omitted), "od012_content_correction_ids": sorted(od012_ids)}


def validate_continuation_edges(entries: list[dict[str, Any]]) -> list[str]:
    by_id = {entry.get("id"): entry for entry in entries if isinstance(entry, dict)}
    errors: list[str] = []
    for entry in entries:
        if not isinstance(entry, dict) or "continuation_of" not in entry:
            continue
        object_id, target_id = entry.get("id"), entry.get("continuation_of")
        target = by_id.get(target_id)
        if entry.get("kind") != "CODE_TREE_NODE":
            errors.append(f"{object_id}: continuation_of is valid only for CODE_TREE_NODE")
        if not isinstance(target, dict) or target.get("kind") != "CODE_TREE_NODE":
            errors.append(f"{object_id}: continuation_of target {target_id} is missing or not CODE_TREE_NODE")
            continue
        if entry.get("parent_id") != target_id:
            errors.append(f"{object_id}: continuation parent_id must equal continuation_of target")
        if not isinstance(entry.get("source_line"), int) or not isinstance(target.get("source_line"), int) or entry["source_line"] <= target["source_line"]:
            errors.append(f"{object_id}: continuation source_line must follow its logical node")
        if "continuation_of" in target:
            errors.append(f"{object_id}: continuation target must be the first logical node")
    return errors


def _expand_allocation_range(value: Any) -> list[str] | None:
    if not isinstance(value, str) or value.count("..") != 1:
        return None
    first, last = value.split("..")
    if (
        len(first) != 11
        or len(last) != 11
        or not first.startswith("NCGS-")
        or not last.startswith("NCGS-")
        or not first[5:].isdigit()
        or not last[5:].isdigit()
    ):
        return None
    start, end = int(first[5:]), int(last[5:])
    if start < 1 or end < start or end - start > 100000:
        return None
    return [f"NCGS-{number:06d}" for number in range(start, end + 1)]


def validate_allocation_batches(
    entries: list[dict[str, Any]], allocation_policy: dict[str, Any]
) -> list[str]:
    errors: list[str] = []
    if not isinstance(allocation_policy, dict):
        return ["allocation_policy must be an object"]

    declared: dict[str, dict[str, Any]] = {}
    allocated_ids: set[str] = set()
    expected_unproven: set[str] = set()

    for policy_key, expected_status in (
        ("historical_batches", "SOURCE_ORDER_VERIFIED_HISTORICAL"),
        ("authorized_batches", "OWNER_AUTHORIZED"),
    ):
        specifications = allocation_policy.get(policy_key)
        if not isinstance(specifications, list):
            errors.append(f"allocation_policy.{policy_key} must be an array")
            continue
        for specification in specifications:
            if not isinstance(specification, dict):
                errors.append(f"allocation_policy.{policy_key} contains a non-object")
                continue
            batch_id = specification.get("batch_id")
            ids = _expand_allocation_range(specification.get("allocated_range"))
            if not isinstance(batch_id, str) or not batch_id:
                errors.append(f"allocation_policy.{policy_key} has an invalid batch_id")
                continue
            if batch_id in declared:
                errors.append(f"allocation_policy declares duplicate batch_id {batch_id}")
                continue
            if ids is None:
                errors.append(f"{batch_id}: invalid allocated_range")
                continue
            overlap = allocated_ids.intersection(ids)
            if overlap:
                errors.append(f"{batch_id}: allocation range overlaps another declared range: {sorted(overlap)}")
            allocated_ids.update(ids)
            declared[batch_id] = {"status": expected_status, "ids": ids, "specification": specification}

    specifications = allocation_policy.get("unproven_ranges")
    if not isinstance(specifications, list):
        errors.append("allocation_policy.unproven_ranges must be an array")
        specifications = []
    for specification in specifications:
        if not isinstance(specification, dict):
            errors.append("allocation_policy.unproven_ranges contains a non-object")
            continue
        ids = _expand_allocation_range(specification.get("allocated_range"))
        if ids is None:
            errors.append("unproven allocation range is invalid")
            continue
        overlap = allocated_ids.intersection(ids)
        if overlap:
            errors.append(f"unproven allocation range overlaps another declared range: {sorted(overlap)}")
        allocated_ids.update(ids)
        expected_unproven.update(ids)

    actual_by_batch: dict[str, list[dict[str, Any]]] = {}
    actual_unproven: set[str] = set()
    for entry in entries:
        object_id = entry.get("id")
        status, batch_id = entry.get("allocation_status"), entry.get("allocation_batch_id")
        if status == "UNPROVEN":
            if batch_id is not None:
                errors.append(f"{object_id}: UNPROVEN allocation must not claim an allocation_batch_id")
            if object_id not in expected_unproven:
                errors.append(f"{object_id}: UNPROVEN allocation is outside an Owner-recorded unproven range")
            actual_unproven.add(object_id)
        elif status in {"SOURCE_ORDER_VERIFIED_HISTORICAL", "OWNER_AUTHORIZED"}:
            if not isinstance(batch_id, str) or not batch_id:
                errors.append(f"{object_id}: proven/authorized allocation requires allocation_batch_id")
                continue
            specification = declared.get(batch_id)
            if specification is None:
                errors.append(f"{object_id}: allocation_batch_id {batch_id} is not declared in allocation_policy")
                continue
            if specification["status"] != status:
                errors.append(f"{object_id}: allocation_status does not match declared batch type {batch_id}")
            actual_by_batch.setdefault(batch_id, []).append(entry)
        else:
            errors.append(f"{object_id}: missing or unknown allocation_status {status}")

    missing_unproven = expected_unproven - actual_unproven
    unexpected_unproven = actual_unproven - expected_unproven
    if missing_unproven:
        errors.append(f"allocation_policy unproven ranges have no matching UNPROVEN entries: {sorted(missing_unproven)}")
    if unexpected_unproven:
        errors.append(f"UNPROVEN entries are not declared in allocation_policy: {sorted(unexpected_unproven)}")

    for batch_id, declaration in declared.items():
        batch = actual_by_batch.get(batch_id, [])
        expected_ids = set(declaration["ids"])
        actual_ids = [entry.get("id") for entry in batch]
        if len(actual_ids) != len(set(actual_ids)) or set(actual_ids) != expected_ids:
            errors.append(
                f"{batch_id}: entries do not exactly match declared allocation range; "
                f"missing={sorted(expected_ids - set(actual_ids))}, extra={sorted(set(actual_ids) - expected_ids)}"
            )
        ordered = sorted(batch, key=lambda item: int(item["id"][-6:]))
        lines = [item.get("source_line") for item in ordered]
        if any(not isinstance(line, int) for line in lines):
            errors.append(f"{batch_id}: source_line must be an integer")
        elif any(lines[i] > lines[i + 1] for i in range(len(lines) - 1)):
            errors.append(f"{batch_id}: IDs are not allocated in physical source order")
        if declaration["status"] == "OWNER_AUTHORIZED":
            specification = declaration["specification"]
            source_order = specification.get("source_order")
            if not isinstance(source_order, list) or set(source_order) != expected_ids or len(source_order) != len(expected_ids):
                errors.append(f"{batch_id}: source_order must list every allocated ID exactly once")
            elif all(isinstance(line, int) for line in lines):
                by_source_line = [entry["id"] for entry in sorted(batch, key=lambda item: item["source_line"])]
                if source_order != by_source_line:
                    errors.append(f"{batch_id}: source_order does not match physical source-line order")
            if specification.get("owner_decision_ref") != allocation_policy.get("owner_decision_ref"):
                errors.append(f"{batch_id}: owner_decision_ref differs from allocation_policy")
    return errors


def validate_registry(
    source_bytes: bytes,
    registry_bytes: bytes,
    registry_schema: dict[str, Any],
    raw_mismatch_path: Path,
    disposition_map_path: Path,
    baseline_registry_bytes: bytes,
) -> dict[str, Any]:
    registry = json.loads(registry_bytes.decode("utf-8"))
    baseline_registry = json.loads(baseline_registry_bytes.decode("utf-8"))
    Draft202012Validator.check_schema(registry_schema)
    schema_errors = list(Draft202012Validator(registry_schema).iter_errors(registry))
    if schema_errors:
        raise ValueError("registry schema errors: " + "; ".join(error.message for error in schema_errors[:10]))

    source = source_bytes.decode("utf-8")
    normalized_source = source.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalized_source.split("\n")
    entries = registry.get("entries")
    baseline_entries = {entry.get("id"): entry for entry in baseline_registry.get("entries", [])}
    if not isinstance(entries, list):
        raise ValueError("registry.entries must be an array")

    source_sha1 = git_blob_sha(source_bytes)
    source_sha256 = hashlib.sha256(source_bytes).hexdigest()
    registry_sha1 = git_blob_sha(registry_bytes)
    raw_register_sha1 = git_blob_sha(raw_mismatch_path.read_bytes())
    baseline_registry_sha1 = git_blob_sha(baseline_registry_bytes)
    if raw_register_sha1 != "0b90f3ebfa20197c771580ee90888ab332f2564c":
        raise ValueError("immutable Audit 065 raw mismatch register blob SHA changed")
    if baseline_registry_sha1 != "5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b":
        raise ValueError("pinned Audit 065 baseline registry blob SHA changed")
    target = registry.get("target", {})
    binding = registry.get("source_line_binding", {})
    if target.get("git_blob_sha") != source_sha1 or binding.get("target_git_blob_sha") != source_sha1:
        raise ValueError("registry target/source_line_binding does not bind the exact source Git blob")
    if target.get("content_sha256") != source_sha256:
        raise ValueError("registry target.content_sha256 does not match exact source bytes")
    if binding.get("target_path") != target.get("path"):
        raise ValueError("source_line_binding.target_path differs from target.path")
    if binding.get("line_numbering") != "ONE_BASED_PHYSICAL_LINE_NUMBER_IN_EXACT_TARGET_BLOB":
        raise ValueError("source_line_binding line-number convention is not the required exact-blob convention")
    if registry.get("entry_count") != len(entries):
        raise ValueError("entry_count does not equal len(entries)")
    continuation_errors = validate_continuation_edges(entries)
    allocation_policy = registry.get("allocation_policy", {})
    allocation_errors = validate_allocation_batches(entries, allocation_policy)
    if continuation_errors or allocation_errors:
        raise ValueError("; ".join(continuation_errors + allocation_errors))
    if allocation_policy.get("owner_decision_ref") != "ENG-NCGS-OD-002" or allocation_policy.get("next_unused_id") != f"NCGS-{len(entries)+1:06d}":
        raise ValueError("allocation_policy does not bind the Owner decision and next unused ID")

    ids = [entry.get("id") for entry in entries]
    expected_ids = [f"NCGS-{number:06d}" for number in range(1, len(entries) + 1)]
    if ids != expected_ids:
        raise ValueError("registry IDs must be unique, contiguous and sorted in numeric order")
    id_set = set(ids)
    roots = [entry.get("id") for entry in entries if entry.get("parent_id") is None]
    if roots != ["NCGS-000001"]:
        raise ValueError(f"expected exactly one registry root NCGS-000001; found {roots}")
    for entry in entries:
        parent_id = entry.get("parent_id")
        if parent_id is not None and parent_id not in id_set:
            raise ValueError(f"{entry.get('id')}: dangling parent_id {parent_id}")
        source_line = entry.get("source_line")
        if not isinstance(source_line, int) or source_line < 1 or source_line > len(lines):
            raise ValueError(f"{entry.get('id')}: source_line outside exact target blob")

    policy = registry.get("excerpt_policy", {})
    if policy.get("decision_status") != "OWNER_DECIDED / APPLIED TO CANDIDATE / RUNTIME VALIDATION PENDING":
        raise ValueError("excerpt policy must bind the approved Owner decision")
    if policy.get("owner_decision_ref") != "ENG-NCGS-OD-001" or policy.get("owner_decision_required") != []:
        raise ValueError("BRACKET_SUFFIX whitespace decision must be recorded as resolved")
    raw_rows, owner_decision_ids = _read_raw_mismatch_register(raw_mismatch_path)
    registry_ids = set(ids)
    if not set(raw_rows).issubset(registry_ids):
        raise ValueError("raw mismatch register contains IDs absent from the current registry")
    crosswalk_omitted_ids = {
        object_id for object_id in owner_decision_ids
        if int(object_id[-6:]) <= 100 or 726 <= int(object_id[-6:]) <= 750
    }
    if len(crosswalk_omitted_ids) != 48:
        raise ValueError(f"expected exactly 48 crosswalk-omitted suffix IDs; found {len(crosswalk_omitted_ids)}")
    disposition_counts = _validate_disposition_map(disposition_map_path, raw_rows, owner_decision_ids, crosswalk_omitted_ids)

    preview_matches = 0
    preview_mismatches: list[str] = []
    suffix_previews_verified = 0
    inline_corrections_verified = 0
    for entry in entries:
        object_id = entry["id"]
        if _marker_occurrences(normalized_source, object_id) != 1:
            raise ValueError(f"{object_id}: expected exactly one identity marker in exact source")
        try:
            reconstructed = reconstruct_excerpt(
                entry, lines, int(registry.get("excerpt_policy", {}).get("max_code_points", 400))
            )
        except Exception as exc:
            raise ValueError(str(exc)) from exc
        if reconstructed != entry.get("excerpt"):
            preview_mismatches.append(object_id)
        else:
            preview_matches += 1
        if object_id in owner_decision_ids:
            baseline_excerpt = baseline_entries.get(object_id, {}).get("excerpt")
            if object_id in {"NCGS-000748", "NCGS-000749", "NCGS-000750"}:
                if entry.get("excerpt") != reconstructed or not reconstructed.endswith(" "):
                    raise ValueError(f"{object_id}: tree-edge adjudication must preserve the marker's preceding source U+0020")
            elif entry.get("excerpt") != baseline_excerpt + " ":
                raise ValueError(f"{object_id}: approved suffix decision must preserve exactly one preceding source U+0020")
            suffix_previews_verified += 1
        if object_id in raw_rows and raw_rows[object_id]["classification"] == "CONFIRMED_PREVIEW_DIFFERENCE":
            baseline_excerpt = baseline_entries.get(object_id, {}).get("excerpt")
            if object_id == "NCGS-000673":
                marker = f"<!-- NCGS-ID: {object_id} -->"
                source_line = lines[entry["source_line"] - 1]
                marker_position = source_line.find(marker)
                if entry.get("excerpt") != reconstructed or marker_position <= 0 or source_line[marker_position - 1] != " ":
                    raise ValueError(f"{object_id}: Owner-approved allocation rule text must reconstruct exactly and preserve marker-adjacent U+0020 before truncation")
            elif object_id in disposition_counts["od012_content_correction_ids"]:
                if entry.get("excerpt") != reconstructed or not reconstructed.endswith(" "):
                    raise ValueError(f"{object_id}: OD-012 correction must reconstruct exact source and preserve one trailing source U+0020")
            elif entry.get("excerpt") != baseline_excerpt + " ":
                raise ValueError(f"{object_id}: inline correction must preserve exactly one trailing source U+0020")
            inline_corrections_verified += 1

    if preview_mismatches:
        raise ValueError(f"{len(preview_mismatches)} deterministic preview mismatches remain: {preview_mismatches[:30]}")
    if preview_matches != len(entries) or suffix_previews_verified != 159 or inline_corrections_verified != 275:
        raise ValueError(
            "unexpected preview accounting: "
            f"matched={preview_matches}, suffix_previews_verified={suffix_previews_verified}, "
            f"inline_corrections_verified={inline_corrections_verified}"
        )

    return {
        "status": "PASS_WITH_LIMITATIONS_OWNER_DECISIONS_APPLIED",
        "normative_acceptance": "NOT_ESTABLISHED",
        "registry_id": registry.get("registry_id"),
        "registry_revision": registry.get("registry_revision"),
        "registry_git_blob_sha": registry_sha1,
        "raw_mismatch_register_git_blob_sha": raw_register_sha1,
        "baseline_registry_git_blob_sha": baseline_registry_sha1,
        "entry_count": len(entries),
        "deterministic_preview_matches": preview_matches,
        "deterministic_preview_mismatches": 0,
        "suffix_previews_reconstructed_after_owner_decision": suffix_previews_verified,
        "owner_decision_required_suffix_ids": sorted(owner_decision_ids),
        "raw_mismatch_register_rows": len(raw_rows),
        "confirmed_inline_preview_corrections": inline_corrections_verified,
        "suffix_marker_boundary_cases": 159,
        "total_bracket_suffix_markers_in_source": 160,
        "allocation_unproven_ids": [entry["id"] for entry in entries if entry.get("allocation_status") == "UNPROVEN"],
        "continuation_edges_verified": sum(1 for entry in entries if "continuation_of" in entry),
        "prior_crosswalk_count": 386,
        "raw_mismatch_count": 434,
        "crosswalk_omitted_count": len(crosswalk_omitted_ids),
        "disposition_map_rows": disposition_counts["rows"],
        "prior_crosswalk_included_rows": disposition_counts["included"],
        "crosswalk_omitted_ids": sorted(crosswalk_omitted_ids),
        "source_git_blob_sha": source_sha1,
        "source_content_sha256": source_sha256,
        "excerpt_policy_version": registry.get("excerpt_policy", {}).get("version"),
        "owner_decision_required": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, required=True)
    parser.add_argument("--registry", type=Path, required=True)
    parser.add_argument("--schema", type=Path, default=Path(__file__).resolve().parents[1] / "schemas" / "ncgs-id-registry.schema.json")
    parser.add_argument("--raw-mismatch-register", type=Path, required=True)
    parser.add_argument("--disposition-map", type=Path, required=True)
    parser.add_argument("--baseline-registry", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    try:
        report = validate_registry(
            args.contract.read_bytes(),
            args.registry.read_bytes(),
            json.loads(args.schema.read_text(encoding="utf-8")),
            args.raw_mismatch_register,
            args.disposition_map,
            args.baseline_registry.read_bytes(),
        )
    except Exception as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
