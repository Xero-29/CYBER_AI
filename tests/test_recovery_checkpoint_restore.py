"""Tests that rebuild SQLite task continuity from the verified SSD checkpoint."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import agent_runner
import evidence_graph
import recovery_checkpoint


class RecoveryCheckpointRestoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.db = self.root / "evidence.sqlite3"
        self.checkpoint_root = self.root / "recovery"
        self.db_patch = patch.object(evidence_graph, "DB_PATH", self.db)
        self.root_patch = patch.object(
            recovery_checkpoint, "DEFAULT_ROOT", self.checkpoint_root
        )
        self.db_patch.start()
        self.root_patch.start()
        self.addCleanup(self.db_patch.stop)
        self.addCleanup(self.root_patch.stop)

    def write_checkpoint(self, session_id, raw_pending=False):
        payload = {
            "task_id": "restore-123",
            "objective": "Resume the original objective.",
            "context": {"effective_prompt": "complete context"},
            "messages": [
                {"role": "system", "content": "system"},
                {"role": "user", "content": "original task"},
            ],
            "plan": {
                "mode": "technical",
                "agent": "FORJA",
                "current_step": "Implement and verify",
            },
            "decisions": {
                "checkpoint_status": "running",
                "last_completed_step": "Implement",
                "next_action": "Run regression tests",
            },
            "files": [{"path": "module.py", "sha256": "abc"}],
            "results": {
                "response": "Persisted partial output",
                "response_this_run": "Persisted partial output",
                "usage": {"eval_count": 42},
                "last_raw_response": {
                    "message": {"content": "raw fragment not yet normalized"}
                },
                "raw_response_pending": raw_pending,
            },
            "pending": ["Run regression tests"],
            "metadata": {
                "session_id": session_id,
                "agent": "FORJA",
                "model": "qwen:test",
                "provider": "ollama",
                "provider_protocol": "ollama",
                "mode": "technical",
                "options": {"num_ctx": 2048},
                "saved_at": "2026-11-30T22:00:00+00:00",
                "status": "running",
            },
        }
        return recovery_checkpoint.save_recovery_checkpoint(
            "restore-123", payload
        )

    def test_missing_sqlite_checkpoint_is_rebuilt_from_ssd_state(self):
        session_id = evidence_graph.create_session("original session")
        self.write_checkpoint(session_id)

        restored = agent_runner.restore_recovery_checkpoint_to_graph("restore-123")

        self.assertEqual(restored["session_id"], session_id)
        self.assertEqual(restored["original_task"], "Resume the original objective.")
        self.assertEqual(restored["status"], "incomplete")
        self.assertEqual(restored["mode"], "technical")
        self.assertEqual(
            restored["partial_output"], "Persisted partial output"
        )
        self.assertEqual(
            restored["next_action"], "Run regression tests"
        )

    def test_unprocessed_raw_response_is_recovered_without_loss(self):
        session_id = evidence_graph.create_session("original session")
        self.write_checkpoint(session_id, raw_pending=True)

        restored = agent_runner.restore_recovery_checkpoint_to_graph("restore-123")

        self.assertEqual(
            restored["partial_output"],
            "Persisted partial outputraw fragment not yet normalized",
        )

    def test_checkpoint_from_another_session_is_rejected(self):
        original_session = evidence_graph.create_session("original")
        other_session = evidence_graph.create_session("other")
        self.write_checkpoint(original_session)

        with self.assertRaises(ValueError):
            agent_runner.restore_recovery_checkpoint_to_graph(
                "restore-123", session_id=other_session
            )

    def test_missing_original_session_is_recreated_and_checkpoint_updated(self):
        self.write_checkpoint("session-no-longer-in-sqlite")

        restored = agent_runner.restore_recovery_checkpoint_to_graph("restore-123")
        saved = recovery_checkpoint.load_recovery_checkpoint("restore-123")

        self.assertTrue(evidence_graph.get_session(restored["session_id"]))
        self.assertEqual(
            saved["payload"]["metadata"]["session_id"], restored["session_id"]
        )
        self.assertEqual(restored["status"], "incomplete")


if __name__ == "__main__":
    unittest.main()
