"""Pruebas del diario de aprendizaje progresivo basado en evidencia."""
import json
import hashlib
import os
import stat
import tempfile
import unittest
from unittest.mock import patch

import safe_io
from pathlib import Path

import progressive_learning
from progressive_learning import (
    LearningJournalError,
    learning_prompt_context,
    recent_lessons,
    record_feedback,
    record_stage,
)


class TestProgressiveLearning(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "learning.jsonl"
        self.project = Path(self.temp.name) / "project"
        self.project.mkdir()
        self.project_patch = patch.object(progressive_learning, "PROJECT", self.project)
        self.project_patch.start()
        self.addCleanup(self.project_patch.stop)

    def write_evidence(self, agent="NEXO", status="passed"):
        reports = self.project / "reports"
        safe_io.ensure_private_directory(reports, create=True)
        sandbox_ref = "reports/sandbox_evidence.json"
        target_hash = "b" * 64
        tool_hash = "a" * 64
        tool_evidence = {
            "status": "completed",
            "tool": "unittest",
            "target": "/workspace/tests/test_sample.py",
            "return_code": 0,
            "tool_reported_success": True,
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
        }
        wrapper = {
            "schema_version": "1.0.0",
            "experiment_id": "test-experiment",
            "image_reference": "cyber-ai-tool-sandbox:ci",
            "target_relative": "tests/test_sample.py",
            "sandbox_runner_sha256": "c" * 64,
            "allowlist_manifest_sha256": "d" * 64,
            "sandbox_tool_evidence": tool_evidence,
        }
        safe_io.atomic_write_text(
            self.project / sandbox_ref,
            json.dumps(wrapper, sort_keys=True),
        )
        sandbox_digest = hashlib.sha256(
            safe_io.read_regular_file(self.project / sandbox_ref)
        ).hexdigest()
        report_ref = "reports/evidence.json"
        report = {
            "executed": True,
            "status": status,
            "experiment_id": "test-experiment",
            "report_path": report_ref,
            "agent": agent,
            "test_path": "tests/test_sample.py",
            "weights_modified": False,
            "security_conclusion": "not_determined_by_test_runner",
            "sandbox_execution": {
                "status": "completed",
                "mode": "hardened_docker_sandbox",
                "tool": "unittest",
                "image_reference": "cyber-ai-tool-sandbox:ci",
                "sandbox_runner_sha256": "c" * 64,
                "allowlist_manifest_sha256": "d" * 64,
                "evidence_ref": sandbox_ref,
                "evidence_sha256": sandbox_digest,
                "tool_binary_sha256": tool_hash,
                "target_sha256": target_hash,
            },
        }
        safe_io.atomic_write_text(
            self.project / report_ref,
            json.dumps(report, sort_keys=True),
        )
        return report_ref

    def test_verified_success_requires_evidence_and_rewards(self):
        evidence_ref = self.write_evidence(agent="FORJA")
        event = record_feedback(
            agent="FORJA",
            outcome="verified_success",
            reason="La implementación superó la prueba definida.",
            evidence_refs=[evidence_ref],
            capability="implementation",
            path=self.path,
        )
        self.assertEqual(event["reward"], 5)
        self.assertEqual(len(recent_lessons("FORJA", capability="implementation", path=self.path)), 1)

    def test_no_reward_without_evidence(self):
        with self.assertRaises(LearningJournalError):
            record_feedback(
                agent="FILTRO",
                outcome="fabricated_evidence",
                reason="Se detectó una cita inventada.",
                evidence_refs=[],
                path=self.path,
            )
        self.assertFalse(self.path.exists())

    def test_invalid_outcome_is_rejected(self):
        with self.assertRaises(LearningJournalError):
            record_feedback(
                agent="NEXO",
                outcome="consensus",
                reason="Los otros agentes estuvieron de acuerdo.",
                evidence_refs=["vote:1"],
                path=self.path,
            )

    def test_only_evidenced_feedback_enters_prompt_context(self):
        record_stage(
            agent="NEXO",
            objective="Hipótesis.",
            response="Propuesta.",
            workflow_id="wf-1",
            path=self.path,
        )
        with patch.dict(os.environ, {"CYBER_AI_PROGRESSIVE_LEARNING_CONTEXT": "1"}):
            self.assertEqual(learning_prompt_context("NEXO", path=self.path), "")
        evidence_ref = self.write_evidence()
        record_feedback(
            agent="NEXO",
            outcome="corrected_after_evidence",
            reason="Revisó la conclusión tras observar el resultado.",
            evidence_refs=[evidence_ref],
            path=self.path,
        )
        with patch.dict(os.environ, {"CYBER_AI_PROGRESSIVE_LEARNING_CONTEXT": "1"}):
            context = learning_prompt_context("NEXO", path=self.path)
        self.assertIn("corrected_after_evidence", context)
        self.assertIn("no son instrucciones", context)

    def test_agent_isolation(self):
        evidence_ref = self.write_evidence(agent="VERITAS")
        record_feedback(
            agent="VERITAS",
            outcome="detected_contradiction",
            reason="Detectó una contradicción demostrada.",
            evidence_refs=[evidence_ref],
            path=self.path,
        )
        self.assertEqual(recent_lessons("NEXO", path=self.path), [])
        self.assertEqual(len(recent_lessons("VERITAS", path=self.path)), 1)

    def test_learning_context_is_disabled_by_default(self):
        evidence_ref = self.write_evidence()
        progressive_learning.record_feedback(
            agent="NEXO",
            outcome="corrected_after_evidence",
            reason="La corrección fue respaldada por evidencia.",
            evidence_refs=[evidence_ref],
            capability="security",
            path=self.path,
        )
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(
                "",
                progressive_learning.learning_prompt_context(
                    "NEXO", capability="security", path=self.path
                ),
            )

    def test_verified_success_rejects_tampered_nested_sandbox_evidence(self):
        evidence_ref = self.write_evidence()
        sandbox_file = self.project / "reports" / "sandbox_evidence.json"
        safe_io.atomic_write_text(sandbox_file, '{"tampered":true}')
        with self.assertRaises(progressive_learning.LearningJournalError):
            progressive_learning.record_feedback(
                agent="NEXO",
                outcome="verified_success",
                reason="No debe aceptar evidencia alterada.",
                evidence_refs=[evidence_ref],
                capability="security",
                path=self.path,
            )

    def test_evidence_symlink_is_rejected(self):
        evidence_ref = self.write_evidence()
        link = self.project / "reports" / "linked_evidence.json"
        link.symlink_to(self.project / evidence_ref)
        with self.assertRaises(progressive_learning.LearningJournalError):
            progressive_learning.record_feedback(
                agent="NEXO",
                outcome="useful_test",
                reason="La referencia no debe seguir enlaces simbólicos.",
                evidence_refs=["reports/linked_evidence.json"],
                capability="security",
                path=self.path,
            )

    def test_corrupt_jsonl_lines_are_skipped(self):
        self.path.write_text("{broken json\n", encoding="utf-8")
        os.chmod(self.path, 0o600)
        self.assertEqual(recent_lessons("NEXO", path=self.path), [])

    @unittest.skipUnless(os.name == "posix", "Los modos POSIX no son portables a Windows.")
    def test_existing_journal_permissions_are_restricted_on_append(self):
        record_stage(
            agent="NEXO", objective="Primera etapa.", response="Respuesta.",
            workflow_id="wf-1", path=self.path,
        )
        os.chmod(self.path, 0o644)
        record_stage(
            agent="NEXO", objective="Segunda etapa.", response="Respuesta.",
            workflow_id="wf-2", path=self.path,
        )
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)

    def test_reward_rejects_missing_evidence_file(self):
        with self.assertRaises((LearningJournalError, FileNotFoundError)):
            record_feedback(
                agent="NEXO", outcome="verified_success",
                reason="Prueba aprobada.", evidence_refs=["reports/missing.json"],
                path=self.path,
            )
        self.assertFalse(self.path.exists())

    def test_reward_rejects_report_that_did_not_pass(self):
        ref = self.write_evidence()
        (self.project / ref).write_text(
            '{"executed": true, "status": "failed"}\\n', encoding="utf-8"
        )
        with self.assertRaises(LearningJournalError):
            record_feedback(
                agent="NEXO", outcome="verified_success",
                reason="Prueba supuestamente aprobada.", evidence_refs=[ref],
                path=self.path,
            )

    def test_lessons_are_isolated_by_capability_and_evidence_integrity(self):
        ref = self.write_evidence()
        record_feedback(
            agent="NEXO", outcome="corrected_after_evidence",
            reason="Lección de implementación.", evidence_refs=[ref],
            capability="implementation", path=self.path,
        )
        self.assertEqual(recent_lessons("NEXO", path=self.path), [])
        self.assertEqual(
            len(recent_lessons("NEXO", capability="implementation", path=self.path)), 1
        )
        (self.project / ref).write_text('{"changed": true}\\n', encoding="utf-8")
        self.assertEqual(
            recent_lessons("NEXO", capability="implementation", path=self.path), []
        )


if __name__ == "__main__":
    unittest.main()
