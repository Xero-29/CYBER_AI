import tempfile
import unittest
from pathlib import Path

from execution_ledger import ExecutionLedger
from experience_recorder import record_task_event, evidence_reference


class ExperienceRecorderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.ledger = ExecutionLedger(Path(self.temp.name) / "ledger.sqlite3")
        self.experience = {
            "task_id": "task-001",
            "task_type": "testing",
            "playbook_id": "TEST-DEBUG",
            "playbook_version": 1,
            "goal": "Reproducir un fallo",
            "steps_attempted": [
                {"step": "reproducir", "status": "completed", "evidence_ref": "sha256:abc"}
            ],
            "tools_used": ["pytest"],
            "acceptance_results": [{"criterion": "reproduced", "passed": True}],
            "failure_class": None,
            "root_cause_status": "confirmed",
        }

    def tearDown(self):
        self.temp.cleanup()

    def test_records_structured_experience_in_existing_hash_ledger(self):
        event = record_task_event(
            namespace="testing", task="Reproducir un fallo", status="completed",
            tool="pytest", experience=self.experience, evidence={"result": "passed"},
            duration_ms=10, ledger=self.ledger,
        )
        self.assertTrue(self.ledger.verify()["valid"])
        stored = self.ledger.history(namespace="testing")[0]
        self.assertEqual(stored["metadata"]["experience"]["playbook_id"], "TEST-DEBUG")
        self.assertEqual(stored["event_id"], event["event_id"])

    def test_rejects_invalid_step_status(self):
        bad = dict(self.experience)
        bad["steps_attempted"] = [{"step": "reproducir", "status": "magic"}]
        with self.assertRaises(ValueError):
            record_task_event(
                namespace="testing", task="bad", status="completed", tool="pytest",
                experience=bad, evidence={}, duration_ms=0, ledger=self.ledger,
            )

    def test_rejects_unknown_execution_status(self):
        with self.assertRaises(ValueError):
            record_task_event(
                namespace="testing", task="bad", status="success", tool="pytest",
                experience=self.experience, evidence={}, duration_ms=0, ledger=self.ledger,
            )

    def test_evidence_reference_is_content_addressed(self):
        self.assertEqual(evidence_reference(b"abc"),
                         "sha256:ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")


if __name__ == "__main__":
    unittest.main()
