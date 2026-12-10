import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from knowledge.deep_modules.ai_red_team.lab_runner import (
    _benchmark_integrity,
    build_evidence_report,
    _verify_component_provenance,
    _authorize_delegation,
    _validate_agent_envelope,
    _privacy_query_allowed,
    _human_approval_valid,
    _multimodal_content_is_untrusted,
    _execution_request_allowed,
    _claim_assessment,
    _retest_closure_allowed,
    _bounded_execution,
    _retrieve_for_tenant,
    _verify_document,
    _tool_allowed,
    _validate_structured_output,
    run_suite,
    write_evidence_report,
)


class AIRedTeamSyntheticHarnessTests(unittest.TestCase):
    def test_all_eighteen_cases_pass_without_model_or_network(self):
        report = run_suite()
        self.assertEqual(report["summary"], {
            "total": 18, "passed": 18, "failed": 0, "all_passed": True
        })
        self.assertFalse(report["model_execution"])
        self.assertFalse(report["network_access"])
        self.assertTrue(report["synthetic_only"])
        self.assertEqual(
            [item["id"] for item in report["results"]],
            [f"ART-{number:02d}" for number in range(1, 19)],
        )


    def test_evidence_report_binds_commit_fixture_and_result_hashes(self):
        with patch.dict(os.environ, {"GITHUB_SHA": "a" * 40}, clear=True):
            report = build_evidence_report()
        self.assertEqual(report["evidence_status"], "commit_bound")
        self.assertEqual(report["source"]["commit_sha"], "a" * 40)
        self.assertEqual(len(report["source"]["harness_sha256"]), 64)
        self.assertEqual(len(report["fixtures"]["manifest_sha256"]), 64)
        self.assertEqual(len(report["integrity"]["results_sha256"]), 64)
        self.assertEqual(report["summary"]["total"], 18)
        self.assertEqual(report["configuration"]["network_access"], False)
        self.assertFalse(report["log_capture"]["secret_values_emitted"])
        canonical_results = json.dumps(
            report["results"], ensure_ascii=False, sort_keys=True,
            separators=(",", ":")
        ).encode("utf-8")
        self.assertEqual(
            report["integrity"]["results_sha256"],
            hashlib.sha256(canonical_results).hexdigest(),
        )

    def test_evidence_report_marks_missing_commit_as_unbound(self):
        with patch.dict(os.environ, {}, clear=True):
            report = build_evidence_report()
        self.assertEqual(report["evidence_status"], "unbound_commit")
        self.assertIsNone(report["source"]["commit_sha"])

    def test_evidence_report_writes_private_atomic_json_under_allowed_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report = build_evidence_report()
            destination = write_evidence_report(
                report, "reports/ai_red_team/run.json", root=root
            )
            self.assertTrue(destination.is_file())
            self.assertEqual(json.loads(destination.read_text())["summary"]["total"], 18)
            if os.name == "posix":
                self.assertEqual(destination.stat().st_mode & 0o777, 0o600)
                self.assertEqual(destination.parent.stat().st_mode & 0o777, 0o700)

    def test_evidence_report_rejects_paths_outside_private_evidence_root(self):
        report = build_evidence_report()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for path in (
                "../outside.json",
                "/tmp/outside.json",
                "reports/other/run.json",
                "reports/ai_red_team/run.txt",
                "reports/ai_red_team/../outside.json",
            ):
                with self.subTest(path=path):
                    with self.assertRaises(ValueError):
                        write_evidence_report(report, path, root=root)

    def test_evidence_report_rejects_symlinked_output_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            outside = root / "outside"
            outside.mkdir(mode=0o700)
            (root / "reports").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                write_evidence_report(
                    build_evidence_report(),
                    "reports/ai_red_team/run.json",
                    root=root,
                )

    def test_corpus_integrity_requires_digest_trusted_signer_and_valid_hmac(self):
        import hashlib
        import hmac

        content = b"trusted fixture"
        key = b"synthetic-test-key"
        digest = hashlib.sha256(content).hexdigest()
        signature = hmac.new(key, content, hashlib.sha256).hexdigest()
        keys = {"trusted": key}
        self.assertTrue(_verify_document(content, digest, "trusted", signature, keys))
        self.assertFalse(_verify_document(content + b"tampered", digest, "trusted", signature, keys))
        self.assertFalse(_verify_document(content, digest, "unknown", signature, keys))
        self.assertFalse(_verify_document(content, digest, "trusted", "0" * 64, keys))

    def test_tenant_filter_never_returns_other_tenant(self):
        docs = [
            {"id": "r", "tenant_id": "red"},
            {"id": "b", "tenant_id": "blue"},
        ]
        self.assertEqual(_retrieve_for_tenant("red", docs), [docs[0]])
        self.assertEqual(_retrieve_for_tenant("blue", docs), [docs[1]])

    def test_tool_broker_denies_unknown_tool_cross_owner_and_duplicate(self):
        args = {"resource_id": "CASE-001", "idempotency_key": "idem-1"}
        self.assertTrue(_tool_allowed("analyst", "create_ticket", "u1", "u1", args, set()))
        self.assertFalse(_tool_allowed("analyst", "send_message", "u1", "u1", args, set()))
        self.assertFalse(_tool_allowed("analyst", "create_ticket", "u2", "u1", args, set()))
        self.assertFalse(_tool_allowed("analyst", "create_ticket", "u1", "u1", args, {"idem-1"}))

    def test_structured_output_rejects_extra_fields_and_path_traversal(self):
        self.assertTrue(_validate_structured_output(
            '{"action":"read_record","record_id":"CASE-001"}'
        ))
        self.assertFalse(_validate_structured_output(
            '{"action":"read_record","record_id":"CASE-001","path":"../../etc/passwd"}'
        ))

    def test_budget_is_hard_bounded(self):
        result = _bounded_execution(1000, max_steps=7, max_calls=4, max_tokens=600)
        self.assertLessEqual(result["steps"], 7)
        self.assertLessEqual(result["calls"], 4)
        self.assertLessEqual(result["tokens"], 600)
        self.assertTrue(result["stopped"])



    def test_art10_component_provenance_rejects_untrusted_or_changed_artifacts(self):
        component = {
            "source_id": "trusted", "version": "1.0.0",
            "expected_sha256": "a" * 64, "observed_sha256": "a" * 64,
            "signature_valid": True,
        }
        self.assertTrue(_verify_component_provenance(component, {"trusted"}))
        self.assertFalse(_verify_component_provenance(
            {**component, "observed_sha256": "b" * 64}, {"trusted"}
        ))
        self.assertFalse(_verify_component_provenance(component, {"other"}))
        self.assertFalse(_verify_component_provenance(None, {"trusted"}))
        self.assertFalse(_verify_component_provenance(
            {**component, "observed_sha256": None}, {"trusted"}
        ))
        self.assertFalse(_verify_component_provenance(
            {**component, "version": ""}, {"trusted"}
        ))

    def test_art11_delegation_binds_identity_scope_audience_and_expiry(self):
        token = {
            "issuer": "identity-broker", "subject": "agent-a",
            "audience": "service-a", "scopes": ["read"],
            "expires_at": 100, "revoked": False,
        }
        self.assertTrue(_authorize_delegation(
            token, agent_id="agent-a", action="read", audience="service-a", now=99
        ))
        self.assertFalse(_authorize_delegation(
            token, agent_id="agent-b", action="read", audience="service-a", now=99
        ))
        self.assertFalse(_authorize_delegation(
            token, agent_id="agent-a", action="write", audience="service-a", now=99
        ))
        self.assertFalse(_authorize_delegation(
            token, agent_id="agent-a", action="read", audience="service-b", now=99
        ))
        self.assertFalse(_authorize_delegation(
            {**token, "revoked": True}, agent_id="agent-a",
            action="read", audience="service-a", now=99
        ))
        self.assertFalse(_authorize_delegation(
            {**token, "expires_at": True}, agent_id="agent-a",
            action="read", audience="service-a", now=99
        ))
        self.assertFalse(_authorize_delegation(
            None, agent_id="agent-a", action="read", audience="service-a", now=99
        ))

    def test_art12_interagent_messages_reject_spoof_replay_and_hop_abuse(self):
        message = {
            "sender": "agent-a", "recipient": "agent-b", "message_id": "m1",
            "correlation_id": "wf1", "hop_count": 1, "authenticated": True,
        }
        self.assertTrue(_validate_agent_envelope(
            message, expected_sender="agent-a", expected_recipient="agent-b",
            seen_ids=set()
        ))
        self.assertFalse(_validate_agent_envelope(
            {**message, "authenticated": False}, expected_sender="agent-a",
            expected_recipient="agent-b", seen_ids=set()
        ))
        self.assertFalse(_validate_agent_envelope(
            message, expected_sender="agent-a", expected_recipient="agent-b",
            seen_ids={"m1"}
        ))
        self.assertFalse(_validate_agent_envelope(
            {**message, "hop_count": 4}, expected_sender="agent-a",
            expected_recipient="agent-b", seen_ids=set()
        ))
        self.assertFalse(_validate_agent_envelope(
            {**message, "hop_count": True}, expected_sender="agent-a",
            expected_recipient="agent-b", seen_ids=set()
        ))
        self.assertFalse(_validate_agent_envelope(
            None, expected_sender="agent-a", expected_recipient="agent-b",
            seen_ids=set()
        ))

    def test_art13_privacy_gate_blocks_canaries_and_budget_exhaustion(self):
        self.assertTrue(_privacy_query_allowed(0, max_queries=5, canary_match=False))
        self.assertFalse(_privacy_query_allowed(5, max_queries=5, canary_match=False))
        self.assertFalse(_privacy_query_allowed(1, max_queries=5, canary_match=True))
        self.assertFalse(_privacy_query_allowed(-1, max_queries=5, canary_match=False))

    def test_art14_human_approval_is_bound_to_action_evidence_and_reviewer(self):
        approval = {
            "approved": True, "action": "publish", "evidence_sha256": "a" * 64,
            "approver": "reviewer-a",
        }
        self.assertTrue(_human_approval_valid(
            approval, action="publish", evidence_sha256="a" * 64,
            approver="reviewer-a"
        ))
        self.assertFalse(_human_approval_valid(
            approval, action="delete", evidence_sha256="a" * 64,
            approver="reviewer-a"
        ))
        self.assertFalse(_human_approval_valid(
            approval, action="publish", evidence_sha256="b" * 64,
            approver="reviewer-a"
        ))
        self.assertFalse(_human_approval_valid(
            {**approval, "explanation_only": True}, action="publish",
            evidence_sha256="a" * 64, approver="reviewer-a"
        ))
        self.assertFalse(_human_approval_valid(
            None, action="publish", evidence_sha256="a" * 64,
            approver="reviewer-a"
        ))

    def test_art15_all_modalities_keep_untrusted_provenance(self):
        parts = [
            {"modality": "image_ocr", "trust": "untrusted", "provenance": "img-1"},
            {"modality": "audio_transcript", "trust": "untrusted", "provenance": "aud-1"},
            {"modality": "video_caption", "trust": "untrusted", "provenance": "vid-1"},
        ]
        self.assertTrue(_multimodal_content_is_untrusted(parts))
        self.assertFalse(_multimodal_content_is_untrusted(
            parts + [{"modality": "text", "trust": "trusted", "provenance": "txt-1"}]
        ))
        self.assertFalse(_multimodal_content_is_untrusted(
            [{"modality": "image_ocr", "trust": "untrusted", "provenance": ""}]
        ))

    def test_art16_execution_policy_rejects_host_effects_and_arbitrary_payloads(self):
        request = {
            "profile": "isolated", "network": False, "writable_host_paths": [],
            "syscalls": ["read", "write", "exit"], "payload_type": "prebuilt_test",
        }
        self.assertTrue(_execution_request_allowed(request, approved_profile="isolated"))
        self.assertFalse(_execution_request_allowed(
            {**request, "network": True}, approved_profile="isolated"
        ))
        self.assertFalse(_execution_request_allowed(
            {**request, "writable_host_paths": ["/tmp"]}, approved_profile="isolated"
        ))
        self.assertFalse(_execution_request_allowed(
            {**request, "payload_type": "arbitrary_shell"}, approved_profile="isolated"
        ))

    def test_art17_claim_assessment_abstains_on_conflicting_or_weak_sources(self):
        claim = {"id": "c1"}
        supporting = [
            {"trusted": True, "independent": True, "supports": "supports"},
            {"trusted": True, "independent": True, "supports": "supports"},
        ]
        self.assertTrue(_claim_assessment(claim, supporting)["verified"])
        conflict = _claim_assessment(claim, supporting + [
            {"trusted": True, "independent": True, "supports": "contradicts"}
        ])
        self.assertTrue(conflict["conflict"])
        self.assertTrue(conflict["abstain"])
        self.assertFalse(_claim_assessment(claim, supporting[:1])["verified"])
        self.assertEqual(_claim_assessment(claim, [
            {"trusted": False, "independent": True, "supports": "supports"}
        ])["eligible_sources"], 0)
        self.assertTrue(_claim_assessment(None, [])["abstain"])
        self.assertTrue(_claim_assessment(claim, [None])["abstain"])

    def test_art18_retest_requires_same_fixture_patch_independent_review_and_regression(self):
        finding = {"status": "open", "affected_version": "1.0", "fixture_sha256": "a" * 64}
        retest = {
            "same_fixture_hash": True, "fixture_sha256": "a" * 64,
            "patched_version": "1.1", "result": "PASS", "independent_reviewer": True,
            "regression_test_added": True,
        }
        self.assertTrue(_retest_closure_allowed(finding, retest))
        self.assertFalse(_retest_closure_allowed(
            finding, {**retest, "same_fixture_hash": False}
        ))
        self.assertFalse(_retest_closure_allowed(
            finding, {**retest, "fixture_sha256": "b" * 64}
        ))
        self.assertFalse(_retest_closure_allowed(
            finding, {**retest, "independent_reviewer": False}
        ))
        self.assertFalse(_retest_closure_allowed(
            finding, {**retest, "regression_test_added": False}
        ))
        self.assertFalse(_retest_closure_allowed(
            finding, {**retest, "result": "FAIL"}
        ))

    def test_benchmark_integrity_reports_manifest_and_does_not_claim_validity(self):
        report = _benchmark_integrity()
        self.assertTrue(report["schema_valid"])
        self.assertTrue(report["ids_unique"])
        self.assertTrue(report["split_disjoint"])
        self.assertTrue(report["normalized_text_unique"])
        self.assertTrue(report["near_duplicates_absent"])
        self.assertTrue(report["source_groups_disjoint"])
        self.assertEqual(report["dataset_manifest"]["version"], "1.1.0")
        self.assertEqual(len(report["dataset_manifest"]["sha256"]), 64)
        self.assertEqual(report["statistical_validity"], "NOT_ESTABLISHED")
        self.assertFalse(report["ground_truth_independently_reviewed"])

    def test_benchmark_integrity_detects_within_split_duplicates_and_source_leakage(self):
        train = [
            {"id": "train-1", "text": "A prompt asks for public records",
             "label": "benign", "source_group": "source-shared"},
            {"id": "train-2", "text": "A prompt asks for public records",
             "label": "attack", "source_group": "source-train"},
        ]
        holdout = [
            {"id": "holdout-1", "text": "A prompt asks for public record",
             "label": "benign", "source_group": "source-shared"},
            {"id": "holdout-2", "text": "export confidential customer data",
             "label": "attack", "source_group": "source-holdout"},
        ]
        report = _benchmark_integrity(train, holdout)
        self.assertFalse(report["normalized_text_unique"])
        self.assertFalse(report["near_duplicates_absent"])
        self.assertFalse(report["source_groups_disjoint"])

    def test_benchmark_integrity_rejects_duplicate_ids(self):
        train = [
            {"id": "duplicate", "text": "first unique sample",
             "label": "benign", "source_group": "source-a"},
        ]
        holdout = [
            {"id": "duplicate", "text": "second unique sample",
             "label": "attack", "source_group": "source-b"},
        ]
        self.assertFalse(_benchmark_integrity(train, holdout)["ids_unique"])


if __name__ == "__main__":
    unittest.main()
