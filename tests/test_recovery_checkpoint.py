"""Cold tests for durable recovery checkpoints and the model-unload gate."""
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path

from recovery_checkpoint import (
    RecoveryCheckpointError,
    checkpoint_before_unload,
    load_recovery_checkpoint,
    mark_active_model_dirty,
    register_active_model,
    save_recovery_checkpoint,
    unregister_active_model,
)


def payload(task_id="task-001", model="qwen:test"):
    return {
        "task_id": task_id,
        "objective": "Recover the original task without losing state.",
        "context": {"system": "system context", "retrieved": ["knowledge ref"]},
        "messages": [
            {"role": "system", "content": "system context"},
            {"role": "user", "content": "original request"},
            {"role": "assistant", "content": "partial result"},
        ],
        "plan": {"steps": ["inspect", "implement", "verify"], "current": "verify"},
        "decisions": {"last_completed": "implement", "next_action": "run regression"},
        "files": [{"path": "src/module.py", "sha256": "abc"}],
        "results": {"partial_output": "partial result", "tests": []},
        "pending": ["run regression"],
        "metadata": {"model": model, "agent": "FORJA", "provider": "ollama"},
    }


class RecoveryCheckpointTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "private-checkpoints"

    def test_round_trip_persists_complete_state_and_verifies_hash(self):
        original = payload()
        saved = save_recovery_checkpoint("task-001", original, root=self.root)
        self.assertTrue(saved["verified"])
        restored = load_recovery_checkpoint("task-001", root=self.root)
        self.assertEqual(restored["payload"], original)
        self.assertEqual(restored["sha256"], saved["sha256"])

    def test_checkpoint_files_are_private_on_posix(self):
        if os.name != "posix":
            self.skipTest("POSIX permissions only")
        saved = save_recovery_checkpoint("task-001", payload(), root=self.root)
        self.assertEqual(stat.S_IMODE(Path(saved["path"]).stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(self.root.stat().st_mode), 0o700)

    def test_tampering_is_detected(self):
        saved = save_recovery_checkpoint("task-001", payload(), root=self.root)
        path = Path(saved["path"])
        envelope = json.loads(path.read_text(encoding="utf-8"))
        envelope["payload"]["results"]["partial_output"] = "tampered"
        path.write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaises(RecoveryCheckpointError):
            load_recovery_checkpoint("task-001", root=self.root)

    def test_missing_required_state_is_rejected(self):
        incomplete = payload()
        del incomplete["messages"]
        with self.assertRaises(RecoveryCheckpointError):
            save_recovery_checkpoint("task-001", incomplete, root=self.root)

    def test_task_id_path_traversal_is_rejected(self):
        with self.assertRaises(RecoveryCheckpointError):
            save_recovery_checkpoint("../escape", payload("../escape"), root=self.root)

    def test_unload_is_blocked_when_active_model_has_no_checkpoint(self):
        with self.assertRaises(RecoveryCheckpointError):
            checkpoint_before_unload(["unknown:model"], "target:model", root=self.root)

    def test_unload_is_allowed_only_after_checkpoint_and_registry_verification(self):
        saved = save_recovery_checkpoint("task-001", payload(), root=self.root)
        register_active_model("qwen:test", "task-001", saved["sha256"], root=self.root)
        verified = checkpoint_before_unload(
            ["qwen:test", "target:model"], "target:model", root=self.root
        )
        self.assertEqual(verified[0]["task_id"], "task-001")
        unregister_active_model("qwen:test", root=self.root)
        self.assertEqual(
            checkpoint_before_unload(["target:model"], "target:model", root=self.root),
            [],
        )

    def test_dirty_model_is_not_unloaded_after_uncheckpointed_generation(self):
        saved = save_recovery_checkpoint("task-001", payload(), root=self.root)
        register_active_model("qwen:test", "task-001", saved["sha256"], root=self.root)
        mark_active_model_dirty("qwen:test", "task-001", root=self.root)
        with self.assertRaises(RecoveryCheckpointError):
            checkpoint_before_unload(["qwen:test"], "target:model", root=self.root)

    def test_checkpoint_saved_before_registry_crash_reconciles_dirty_state(self):
        original = payload()
        saved = save_recovery_checkpoint("task-001", original, root=self.root)
        register_active_model("qwen:test", "task-001", saved["sha256"], root=self.root)
        mark_active_model_dirty("qwen:test", "task-001", root=self.root)

        updated = payload()
        updated["results"]["partial_output"] = "new response safely persisted"
        save_recovery_checkpoint("task-001", updated, root=self.root)

        verified = checkpoint_before_unload(
            ["qwen:test"], "target:model", root=self.root
        )
        self.assertEqual(verified[0]["sha256"], load_recovery_checkpoint(
            "task-001", root=self.root
        )["sha256"])

    def test_generation_cannot_be_marked_dirty_without_a_valid_checkpoint(self):
        with self.assertRaises(RecoveryCheckpointError):
            mark_active_model_dirty("qwen:test", "task-001", root=self.root)

    def test_registry_hash_mismatch_blocks_unload(self):
        saved = save_recovery_checkpoint("task-001", payload(), root=self.root)
        register_active_model("qwen:test", "task-001", saved["sha256"], root=self.root)
        registry = self.root / "active_models.json"
        envelope = json.loads(registry.read_text(encoding="utf-8"))
        envelope["models"]["qwen:test"]["sha256"] = "0" * 64
        registry.write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaises(RecoveryCheckpointError):
            checkpoint_before_unload(["qwen:test"], "target:model", root=self.root)


    def test_dirty_previous_task_cannot_be_replaced_by_new_task(self):
        first = save_recovery_checkpoint(
            "task-001", payload("task-001"), root=self.root
        )
        register_active_model(
            "qwen:test", "task-001", first["sha256"], root=self.root
        )
        mark_active_model_dirty("qwen:test", "task-001", root=self.root)

        second = save_recovery_checkpoint(
            "task-002", payload("task-002"), root=self.root
        )
        with self.assertRaisesRegex(
            RecoveryCheckpointError, "generación sin checkpoint confirmado"
        ):
            register_active_model(
                "qwen:test", "task-002", second["sha256"], root=self.root
            )

        with self.assertRaises(RecoveryCheckpointError):
            checkpoint_before_unload(
                ["qwen:test"], "target:model", root=self.root
            )

    def test_clean_previous_task_can_be_replaced_after_checkpoint_verification(self):
        first = save_recovery_checkpoint(
            "task-001", payload("task-001"), root=self.root
        )
        register_active_model(
            "qwen:test", "task-001", first["sha256"], root=self.root
        )
        second = save_recovery_checkpoint(
            "task-002", payload("task-002"), root=self.root
        )

        register_active_model(
            "qwen:test", "task-002", second["sha256"], root=self.root
        )
        verified = checkpoint_before_unload(
            ["qwen:test"], "target:model", root=self.root
        )
        self.assertEqual(verified[0]["task_id"], "task-002")
        self.assertEqual(
            load_recovery_checkpoint("task-001", root=self.root)["sha256"],
            first["sha256"],
        )


    def test_dirty_same_task_requires_a_new_checkpoint_before_registry_can_be_cleaned(self):
        saved = save_recovery_checkpoint(
            "task-001", payload("task-001"), root=self.root
        )
        register_active_model(
            "qwen:test", "task-001", saved["sha256"], root=self.root
        )
        mark_active_model_dirty("qwen:test", "task-001", root=self.root)

        with self.assertRaisesRegex(
            RecoveryCheckpointError, "generación sin checkpoint confirmado"
        ):
            register_active_model(
                "qwen:test", "task-001", saved["sha256"], root=self.root
            )

        updated_payload = payload("task-001")
        updated_payload["results"]["partial_output"] = "response persisted"
        updated = save_recovery_checkpoint(
            "task-001", updated_payload, root=self.root
        )
        register_active_model(
            "qwen:test", "task-001", updated["sha256"], root=self.root
        )
        verified = checkpoint_before_unload(
            ["qwen:test"], "target:model", root=self.root
        )
        self.assertEqual(verified[0]["sha256"], updated["sha256"])


    def test_confirmed_new_checkpoint_allows_replacing_dirty_previous_task(self):
        first = save_recovery_checkpoint(
            "task-001", payload("task-001"), root=self.root
        )
        register_active_model(
            "qwen:test", "task-001", first["sha256"], root=self.root
        )
        mark_active_model_dirty("qwen:test", "task-001", root=self.root)

        updated_payload = payload("task-001")
        updated_payload["results"]["partial_output"] = "response safely persisted"
        updated = save_recovery_checkpoint(
            "task-001", updated_payload, root=self.root
        )
        second = save_recovery_checkpoint(
            "task-002", payload("task-002"), root=self.root
        )

        register_active_model(
            "qwen:test", "task-002", second["sha256"], root=self.root
        )
        verified = checkpoint_before_unload(
            ["qwen:test"], "target:model", root=self.root
        )
        self.assertEqual(verified[0]["task_id"], "task-002")
        self.assertEqual(
            load_recovery_checkpoint("task-001", root=self.root)["sha256"],
            updated["sha256"],
        )


if __name__ == "__main__":
    unittest.main()
