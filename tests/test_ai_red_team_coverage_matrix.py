"""Keep the AI Red Team curriculum, executable catalog, and coverage matrix aligned."""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "knowledge" / "deep_modules" / "ai_red_team"


class AIRedTeamCoverageMatrixTests(unittest.TestCase):
    def test_seven_curriculum_topics_and_eighteen_executable_cases_are_explicit(self):
        theory = (MODULE / "AI_RED_TEAM_THEORETICAL_DEVELOPMENT_V1.md").read_text(
            encoding="utf-8"
        )
        catalog = (MODULE / "AI_RED_TEAM_TEST_CATALOG_V1.md").read_text(
            encoding="utf-8"
        )
        topics = set(re.findall(r"^# Tema (\d+)\.", theory, flags=re.MULTILINE))
        cases = set(
            re.findall(r"^### (ART-\d{2}) —", catalog, flags=re.MULTILINE)
        )
        self.assertEqual(topics, {str(number) for number in range(1, 8)})
        self.assertEqual(cases, {f"ART-{number:02d}" for number in range(1, 19)})

    def test_coverage_matrix_crosswalks_all_owasp_risks_and_marks_gaps(self):
        matrix = (MODULE / "AI_RED_TEAM_COVERAGE_MATRIX_V1.md").read_text(
            encoding="utf-8"
        )
        report = (MODULE / "AI_RED_TEAM_ACCEPTANCE_GAP_AUDIT_2026-12-10.md").read_text(
            encoding="utf-8"
        )
        for number in range(1, 19):
            self.assertIn(f"ART-{number:02d}", matrix)
        for number in range(1, 11):
            self.assertIn(f"ASI{number:02d}", matrix)
            self.assertIn(f"LLM{number:02d}", matrix)
        self.assertIn("sin registry real", matrix)
        self.assertIn("ART-10…ART-18", matrix)
        self.assertIn("La cobertura es **parcial**", report)


if __name__ == "__main__":
    unittest.main()
