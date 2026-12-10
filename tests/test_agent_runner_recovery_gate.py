"""Integration tests for the agent runner's fail-closed model handoff."""
import unittest
from unittest.mock import call, patch

import agent_runner
from recovery_checkpoint import RecoveryCheckpointError


class AgentRunnerRecoveryGateTests(unittest.TestCase):
    def test_unload_is_blocked_before_any_model_is_released(self):
        with (
            patch.object(
                agent_runner, "request_json",
                return_value={"models": [{"name": "previous:model"}]},
            ) as request,
            patch.object(
                agent_runner, "checkpoint_before_unload",
                side_effect=RecoveryCheckpointError("checkpoint missing"),
            ) as gate,
        ):
            with self.assertRaises(RecoveryCheckpointError):
                agent_runner.unload_other_models("next:model")

        gate.assert_called_once_with(["previous:model"], "next:model")
        request.assert_called_once_with("api/ps")

    def test_all_checkpoints_are_validated_before_first_unload(self):
        with (
            patch.object(
                agent_runner, "request_json",
                side_effect=[
                    {"models": [{"name": "first:model"}, {"name": "second:model"}]},
                    {"status": "success"},
                    {"status": "success"},
                    {"models": []},
                ],
            ) as request,
            patch.object(agent_runner, "checkpoint_before_unload") as gate,
            patch.object(agent_runner, "unregister_active_model") as unregister,
        ):
            agent_runner.unload_other_models("target:model")

        gate.assert_called_once_with(
            ["first:model", "second:model"], "target:model"
        )
        self.assertEqual(
            request.call_args_list,
            [
                call("api/ps"),
                call(
                    "api/generate",
                    {"model": "first:model", "prompt": "", "keep_alive": 0, "stream": False},
                    timeout=120,
                ),
                call(
                    "api/generate",
                    {"model": "second:model", "prompt": "", "keep_alive": 0, "stream": False},
                    timeout=120,
                ),
                call("api/ps"),
            ],
        )
        unregister.assert_has_calls([call("first:model"), call("second:model")])

    def test_registry_is_not_cleared_if_ollama_keeps_a_model_loaded(self):
        with (
            patch.object(
                agent_runner, "request_json",
                side_effect=[
                    {"models": [{"name": "previous:model"}]},
                    {"status": "success"},
                    {"models": [{"name": "previous:model"}]},
                ],
            ),
            patch.object(agent_runner, "checkpoint_before_unload"),
            patch.object(agent_runner, "unregister_active_model") as unregister,
        ):
            with self.assertRaises(RecoveryCheckpointError):
                agent_runner.unload_other_models("target:model")
        unregister.assert_not_called()

    def test_preflight_checkpoint_contains_recovery_state_before_registration(self):
        payload = {
            "task_id": "task-123",
            "session_id": "session-123",
            "original_task": "Original objective",
            "prompt": "Current prompt",
            "effective_prompt": "Context plus current prompt",
            "system": "System instructions",
            "chat_payload": {
                "messages": [
                    {"role": "system", "content": "System instructions"},
                    {"role": "user", "content": "Current prompt"},
                ]
            },
            "mode": "technical",
            "agent_name": "FORJA",
            "model": "qwen:test",
            "provider": {"name": "ollama", "protocol": "ollama"},
            "matched_skills": [{"id": "skill-1"}],
            "retrieved_knowledge": [{"source": "knowledge/a.md", "title": "A"}],
            "options": {"num_ctx": 2048},
            "status": "prepared",
            "answer": "",
            "register_active": True,
        }
        with (
            patch.object(
                agent_runner, "save_recovery_checkpoint",
                return_value={"task_id": "task-123", "sha256": "a" * 64, "verified": True},
            ) as save,
            patch.object(agent_runner, "register_active_model") as register,
        ):
            result = agent_runner.persist_model_recovery_checkpoint(**payload)

        self.assertTrue(result["verified"])
        stored = save.call_args.args[1]
        self.assertEqual(stored["objective"], "Original objective")
        self.assertEqual(stored["messages"], payload["chat_payload"]["messages"])
        self.assertEqual(stored["plan"]["mode"], "technical")
        self.assertEqual(stored["files"][0]["source"], "knowledge/a.md")
        register.assert_called_once_with("qwen:test", "task-123", "a" * 64)


if __name__ == "__main__":
    unittest.main()
