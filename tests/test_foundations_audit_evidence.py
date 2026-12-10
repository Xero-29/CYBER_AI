"""Ensure the Foundations audit evidence map contains only resolvable repository files."""
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FOUNDATIONS = ROOT / "knowledge" / "deep_modules" / "foundations"
AUDIT = FOUNDATIONS / "FOUNDATIONS_SUBTOPIC_AUDIT_V2.json"


class FoundationsAuditEvidenceTests(unittest.TestCase):
    def test_every_subtopic_evidence_reference_resolves_inside_repository(self):
        document = json.loads(AUDIT.read_text(encoding="utf-8"))
        self.assertEqual(len(document["subtopics"]), 102)
        for subtopic in document["subtopics"]:
            for reference in subtopic.get("evidence", []):
                with self.subTest(subtopic=subtopic["id"], reference=reference):
                    relative = Path(reference)
                    self.assertFalse(relative.is_absolute())
                    candidate = FOUNDATIONS / relative
                    cursor = FOUNDATIONS
                    for part in relative.parts:
                        if part == "..":
                            cursor = cursor.parent
                        elif part not in {"", "."}:
                            cursor = cursor / part
                        self.assertFalse(cursor.is_symlink(), f"Symlink in evidence path: {reference}")
                    resolved = candidate.resolve(strict=True)
                    self.assertTrue(resolved.is_relative_to(ROOT.resolve()))
                    self.assertTrue(resolved.is_file())


if __name__ == "__main__":
    unittest.main()
