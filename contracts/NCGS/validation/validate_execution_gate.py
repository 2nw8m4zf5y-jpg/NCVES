#!/usr/bin/env python3
"""Fail-closed structural and queue-order validator for the NCGS execution gate."""
import argparse
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

REQUIRED_STARTUP = {
    "G0-EAX-RECOVERY",
    "G1-AUTHORITY",
    "G1-ROLE-REPORTS-AND-OWNER-DECISIONS",
    "G2-LIVE-BASELINES",
    "G2-REGISTERS-CHECKPOINT",
    "G2-AUDIT-INTAKE",
    "G2-CANONICAL-CANDIDATE-SEPARATION",
    "G3-RESUME-AND-QUEUE",
}

def validate_record(schema_path: Path, record_path: Path) -> list[str]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    record = json.loads(record_path.read_text(encoding="utf-8"))
    errors = [f"schema: {e.message} at {list(e.absolute_path)}"
              for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(record)]
    if errors:
        return errors
    checks = {x["id"]: x for x in record["startup_checks"]}
    missing = sorted(REQUIRED_STARTUP - set(checks))
    if missing:
        errors.append("missing mandatory startup checks: " + ", ".join(missing))
    failed = sorted(k for k in REQUIRED_STARTUP if k in checks and checks[k]["status"] != "PASS")
    if failed:
        errors.append("mandatory startup checks not PASS: " + ", ".join(failed))
    if record["gate_status"] in {"READY", "IN_PROGRESS", "CHECKPOINTED", "CLOSED"} and (missing or failed):
        errors.append("gate status claims readiness despite incomplete startup checks")
    queue = sorted(record["queue"], key=lambda x: x["order"])
    actionable = [x for x in queue if x["actionable"]]
    if actionable:
        first = actionable[0]
        if record["selection"]["item_id"] != first["item_id"]:
            errors.append(
                f"queue selection skipped first actionable Engineering work package {first['item_id']} "
                f"and selected {record['selection']['item_id']}"
            )
    elif record["gate_status"] in {"READY", "IN_PROGRESS"}:
        errors.append("no actionable Engineering work package exists while gate claims active work")
    if not record["execution"]["continuous_until_queue_exhausted"]:
        errors.append("continuous execution flag must remain true")
    if record["sync"]["status"] == "VERIFIED":
        for pair in record["sync"]["verified_pairs"]:
            if not pair["content_equal"]:
                errors.append(f"sync pair is not content-equal: {pair['documents_path']}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--schema", required=True, type=Path)
    parser.add_argument("--record", required=True, type=Path)
    args = parser.parse_args()
    errors = validate_record(args.schema, args.record)
    if errors:
        print("NCGS EXECUTION GATE: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("NCGS EXECUTION GATE: PASS (record structure and deterministic queue selection)")
    print("NOTE: source truth and external evidence still require read-back verification.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
