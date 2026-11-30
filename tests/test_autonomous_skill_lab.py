import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import autonomous_skill_lab as lab


class AutonomousSkillLabTests(unittest.TestCase):
    def valid_files(self):
        return {
            "Cargo.toml": '[package]\nname = "safe-lab"\nversion = "0.1.0"\nedition = "2021"\n',
            "src/main.rs": '#[test]\nfn arithmetic_is_checked() { assert_eq!(2usize.checked_add(2), Some(4)); }\nfn main() {}\n',
        }

    def test_json_must_be_object(self):
        with self.assertRaises(lab.LabError):
            lab._json_object('["not", "an", "object"]')

    def test_accepts_minimal_dependency_free_rust_project(self):
        result = lab.validate_generated_files(self.valid_files())
        self.assertIn("Cargo.toml", result)
        self.assertIn("src/main.rs", result)

    def test_rejects_path_traversal_and_unapproved_files(self):
        files = self.valid_files()
        files["../../outside.txt"] = "no"
        with self.assertRaisesRegex(lab.LabError, "allowlist"):
            lab.validate_generated_files(files)

    def test_rejects_dependencies_and_build_scripts(self):
        for addition in (
            '\n[dependencies]\nserde = "1"\n',
            '\nbuild = "build.rs"\n',
        ):
            files = self.valid_files()
            files["Cargo.toml"] += addition
            with self.subTest(addition=addition), self.assertRaises(lab.LabError):
                lab.validate_generated_files(files)

    def test_rejects_oversized_or_empty_files(self):
        files = self.valid_files()
        files["src/main.rs"] = "x" * (lab.MAX_FILE_BYTES + 1)
        with self.assertRaisesRegex(lab.LabError, "grande"):
            lab.validate_generated_files(files)
        files["src/main.rs"] = ""
        with self.assertRaises(lab.LabError):
            lab.validate_generated_files(files)

    def test_docker_command_has_isolation_and_no_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            command = lab.build_docker_command(tmp, timeout=90)
        for flag in ("--network=none", "--read-only", "--cap-drop=ALL",
                     "--security-opt=no-new-privileges:true", "--pids-limit=96",
                     "--memory=1g", "--cpus=2"):
            self.assertIn(flag, command)
        self.assertIn("CARGO_NET_OFFLINE=true", command)
        self.assertIn("/tmp:rw,nosuid,nodev,exec,size=512m", command)
        user_flag = next(item for item in command if item.startswith("--user="))
        self.assertNotEqual(user_flag, "--user=0:0")
        self.assertEqual(command[-4:], ["test", "--offline", "--manifest-path", "/workspace/Cargo.toml"])

    def test_docker_command_rejects_bad_timeout_and_image(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(lab.LabError):
                lab.build_docker_command(tmp, timeout=0)
            with self.assertRaises(lab.LabError):
                lab.build_docker_command(tmp, image="bad image")

    def test_ollama_url_is_loopback_only(self):
        with patch.object(lab.urllib.request, "urlopen") as open_url:
            with self.assertRaisesRegex(lab.LabError, "loopback"):
                lab.ollama_chat("model", [], base_url="http://example.com:11434")
            open_url.assert_not_called()

    def test_learning_cycle_retries_and_keeps_skill_as_candidate(self):
        plan = {"objective": "safe demonstration"}
        execution = {
            "files": self.valid_files(),
            "procedure": ["write project", "cargo test"],
            "expected_result": "tests pass",
        }
        failed = {"status": "failed", "return_code": 101, "stderr": "test failed"}
        passed = {"status": "passed", "return_code": 0, "stdout": "1 passed"}
        with patch.object(lab, "_ask_json", side_effect=[plan, execution, plan, execution]), \
             patch.object(lab, "run_rust_lab", side_effect=[failed, passed]):
            result = lab.run_learning_cycle(
                "Prueba Rust", max_rounds=2, docker_bin="docker"
            )
        self.assertEqual(result["status"], "passed")
        self.assertEqual(len(result["attempts"]), 2)
        self.assertEqual(result["skill_candidate"]["status"], "candidate_only")

    def test_rejects_nested_dependency_tables_and_invalid_toml(self):
        files = self.valid_files()
        files["Cargo.toml"] += "\n[target.'cfg(unix)'.dependencies]\nserde = \"1\"\n"
        with self.assertRaisesRegex(lab.LabError, "dependencias"):
            lab.validate_generated_files(files)

        files = self.valid_files()
        files["Cargo.toml"] = '[package]\nname = "broken"\nversion =\n'
        with self.assertRaisesRegex(lab.LabError, "TOML válido"):
            lab.validate_generated_files(files)

    def test_requires_complete_package_manifest(self):
        files = self.valid_files()
        files["Cargo.toml"] = '[workspace]\nmembers = []\n'
        with self.assertRaisesRegex(lab.LabError, "sección \\[package\\]"):
            lab.validate_generated_files(files)

    def test_docker_command_uses_configured_binary(self):
        with tempfile.TemporaryDirectory() as tmp:
            command = lab.build_docker_command(tmp, docker_bin="/usr/bin/podman")
        self.assertEqual(command[0], "/usr/bin/podman")

    def test_ollama_chat_streams_json_and_requests_model_unload(self):
        events = [
            {"message": {"content": "{\"ok\":"}, "done": False},
            {"message": {"content": "true}"}, "done": False},
            {"done": True, "done_reason": "stop"},
        ]
        stream = [json.dumps(event).encode() + b"\n" for event in events]
        with patch.object(lab.urllib.request, "urlopen") as open_url:
            open_url.return_value.__enter__.return_value.__iter__.return_value = iter(stream)
            self.assertEqual(lab.ollama_chat("test-model", []), '{"ok":true}')
        body = json.loads(open_url.call_args.args[0].data.decode())
        self.assertEqual(body["keep_alive"], 0)
        self.assertEqual(body["format"], "json")
        self.assertTrue(body["stream"])
        self.assertEqual(body["options"]["num_predict"], lab.DEFAULT_MAX_TOKENS)
        self.assertNotIn("think", body)

    def test_ollama_chat_enforces_token_budget_and_total_deadline(self):
        event = json.dumps({"message": {"content": "{}"}, "done": False}).encode() + b"\\n"
        done_event = json.dumps({"done": True}).encode() + b"\\n"
        with patch.object(lab.urllib.request, "urlopen") as open_url:
            open_url.return_value.__enter__.return_value.__iter__.return_value = iter([event, done_event])
            self.assertEqual(lab.ollama_chat("bounded", [], max_tokens=321), "{}")
        body = json.loads(open_url.call_args.args[0].data.decode())
        self.assertEqual(body["options"]["num_predict"], 321)

        with patch.object(lab.urllib.request, "urlopen") as open_url, \\
             patch.object(lab.time, "monotonic", side_effect=[0.0, 2.0]):
            open_url.return_value.__enter__.return_value.__iter__.return_value = iter([event])
            with self.assertRaisesRegex(lab.LabError, "límite total"):
                lab.ollama_chat("slow", [], timeout=1)

    def test_detects_three_identical_output_blocks(self):
        self.assertTrue(lab._has_repeated_suffix("R" * (lab.REPETITION_WINDOW * 3)))
        self.assertFalse(lab._has_repeated_suffix("R" * (lab.REPETITION_WINDOW * 2)))

    def test_ollama_chat_sets_think_only_when_requested(self):
        events = [json.dumps({"message": {"content": "{}"}, "done": False}).encode() + b"\n",
                  json.dumps({"done": True}).encode() + b"\n"]
        with patch.object(lab.urllib.request, "urlopen") as open_url:
            open_url.return_value.__enter__.return_value.__iter__.return_value = iter(events)
            self.assertEqual(lab.ollama_chat("planner", [], think=True), "{}")
        body = json.loads(open_url.call_args.args[0].data.decode())
        self.assertIs(body["think"], True)

    def test_ollama_chat_reports_http_error_body(self):
        error = lab.urllib.error.HTTPError("http://127.0.0.1:11434/api/chat", 400, "Bad Request", {}, None)
        error.read = lambda: b'{"error":"think is not supported"}'
        with patch.object(lab.urllib.request, "urlopen", side_effect=error):
            with self.assertRaisesRegex(lab.LabError, "think is not supported"):
                lab.ollama_chat("executor", [], think=True)

    def test_ask_json_error_identifies_model_and_response(self):
        with patch.object(lab, "ollama_chat", return_value="not-json"):
            with self.assertRaisesRegex(lab.LabError, "test-model.*not-json"):
                lab._ask_json("test-model", "system", "user")

    def test_skill_candidate_memory_is_persisted_and_retrieved_as_untrusted_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            memory = Path(tmp) / "skills.jsonl"
            digest = lab.persist_skill_candidate("Rust vector bounds check", ["create crate", "run cargo test"], "planner-9b", "executor-2b", memory)
            self.assertEqual(len(digest), 64)
            found = lab.load_skill_memory("Rust bounds check", memory)
            self.assertEqual(len(found), 1)
            self.assertEqual(found[0]["status"], "candidate_only")
            self.assertEqual(found[0]["candidate_sha256"], digest)
            self.assertEqual(memory.parent.stat().st_mode & 0o777, 0o700)
            self.assertEqual(memory.stat().st_mode & 0o777, 0o600)

    def test_main_persists_interrupted_run_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "interrupted.json"
            with patch.object(lab, "run_learning_cycle", side_effect=KeyboardInterrupt()), \\
                 contextlib.redirect_stdout(io.StringIO()):
                result = lab.main(["--task", "Prueba interrumpida", "--output", str(output)])
            self.assertEqual(result, 130)
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "interrupted")

    def test_failed_or_inconclusive_execution_is_not_promoted(self):
        plan = {"objective": "safe demonstration"}
        execution = {"files": self.valid_files(), "procedure": [], "expected_result": ""}
        with patch.object(lab, "_ask_json", side_effect=[plan, execution]), \
             patch.object(lab, "run_rust_lab", return_value={"status": "failed"}):
            result = lab.run_learning_cycle("Prueba Rust", max_rounds=1)
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["skill_candidate"]["status"], "not_eligible")


if __name__ == "__main__":
    unittest.main()
