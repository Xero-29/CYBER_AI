"""Integración del aprendizaje verificado con el orquestador."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import progressive_learning
import safe_io
import team_orchestrator


class ProgressiveLearningOrchestrationTests(unittest.TestCase):
    def test_prompt_uses_only_evidence_backed_agent_lessons_when_enabled(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            project = root / "project"
            project.mkdir(mode=0o700)
            evidence = project / "reports" / "experiment.json"
            safe_io.ensure_private_directory(evidence.parent, create=True)
            safe_io.atomic_write_text(evidence, '{"executed":true,"status":"passed"}')
            journal = root / "learning.jsonl"
            with (
                patch.object(progressive_learning, "PROJECT", project),
                patch.dict(
                    os.environ,
                    {
                        "CYBER_AI_LEARNING_JOURNAL": str(journal),
                        "CYBER_AI_PROGRESSIVE_LEARNING_CONTEXT": "1",
                    },
                ),
            ):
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

    def test_prompt_context_is_disabled_by_default(self):
        with patch.dict(os.environ, {}, clear=True):
            prompt = team_orchestrator.build_prompt(
                "Tarea", "Objetivo local", [], 5000, agent="NEXO"
            )
        self.assertIn("TAREA PRINCIPAL", prompt)
        self.assertNotIn("EXPERIENCIAS PREVIAS", prompt)

    def test_prompt_without_agent_preserves_legacy_behavior(self):
        prompt = team_orchestrator.build_prompt("Tarea", "Objetivo local", [], 5000)
        self.assertIn("TAREA PRINCIPAL", prompt)
        self.assertNotIn("EXPERIENCIAS PREVIAS", prompt)

    def test_verification_requires_explicit_enablement(self):
        step = {
            "agent": "NEXO",
            "objective": "Validar el contrato.",
            "verification": {
                "required": True,
                "test_path": "tests/test_contract.py",
                "hypothesis": "El contrato se cumple.",
                "timeout": 30,
            },
        }
        with patch.object(team_orchestrator.experiment_engine, "run_experiment") as runner:
            self.assertIsNone(team_orchestrator.verify_workflow_stage(step, enabled=False, agent="NEXO"))
        runner.assert_not_called()

    def test_verification_runs_declared_test_with_agent_identity(self):
        step = {
            "agent": "NEXO",
            "objective": "Validar el contrato.",
            "verification": {
                "required": True,
                "test_path": "tests/test_contract.py",
                "hypothesis": "El contrato se cumple.",
                "timeout": 30,
            },
        }
        result = {
            "status": "passed",
            "executed": True,
            "experiment_id": "exp-1",
            "report_path": "reports/experiments/exp-1.json",
            "elapsed_seconds": 1.2,
        }
        with patch.object(
            team_orchestrator.experiment_engine, "run_experiment", return_value=result
        ) as runner:
            verification = team_orchestrator.verify_workflow_stage(
                step, enabled=True, agent="NEXO"
            )
        self.assertEqual(verification["status"], "passed")
        self.assertTrue(verification["executed"])
        runner.assert_called_once_with(
            hypothesis="El contrato se cumple.",
            test_path="tests/test_contract.py",
            timeout=30,
            execute=True,
            agent="NEXO",
        )

    def test_failed_or_pending_verification_never_rewards(self):
        step_record = {
            "objective": "Validar el contrato.",
            "response": "Resultado provisional.",
        }
        with (
            patch.object(
                progressive_learning, "record_stage", return_value={"event_id": "stage-1"}
            ) as record_stage,
            patch.object(progressive_learning, "record_feedback") as record_feedback,
        ):
            result = team_orchestrator.record_stage_verification_feedback(
                "NEXO",
                step_record,
                {"status": "failed", "executed": True},
                workflow_id="wf-1",
                capability="security",
            )
        self.assertEqual(result["reward"], 0)
        self.assertFalse(result["weights_modified"])
        self.assertEqual(
            record_stage.call_args.kwargs["verification_status"], "inconclusive"
        )
        record_feedback.assert_not_called()

    def test_passed_verification_records_reward_without_weight_changes(self):
        step_record = {
            "objective": "Validar el contrato.",
            "response": "La etapa produjo el resultado esperado.",
        }
        verification = {
            "status": "passed",
            "executed": True,
            "report_path": "reports/experiments/exp-1.json",
        }
        with (
            patch.object(
                progressive_learning, "record_stage", return_value={"event_id": "stage-1"}
            ) as record_stage,
            patch.object(
                progressive_learning,
                "record_feedback",
                return_value={"event_id": "feedback-1", "reward": 5},
            ) as record_feedback,
        ):
            result = team_orchestrator.record_stage_verification_feedback(
                "NEXO",
                step_record,
                verification,
                workflow_id="wf-1",
                capability="security",
            )
        self.assertEqual(result["reward"], 5)
        self.assertFalse(result["weights_modified"])
        self.assertEqual(record_stage.call_args.kwargs["verification_status"], "verified")
        self.assertEqual(record_feedback.call_args.kwargs["outcome"], "verified_success")


if __name__ == "__main__":
    unittest.main()
