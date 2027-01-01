import re
import unittest
from pathlib import Path

CONTRACT_PATH = (
    Path(__file__).resolve().parents[2]
    / "canonical"
    / "NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md"
)


class NCGSDocumentControlConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = CONTRACT_PATH.read_text(encoding="utf-8")

    def test_section_9_document_identity_matches_section_29_1_amendment(self):
        section9 = self.text.split("## 9. Required contract structure", 1)[1].split(
            "\n## 10.", 1
        )[0]
        actual = next(line for line in section9.splitlines() if "NCGS-ID: NCGS-000214" in line)
        amendment = self.text.split(
            'Replace item 1 in §9, "Document control", with:', 1
        )[1]
        replacement = next(line for line in amendment.splitlines() if line.startswith("1. **Document identity:**"))
        marker = re.compile(r"\s*<!-- NCGS-ID: NCGS-\d{6} -->$")
        self.assertEqual(marker.sub("", actual).strip(), marker.sub("", replacement).strip())

    def test_section_9_separates_mutable_workflow_metadata(self):
        section9 = self.text.split("## 9. Required contract structure", 1)[1].split(
            "\n## 10.", 1
        )[0]
        actual = next(line for line in section9.splitlines() if "NCGS-ID: NCGS-000214" in line)
        self.assertIn("MUST live only in validated metadata and append-only records", actual)
        self.assertIn("not normative Markdown", actual)
        self.assertNotIn("Document control: stable ID, title, revision, status, owner, reviewers, dates", actual)

    def test_document_identity_requires_static_metadata_pointer(self):
        section9 = self.text.split("## 9. Required contract structure", 1)[1].split(
            "\n## 10.", 1
        )[0]
        actual = next(line for line in section9.splitlines() if "NCGS-ID: NCGS-000214" in line)
        self.assertIn("static pointer", actual)
        self.assertIn("authoritative metadata and lifecycle records", actual)

    def test_inline_marker_preserves_exactly_one_preceding_space(self):
        section9 = self.text.split("## 9. Required contract structure", 1)[1].split(
            "\n## 10.", 1
        )[0]
        actual = next(line for line in section9.splitlines() if "NCGS-ID: NCGS-000214" in line)
        self.assertIn(" <!-- NCGS-ID: NCGS-000214 -->", actual)
        self.assertNotIn("  <!-- NCGS-ID: NCGS-000214 -->", actual)


if __name__ == "__main__":
    unittest.main()
