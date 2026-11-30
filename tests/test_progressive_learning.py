"""Pruebas del diario de aprendizaje progresivo basado en evidencia."""
import json
import os
import stat
import tempfile
import unittest
from unittest.mock import patch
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

    def write_evidence(self, relative="reports/evidence.json", agent="FORJA"):
        target = self.project / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps({
            "executed": True, "status": "passed",
            "experiment_id": "test-experiment", "report_path": relative, "agent": agent,
        }) + "\n", encoding="utf-8")
        return relative

    def events(self):
        return [
            json.loads(line)
            for line in self.path.read_text(encoding="utf-8").splitlines()
        ]

    def test_unverified_stage_is_neutral_and_pending(self):
        event = record_stage(
            agent="NEXO",
            objective="Proponer una hipótesis.",
            response="Una posible explicación.",
            workflow_id="wf-1",
            path=self.path,
        )
        self.assertEqual(event["verification_status"], "pending")
        self.assertEqual(event["reward"], 0)
        self.assertEqual(event["evidence_refs"], [])
        self.assertFalse(event.get("weights_modified", True))

    def test_verified_stage_requires_and_keeps_evidence_reference(self):
        evidence_ref = self.write_evidence()
        event = record_stage(
            agent="FORJA",
            objective="Implementar una corrección.",
            response="La corrección propuesta.",
            workflow_id="wf-2",
            verification_status="verified",
            evidence_refs=[evidence_ref],
            path=self.path,
        )
        self.assertEqual(event["verification_status"], "verified")
        self.assertEqual(event["evidence_refs"], [evidence_ref])
        self.assertEqual(event["reward"], 0)

    def test_verified_stage_without_evidence_is_rejected(self):
        with self.assertRaises(LearningJournalError):
            record_stage(
                agent="FORJA",
                objective="Implementar una corrección.",
                response="La corrección propuesta.",
                workflow_id="wf-2",
                verification_status="verified",
                path=self.path,
            )

    def test_refuted_hypothesis_is_not_penalized(self):
        event = record_feedback(
            agent="NEXO",
            outcome="hypothesis_refuted",
            reason="La prueba contradijo la hipótesis.",
            evidence_refs=["experiment:123"],
            path=self.path,
        )
        self.assertEqual(event["reward"], 0)
        self.assertEqual(event["weights_modified"], False)

    def test_verified_success_requires_evidence_and_rewards(self):
        evidence_ref = self.write_evidence()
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
        self.assertEqual(learning_prompt_context("NEXO", path=self.path), "")
        evidence_ref = self.write_evidence()
        record_feedback(
            agent="NEXO",
            outcome="corrected_after_evidence",
            reason="Revisó la conclusión tras observar el resultado.",
            evidence_refs=[evidence_ref],
            path=self.path,
        )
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

    def test_corrupt_jsonl_lines_are_skipped(self):
        self.path.write_text("{broken json\n", encoding="utf-8")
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
