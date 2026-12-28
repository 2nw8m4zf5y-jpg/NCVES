from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


TEST_DIR = Path(__file__).resolve().parent
REPO_ROOT = TEST_DIR.parents[2]
SCHEMA_DIR = REPO_ROOT / "contracts/NCGS/schemas"
FIXTURE_PATH = TEST_DIR / "fixtures/records/record-schema-positive-fixtures.json"


class RecordSchemaBoundaryTests(unittest.TestCase):
    """Adversarial boundary checks for the nine record schemas in the fixture set.

    These tests validate JSON shape only. They do not authenticate actors,
    verify signatures, recompute artifact/event hashes, establish custody,
    or define lifecycle authority.
    """

    @classmethod
    def setUpClass(cls):
        cls.positive = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        cls.validators = {}
        for name in cls.positive:
            schema = json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
            cls.validators[name] = Draft202012Validator(
                schema, format_checker=FormatChecker()
            )

    def assert_rejected(self, schema_name, value):
        errors = list(self.validators[schema_name].iter_errors(value))
        self.assertTrue(errors, f"{schema_name} unexpectedly accepted: {value!r}")

    def test_fixture_schema_coverage_is_exact_for_record_schemas(self):
        expected = {
            "contract-record.schema.json",
            "evidence-bundle.schema.json",
            "revocation-record.schema.json",
            "human-review-attestation.schema.json",
            "delegation-record.schema.json",
            "transition-event.schema.json",
            "requirement-record.schema.json",
            "traceability-edge.schema.json",
            "object-lineage-event.schema.json",
        }
        self.assertEqual(set(self.positive), expected)
        self.assertEqual(set(self.validators), expected)

    def test_unknown_top_level_property_is_rejected_by_every_record_schema(self):
        for name, fixture in self.positive.items():
            invalid = copy.deepcopy(fixture)
            invalid["__unexpected_boundary_probe__"] = True
            with self.subTest(schema=name):
                self.assert_rejected(name, invalid)

    def test_all_declared_hash_fields_reject_malformed_values(self):
        probes = [
            ("contract-record.schema.json", "spec_hash", "not-a-sha256"),
            ("contract-record.schema.json", "meta_hash", "not-a-sha256"),
            ("evidence-bundle.schema.json", "spec_hash", "not-a-sha256"),
            ("transition-event.schema.json", "spec_hash", "not-a-sha256"),
            ("transition-event.schema.json", "event_hash", "not-a-sha256"),
            ("human-review-attestation.schema.json", "spec_hash", "not-a-sha256"),
        ]
        for schema_name, field, bad_value in probes:
            invalid = copy.deepcopy(self.positive[schema_name])
            invalid[field] = bad_value
            with self.subTest(schema=schema_name, field=field):
                self.assert_rejected(schema_name, invalid)

    def test_evidence_artifact_reference_rejects_malformed_digest(self):
        invalid = copy.deepcopy(self.positive["evidence-bundle.schema.json"])
        invalid["artifact_refs"][0]["sha256"] = "not-a-sha256"
        self.assert_rejected("evidence-bundle.schema.json", invalid)

    def test_evidence_pass_with_nonzero_exit_is_rejected(self):
        invalid = copy.deepcopy(self.positive["evidence-bundle.schema.json"])
        invalid["exit_code"] = 1
        self.assert_rejected("evidence-bundle.schema.json", invalid)

    def test_revocation_retroactive_without_rationale_is_rejected(self):
        invalid = copy.deepcopy(self.positive["revocation-record.schema.json"])
        invalid["retroactive"] = True
        invalid.pop("retroactive_rationale", None)
        self.assert_rejected("revocation-record.schema.json", invalid)

    def test_human_attestation_rejects_duplicate_artifact_hashes(self):
        invalid = copy.deepcopy(
            self.positive["human-review-attestation.schema.json"]
        )
        invalid["artifact_hashes"].append(invalid["artifact_hashes"][0])
        self.assert_rejected("human-review-attestation.schema.json", invalid)

    def test_human_attestation_rejects_non_human_reviewer(self):
        invalid = copy.deepcopy(
            self.positive["human-review-attestation.schema.json"]
        )
        invalid["reviewer"]["reviewer_type"] = "AI"
        self.assert_rejected("human-review-attestation.schema.json", invalid)

    def test_transition_initialization_sequence_and_predecessor_constraints(self):
        invalid_sequence = copy.deepcopy(
            self.positive["transition-event.schema.json"]
        )
        invalid_sequence["sequence"] = 2
        self.assert_rejected("transition-event.schema.json", invalid_sequence)

        invalid_predecessor = copy.deepcopy(
            self.positive["transition-event.schema.json"]
        )
        invalid_predecessor["previous_event_hash"] = "a" * 64
        self.assert_rejected("transition-event.schema.json", invalid_predecessor)


if __name__ == "__main__":
    unittest.main()
