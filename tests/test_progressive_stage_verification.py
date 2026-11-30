"""Pruebas del punto de control de verificación por etapa."""
import unittest
from unittest.mock import patch

import team_orchestrator


class TestProgressiveStageVerification(unittest.TestCase):
    def test_disabled_verification_does_not_execute(self):
        with patch.object(team_orchestrator.experiment_engine, "run_experiment") as run:
            result = team_orchestrator.verify_workflow_stage(
                {"verification": {
                    "test_path": "tests/test_example.py",
                    "hypothesis": "La prueba debe pasar.",
                }},
                enabled=False,
            )
        self.assertIsNone(result)
        run.assert_not_called()

    def test_enabled_without_declaration_is_explicitly_pending(self):
        with patch.object(team_orchestrator.experiment_engine, "run_experiment") as run:
            result = team_orchestrator.verify_workflow_stage({}, enabled=True)
        self.assertEqual(result, {"status": "not_configured", "executed": False})
        run.assert_not_called()

    def test_declared_verification_runs_through_experiment_engine(self):
        expected = {
            "status": "passed",
            "executed": True,
            "test_path": "tests/test_example.py",
            "report_path": "reports/experiments/result.json",
        }
        with patch.object(
            team_orchestrator.experiment_engine,
            "run_experiment",
            return_value=expected,
        ) as run:
            result = team_orchestrator.verify_workflow_stage(
                {"agent": "NEXO", "verification": {
                    "test_path": "tests/test_example.py",
                    "hypothesis": "La corrección supera la regresión.",
                    "timeout": 25,
                }},
                enabled=True,
            )
        self.assertEqual(result, expected)
        run.assert_called_once_with(
            hypothesis="La corrección supera la regresión.",
            test_path="tests/test_example.py",
            timeout=25,
            execute=True,
            agent="NEXO",
        )

    def test_invalid_verification_is_rejected_before_execution(self):
        with patch.object(team_orchestrator.experiment_engine, "run_experiment") as run:
            with self.assertRaises(ValueError):
                team_orchestrator.verify_workflow_stage(
                    {"verification": {"test_path": "", "hypothesis": "x"}},
                    enabled=True,
                )
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
