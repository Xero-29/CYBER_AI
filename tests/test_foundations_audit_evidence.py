"""Ensure the Foundations audit evidence map contains only resolvable repository files."""
import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FOUNDATIONS = ROOT / "knowledge" / "deep_modules" / "foundations"
AUDIT = FOUNDATIONS / "FOUNDATIONS_SUBTOPIC_AUDIT_V2.json"


class FoundationsAuditEvidenceTests(unittest.TestCase):
    def test_subtopic_statuses_never_claim_unearned_acceptance(self):
        document = json.loads(AUDIT.read_text(encoding="utf-8"))
        self.assertEqual(len(document["subtopics"]), 102)
        in_progress_ids = {
            subtopic["id"]
            for subtopic in document["subtopics"]
            if any(
                value == "in_progress"
                for value in (
                    list(subtopic.get("layers", {}).values())
                    + list(subtopic.get("capabilities", {}).values())
                )
            )
        }
        self.assertEqual(in_progress_ids, {"FND-01.01", "FND-01.02", "FND-01.03"})
        layer_states = [
            value
            for subtopic in document["subtopics"]
            for value in subtopic.get("layers", {}).values()
        ]
        capability_states = [
            value
            for subtopic in document["subtopics"]
            for value in subtopic.get("capabilities", {}).values()
        ]
        self.assertEqual(layer_states.count("in_progress"), 36)
        self.assertEqual(layer_states.count("not_assessed"), 1188)
        self.assertEqual(capability_states.count("in_progress"), 12)
        self.assertEqual(capability_states.count("not_assessed"), 396)
        for subtopic in document["subtopics"]:
            with self.subTest(subtopic=subtopic["id"]):
                self.assertEqual(subtopic["theoretical_maturity"], "T0")
                self.assertEqual(subtopic["operational_maturity"], "O0")
                self.assertNotIn("passed", subtopic.get("layers", {}).values())
                self.assertNotIn("passed", subtopic.get("capabilities", {}).values())
        self.assertEqual(
            sum(len(subtopic.get("evidence", [])) for subtopic in document["subtopics"]),
            39,
        )

    def test_nist_800_160_addendum_hashes_match_and_do_not_promote_review_status(self):
        registry = json.loads(
            (FOUNDATIONS / "source_registry.json").read_text(encoding="utf-8")
        )
        for source_id in ("NIST-SP-800-160v1r1", "NIST-SP-800-160v2r1"):
            source = next(item for item in registry["sources"] if item["id"] == source_id)
            self.assertEqual(source["verification_status"], "selected_sections_reviewed")
            self.assertEqual(source["reviewer_role"], "Auditoría técnica interna del repositorio; no revisión independiente.")
            addendum = source["supplemental_review_addenda"][0]
            path = FOUNDATIONS / addendum["path"]
            self.assertTrue(path.is_file())
            self.assertEqual(
                hashlib.sha256(path.read_bytes()).hexdigest(),
                addendum["sha256"],
            )
            self.assertIn("not full-text", addendum["scope"])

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
