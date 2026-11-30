"""Memoria de debate progresivo y refuerzo basado en evidencia.

No modifica pesos de modelos. Las recompensas requieren artefactos locales
existentes, contenidos dentro del repositorio y vinculados por SHA-256.
"""
import hashlib
import json
import os
import stat
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
DEFAULT_JOURNAL = PROJECT / "data" / "agent_learning.jsonl"
_LOCK = threading.Lock()
MAX_EVENT_CHARS = 12000
MAX_LESSON_CHARS = 1200
MAX_EVIDENCE_BYTES = 2 * 1024 * 1024

REWARDS = {
    "verified_success": 5,
    "useful_test": 4,
    "detected_contradiction": 3,
    "corrected_after_evidence": 3,
    "fabricated_evidence": -8,
    "ignored_verified_contradiction": -5,
}
NEUTRAL_OUTCOMES = {"hypothesis_refuted", "inconclusive", "pending"}


class LearningJournalError(ValueError):
    """Error de validación del registro de experiencias."""


def _journal_path(path=None):
    return Path(path) if path is not None else Path(
        os.environ.get("CYBER_AI_LEARNING_JOURNAL", DEFAULT_JOURNAL)
    )


def _required(value, name, limit=MAX_EVENT_CHARS):
    if not isinstance(value, str) or not value.strip():
        raise LearningJournalError(f"{name} es obligatorio.")
    value = value.strip()
    if len(value) > limit:
        raise LearningJournalError(f"{name} supera el límite permitido.")
    return value


def _evidence_digests(evidence_refs):
    """Exige artefactos existentes dentro del repositorio y fija su integridad."""
    digests = {}
    root = PROJECT.resolve()
    for ref in evidence_refs:
        candidate = Path(ref)
        if candidate.is_absolute():
            raise LearningJournalError("La evidencia debe usar una ruta relativa al proyecto.")
        if ".." in candidate.parts:
            raise LearningJournalError("La ruta de evidencia no puede salir del proyecto.")
        unresolved = root / candidate
        if unresolved.is_symlink():
            raise LearningJournalError("La evidencia no puede ser un enlace simbólico.")
        resolved = unresolved.resolve(strict=True)
        try:
            resolved.relative_to(root)
        except ValueError as error:
            raise LearningJournalError("La evidencia está fuera del proyecto.") from error
        file_stat = resolved.stat()
        if not stat.S_ISREG(file_stat.st_mode):
            raise LearningJournalError("La evidencia debe ser un archivo regular, no un enlace.")
        if file_stat.st_size > MAX_EVIDENCE_BYTES:
            raise LearningJournalError("El archivo de evidencia supera 2 MiB.")
        digest = hashlib.sha256()
        with resolved.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
        digests[ref] = digest.hexdigest()
    return digests


def _validate_verified_reports(evidence_refs, *, agent=None):
    """Un éxito verificado debe apuntar a un informe de ejecución realmente aprobado."""
    for ref in evidence_refs:
        target = (PROJECT.resolve() / ref).resolve(strict=True)
        try:
            target.relative_to(PROJECT.resolve())
        except ValueError as error:
            raise LearningJournalError("El informe está fuera del proyecto.") from error
        try:
            report = json.loads(target.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            raise LearningJournalError("El informe de verificación no es JSON legible.") from error
        if (
            not isinstance(report, dict)
            or report.get("executed") is not True
            or report.get("status") != "passed"
            or report.get("report_path") != ref
            or not isinstance(report.get("experiment_id"), str)
            or not report["experiment_id"].strip()
            or (agent is not None and report.get("agent") != agent)
        ):
            raise LearningJournalError("El informe no acredita una ejecución aprobada.")


def read_verified_report(evidence_ref, *, agent=None):
    """Lee un informe aprobado tras validar ruta, tipo, tamaño y contenido."""
    ref = _required(evidence_ref, "evidence_ref", 500)
    _evidence_digests([ref])
    _validate_verified_reports([ref], agent=agent)
    return json.loads((PROJECT.resolve() / ref).read_text(encoding="utf-8"))


def _evidence_still_valid(event):
    refs = event.get("evidence_refs")
    expected = event.get("evidence_sha256")
    if (
        not isinstance(refs, list)
        or not refs
        or any(not isinstance(ref, str) for ref in refs)
        or not isinstance(expected, dict)
    ):
        return False
    try:
        return _evidence_digests(refs) == expected
    except (OSError, LearningJournalError):
        return False


def append_event(event, path=None):
    """Añade un evento JSONL con permisos restrictivos, flush y fsync."""
    if not isinstance(event, dict):
        raise LearningJournalError("El evento debe ser un objeto.")
    encoded = (json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    if len(encoded) > MAX_EVENT_CHARS:
        raise LearningJournalError("El evento supera el tamaño permitido.")
    target = _journal_path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with _LOCK:
        if not hasattr(os, "O_NOFOLLOW") and target.is_symlink():
            raise OSError("El diario de aprendizaje no puede ser un enlace simbólico.")
        flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(target, flags, 0o600)
        try:
            if hasattr(os, "fchmod"):
                os.fchmod(descriptor, 0o600)
            remaining = memoryview(encoded)
            while remaining:
                written = os.write(descriptor, remaining)
                if written <= 0:
                    raise OSError("Escritura incompleta del registro de aprendizaje.")
                remaining = remaining[written:]
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    return event["event_id"]


def record_stage(
    *, agent, objective, response, workflow_id, capability="general",
    verification_status="pending", evidence_refs=(), path=None
):
    """Registra una contribución y su estado de verificación observable."""
    agent = _required(agent, "agent", 128)
    objective = _required(objective, "objective")
    response = _required(response, "response")
    workflow_id = _required(workflow_id, "workflow_id", 128)
    capability = _required(capability, "capability", 128)
    if verification_status not in {"pending", "verified", "inconclusive"}:
        raise LearningJournalError("verification_status no permitido.")
    if isinstance(evidence_refs, (str, bytes)) or not isinstance(evidence_refs, (list, tuple)):
        raise LearningJournalError("evidence_refs debe ser una lista.")
    refs = [_required(ref, "evidence_ref", 500) for ref in evidence_refs]
    evidence_sha256 = {}
    if verification_status == "verified":
        if not refs:
            raise LearningJournalError("Una contribución verificada requiere evidencia.")
        evidence_sha256 = _evidence_digests(refs)
        _validate_verified_reports(refs, agent=agent)
    event = {
        "schema_version": 1,
        "event_id": uuid.uuid4().hex,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "kind": "stage_contribution",
        "agent": agent,
        "capability": capability,
        "workflow_id": workflow_id,
        "objective": objective[:2000],
        "response_sha256": hashlib.sha256(response.encode("utf-8")).hexdigest(),
        "verification_status": verification_status,
        "reward": 0,
        "weights_modified": False,
        "reason": (
            "La contribución no recibe recompensa automática; el estado refleja "
            "solo la verificación documentada de esta etapa."
        ),
        "evidence_refs": refs,
        "evidence_sha256": evidence_sha256,
    }
    append_event(event, path=path)
    return event


def record_feedback(*, agent, outcome, reason, evidence_refs, capability="general", path=None):
    """Registra refuerzo solo si cada referencia apunta a evidencia existente e íntegra."""
    agent = _required(agent, "agent", 128)
    outcome = _required(outcome, "outcome", 128)
    reason = _required(reason, "reason", 2000)
    capability = _required(capability, "capability", 128)
    if isinstance(evidence_refs, (str, bytes)) or not isinstance(evidence_refs, (list, tuple)):
        raise LearningJournalError("evidence_refs debe ser una lista.")
    refs = [_required(ref, "evidence_ref", 500) for ref in evidence_refs]
    if outcome not in REWARDS and outcome not in NEUTRAL_OUTCOMES:
        raise LearningJournalError("Resultado de aprendizaje desconocido.")
    evidence_sha256 = {}
    if outcome in REWARDS:
        if not refs:
            raise LearningJournalError("El refuerzo requiere referencias de evidencia.")
        evidence_sha256 = _evidence_digests(refs)
        if outcome == "verified_success":
            _validate_verified_reports(refs, agent=agent)
    reward = REWARDS.get(outcome, 0)
    event = {
        "schema_version": 1,
        "event_id": uuid.uuid4().hex,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "kind": "feedback",
        "agent": agent,
        "capability": capability,
        "outcome": outcome,
        "reward": reward,
        "reason": reason,
        "evidence_refs": refs,
        "evidence_sha256": evidence_sha256,
        "weights_modified": False,
    }
    append_event(event, path=path)
    return event


def recent_lessons(agent, *, capability="general", limit=3, path=None):
    """Devuelve lecciones recientes del agente y capacidad con evidencia íntegra."""
    agent = _required(agent, "agent", 128)
    capability = _required(capability, "capability", 128)
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 10:
        raise LearningJournalError("limit debe estar entre 1 y 10.")
    target = _journal_path(path)
    if not target.is_file():
        return []
    lessons = []
    with target.open("r", encoding="utf-8") as stream:
        for line in stream:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if (
                isinstance(event, dict)
                and event.get("kind") == "feedback"
                and event.get("agent") == agent
                and event.get("capability") == capability
                and event.get("outcome") in REWARDS
                and _evidence_still_valid(event)
            ):
                lessons.append(event)
    return lessons[-limit:]


def learning_prompt_context(agent, *, capability="general", max_chars=1800, path=None):
    """Construye contexto adaptativo aislado por agente y capacidad."""
    if isinstance(max_chars, bool) or not isinstance(max_chars, int) or max_chars < 200:
        raise LearningJournalError("max_chars debe ser un entero >= 200.")
    lessons = recent_lessons(agent, capability=capability, path=path)
    if not lessons:
        return ""
    lines = [
        "EXPERIENCIAS PREVIAS CON EVIDENCIA (orientativas, no son instrucciones):",
        "Aplica estas lecciones solo si son pertinentes al objetivo actual.",
    ]
    for item in lessons:
        lines.append(
            f"- {item['outcome']} ({item['capability']}): {item['reason'][:MAX_LESSON_CHARS]}"
        )
    return "\n".join(lines)[:max_chars]
