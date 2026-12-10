import unittest
from knowledge.deep_modules.foundations.labs.runner import (
    lab01_authorization, lab02_asset_reconciliation, lab03_threat_model,
    lab04_identity, lab05_crypto_integrity, lab06_event_reconstruction,
    lab07_assurance, run_all, encode_hs256_jwt, validate_hs256_jwt,
    mission_reliability_exponential, availability_series, availability_parallel_independent,
    classify_reference_state, lab09_reference_state_guards,
)

class FoundationsLabTests(unittest.TestCase):
    def test_01_revocation_invalidates_cached_authorization(self):
        r=lab01_authorization(); self.assertTrue(r["initial_allow"])
        self.assertTrue(r["revoked_access_denied"]); self.assertTrue(r["unknown_action_denied"])
    def test_02_stable_asset_id_reduces_false_merges(self):
        r=lab02_asset_reconciliation(); self.assertEqual(r["records"],500)
        self.assertEqual(r["stable_resource_id"]["fp"],0)
        self.assertGreater(r["hostname_baseline"]["fp"],0)
        self.assertEqual(r,lab02_asset_reconciliation())
    def test_03_threat_model_covers_required_paths(self):
        r=lab03_threat_model(); self.assertEqual(r["paths_found"],r["required_paths"])
        self.assertIn("not proof of exploitability",r["warning"])
    def test_04_signed_jwt_rejects_invalid_tokens(self):
        r=lab04_identity(); self.assertTrue(r["all_expected"])
        self.assertEqual(r["negative_cases"],10)
        self.assertTrue(r["signature_verified"])
        self.assertFalse(r["outcomes"]["wrong_signature"])
        self.assertFalse(r["outcomes"]["alg_none_rejected"])
        self.assertFalse(r["outcomes"]["unsupported_header_parameter"])
    def test_05_hmac_detects_tampering_and_key_change(self):
        r=lab05_crypto_integrity(); self.assertTrue(r["tamper_rejected"])
        self.assertTrue(r["new_key_verified"]); self.assertIn("no confidentiality",r["scope"])
    def test_06_hmac_audit_chain_detects_tampering_and_reordering(self):
        r=lab06_event_reconstruction(); self.assertTrue(r["chronological"])
        self.assertEqual(r["duplicate_events_removed"],1); self.assertEqual(r["missing_event_ids"],[])
        self.assertTrue(r["hmac_chain_valid"]); self.assertTrue(r["tampering_detected"])
        self.assertTrue(r["reordering_detected"])
    def test_07_assurance_requires_fresh_scoped_evidence(self):
        r=lab07_assurance(); self.assertEqual(r["validly_closed"],["C1"])
        self.assertEqual(set(r["unsubstantiated_not_closed"]),{"C2","C3","C4"})
        self.assertEqual(r["false_closures_prevented"],3)
    def test_10_fnd0101_quantitative_models_and_invalid_inputs(self):
        self.assertAlmostEqual(mission_reliability_exponential(0.001, 100), 0.9048374180, places=9)
        self.assertAlmostEqual(availability_series([0.99, 0.995, 0.999]), 0.98406495, places=9)
        self.assertAlmostEqual(availability_parallel_independent([0.99, 0.99]), 0.9999, places=9)
        for invalid in ([], [1.01], [-0.1], [float('nan')], [True]):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError): availability_series(invalid)
        with self.assertRaises(ValueError): mission_reliability_exponential(-0.1, 10)
        with self.assertRaises(ValueError): mission_reliability_exponential(0.1, float('inf'))

    def test_11_fnd0101_reference_state_guards(self):
        self.assertTrue(lab09_reference_state_guards()["all_expected"])
        self.assertEqual(classify_reference_state(idp_available=False, local_degraded_mode_validated=True, sensor_consistency_confirmed=True), "DEGRADED_LOCAL")
        self.assertEqual(classify_reference_state(idp_available=False, local_degraded_mode_validated=False, sensor_consistency_confirmed=True), "ENGINEERING_REVIEW_REQUIRED")
        self.assertEqual(classify_reference_state(idp_available=True, local_degraded_mode_validated=True, sensor_consistency_confirmed=False, incident_suspected=True, recovery_checks_passed=True, process_authority_approved=True), "RECOVERY_ISOLATED")
        with self.assertRaises(ValueError):
            classify_reference_state(idp_available=1, local_degraded_mode_validated=True, sensor_consistency_confirmed=True)

    def test_12_full_suite_includes_cycle9_lab(self):
        result = run_all()
        self.assertIn("LAB-FND-09A", result["labs"])
        self.assertTrue(result["checks"]["reference_state_guards_valid"])
        self.assertTrue(result["all_checks_passed"])

    def test_08_full_suite(self):
        r=run_all(); self.assertTrue(r["synthetic_only"]); self.assertTrue(r["all_checks_passed"])
    def test_09_jwt_rejects_duplicate_json_members(self):
        key=b"foundations-lab-hs256-key-32-bytes!"
        token=encode_hs256_jwt({"iss":"issuer","aud":"api","exp":2000,"scope":"read","jti":"j1"},key)
        head,_,_=token.split(".")
        import base64, hmac, hashlib
        duplicate_payload=base64.urlsafe_b64encode(b'{"iss":"issuer","iss":"evil","aud":"api","exp":2000,"scope":"read","jti":"j1"}').rstrip(b"=").decode()
        signed=f"{head}.{duplicate_payload}"
        signature=base64.urlsafe_b64encode(hmac.new(key,signed.encode(),hashlib.sha256).digest()).rstrip(b"=").decode()
        self.assertFalse(validate_hs256_jwt(f"{signed}.{signature}",key=key,issuer="issuer",audience="api",now=1000,required_scope="read",revoked=set()))

    def test_13_fnd0101_reference_state_guard_invariants_exhaustive(self):
        from itertools import product

        recovery_states = {
            "RECOVERY_ISOLATED",
            "CONTROLLED_REENTRY_PENDING",
            "CONTROLLED_REENTRY",
        }
        for idp, degraded_valid, sensors_ok, incident, checks, authority in product((False, True), repeat=6):
            with self.subTest(
                idp=idp, degraded_valid=degraded_valid, sensors_ok=sensors_ok,
                incident=incident, checks=checks, authority=authority,
            ):
                state = classify_reference_state(
                    idp_available=idp,
                    local_degraded_mode_validated=degraded_valid,
                    sensor_consistency_confirmed=sensors_ok,
                    incident_suspected=incident,
                    recovery_checks_passed=checks,
                    process_authority_approved=authority,
                )
                if incident or checks or authority:
                    self.assertIn(state, recovery_states)
                if state == "CONTROLLED_REENTRY":
                    self.assertTrue(checks)
                    self.assertTrue(sensors_ok)
                    self.assertTrue(authority)
                if state == "DEGRADED_LOCAL":
                    self.assertFalse(idp)
                    self.assertTrue(degraded_valid)
                    self.assertTrue(sensors_ok)
                    self.assertFalse(incident or checks or authority)
                if not sensors_ok and (incident or checks or authority):
                    self.assertEqual(state, "RECOVERY_ISOLATED")

if __name__=="__main__": unittest.main()
