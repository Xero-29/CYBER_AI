import json
import tempfile
import unittest
from pathlib import Path

from execution_ledger import ExecutionLedger
import experience_history


class ExperienceHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.ledger = ExecutionLedger(self.root / "ledger.sqlite3")

    def tearDown(self):
        self.temp.cleanup()

    def test_playbook_catalog_has_complete_examples(self):
        catalog = experience_history.load_playbooks()
        self.assertGreaterEqual(len(catalog["playbooks"]), 10)
        for item in catalog["playbooks"]:
            self.assertTrue(item["steps"])
            self.assertTrue(item["acceptance"])
            self.assertIn("symptom", item["failure_example"])

    def test_duplicate_playbook_ids_are_rejected(self):
        path = self.root / "bad.json"
        path.write_text(json.dumps({"schema_version": 1, "playbooks": [
            {"id": "X"}, {"id": "X"}
        ]}), encoding="utf-8")
        with self.assertRaises(ValueError):
            experience_history.load_playbooks(path)

    def test_report_groups_success_and_failure_without_claiming_unvalidated_success(self):
        common = {
            "namespace": "research", "task": "run regression test",
            "tool": "pytest", "model": "local-model", "environment": "ubuntu",
        }
        self.ledger.append(**common, status="completed", evidence={"stdout": "ok"},
                           duration_ms=100, metadata={"experience": {
                               "task_type": "testing",
                               "acceptance_results": [{"criterion": "test", "passed": True}]
                           }})
        self.ledger.append(**common, status="failed", evidence={"stderr": "error"},
                           duration_ms=50, metadata={"experience": {
                               "task_type": "testing", "failure_class": "assertion"
                           }})
        report = experience_history.build_report("research", ledger=self.ledger)
        summary = report["summary_by_task_type"]["testing"]
        self.assertEqual(summary["attempts"], 2)
        self.assertEqual(summary["completed"], 1)
        self.assertEqual(summary["failed"], 1)
        self.assertEqual(summary["validated_successes"], 1)
        self.assertEqual(summary["failure_classes"]["assertion"], 1)
        self.assertTrue(report["ledger_integrity"]["valid"])

    def test_unclassified_legacy_events_remain_visible(self):
        self.ledger.append(namespace="research", task="old task", status="completed",
                           tool="legacy", evidence={}, duration_ms=0)
        report = experience_history.build_report("research", ledger=self.ledger)
        self.assertIn("unclassified", report["summary_by_task_type"])

    def test_invalid_ledger_is_rejected(self):
        class InvalidLedger:
            def verify(self):
                return {"valid": False, "reason": "test"}
        with self.assertRaises(RuntimeError):
            experience_history.build_report("research", ledger=InvalidLedger())


if __name__ == "__main__":
    unittest.main()
