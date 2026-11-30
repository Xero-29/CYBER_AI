import json
import tempfile
import unittest
from pathlib import Path

from experience_bank import (
    capture_task, capture_failure, review_task, approve_task, experience_report,
    export_approved_to_dataset,
)
from training_dataset import load_dataset, export_preference_dataset


class ExperienceBankTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.tasks = self.root / "agent_tasks.jsonl"
        self.events = self.root / "experience.jsonl"
        self.dataset = self.root / "examples.jsonl"
        self.tasks.write_text(json.dumps({
            "task_id": "task-1", "agent": "reviewer", "model": "local-model",
            "task": "Revisa una función de autorización.",
            "response": "La función parece correcta, pero falta probar el acceso cruzado.",
            "done_reason": "stop",
        }) + "\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_capture_starts_pending_and_is_idempotent(self):
        first = capture_task("task-1", task_log=self.tasks, experience_log=self.events)
        second = capture_task("task-1", task_log=self.tasks, experience_log=self.events)
        self.assertTrue(first["captured"])
        self.assertFalse(second["captured"])
        self.assertEqual(experience_report(self.events)["counts"]["pending"], 1)

    def test_successful_experience_requires_review_and_approval(self):
        capture_task("task-1", task_log=self.tasks, experience_log=self.events)
        review_task("task-1", verdict="works", evidence="Prueba autorizada repetida y revisada.",
                    reviewer="human-reviewer", experience_log=self.events)
        approve_task("task-1", reviewer="dataset-curator", evidence="Evidencia comprobada.",
                     experience_log=self.events)
        result = export_approved_to_dataset(dataset=self.dataset, experience_log=self.events)
        self.assertEqual(result["added"], 1)
        item = json.loads(self.dataset.read_text(encoding="utf-8"))
        self.assertEqual(item["quality_status"], "approved")
        self.assertEqual(item["outcome"], "works")

    def test_execution_failure_can_be_recorded_and_corrected(self):
        capture_failure("task-1", "Implementa una función.", "El proveedor local no respondió.",
                        experience_log=self.events)
        with self.assertRaises(ValueError):
            review_task("task-1", verdict="works", evidence="No hay respuesta.",
                        reviewer="reviewer", experience_log=self.events)
        review_task("task-1", verdict="failed", evidence="El proveedor no respondió.",
                    reviewer="reviewer", correction="Reintentar con timeout controlado.",
                    experience_log=self.events)
        approve_task("task-1", reviewer="curator", evidence="La corrección fue comprobada.",
                     experience_log=self.events)
        export_approved_to_dataset(dataset=self.dataset, experience_log=self.events)
        item = json.loads(self.dataset.read_text(encoding="utf-8"))
        self.assertEqual(item["outcome"], "failed")
        self.assertIn("ejecución falló", item["rejected_response"].lower())
        self.assertEqual(load_dataset(self.dataset)[0]["quality_status"], "approved")
        preference_path = self.root / "preferences.jsonl"
        result = export_preference_dataset(self.dataset, preference_path)
        self.assertEqual(result["exported_pairs"], 1)
        pair = json.loads(preference_path.read_text(encoding="utf-8"))
        self.assertIn("chosen", pair)
        self.assertIn("rejected", pair)

    def test_failed_experience_requires_correction(self):
        capture_task("task-1", task_log=self.tasks, experience_log=self.events)
        with self.assertRaises(ValueError):
            review_task("task-1", verdict="failed", evidence="Falló la prueba.",
                        reviewer="reviewer", experience_log=self.events)
        review_task("task-1", verdict="failed", evidence="La prueba de acceso cruzado falló.",
                    reviewer="reviewer", correction="La autorización debe comprobar el propietario.",
                    experience_log=self.events)
        approve_task("task-1", reviewer="curator", evidence="Corrección validada.",
                     experience_log=self.events)
        export_approved_to_dataset(dataset=self.dataset, experience_log=self.events)
        item = json.loads(self.dataset.read_text(encoding="utf-8"))
        self.assertEqual(item["outcome"], "failed")
        self.assertIn("propietario", item["messages"][-1]["content"])
        self.assertIn("parece correcta", item["rejected_response"])


if __name__ == "__main__":
    unittest.main()
