import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sandbox_runner
import tool_adapters
from tool_adapters import ToolExecutionError
from sandbox_runner import SANDBOX_TOOLS


class SandboxRunnerTests(unittest.TestCase):

    def test_unittest_tool_is_rejected_outside_container_sandbox(self):
        with patch.dict("os.environ", {"CYBER_AI_SANDBOX_EXECUTION": "0"}):
            with self.assertRaises(ToolExecutionError):
                tool_adapters.run_local_tool("unittest", "tests/test_safe_io.py")

    def test_pytest_is_registered_as_container_only_tool(self):
        self.assertIn("unittest", SANDBOX_TOOLS)
        self.assertTrue(tool_adapters.TOOL_SPECS["unittest"]["requires_container_sandbox"])

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "sample.py").write_text("print('safe')", encoding="utf-8")
        self.allowlist = self.root / "allowlist.json"
        self.allowlist.write_text(
            json.dumps({"schema_version": 1, "tools": {"ruff": {"sha256": "a" * 64}},
                        "signature": "b" * 64}),
            encoding="utf-8",
        )
        self.allowlist.chmod(0o600)
        self.root_patch = patch.object(sandbox_runner, "PROJECT_ROOT", self.root)
        self.root_patch.start()
        self.adapter_root_patch = patch.object(tool_adapters, "PROJECT_ROOT", self.root)
        self.adapter_root_patch.start()

    def tearDown(self):
        self.adapter_root_patch.stop()
        self.root_patch.stop()
        self.temp.cleanup()

    def _build(self, tool="ruff", target="sample.py", evidence=None, **kwargs):
        if evidence is None:
            evidence = self.root.parent / (self.root.name + "-evidence")
        return sandbox_runner.build_docker_command(
            tool, target, evidence, docker_path="/usr/bin/docker",
            allowlist_path=self.allowlist, **kwargs,
        )

    def test_docker_command_enforces_isolation_flags_and_read_only_source(self):
        command = self._build(image="sandbox:test", timeout=60)
        joined = " ".join(command)
        for flag in (
            "--network=none", "--read-only", "--cap-drop=ALL",
            "--security-opt=no-new-privileges:true", "--pids-limit=128",
            "--memory=1g", "--cpus=2",
        ):
            self.assertIn(flag, command)
        user_flag = next(item for item in command if item.startswith("--user="))
        self.assertNotEqual(user_flag, "--user=0:0")
        self.assertIn("readonly", joined)
        self.assertIn("dst=/evidence", joined)
        self.assertIn("dst=/evidence/tool-allowlist.json,readonly", joined)
        self.assertIn("CYBER_AI_LEDGER_PATH=/evidence/execution_ledger.sqlite3", command)
        self.assertIn("CYBER_AI_TOOL_ALLOWLIST_REQUIRED=1", command)
        self.assertIn("--require-ledger", command)
        self.assertNotIn("--privileged", command)
        self.assertNotIn("/var/run/docker.sock", joined)

    def test_only_tools_bundled_in_image_are_allowed(self):
        self.assertEqual(SANDBOX_TOOLS, frozenset({"ruff", "bandit", "unittest"}))
        for tool in ("semgrep", "syft", "trivy"):
            with self.subTest(tool=tool):
                with self.assertRaises(ToolExecutionError):
                    self._build(tool=tool)

    def test_allowlist_matches_tools_installed_in_image(self):
        dockerfile = Path(sandbox_runner.__file__).parent / "sandbox" / "Dockerfile"
        content = dockerfile.read_text(encoding="utf-8")
        self.assertIn("ruff==0.14.5", content)
        self.assertIn("bandit==1.8.6", content)
        self.assertIn(
            "python:3.12-slim-bookworm@sha256:0f086103b026048cc50cb5da25ec435c023c5241a83fc44daea593377abc61c4",
            content,
        )
        self.assertEqual(SANDBOX_TOOLS, frozenset({"ruff", "bandit", "unittest"}))

    def test_ci_allowlist_enrolls_the_exact_sandbox_image(self):
        workflow = Path(sandbox_runner.__file__).parent / ".github" / "workflows" / "docker-sandbox.yml"
        content = workflow.read_text(encoding="utf-8")
        self.assertIn(
            'sandbox_image_id = _docker_image_id(', content
        )
        self.assertIn(
            'docker, "cyber-ai-tool-sandbox:ci"', content
        )
        self.assertIn(
            '"sandbox_image": {"sha256": sandbox_image_id}', content
        )

    def test_successful_execution_redacts_and_prints_captured_output(self):
        command = [
            "/usr/bin/docker", "run", "--name",
            "cyber-ai-sandbox-" + "a" * 32,
        ]
        process_result = {
            "timed_out": False, "output_truncated": False,
            "output_capture_complete": True, "returncode": 0,
            "stdout": "sandbox stdout\\n", "stderr": "sandbox stderr\\n",
        }
        stdout = io.StringIO()
        stderr = io.StringIO()
        with (
            patch.object(sandbox_runner.shutil, "which", return_value="/usr/bin/docker"),
            patch.object(
                sandbox_runner, "_prepare_runtime_allowlist",
                return_value=(
                    "/usr/bin/docker", "a" * 64, "b" * 64, "c" * 64,
                    {"schema_version": 1, "tools": {"ruff": {"sha256": "d" * 64}},
                     "signature": "e" * 64},
                ),
            ),
            patch.object(sandbox_runner, "build_docker_command", return_value=command),
            patch.object(
                sandbox_runner, "run_bounded_process", return_value=process_result
            ),
            patch.object(
                sandbox_runner, "hash_executable",
                return_value={"sha256": "a" * 64, "resolved_path": "/usr/bin/docker"},
            ),
            contextlib.redirect_stdout(stdout),
            contextlib.redirect_stderr(stderr),
        ):
            result = sandbox_runner.main([
                "--tool", "ruff", "--target", "sample.py", "--execute",
            ])
        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue(), "sandbox stdout\\n")
        self.assertEqual(stderr.getvalue(), "sandbox stderr\\n")

    def test_host_timeout_bounds_docker_process(self):
        command = [
            "/usr/bin/docker", "run", "--name",
            "cyber-ai-sandbox-" + "a" * 32,
        ]
        timeout_result = {
            "timed_out": True, "output_truncated": False,
            "output_capture_complete": True, "returncode": -1,
            "stdout": "", "stderr": "",
        }
        cleanup_result = {
            "timed_out": False, "output_truncated": False,
            "output_capture_complete": True, "returncode": 0,
            "stdout": "", "stderr": "",
        }
        with patch.object(sandbox_runner.shutil, "which", return_value="/usr/bin/docker"), \
             patch.object(
                 sandbox_runner, "_prepare_runtime_allowlist",
                 return_value=(
                     "/usr/bin/docker", "a" * 64, "b" * 64, "c" * 64,
                     {"schema_version": 1, "tools": {"ruff": {"sha256": "d" * 64}},
                      "signature": "e" * 64},
                 ),
             ), \
             patch.object(sandbox_runner, "build_docker_command", return_value=command), \
             patch.object(
                 sandbox_runner, "run_bounded_process",
                 side_effect=[timeout_result, cleanup_result, cleanup_result],
             ) as run:
            result = sandbox_runner.main([
                "--tool", "ruff", "--target", "sample.py", "--execute",
            ])
        self.assertEqual(result, 124)
        self.assertEqual(run.call_args_list[0].kwargs["timeout"], 180)
        container_name = run.call_args_list[1].args[0][2]
        self.assertRegex(container_name, r"^cyber-ai-sandbox-[0-9a-f]{32}$")
        self.assertEqual(
            run.call_args_list[2].args[0],
            ["/usr/bin/docker", "rm", "--force", container_name],
        )
        self.assertEqual(run.call_count, 3)

    def test_evidence_path_rejects_mount_delimiters(self):
        evidence = self.root.parent / (self.root.name + ",bad")
        with self.assertRaises(ToolExecutionError):
            self._build(evidence=evidence, image="sandbox:test")

    def test_network_tool_is_denied(self):
        with self.assertRaises(ToolExecutionError):
            self._build(tool="pip_audit")

    def test_invalid_timeout_is_denied(self):
        with self.assertRaises(ToolExecutionError):
            self._build(timeout=999)

    def test_target_outside_repo_is_denied(self):
        with tempfile.TemporaryDirectory() as outside:
            with self.assertRaises(ToolExecutionError):
                self._build(target=outside)


if __name__ == "__main__":
    unittest.main()
