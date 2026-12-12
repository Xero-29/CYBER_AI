import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import autonomous_research as research


class AutonomousResearchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.policy_path = self.root / "policy.json"
        self.db_path = self.root / "queue.sqlite3"
        self.policy = {
            "schema_version": 1,
            "enabled": False,
            "max_tasks_per_day": 2,
            "max_results_per_task": 3,
            "max_runtime_seconds": 300,
            "max_concurrent_tasks": 1,
            "max_attempts": 2,
            "minimum_free_disk_bytes": 1,
            "database_path": str(self.db_path),
            "allow_recursive_crawling": False,
            "allow_automatic_model_weight_updates": False,
        }

    def tearDown(self):
        self.temp.cleanup()

    def test_policy_rejects_nonpositive_budget(self):
        path = self.policy_path
        self.policy["max_tasks_per_day"] = 0
        path.write_text(json.dumps(self.policy), encoding="utf-8")
        with self.assertRaises(ValueError):
            research.load_policy(path)

    def test_policy_rejects_recursive_crawling(self):
        self.policy["allow_recursive_crawling"] = True
        self.policy_path.write_text(json.dumps(self.policy), encoding="utf-8")
        with self.assertRaises(ValueError):
            research.load_policy(self.policy_path)

    def test_enqueue_and_list(self):
        task_id = research.enqueue(self.policy, "NIST SP 800-53", topic_id="FND-0101")
        tasks = research.list_tasks(self.policy)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["task_id"], task_id)
        self.assertEqual(tasks[0]["status"], "pending")

    def test_enqueue_rejects_empty_or_oversized_query(self):
        for query in (" ", "x" * 1001):
            with self.assertRaises(ValueError):
                research.enqueue(self.policy, query)

    def test_worker_is_disabled_by_default(self):
        result = research.run_once(self.policy)
        self.assertEqual(result["status"], "disabled")
        self.assertEqual(research.list_tasks(self.policy), [])

    def test_claim_requires_enabled_policy(self):
        research.enqueue(self.policy, "CISA guidance")
        self.assertIsNone(research.claim_next(self.policy))

    def test_claims_one_task_when_enabled(self):
        task_id = research.enqueue(self.policy, "CISA guidance")
        self.policy["enabled"] = True
        claimed = research.claim_next(self.policy)
        self.assertEqual(claimed["task_id"], task_id)
        self.assertEqual(claimed["status"], "running")
        self.assertEqual(research.claim_next(self.policy), None)

    def test_finish_only_accepts_running_task(self):
        task_id = research.enqueue(self.policy, "CISA guidance")
        with self.assertRaises(RuntimeError):
            research.finish_task(self.policy, task_id, "a.md", "a.json")

    def test_only_one_running_task_is_allowed(self):
        first = research.enqueue(self.policy, "first")
        research.enqueue(self.policy, "second")
        self.policy["enabled"] = True
        claimed = research.claim_next(self.policy)
        self.assertEqual(claimed["task_id"], first)
        self.assertIsNone(research.claim_next(self.policy))

    def test_failed_task_can_be_retried_within_budget(self):
        task_id = research.enqueue(self.policy, "retry me")
        self.policy["enabled"] = True
        research.claim_next(self.policy)
        research.fail_task(self.policy, task_id, "temporary network error", max_attempts=2)
        task = research.list_tasks(self.policy)[0]
        self.assertEqual(task["status"], "pending")
        claimed = research.claim_next(self.policy)
        self.assertEqual(claimed["task_id"], task_id)
        research.fail_task(self.policy, task_id, "second failure", max_attempts=2)
        self.assertEqual(research.list_tasks(self.policy)[0]["status"], "failed")

    def test_failed_task_cannot_be_finished(self):
        task_id = research.enqueue(self.policy, "CISA guidance")
        self.policy["enabled"] = True
        research.claim_next(self.policy)
        research.fail_task(self.policy, task_id, "network timeout")
        with self.assertRaises(RuntimeError):
            research.finish_task(self.policy, task_id, {}, "a.md", "a.json")

    def test_worker_publishes_only_pending_review_report(self):
        task_id = research.enqueue(self.policy, "NIST guidance")
        self.policy["enabled"] = True
        report = {"results": [{"url": "https://csrc.nist.gov"}]}
        with patch("web_research.search_web", return_value=report), patch(
            "web_research.write_report", return_value=("report.md", "report.json")
        ), patch("experience_recorder.record_task_event", side_effect=[
            {"event_id": "start-event"}, {"event_id": "finish-event"}
        ]) as recorder:
            result = research.run_once(self.policy)
        self.assertEqual(recorder.call_count, 2)
        self.assertEqual(recorder.call_args_list[0].kwargs["status"], "started")
        self.assertEqual(recorder.call_args_list[1].kwargs["status"], "completed")
        self.assertEqual(result["status"], "awaiting_review")
        task = research.list_tasks(self.policy)[0]
        self.assertEqual(task["task_id"], task_id)
        self.assertEqual(task["status"], "awaiting_review")
        self.assertEqual(task["report_json"], "report.json")


if __name__ == "__main__":
    unittest.main()
