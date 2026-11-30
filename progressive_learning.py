"""Memoria de debate progresivo y refuerzo basado en evidencia.

No modifica pesos de modelos. Las hipótesis sin verificar no reciben premio
ni penalización; solo los resultados respaldados por evidencia verificable
pueden producir refuerzo.
"""
import hashlib
import json
import os
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
DEFAULT_JOURNAL = PROJECT / "data" / "agent_learning.jsonl"
_LOCK = threading.Lock()
MAX_EVENT_CHARS = 12000
MAX_LESSON_CHARS = 1200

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


def append_event(event, path=None):
    """Añade un evento JSONL atómico, con flush y fsync."""
    if not isinstance(event, dict):
        raise LearningJournalError("El evento debe ser un objeto.")
    encoded = (json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    if len(encoded) > MAX_EVENT_CHARS:
        raise LearningJournalError("El evento supera el tamaño permitido.")
    target = _journal_path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with _LOCK:
        descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        try:
            written = os.write(descriptor, encoded)
            if written != len(encoded):
                raise OSError("Escritura incompleta del registro de aprendizaje.")
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    return event["event_id"]


def record_stage(
    *, agent, objective, response, workflow_id,
    verification_status="pending", evidence_refs=(), path=None
):
    """Registra una contribución y su estado de verificación observable."""
    agent = _required(agent, "agent", 128)
    objective = _required(objective, "objective")
    response = _required(response, "response")
    workflow_id = _required(workflow_id, "workflow_id", 128)
    if verification_status not in {"pending", "verified", "inconclusive"}:
        raise LearningJournalError("verification_status no permitido.")
    if isinstance(evidence_refs, (str, bytes)) or not isinstance(evidence_refs, (list, tuple)):
        raise LearningJournalError("evidence_refs debe ser una lista.")
    refs = [_required(ref, "evidence_ref", 500) for ref in evidence_refs]
    if verification_status == "verified" and not refs:
        raise LearningJournalError("Una contribución verificada requiere evidencia.")
    event = {
        "schema_version": 1,
        "event_id": uuid.uuid4().hex,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "kind": "stage_contribution",
        "agent": agent,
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
    }
    append_event(event, path=path)
    return event


def record_feedback(*, agent, outcome, reason, evidence_refs, capability="general", path=None):
    """Registra refuerzo solo cuando existe una referencia de evidencia.

    Refutar una hipótesis, no disponer de pruebas o declarar incertidumbre
    son resultados neutrales. La penalización requiere evidencia explícita
    de una conducta incorrecta, no el mero desacuerdo con una hipótesis.
    """
    agent = _required(agent, "agent", 128)
    outcome = _required(outcome, "outcome", 128)
    reason = _required(reason, "reason", 2000)
    capability = _required(capability, "capability", 128)
    if isinstance(evidence_refs, (str, bytes)) or not isinstance(evidence_refs, (list, tuple)):
        raise LearningJournalError("evidence_refs debe ser una lista.")
    refs = [_required(ref, "evidence_ref", 500) for ref in evidence_refs]
    if outcome not in REWARDS and outcome not in NEUTRAL_OUTCOMES:
        raise LearningJournalError("Resultado de aprendizaje desconocido.")
    if outcome in REWARDS and not refs:
        raise LearningJournalError("El refuerzo requiere referencias de evidencia.")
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
        "weights_modified": False,
    }
    append_event(event, path=path)
    return event


def recent_lessons(agent, *, limit=3, path=None):
    """Devuelve aprendizajes recientes y evidenciados para adaptar prompts."""
    agent = _required(agent, "agent", 128)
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
                and event.get("evidence_refs")
                and event.get("outcome") in REWARDS
            ):
                lessons.append(event)
    return lessons[-limit:]


def learning_prompt_context(agent, *, max_chars=1800, path=None):
    """Construye contexto adaptativo sin convertir experiencias en hechos."""
    if isinstance(max_chars, bool) or not isinstance(max_chars, int) or max_chars < 200:
        raise LearningJournalError("max_chars debe ser un entero >= 200.")
    lessons = recent_lessons(agent, path=path)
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
