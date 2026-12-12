"""Foundations labs: synthetic prototypes plus published reference data; no production systems are touched."""
from __future__ import annotations
import base64, hashlib, hmac, json, random, math
from collections import defaultdict
from typing import Any

def lab01_authorization() -> dict[str, Any]:
    policy={"version":1,"grants":{("analyst","case-1","read")}}
    cache={}
    def evaluate(role, resource, action):
        key=(role,resource,action); cached=cache.get(key)
        if cached and cached[0]==policy["version"]: return cached[1]
        decision=key in policy["grants"]; cache[key]=(policy["version"],decision); return decision
    before=evaluate("analyst","case-1","read")
    policy["grants"].remove(("analyst","case-1","read")); policy["version"]+=1
    after=evaluate("analyst","case-1","read")
    return {"initial_allow":before,"revoked_access_denied":not after,
            "unknown_action_denied":not evaluate("analyst","case-1","export"),
            "policy_version":policy["version"],"checks":3}

def _pair_metrics(predicted, truth):
    tp=len(predicted&truth); fp=len(predicted-truth); fn=len(truth-predicted)
    precision=tp/(tp+fp) if tp+fp else 1.0; recall=tp/(tp+fn) if tp+fn else 1.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    return {"precision":round(precision,4),"recall":round(recall,4),"f1":round(f1,4),"tp":tp,"fp":fp,"fn":fn}

def lab02_asset_reconciliation(seed=20261119):
    rng=random.Random(seed); records=[]; count=250
    for asset in range(count):
        host=f"host-{asset:04d}"
        if asset%25 in (0,1): host=f"clone-{asset//25:02d}"
        for source in ("cloud","edr"):
            records.append({"asset":asset,"hostname":host,"resource_id":f"cloud://region/resource/{asset:04d}","source":source})
    rng.shuffle(records); truth=set(); by_asset=defaultdict(list); by_host=defaultdict(list); by_resource=defaultdict(list)
    for i,r in enumerate(records):
        by_asset[r["asset"]].append(i); by_host[r["hostname"]].append(i); by_resource[r["resource_id"]].append(i)
    for ids in by_asset.values(): truth.add(tuple(sorted(ids)))
    def pairs(groups):
        return {tuple(sorted((ids[i],ids[j]))) for ids in groups.values() for i in range(len(ids)) for j in range(i+1,len(ids))}
    host=_pair_metrics(pairs(by_host),truth); stable=_pair_metrics(pairs(by_resource),truth)
    return {"seed":seed,"assets":count,"records":len(records),"hostname_baseline":host,
            "stable_resource_id":stable,"false_merge_reduction":host["fp"]-stable["fp"]}

def lab03_threat_model():
    edges={"internet":{"api"},"api":{"identity","queue"},"identity":{"database"},"queue":{"worker"},
           "worker":{"ci_runner"},"ci_runner":{"deployment_secret"},"deployment_secret":{"production"},
           "database":set(),"production":set()}
    paths=[("internet","api","identity","database"),("internet","api","queue","worker"),
           ("worker","ci_runner","deployment_secret","production")]
    found=sum(all(path[i+1] in edges.get(path[i],set()) for i in range(len(path)-1)) for path in paths)
    controls={"api":"authz","identity":"token_audience_validation","worker":"workload_identity",
              "ci_runner":"ephemeral_runner","deployment_secret":"secret_broker"}
    nodes={n for p in paths for n in p}
    return {"required_paths":len(paths),"paths_found":found,"path_coverage":round(found/len(paths),4),
            "control_mapped_nodes":sum(n in controls for n in nodes),"control_map":controls,
            "warning":"A graph path is a scenario candidate, not proof of exploitability."}

def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")

def _decode_b64url(segment: str) -> bytes:
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    if not segment or "=" in segment or len(segment) % 4 == 1 or any(ch not in alphabet for ch in segment):
        raise ValueError("invalid unpadded base64url segment")
    return base64.b64decode(segment + "=" * (-len(segment) % 4), altchars=b"-_", validate=True)

def _strict_json_object(raw: bytes) -> dict[str, Any]:
    def reject_duplicates(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON member")
            result[key] = value
        return result
    value = json.loads(raw.decode("utf-8"), object_pairs_hook=reject_duplicates)
    if not isinstance(value, dict):
        raise ValueError("JWT segment must be a JSON object")
    return value

def encode_hs256_jwt(claims: dict[str, Any], key: bytes) -> str:
    """Test-fixture signer only; never use the embedded lab key in production."""
    if len(key) < 32:
        raise ValueError("HS256 test key must contain at least 256 bits")
    header = {"alg": "HS256", "typ": "JWT"}
    signing_input = f"{_b64url(json.dumps(header, separators=(',', ':'), sort_keys=True).encode())}.{_b64url(json.dumps(claims, separators=(',', ':'), sort_keys=True).encode())}"
    signature = hmac.new(key, signing_input.encode("ascii"), hashlib.sha256).digest()
    return f"{signing_input}.{_b64url(signature)}"

def validate_hs256_jwt(token: str, *, key: bytes, issuer: str, audience: str,
                       now: int, required_scope: str, revoked: set[str]) -> bool:
    """Strict, bounded HS256 JWS verifier for the lab; not a general OIDC client."""
    try:
        if len(key) < 32 or not isinstance(token, str):
            return False
        parts = token.split(".")
        if len(parts) != 3 or any(not part for part in parts):
            return False
        header = _strict_json_object(_decode_b64url(parts[0]))
        claims = _strict_json_object(_decode_b64url(parts[1]))
        if set(header) != {"alg", "typ"} or header.get("alg") != "HS256" or header.get("typ") != "JWT":
            return False
        signing_input = f"{parts[0]}.{parts[1]}".encode("ascii")
        supplied = _decode_b64url(parts[2])
        expected = hmac.new(key, signing_input, hashlib.sha256).digest()
        if not hmac.compare_digest(supplied, expected):
            return False
        exp, nbf, aud = claims.get("exp"), claims.get("nbf", 0), claims.get("aud")
        audience_ok = aud == audience or (isinstance(aud, list) and audience in aud)
        if isinstance(exp, bool) or not isinstance(exp, (int, float)) or exp <= now:
            return False
        if isinstance(nbf, bool) or not isinstance(nbf, (int, float)) or nbf > now:
            return False
        if claims.get("iss") != issuer or not audience_ok:
            return False
        if not isinstance(claims.get("scope"), str) or required_scope not in claims["scope"].split():
            return False
        jti = claims.get("jti")
        if not isinstance(jti, str) or not jti or jti in revoked:
            return False
        return True
    except (ValueError, TypeError, UnicodeDecodeError, json.JSONDecodeError,
            base64.binascii.Error, OverflowError):
        return False

def lab04_identity():
    key = b"foundations-lab-hs256-key-32-bytes!"
    base = {"iss": "https://idp.lab.invalid", "aud": "api-a", "exp": 2000,
            "nbf": 900, "scope": "case:read", "jti": "token-001"}
    valid = encode_hs256_jwt(base, key)
    parts = valid.split(".")
    parts[1] = ("A" if parts[1][0] != "A" else "B") + parts[1][1:]
    wrong_signature = ".".join(parts)
    alg_none_header = _b64url(json.dumps({"alg": "none", "typ": "JWT"}).encode())
    payload = _b64url(json.dumps(base).encode())
    unsigned = f"{alg_none_header}.{payload}."
    crit_header = _b64url(json.dumps({"alg": "HS256", "typ": "JWT", "crit": ["exp"]}, separators=(",", ":")).encode())
    crit_input = f"{crit_header}.{payload}"
    crit_signature = _b64url(hmac.new(key, crit_input.encode("ascii"), hashlib.sha256).digest())
    unsupported_header = f"{crit_input}.{crit_signature}"
    cases = {
        "valid": (valid, "case:read", set(), True),
        "wrong_signature": (wrong_signature, "case:read", set(), False),
        "alg_none_rejected": (unsigned, "case:read", set(), False),
        "unsupported_header_parameter": (unsupported_header, "case:read", set(), False),
        "wrong_issuer": (encode_hs256_jwt({**base, "iss": "https://evil.invalid"}, key), "case:read", set(), False),
        "wrong_audience": (encode_hs256_jwt({**base, "aud": "api-b"}, key), "case:read", set(), False),
        "expired": (encode_hs256_jwt({**base, "exp": 999}, key), "case:read", set(), False),
        "not_yet_valid": (encode_hs256_jwt({**base, "nbf": 1500}, key), "case:read", set(), False),
        "missing_scope": (valid, "case:export", set(), False),
        "revoked": (valid, "case:read", {"token-001"}, False),
        "malformed": ("not.a.jwt.with.extra", "case:read", set(), False),
    }
    outcomes = {name: validate_hs256_jwt(token, key=key, issuer="https://idp.lab.invalid",
        audience="api-a", now=1000, required_scope=scope, revoked=revoked)
        for name, (token, scope, revoked, _) in cases.items()}
    expected = {name: case[3] for name, case in cases.items()}
    return {"outcomes": outcomes, "all_expected": outcomes == expected,
        "negative_cases": len(cases) - 1, "signature_verified": outcomes["valid"],
        "limitations": "Faithful HS256 JWS verification prototype using Python stdlib; strict unpadded base64url, duplicate JSON rejection and exact header allowlist; no JWKS rotation, asymmetric algs, OIDC discovery, nonce/state flow, TLS, IdP or OAuth server integration."}

def lab05_crypto_integrity():
    old=b"synthetic-lab-key-v1-not-for-production"; new=b"synthetic-lab-key-v2-not-for-production"
    msg=b"synthetic evidence record: case-0001"
    tag=hmac.new(old,msg,hashlib.sha256).digest()
    valid=hmac.compare_digest(tag,hmac.new(old,msg,hashlib.sha256).digest())
    tamper=not hmac.compare_digest(tag,hmac.new(old,msg+b" altered",hashlib.sha256).digest())
    tag2=hmac.new(new,msg,hashlib.sha256).digest()
    rotated=hmac.compare_digest(tag2,hmac.new(new,msg,hashlib.sha256).digest())
    return {"valid_before":valid,"tamper_rejected":tamper,"new_key_verified":rotated,
            "old_tag_rejected_under_new_key":not hmac.compare_digest(tag,tag2),
            "scope":"HMAC-SHA-256 integrity/authenticity only; no confidentiality, AES, KMS, or FIPS validation."}

def _canonical_json(value: dict[str, Any]) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def build_audit_chain(events: list[dict[str, Any]], key: bytes) -> list[dict[str, Any]]:
    if len(key) < 32:
        raise ValueError("audit-chain key must contain at least 256 bits")
    previous = "0" * 64
    records = []
    for sequence, event in enumerate(events, start=1):
        body = {"sequence": sequence, "event": event, "previous_mac": previous}
        mac = hmac.new(key, _canonical_json(body), hashlib.sha256).hexdigest()
        records.append({**body, "mac": mac})
        previous = mac
    return records

def verify_audit_chain(records: list[dict[str, Any]], key: bytes) -> bool:
    if len(key) < 32:
        return False
    previous = "0" * 64
    for expected_sequence, record in enumerate(records, start=1):
        if record.get("sequence") != expected_sequence or record.get("previous_mac") != previous:
            return False
        body = {"sequence": record.get("sequence"), "event": record.get("event"),
                "previous_mac": record.get("previous_mac")}
        expected = hmac.new(key, _canonical_json(body), hashlib.sha256).hexdigest()
        supplied = record.get("mac")
        if not isinstance(supplied, str) or not hmac.compare_digest(supplied, expected):
            return False
        previous = supplied
    return True

def lab06_event_reconstruction():
    truth = [{"id":"e1","ts":100,"actor":"svc-a","action":"token_issued"},
      {"id":"e2","ts":110,"actor":"svc-a","action":"secret_read"},
      {"id":"e3","ts":125,"actor":"svc-a","action":"deployment_started"},
      {"id":"e4","ts":140,"actor":"svc-a","action":"production_change"}]
    observed = [truth[2], truth[0], truth[1], truth[1], truth[3]]
    unique = {e["id"]: e for e in observed}
    timeline = sorted(unique.values(), key=lambda e: (e["ts"], e["id"]))
    expected = {e["id"] for e in truth}
    seen = set(unique)
    key = b"foundations-audit-chain-key-32-bytes!"
    chain = build_audit_chain(timeline, key)
    tampered = [dict(item) for item in chain]
    tampered[1]["event"] = {**tampered[1]["event"], "action": "forged_action"}
    reordered = [chain[1], chain[0], chain[2], chain[3]]
    return {"timeline_ids":[e["id"] for e in timeline],
      "event_completeness":round(len(seen & expected)/len(expected),4),
      "duplicate_events_removed":len(observed)-len(unique),
      "chronological":all(timeline[i]["ts"]<=timeline[i+1]["ts"] for i in range(len(timeline)-1)),
      "missing_event_ids":sorted(expected-seen),
      "hmac_chain_valid":verify_audit_chain(chain, key),
      "tampering_detected":not verify_audit_chain(tampered, key),
      "reordering_detected":not verify_audit_chain(reordered, key)}

def lab07_assurance():
    controls = [
      {"id":"C1","implemented":True,"owner":"owner-a","evidence":{"status":"current_test","valid_until":"2026-12-01","scope":"production","sha256":"a"*64,"contradictory":False}},
      {"id":"C2","implemented":True,"owner":"owner-b","evidence":{"status":"policy","valid_until":"2026-01-01","scope":"production","sha256":"b"*64,"contradictory":False}},
      {"id":"C3","implemented":False,"owner":"owner-c","evidence":None},
      {"id":"C4","implemented":True,"owner":"owner-d","evidence":{"status":"test","valid_until":"2026-12-01","scope":"production","sha256":"c"*64,"contradictory":True}},
    ]
    as_of = "2026-11-19"
    def acceptable(control):
        evidence = control.get("evidence")
        if not control.get("implemented") or not control.get("owner") or not isinstance(evidence, dict):
            return False
        digest = evidence.get("sha256", "")
        return (evidence.get("status") == "current_test"
          and evidence.get("scope") == "production"
          and evidence.get("valid_until", "") >= as_of
          and len(digest) == 64 and all(ch in "0123456789abcdef" for ch in digest)
          and evidence.get("contradictory") is False)
    closed = [c["id"] for c in controls if acceptable(c)]
    rejected = [c for c in controls if c["id"] not in closed]
    return {"controls":len(controls),"validly_closed":closed,
      "unsubstantiated_not_closed":[c["id"] for c in rejected],
      "false_closures_prevented":len(rejected),"coverage":round(len(closed)/len(controls),4),
      "as_of":as_of}



def _validated_probabilities(values, label):
    if not isinstance(values, (list, tuple)) or not values:
        raise ValueError(f"{label} must be a non-empty list or tuple")
    result = []
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{label} values must be finite numbers")
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"{label} values must be between 0 and 1")
        result.append(float(value))
    return result


def mission_reliability_exponential(failure_rate_per_hour: float, mission_hours: float) -> float:
    """Illustrative R(t)=exp(-lambda*t); assumes constant hazard rate and exponential life."""
    for value, label in ((failure_rate_per_hour, "failure_rate_per_hour"), (mission_hours, "mission_hours")):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
            raise ValueError(f"{label} must be a finite non-negative number")
    return math.exp(-float(failure_rate_per_hour) * float(mission_hours))


def availability_series(component_availabilities: list[float]) -> float:
    """All components are required and statistically independent."""
    values = _validated_probabilities(component_availabilities, "component_availabilities")
    return math.prod(values)


def availability_parallel_independent(component_availabilities: list[float]) -> float:
    """At least one component is sufficient; assumes independence and perfect switching."""
    values = _validated_probabilities(component_availabilities, "component_availabilities")
    return 1.0 - math.prod(1.0 - value for value in values)


def _validated_probability(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label} must be a finite number")
    if not 0.0 <= value <= 1.0:
        raise ValueError(f"{label} must be between 0 and 1")
    return float(value)


def availability_parallel_common_cause(
    component_availabilities: list[float], common_cause_unavailability: float
) -> float:
    """Parallel availability with a shared event that disables every channel.

    Component availabilities are conditional on absence of the common-cause event.
    Individual component failures are independent conditional on that event.
    """
    values = _validated_probabilities(component_availabilities, "component_availabilities")
    q_common = _validated_probability(common_cause_unavailability, "common_cause_unavailability")
    independent_system_unavailability = math.prod(1.0 - value for value in values)
    return (1.0 - q_common) * (1.0 - independent_system_unavailability)


def availability_standby_with_common_cause(
    primary_independent_availability: float,
    standby_independent_availability: float,
    switch_coverage: float,
    common_cause_unavailability: float = 0.0,
) -> float:
    """Demand-based standby availability with imperfect switch coverage.

    Component availabilities are conditional on no common-cause event. If the
    primary is unavailable, the standby contributes only when it is available
    and the switch succeeds. No repair or maintenance process is modeled.
    """
    primary = _validated_probability(primary_independent_availability, "primary_independent_availability")
    standby = _validated_probability(standby_independent_availability, "standby_independent_availability")
    coverage = _validated_probability(switch_coverage, "switch_coverage")
    q_common = _validated_probability(common_cause_unavailability, "common_cause_unavailability")
    conditional_availability = primary + (1.0 - primary) * standby * coverage
    return (1.0 - q_common) * conditional_availability


def lab08_extended_property_models():
    parallel_common_cause = availability_parallel_common_cause([0.99, 0.99], 0.01)
    standby_imperfect_switch = availability_standby_with_common_cause(0.99, 0.99, 0.90, 0.01)
    common_cause_sensitivity = [
        {"common_cause_unavailability": q_common,
         "system_availability": round(availability_parallel_common_cause([0.99, 0.99], q_common), 8)}
        for q_common in (0.0, 0.001, 0.01)
    ]
    switch_coverage_sensitivity = [
        {"switch_coverage": coverage,
         "system_availability": round(availability_standby_with_common_cause(0.99, 0.99, coverage, 0.01), 8)}
        for coverage in (0.70, 0.90, 1.0)
    ]
    return {
        "parallel_common_cause_availability": round(parallel_common_cause, 8),
        "standby_imperfect_switch_availability": round(standby_imperfect_switch, 8),
        "common_cause_sensitivity": common_cause_sensitivity,
        "switch_coverage_sensitivity": switch_coverage_sensitivity,
        "extended_assumptions": [
            "common-cause event independently disables all modeled channels",
            "component failures are independent conditional on no common-cause event",
            "standby is demand-based; switch coverage is probability of successful transfer on demand",
            "component availabilities are conditional on no common-cause event",
            "no repair, maintenance, partial degradation, non-stationarity or parameter uncertainty"
        ],
        "extended_limitations": (
            "Analytical scenario models only. Common-cause and switch-coverage parameters are "
            "illustrative inputs, not empirically estimated. The model excludes repair/maintenance "
            "dynamics, partial degradation, imperfect detection, load sharing, time-dependent "
            "dependencies and parameter uncertainty. Do not use as a field estimate or safety case."
        )
    }


def lab08_property_models():
    series = availability_series([0.99, 0.995, 0.999])
    parallel = availability_parallel_independent([0.99, 0.99])
    reliability = mission_reliability_exponential(0.001, 100)
    return {
        "series_availability": round(series, 8),
        "parallel_availability": round(parallel, 8),
        "mission_reliability": round(reliability, 8),
        **lab08_extended_property_models(),
        "assumptions": [
            "series: all components required and independent",
            "parallel: at least one component sufficient, independent failures, perfect switching",
            "reliability: constant failure rate and exponential lifetime",
        ],
        "limitations": "Illustrative calculations only; excludes common-cause failures, imperfect coverage, maintenance policy, partial degradation, non-stationarity and empirical parameter uncertainty.",
    }




def classify_reference_state(*, idp_available: bool, local_degraded_mode_validated: bool,
                              sensor_consistency_confirmed: bool, incident_suspected: bool = False,
                              recovery_checks_passed: bool = False,
                              process_authority_approved: bool = False) -> str:
    """Classify a synthetic reference state; it never commands equipment or selects a physical safe state."""
    values = {
        "idp_available": idp_available,
        "local_degraded_mode_validated": local_degraded_mode_validated,
        "sensor_consistency_confirmed": sensor_consistency_confirmed,
        "incident_suspected": incident_suspected,
        "recovery_checks_passed": recovery_checks_passed,
        "process_authority_approved": process_authority_approved,
    }
    if any(type(value) is not bool for value in values.values()):
        raise ValueError("all state inputs must be booleans")
    if incident_suspected or recovery_checks_passed or process_authority_approved:
        if not recovery_checks_passed or not sensor_consistency_confirmed:
            return "RECOVERY_ISOLATED"
        if not process_authority_approved:
            return "CONTROLLED_REENTRY_PENDING"
        return "CONTROLLED_REENTRY"
    if not sensor_consistency_confirmed:
        return "ENGINEERING_REVIEW_REQUIRED"
    if not idp_available:
        return "DEGRADED_LOCAL" if local_degraded_mode_validated else "ENGINEERING_REVIEW_REQUIRED"
    return "NORMAL"


def lab09_reference_state_guards():
    cases = {
        "normal": classify_reference_state(idp_available=True, local_degraded_mode_validated=False, sensor_consistency_confirmed=True),
        "validated_local_degraded": classify_reference_state(idp_available=False, local_degraded_mode_validated=True, sensor_consistency_confirmed=True),
        "unvalidated_local_mode": classify_reference_state(idp_available=False, local_degraded_mode_validated=False, sensor_consistency_confirmed=True),
        "sensor_disagreement": classify_reference_state(idp_available=True, local_degraded_mode_validated=True, sensor_consistency_confirmed=False),
        "incident_unchecked": classify_reference_state(idp_available=True, local_degraded_mode_validated=True, sensor_consistency_confirmed=True, incident_suspected=True),
        "checks_without_authority": classify_reference_state(idp_available=True, local_degraded_mode_validated=True, sensor_consistency_confirmed=True, recovery_checks_passed=True),
        "authorized_reentry": classify_reference_state(idp_available=True, local_degraded_mode_validated=True, sensor_consistency_confirmed=True, incident_suspected=True, recovery_checks_passed=True, process_authority_approved=True),
        "sensor_uncertain_during_recovery": classify_reference_state(idp_available=True, local_degraded_mode_validated=True, sensor_consistency_confirmed=False, incident_suspected=True, recovery_checks_passed=True, process_authority_approved=True),
    }
    expected = {
        "normal": "NORMAL",
        "validated_local_degraded": "DEGRADED_LOCAL",
        "unvalidated_local_mode": "ENGINEERING_REVIEW_REQUIRED",
        "sensor_disagreement": "ENGINEERING_REVIEW_REQUIRED",
        "incident_unchecked": "RECOVERY_ISOLATED",
        "checks_without_authority": "CONTROLLED_REENTRY_PENDING",
        "authorized_reentry": "CONTROLLED_REENTRY",
        "sensor_uncertain_during_recovery": "RECOVERY_ISOLATED",
    }
    return {"cases": cases, "expected": expected, "all_expected": cases == expected,
            "limitations": "Synthetic state classification only; no actuator command, no process safety logic, no operational parameters and no validation of a real safety state."}



def fit_weibull_2p_right_censored(failures, right_censored):
    """Fit a two-parameter Weibull by MLE with independent right censoring.

    This bounded educational implementation uses a one-dimensional bisection
    for the Weibull shape score and the profiled closed-form scale estimate.
    It is not a substitute for a validated statistical package or full
    uncertainty/diagnostic analysis.
    """
    def validate_times(values, name, allow_empty):
        if not isinstance(values, (list, tuple)) or (not values and not allow_empty):
            raise ValueError(f"{name} must be a non-empty sequence" if not allow_empty else f"{name} must be a sequence")
        checked = []
        for value in values:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{name} must contain finite positive numbers")
            number = float(value)
            if not math.isfinite(number) or number <= 0:
                raise ValueError(f"{name} must contain finite positive numbers")
            checked.append(number)
        return checked

    observed = validate_times(failures, "failures", False)
    censored = validate_times(right_censored, "right_censored", True)
    all_times = observed + censored
    d = len(observed)
    log_failures = sum(math.log(value) for value in observed)

    def shape_score(shape):
        powered = [value ** shape for value in all_times]
        denominator = sum(powered)
        return (1.0 / shape) + (log_failures / d) - (
            sum(weight * math.log(value) for weight, value in zip(powered, all_times)) / denominator
        )

    lower, upper = 1e-8, 1.0
    if shape_score(lower) <= 0:
        raise ValueError("data do not yield a finite positive Weibull shape root")
    while shape_score(upper) > 0 and upper < 1e6:
        upper *= 2.0
    if shape_score(upper) > 0:
        raise ValueError("could not bracket the Weibull shape MLE")

    for _ in range(200):
        middle = (lower + upper) / 2.0
        if shape_score(middle) > 0:
            lower = middle
        else:
            upper = middle
    shape = (lower + upper) / 2.0
    scale = (sum(value ** shape for value in all_times) / d) ** (1.0 / shape)
    weibull_loglik = (
        d * math.log(shape) - d * shape * math.log(scale)
        + (shape - 1.0) * log_failures
        - sum((value / scale) ** shape for value in all_times)
    )
    weibull_aic = 2.0 * 2 - 2.0 * weibull_loglik
    n = len(all_times)
    weibull_aicc = weibull_aic + (2.0 * 2 * 3) / (n - 2 - 1) if n > 3 else None


    # Approximate 95% profile-likelihood intervals using the asymptotic
    # chi-square(1) likelihood-ratio cutoff. These are not exact small-sample
    # coverage guarantees and do not replace residual/model-adequacy checks.
    lr_cutoff = 3.841458820694124
    target_loglik = weibull_loglik - lr_cutoff / 2.0

    def loglik_at(shape_value, scale_value):
        return (
            d * math.log(shape_value) - d * shape_value * math.log(scale_value)
            + (shape_value - 1.0) * log_failures
            - sum((value / scale_value) ** shape_value for value in all_times)
        )

    def profile_shape(log_shape):
        shape_value = math.exp(log_shape)
        scale_value = (sum(value ** shape_value for value in all_times) / d) ** (1.0 / shape_value)
        return loglik_at(shape_value, scale_value)

    def profile_scale(log_scale):
        scale_value = math.exp(log_scale)
        left, right = -8.0, 8.0
        golden = (math.sqrt(5.0) - 1.0) / 2.0
        x1 = right - golden * (right - left)
        x2 = left + golden * (right - left)
        f1 = loglik_at(math.exp(x1), scale_value)
        f2 = loglik_at(math.exp(x2), scale_value)
        for _ in range(160):
            if f1 > f2:
                right, x2, f2 = x2, x1, f1
                x1 = right - golden * (right - left)
                f1 = loglik_at(math.exp(x1), scale_value)
            else:
                left, x1, f1 = x1, x2, f2
                x2 = left + golden * (right - left)
                f2 = loglik_at(math.exp(x2), scale_value)
        optimum = (left + right) / 2.0
        if abs(optimum) > 7.9:
            raise ValueError("profile likelihood shape optimum reached search boundary")
        return loglik_at(math.exp(optimum), scale_value)

    def profile_interval(profile_function, center_log, direction):
        step = 0.25
        outside = center_log + direction * step
        for _ in range(80):
            if profile_function(outside) <= target_loglik:
                break
            step *= 1.5
            outside = center_log + direction * step
        else:
            raise ValueError("could not bracket profile-likelihood confidence limit")
        inside = center_log
        for _ in range(100):
            middle = (inside + outside) / 2.0
            if profile_function(middle) > target_loglik:
                inside = middle
            else:
                outside = middle
        return math.exp((inside + outside) / 2.0)

    beta_ci = [
        round(profile_interval(profile_shape, math.log(shape), -1.0), 8),
        round(profile_interval(profile_shape, math.log(shape), 1.0), 8),
    ]
    eta_ci = [
        round(profile_interval(profile_scale, math.log(scale), -1.0), 8),
        round(profile_interval(profile_scale, math.log(scale), 1.0), 8),
    ]

    total_time = sum(all_times)
    exponential_rate = d / total_time
    exponential_loglik = d * math.log(exponential_rate) - exponential_rate * total_time
    exponential_aic = 2.0 - 2.0 * exponential_loglik
    exponential_aicc = exponential_aic + (2.0 * 1 * 2) / (n - 1 - 1) if n > 2 else None

    return {
        "failures": d,
        "right_censored": len(censored),
        "total_units": n,
        "weibull_shape_beta": shape,
        "weibull_scale_eta_hours": scale,
        "weibull_log_likelihood": weibull_loglik,
        "weibull_aic": weibull_aic,
        "weibull_aicc": weibull_aicc,
        "weibull_shape_beta_profile_95_ci": beta_ci,
        "weibull_scale_eta_hours_profile_95_ci": eta_ci,
        "profile_ci_method": "approximate 95% likelihood-ratio profile intervals; chi-square(1) cutoff 3.8414588207",
        "exponential_rate_per_hour": exponential_rate,
        "exponential_log_likelihood": exponential_loglik,
        "exponential_aic": exponential_aic,
        "exponential_aicc": exponential_aicc,
        "delta_aic_weibull_minus_exponential": weibull_aic - exponential_aic,
        "delta_aicc_weibull_minus_exponential": (
            weibull_aicc - exponential_aicc
            if weibull_aicc is not None and exponential_aicc is not None else None
        ),
        "weibull_reliability_at_300h": math.exp(-((300.0 / scale) ** shape)),
        "exponential_reliability_at_300h": math.exp(-exponential_rate * 300.0),
        "weibull_mean_hours": scale * math.gamma(1.0 + 1.0 / shape),
        "weibull_stddev_hours": scale * math.sqrt(
            math.gamma(1.0 + 2.0 / shape) - math.gamma(1.0 + 1.0 / shape) ** 2
        ),
        "assumptions": [
            "independent and non-informative right censoring",
            "homogeneous iid population and one failure mode",
            "exact observed failure times and right-censoring times",
            "two-parameter Weibull or exponential lifetime model",
        ],
        "limitations": (
            "Small published example (10 failures, 10 right-censored at 500 h). "
            "No covariates, competing risks, interval censoring, truncation or frailty. "
            "Profile-likelihood intervals use an asymptotic chi-square cutoff and "
            "may have inaccurate coverage at this small sample size. Formal "
            "goodness-of-fit/residual diagnostics remain outstanding. "
            "AIC/AICc differences this small do not establish a uniquely best model."
        ),
    }


def lab10_nist_censored_weibull_example():
    """Reproduce the published NIST right-censored Weibull worked example."""
    failures = [54, 187, 216, 240, 244, 335, 361, 373, 375, 386]
    right_censored = [500] * 10
    fit = fit_weibull_2p_right_censored(failures, right_censored)
    return {
        "source": "NIST/SEMATECH Engineering Statistics Handbook, section 8.4.1.3",
        "source_url": "https://itl.nist.gov/div898/handbook/apr/section4/apr413.htm",
        "failure_times_hours": failures,
        "right_censoring_times_hours": right_censored,
        "fit": {key: round(value, 8) if isinstance(value, float) else value for key, value in fit.items()},
        "nist_reference": {
            "weibull_shape_beta": 1.7208,
            "weibull_scale_eta_hours": 606.5280,
            "weibull_log_likelihood": -75.135,
            "weibull_aic": 154.27,
        },
        "reference_match": (
            abs(fit["weibull_shape_beta"] - 1.7208) < 0.0001
            and abs(fit["weibull_scale_eta_hours"] - 606.5280) < 0.001
            and abs(fit["weibull_log_likelihood"] - (-75.135)) < 0.001
            and abs(fit["weibull_aic"] - 154.27) < 0.01
        ),
        "synthetic": False,
        "limitations": fit["limitations"],
    }


def run_all():
    labs={"LAB-FND-01A":lab01_authorization(),"LAB-FND-02A":lab02_asset_reconciliation(),
      "LAB-FND-03A":lab03_threat_model(),"LAB-FND-04A":lab04_identity(),
      "LAB-FND-05A":lab05_crypto_integrity(),"LAB-FND-06A":lab06_event_reconstruction(),
      "LAB-FND-07A":lab07_assurance(),"LAB-FND-08A":lab08_property_models(),"LAB-FND-09A":lab09_reference_state_guards(),
      "LAB-FND-10A":lab10_nist_censored_weibull_example()}
    checks={"authz_revocation":labs["LAB-FND-01A"]["revoked_access_denied"],
      "asset_stable_id_beats_hostname":labs["LAB-FND-02A"]["stable_resource_id"]["f1"]>=labs["LAB-FND-02A"]["hostname_baseline"]["f1"],
      "threat_paths_represented":labs["LAB-FND-03A"]["paths_found"]==labs["LAB-FND-03A"]["required_paths"],
      "identity_negative_tests":labs["LAB-FND-04A"]["all_expected"],
      "jwt_signature_verified":labs["LAB-FND-04A"]["signature_verified"],
      "crypto_tamper_rejected":labs["LAB-FND-05A"]["tamper_rejected"],
      "timeline_ordered":labs["LAB-FND-06A"]["chronological"],
      "audit_chain_tamper_detected":labs["LAB-FND-06A"]["tampering_detected"],
      "audit_chain_reordering_detected":labs["LAB-FND-06A"]["reordering_detected"],
      "assurance_stale_evidence_rejected":"C2" in labs["LAB-FND-07A"]["unsubstantiated_not_closed"],
      "property_models_validated":labs["LAB-FND-08A"]["series_availability"]==0.98406495 and labs["LAB-FND-08A"]["parallel_availability"]==0.9999 and labs["LAB-FND-08A"]["mission_reliability"]==0.90483742,
      "reference_state_guards_valid":labs["LAB-FND-09A"]["all_expected"],
      "common_cause_model_validated":math.isclose(labs["LAB-FND-08A"]["parallel_common_cause_availability"], 0.989901, rel_tol=0.0, abs_tol=1e-12),
      "imperfect_switch_model_validated":math.isclose(labs["LAB-FND-08A"]["standby_imperfect_switch_availability"], 0.9889209, rel_tol=0.0, abs_tol=1e-12),
      "sensitivity_is_monotonic":(
        labs["LAB-FND-08A"]["common_cause_sensitivity"][0]["system_availability"] > labs["LAB-FND-08A"]["common_cause_sensitivity"][1]["system_availability"] > labs["LAB-FND-08A"]["common_cause_sensitivity"][2]["system_availability"]
        and labs["LAB-FND-08A"]["switch_coverage_sensitivity"][0]["system_availability"] < labs["LAB-FND-08A"]["switch_coverage_sensitivity"][1]["system_availability"] < labs["LAB-FND-08A"]["switch_coverage_sensitivity"][2]["system_availability"]
      ),
      "nist_censored_weibull_example_reproduced":labs["LAB-FND-10A"]["reference_match"]}
    return {"schema_version":"1.0.0","seed":20261119,"synthetic_only":False,
            "data_scope":"mixed_synthetic_labs_and_published_reference_example",
            "checks":checks,"all_checks_passed":all(checks.values()),"labs":labs}

if __name__=="__main__": print(json.dumps(run_all(),indent=2,sort_keys=True))
