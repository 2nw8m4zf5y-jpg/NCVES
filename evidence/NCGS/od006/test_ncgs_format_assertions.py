from pathlib import Path
import json
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas"

CORE_SCHEMAS = (
    "baseline-manifest.schema.json",
    "contract-record.schema.json",
    "contract-transition-event.schema.json",
    "delegation-record.schema.json",
    "evidence-bundle.schema.json",
    "human-review-attestation.schema.json",
    "revocation-record.schema.json",
)

FORMAT_CASES = (
    ("baseline-manifest.schema.json", ("properties", "generated_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("contract-record.schema.json", ("properties", "ai_provenance", "properties", "tool_calls", "items", "properties", "timestamp"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("contract-transition-event.schema.json", ("properties", "occurred_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("delegation-record.schema.json", ("properties", "issued_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("delegation-record.schema.json", ("properties", "valid_from"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("delegation-record.schema.json", ("properties", "expires_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("evidence-bundle.schema.json", ("properties", "created_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("evidence-bundle.schema.json", ("properties", "retention_until"), "date", "2026-99-99", "2027-12-13"),
    ("evidence-bundle.schema.json", ("properties", "ai_provenance", "properties", "tool_calls", "items", "properties", "timestamp"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("human-review-attestation.schema.json", ("properties", "reviewed_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("revocation-record.schema.json", ("properties", "effective_from"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
    ("revocation-record.schema.json", ("properties", "issued_at"), "date-time", "not-a-timestamp", "2026-12-13T10:00:00Z"),
)


def load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def field_at(schema: dict, path: tuple[str, ...]) -> dict:
    current = schema
    for key in path:
        current = current[key]
    return current


class NCGSFormatAssertionTests(unittest.TestCase):
    def test_all_seven_core_schemas_are_valid_draft_2020_12(self):
        for name in CORE_SCHEMAS:
            with self.subTest(schema=name):
                self.assertTrue((SCHEMA_DIR / name).is_file(), f"missing core schema: {name}")
                Draft202012Validator.check_schema(load_schema(name))

    def test_all_twelve_declared_date_and_datetime_formats_are_asserted(self):
        self.assertEqual(len(FORMAT_CASES), 12)
        for schema_name, path, expected_format, invalid_value, valid_value in FORMAT_CASES:
            with self.subTest(schema=schema_name, path=path):
                field_schema = field_at(load_schema(schema_name), path)
                self.assertEqual(field_schema.get("format"), expected_format)
                validator = Draft202012Validator(field_schema, format_checker=FormatChecker())
                self.assertTrue(validator.is_valid(valid_value), f"valid {expected_format} value rejected")
                self.assertFalse(validator.is_valid(invalid_value), f"invalid {expected_format} value accepted")


if __name__ == "__main__":
    unittest.main()
