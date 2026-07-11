import json
import tempfile
import unittest
from pathlib import Path

from validate import validate_file


ROOT = Path(__file__).resolve().parents[1]


class ValidateCasepackTests(unittest.TestCase):
    def test_public_preview_is_valid(self):
        errors, summary = validate_file(ROOT / "data" / "preview.jsonl")
        self.assertEqual(errors, [])
        self.assertEqual(summary["records"], 10)
        self.assertEqual(summary["unique_ids"], 10)
        self.assertGreaterEqual(len(summary["family_counts"]), 6)

    def test_duplicate_id_is_rejected(self):
        first = json.loads(
            (ROOT / "data" / "preview.jsonl")
            .read_text(encoding="utf-8")
            .splitlines()[0]
        )
        second = dict(first)
        second["title"] = "A different title with the same identifier"
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "duplicate.jsonl"
            candidate.write_text(
                json.dumps(first) + "\n" + json.dumps(second) + "\n",
                encoding="utf-8",
            )
            errors, _ = validate_file(candidate)
        self.assertTrue(any("duplicate case_id" in error for error in errors))

    def test_missing_or_unknown_fields_are_rejected(self):
        record = json.loads(
            (ROOT / "data" / "preview.jsonl")
            .read_text(encoding="utf-8")
            .splitlines()[0]
        )
        del record["oracle"]
        record["testimonial"] = "invented"
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "bad.jsonl"
            candidate.write_text(json.dumps(record) + "\n", encoding="utf-8")
            errors, _ = validate_file(candidate)
        self.assertTrue(any("missing field oracle" in error for error in errors))
        self.assertTrue(any("unknown fields: testimonial" in error for error in errors))


if __name__ == "__main__":
    unittest.main()

