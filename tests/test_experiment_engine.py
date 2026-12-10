import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import experiment_engine as engine
import safe_io


class ExperimentEngineTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.project = self.root / "repo"
        self.project.mkdir(mode=0o700)
        (self.project / "tests").mkdir(mode=0o700)
        self.test_file = self.project / "tests" / "test_sample.py"
        self.test_file.write_text(
            "import unittest\\nclass SampleTests(unittest.TestCase):\\n"
            "    def test_ok(self): self.assertTrue(True)\\n",
            encoding="utf-8",
        )
        os.chmod(self.test_file, 0o600)
        self.sandbox_runner = self.project / "sandbox_runner.py"
        self.sandbox_runner.write_text("# trusted test stub\\n", encoding="utf-8")
        os.chmod(self.sandbox_runner, 0o600)
        self.allowlist = self.root / "tool-allowlist.json"
        self.allowlist.write_text('{"schema_version":1,"tools":{}}', encoding="utf-8")
        os.chmod(self.allowlist, 0o600)
        self.project_patch = patch.object(engine, "PROJECT", self.project)
        self.project_patch.start()
        self.environment_patch = patch.dict(
            os.environ,
            {
                "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
                "HOME": "/tmp",
                "CYBER_AI_TOOL_ALLOWLIST_PATH": str(self.allowlist),
                "CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY": "k" * 64,
                "CYBER_AI_EXPERIMENT_SANDBOX_IMAGE": "cyber-ai-tool-sandbox:ci",
            },
            clear=True,
        )
        self.environment_patch.start()
        self.patches = [
            patch.object(engine.evidence_graph, "create_session", return_value="session-1"),
            patch.object(engine.evidence_graph, "add_node", return_value="hypothesis-node"),
            patch.object(engine.evidence_graph, "add_edge", return_value="edge-1"),
            patch.object(
                engine,
                "store_evidence",
                return_value={"node_id": "evidence-node", "block_id": "block-1"},
            ),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.environment_patch.stop()
        self.project_patch.stop()
        self.temporary.cleanup()

    def make_tool_evidence(self, *, status="completed", return_code=0):
        target_hash = hashlib.sha256(self.test_file.read_bytes()).hexdigest()
        tool_hash = "a" * 64
        output = "Ran 1 test in 0.001s\\nOK\\n"
        return {
            "status": status,
            "tool": "unittest",
            "target": "/workspace/tests/test_sample.py",
            "return_code": return_code,
            "tool_reported_success": return_code == 0,
            "output_capture_complete": True,
            "output_truncated": False,
            "output_limit_exceeded": False,
            "output_limit_termination_failed": False,
            "target_modified": False,
            "target_sha256": target_hash,
            "target_sha256_after": target_hash,
            "tool_binary_modified": False,
            "tool_binary_sha256": tool_hash,
            "tool_binary_sha256_after": tool_hash,
            "stdout": output,
            "stdout_sha256": hashlib.sha256(output.encode()).hexdigest(),
            "stdout_bytes": len(output.encode()),
            "stdout_truncated": False,
            "stderr": "",
            "stderr_sha256": hashlib.sha256(b"").hexdigest(),
            "stderr_bytes": 0,
            "stderr_truncated": False,
        }

    def fake_runner(self, command, **kwargs):
        evidence_dir = Path(command[command.index("--evidence-dir") + 1])
        safe_io.ensure_private_directory(evidence_dir, create=True)
        evidence = self.make_tool_evidence()
        safe_io.atomic_write_text(
            evidence_dir / "tool-evidence.json",
            json.dumps(evidence, sort_keys=True),
        )
        output = {**evidence, "evidence_file": "/evidence/tool-evidence.json"}
        return {
            "returncode": 0,
            "stdout": json.dumps(output),
            "stderr": "",
            "timed_out": False,
            "output_capture_complete": True,
            "output_truncated": False,
        }

    def test_build_plan_uses_only_hardened_unittest_runner(self):
        plan = engine.build_plan("Verificar contrato", "tests/test_sample.py")
        self.assertEqual(plan["execution_mode"], "hardened_docker_sandbox")
        self.assertIn("--tool", plan["command"])
        self.assertEqual(plan["command"][plan["command"].index("--tool") + 1], "unittest")
        self.assertNotIn("--execute", plan["command"])
        self.assertFalse(plan["weights_modified"])

    def test_execution_is_opt_in(self):
        with patch.object(engine, "run_bounded_process") as runner:
            result = engine.run_experiment(
                hypothesis="Verificar contrato",
                test_path="tests/test_sample.py",
                execute=False,
            )
        runner.assert_not_called()
        self.assertEqual(result["status"], "planned")
        self.assertFalse(result["executed"])

    def test_success_requires_complete_signed_sandbox_evidence(self):
        with patch.object(engine, "run_bounded_process", side_effect=self.fake_runner) as runner:
            result = engine.run_experiment(
                hypothesis="Verificar contrato",
                test_path="tests/test_sample.py",
                timeout=30,
                execute=True,
                agent="NEXO",
            )
        self.assertEqual(result["status"], "passed")
        self.assertTrue(result["executed"])
        self.assertEqual(result["agent"], "NEXO")
        self.assertFalse(result["weights_modified"])
        self.assertEqual(result["sandbox_execution"]["tool"], "unittest")
        self.assertEqual(result["sandbox_execution"]["mode"], "hardened_docker_sandbox")
        self.assertTrue((self.project / result["sandbox_execution"]["evidence_ref"]).is_file())
        self.assertTrue((self.project / result["report_path"]).is_file())
        command = runner.call_args.args[0]
        self.assertIn("--execute", command)
        self.assertIn("--evidence-dir", command)

    def test_failed_test_is_not_reported_as_passed(self):
        def failed_runner(command, **kwargs):
            evidence_dir = Path(command[command.index("--evidence-dir") + 1])
            safe_io.ensure_private_directory(evidence_dir, create=True)
            evidence = self.make_tool_evidence(status="failed", return_code=1)
            safe_io.atomic_write_text(
                evidence_dir / "tool-evidence.json",
                json.dumps(evidence, sort_keys=True),
            )
            output = {**evidence, "evidence_file": "/evidence/tool-evidence.json"}
            return {
                "returncode": 1,
                "stdout": json.dumps(output),
                "stderr": "",
                "timed_out": False,
                "output_capture_complete": True,
                "output_truncated": False,
            }

        with patch.object(engine, "run_bounded_process", side_effect=failed_runner):
            result = engine.run_experiment(
                hypothesis="Verificar contrato",
                test_path="tests/test_sample.py",
                execute=True,
            )
        self.assertEqual(result["status"], "failed")
        self.assertFalse(result["weights_modified"])

    def test_timeout_is_not_verified(self):
        with patch.object(
            engine,
            "run_bounded_process",
            return_value={
                "returncode": -1,
                "stdout": "",
                "stderr": "",
                "timed_out": True,
                "output_capture_complete": True,
                "output_truncated": False,
            },
        ):
            result = engine.run_experiment(
                hypothesis="Verificar contrato",
                test_path="tests/test_sample.py",
                execute=True,
            )
        self.assertEqual(result["status"], "timeout")
        self.assertIsNone(result["sandbox_execution"]["evidence_ref"])

    def test_execution_requires_signed_allowlist(self):
        with patch.dict(
            os.environ,
            {
                "PATH": "/usr/bin:/bin",
                "HOME": "/tmp",
                "CYBER_AI_EXPERIMENT_SANDBOX_IMAGE": "cyber-ai-tool-sandbox:ci",
            },
            clear=True,
        ):
            with self.assertRaises(ValueError):
                engine.run_experiment(
                    hypothesis="Verificar contrato",
                    test_path="tests/test_sample.py",
                    execute=True,
                )

    def test_rejects_path_traversal_and_symlink_targets(self):
        with self.assertRaises(ValueError):
            engine.validate_test_path("../outside/test_bad.py")
        outside = self.root / "outside.py"
        outside.write_text("print('not a test')", encoding="utf-8")
        os.chmod(outside, 0o600)
        link = self.project / "tests" / "test_link.py"
        link.symlink_to(outside)
        with self.assertRaises(ValueError):
            engine.validate_test_path("tests/test_link.py")

    def test_rejects_invalid_timeout(self):
        with self.assertRaises(ValueError):
            engine.build_plan("Valid hypothesis", "tests/test_sample.py", timeout=0)


if __name__ == "__main__":
    unittest.main()
