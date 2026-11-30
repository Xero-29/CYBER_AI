"""Pruebas de refuerzo tras verificaciones incrementales."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import team_orchestrator
import progressive_learning


class TestStageVerificationFeedback(unittest.TestCase):
    def test_passed_verification_rewards_only_with_report_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = Path(directory) / "learning.jsonl"
            project = Path(directory) / "project"
            report = project / "reports" / "experiments" / "verified.json"
            report.parent.mkdir(parents=True)
            report.write_text(json.dumps({
                "executed": True, "status": "passed",
                "experiment_id": "experiment-1", "agent": "FORJA",
                "report_path": "reports/experiments/verified.json",
            }) + "\n", encoding="utf-8")
            with patch.object(progressive_learning, "PROJECT", project), patch.dict("os.environ", {"CYBER_AI_LEARNING_JOURNAL": str(journal)}):
                feedback = team_orchestrator.record_stage_verification_feedback(
                    "FORJA",
                    {
                        "executed": True,
                        "status": "passed",
                        "experiment_id": "experiment-1",
                        "report_path": "reports/experiments/verified.json",
                    },
                    capability="application_security",
                )
            self.assertEqual(feedback["outcome"], "verified_success")
            self.assertEqual(feedback["reward"], 5)
            self.assertFalse(feedback["weights_modified"])
            stored = json.loads(journal.read_text(encoding="utf-8").strip())
            self.assertEqual(stored["evidence_refs"], ["reports/experiments/verified.json"])
            self.assertEqual(stored["capability"], "application_security")

    def test_failed_test_is_neutral_not_a_penalty(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = Path(directory) / "learning.jsonl"
            with patch.dict("os.environ", {"CYBER_AI_LEARNING_JOURNAL": str(journal)}):
                feedback = team_orchestrator.record_stage_verification_feedback(
                    "NEXO",
                    {
                        "executed": True,
                        "status": "failed",
                        "report_path": "reports/experiments/failed.json",
                    },
                )
            self.assertEqual(feedback["outcome"], "inconclusive")
            self.assertEqual(feedback["reward"], 0)

    def test_missing_evidence_reference_cannot_reward(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = Path(directory) / "learning.jsonl"
            with patch.dict("os.environ", {"CYBER_AI_LEARNING_JOURNAL": str(journal)}):
                feedback = team_orchestrator.record_stage_verification_feedback(
                    "FORJA",
                    {"executed": True, "status": "passed"},
                )
            self.assertIsNone(feedback)
            self.assertFalse(journal.exists())

    def test_unexecuted_verification_cannot_reward(self):
        self.assertIsNone(team_orchestrator.record_stage_verification_feedback(
            "FORJA",
            {"executed": False, "status": "passed", "report_path": "fake.json"},
        ))

    def test_passed_report_for_another_agent_cannot_reward(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = Path(directory) / "learning.jsonl"
            project = Path(directory) / "project"
            report = project / "reports" / "experiments" / "verified.json"
            report.parent.mkdir(parents=True)
            report.write_text(json.dumps({
                "executed": True, "status": "passed",
                "experiment_id": "experiment-1", "agent": "NEXO",
                "report_path": "reports/experiments/verified.json",
            }) + "\n", encoding="utf-8")
            with patch.object(progressive_learning, "PROJECT", project), patch.dict(
                "os.environ", {"CYBER_AI_LEARNING_JOURNAL": str(journal)}
            ):
                feedback = team_orchestrator.record_stage_verification_feedback(
                    "FORJA",
                    {
                        "executed": True, "status": "passed",
                        "experiment_id": "experiment-1",
                        "report_path": "reports/experiments/verified.json",
                    },
                )
            self.assertIsNone(feedback)
            self.assertFalse(journal.exists())


if __name__ == "__main__":
    unittest.main()
