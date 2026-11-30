import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from isolated_tool_runner import run_isolated_tool, _docker_image_id
from tool_allowlist import sign_tool_allowlist


def capture(stdout="", stderr="", returncode=0, timed_out=False, truncated=False):
    import hashlib
    return {
        "returncode": returncode,
        "stdout": stdout,
        "stderr": stderr,
        "timed_out": timed_out,
        "output_capture_complete": True,
        "output_truncated": truncated,
        "stdout_sha256": hashlib.sha256(stdout.encode()).hexdigest(),
        "stderr_sha256": hashlib.sha256(stderr.encode()).hexdigest(),
        "stdout_bytes": len(stdout.encode()),
        "stderr_bytes": len(stderr.encode()),
        "stdout_truncated": truncated,
        "stderr_truncated": False,
        "process_group_isolation_enforced": True,
        "process_tree_isolation_enforced": False,
    }


class IsolatedToolRunnerTests(unittest.TestCase):
    def test_yara_runs_in_networkless_readonly_container(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "sample.bin"
            target.write_bytes(b"sample")
            rules = root / "rules.yar"
            rules.write_text("rule sample { condition: true }", encoding="utf-8")
            with (
                patch("isolated_tool_runner.shutil.which", return_value="/usr/bin/docker"),
                patch(
                    "isolated_tool_runner.hash_executable",
                    return_value={"resolved_path": "/usr/bin/docker", "sha256": "b" * 64},
                ),
                patch("isolated_tool_runner.verify_tool_allowed", return_value={"enforced": True}),
                patch(
                    "isolated_tool_runner.run_bounded_process",
                    side_effect=[
                        capture(stdout="sha256:" + "a" * 64),
                        capture(stdout="sample output"),
                    ],
                ) as run,
            ):
                evidence = run_isolated_tool(
                    "yara", str(target), config_path=str(rules), allow_external=True
                )
            command = run.call_args_list[1].args[0]
            self.assertIn("--network=none", command)
            self.assertIn("--read-only", command)
            self.assertIn("--cap-drop=ALL", command)
            self.assertIn("--security-opt=no-new-privileges", command)
            self.assertIn("--pids-limit=64", command)
            self.assertFalse(any("docker.sock" in arg for arg in command))
            self.assertTrue(any(arg.endswith(",readonly") for arg in command))
            self.assertTrue(evidence["network_isolation_enforced"])
            self.assertEqual(evidence["status"], "completed")
            self.assertEqual(evidence["tool_binary_sha256"], "b" * 64)
            self.assertEqual(evidence["analysis_image_sha256"], "a" * 64)
            self.assertTrue(evidence["output_capture_complete"])

    def test_unknown_tools_are_rejected(self):
        with self.assertRaises(Exception):
            run_isolated_tool("shell", "/tmp", allow_external=True)

    def test_timeout_kills_container_by_cidfile(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "sample.pcap"
            target.write_bytes(b"pcap")

            def fake_bounded(command, **kwargs):
                if command[1:3] == ["image", "inspect"]:
                    return capture(stdout="sha256:" + "a" * 64)
                if command[1] == "run":
                    cid_path = Path(command[command.index("--cidfile") + 1])
                    cid_path.write_text("b" * 64, encoding="ascii")
                    return capture(returncode=-9, timed_out=True)
                if command[1] == "kill":
                    return capture(stdout="b" * 64)
                if command[1] == "inspect" and command[2] == "--format":
                    return capture(stdout="false")
                raise AssertionError(command)

            with (
                patch("isolated_tool_runner.shutil.which", return_value="/usr/bin/docker"),
                patch(
                    "isolated_tool_runner.hash_executable",
                    return_value={"resolved_path": "/usr/bin/docker", "sha256": "c" * 64},
                ),
                patch("isolated_tool_runner.verify_tool_allowed", return_value={"enforced": True}),
                patch("isolated_tool_runner.run_bounded_process", side_effect=fake_bounded),
            ):
                evidence = run_isolated_tool(
                    "tshark", str(target), allow_external=True, timeout=1
                )
            self.assertEqual(evidence["status"], "timeout")
            self.assertTrue(evidence["container_termination_confirmed"])

    def test_missing_cidfile_blocks_success_after_timeout(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "sample.pcap"
            target.write_bytes(b"pcap")

            def fake_bounded(command, **kwargs):
                if command[1:3] == ["image", "inspect"]:
                    return capture(stdout="sha256:" + "a" * 64)
                if command[1] == "run":
                    return capture(returncode=-9, timed_out=True)
                raise AssertionError(command)

            with (
                patch("isolated_tool_runner.shutil.which", return_value="/usr/bin/docker"),
                patch(
                    "isolated_tool_runner.hash_executable",
                    return_value={"resolved_path": "/usr/bin/docker", "sha256": "c" * 64},
                ),
                patch("isolated_tool_runner.verify_tool_allowed", return_value={"enforced": True}),
                patch("isolated_tool_runner.run_bounded_process", side_effect=fake_bounded),
            ):
                evidence = run_isolated_tool(
                    "tshark", str(target), allow_external=True, timeout=1
                )
            self.assertEqual(evidence["status"], "isolation_error")
            self.assertFalse(evidence["tool_reported_success"])
            self.assertFalse(evidence["container_termination_confirmed"])

    @unittest.skipUnless(
        os.environ.get("CYBER_AI_RUN_DOCKER_SANDBOX_TESTS") == "1",
        "Docker sandbox integration is enabled only in the Docker CI job.",
    )
    def test_real_yara_execution_in_hardened_docker_image(self):
        docker = __import__("shutil").which("docker")
        self.assertTrue(docker)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "samples"
            target.mkdir()
            (target / "sample.bin").write_bytes(b"sample-data")
            rules = root / "rules.yar"
            rules.write_text(
                'rule cyber_ai_test { strings: $sample = "sample-data" condition: $sample }',
                encoding="utf-8",
            )
            image = os.environ.get(
                "CYBER_AI_ANALYSIS_SANDBOX_IMAGE", "cyber-ai-analysis-sandbox:1.0"
            )
            image_id = _docker_image_id(docker, image)
            from binary_integrity import hash_executable
            docker_sha = hash_executable(docker)["sha256"]
            key = "integration-test-key-material-32-bytes-minimum"
            allowlist = sign_tool_allowlist(
                {
                    "docker": {"sha256": docker_sha},
                    "yara": {"sha256": image_id},
                },
                key.encode(),
            )
            allowlist_path = root / "tool-allowlist.json"
            allowlist_path.write_text(json.dumps(allowlist), encoding="utf-8")
            allowlist_path.chmod(0o600)
            with patch.dict(os.environ, {
                "CYBER_AI_TOOL_ALLOWLIST_PATH": str(allowlist_path),
                "CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY": key,
                "CYBER_AI_TOOL_ALLOWLIST_REQUIRED": "1",
                "CYBER_AI_ANALYSIS_SANDBOX_IMAGE": image,
            }, clear=False):
                evidence = run_isolated_tool(
                    "yara", str(target), config_path=str(rules),
                    allow_external=True, timeout=30,
                )
            self.assertEqual(evidence["status"], "completed", evidence.get("stderr"))
            self.assertTrue(evidence["network_isolation_enforced"])
            self.assertIn("cyber_ai_test", evidence["stdout"])


if __name__ == "__main__":
    unittest.main()
