"""Contratos de verificación progresiva por etapa."""
import unittest

from workflow_contracts import WorkflowContractError, validate_workflow_definition


class TestProgressiveVerificationContract(unittest.TestCase):
    def workflow(self, verification):
        return {
            "steps": [{
                "agent": "NEXO",
                "objective": "Proponer y justificar una solución.",
                "verification": verification,
            }]
        }

    def test_accepts_valid_stage_verification(self):
        steps = validate_workflow_definition(self.workflow({
            "test_path": "tests/test_example.py",
            "hypothesis": "La corrección supera la regresión.",
            "timeout": 30,
        }))
        self.assertEqual(
            steps[0]["verification"]["test_path"],
            "tests/test_example.py",
        )

    def test_rejects_non_object_verification(self):
        with self.assertRaises(WorkflowContractError):
            validate_workflow_definition(self.workflow("tests/test_example.py"))

    def test_rejects_missing_test_path(self):
        with self.assertRaises(WorkflowContractError):
            validate_workflow_definition(self.workflow({
                "hypothesis": "Comprobar el resultado.",
            }))

    def test_rejects_empty_hypothesis(self):
        with self.assertRaises(WorkflowContractError):
            validate_workflow_definition(self.workflow({
                "test_path": "tests/test_example.py",
                "hypothesis": " ",
            }))

    def test_rejects_timeout_outside_limit(self):
        with self.assertRaises(WorkflowContractError):
            validate_workflow_definition(self.workflow({
                "test_path": "tests/test_example.py",
                "hypothesis": "Comprobar.",
                "timeout": 121,
            }))

    def test_rejects_boolean_timeout(self):
        with self.assertRaises(WorkflowContractError):
            validate_workflow_definition(self.workflow({
                "test_path": "tests/test_example.py",
                "hypothesis": "Comprobar.",
                "timeout": True,
            }))

    def test_capability_defaults_to_general_and_is_normalized(self):
        steps = validate_workflow_definition({\n            "steps": [{"agent": "NEXO", "objective": "Investigar."}]\n        })
        self.assertEqual(steps[0]["capability"], "general")
        steps = validate_workflow_definition({
            "steps": [{
                "agent": "NEXO", "objective": "Investigar.",
                "capability": "  application_security  ",
            }]
        })
        self.assertEqual(steps[0]["capability"], "application_security")

    def test_rejects_invalid_capability(self):
        for capability in ("", " " * 3, "x" * 129, 42):
            with self.subTest(capability=capability):
                with self.assertRaises(WorkflowContractError):
                    validate_workflow_definition({
                        "steps": [{
                            "agent": "NEXO", "objective": "Investigar.",
                            "capability": capability,
                        }]
                    })


if __name__ == "__main__":
    unittest.main()
