"""Integración de memoria de aprendizaje en los prompts del equipo."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import team_orchestrator
import progressive_learning


class TestProgressiveLearningOrchestration(unittest.TestCase):
    def test_prompt_uses_only_evidence_backed_agent_lessons(self):
        with tempfile.TemporaryDirectory() as directory:
            journal = Path(directory) / "learning.jsonl"
            project = Path(directory) / "project"
            evidence = project / "reports" / "experiment.json"
            evidence.parent.mkdir(parents=True)
            evidence.write_text('{"executed": true, "status": "passed"}\\n', encoding="utf-8")
            with patch.object(progressive_learning, "PROJECT", project), patch.dict("os.environ", {"CYBER_AI_LEARNING_JOURNAL": str(journal)}):
                progressive_learning.record_stage(
                    agent="NEXO",
                    objective="Proponer.",
                    response="Hipótesis sin probar.",
                    workflow_id="wf-1",
                )
                prompt = team_orchestrator.build_prompt(
                    "Tarea", "Objetivo local", [], 5000, agent="NEXO"
                )
                self.assertNotIn("EXPERIENCIAS PREVIAS", prompt)
                progressive_learning.record_feedback(
                    agent="NEXO",
                    outcome="corrected_after_evidence",
                    reason="Corrigió una inferencia tras revisar el resultado.",
                    evidence_refs=["reports/experiment.json"],
                )
                prompt = team_orchestrator.build_prompt(
                    "Tarea", "Objetivo local", [], 5000, agent="NEXO"
                )
                self.assertIn("EXPERIENCIAS PREVIAS", prompt)
                self.assertIn("corrected_after_evidence", prompt)
                self.assertLessEqual(len(prompt), 5000)

    def test_prompt_without_agent_preserves_legacy_behavior(self):
        prompt = team_orchestrator.build_prompt(
            "Tarea", "Objetivo local", [], 5000
        )
        self.assertIn("TAREA PRINCIPAL", prompt)
        self.assertNotIn("EXPERIENCIAS PREVIAS", prompt)


if __name__ == "__main__":
    unittest.main()
