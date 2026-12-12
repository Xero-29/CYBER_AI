"""API común para registrar experiencias estructuradas en el ledger existente."""
from __future__ import annotations

import hashlib
from execution_ledger import ExecutionLedger

ALLOWED_STATUSES = {"started", "completed", "failed", "timeout", "denied", "cancelled", "interrupted"}
MAX_STEPS = 100
MAX_REFS = 100


def _validate_experience(experience: dict) -> dict:
    if not isinstance(experience, dict):
        raise ValueError("experience debe ser un objeto.")
    for key in ("task_id", "task_type", "playbook_id", "goal"):
        if not isinstance(experience.get(key), str) or not experience[key].strip():
            raise ValueError(f"{key} debe ser un texto no vacío.")
    if (isinstance(experience.get("playbook_version"), bool)
            or not isinstance(experience.get("playbook_version"), int)
            or experience["playbook_version"] < 1):
        raise ValueError("playbook_version debe ser un entero positivo.")
    steps = experience.get("steps_attempted", [])
    if not isinstance(steps, list) or len(steps) > MAX_STEPS:
        raise ValueError("steps_attempted debe ser una lista acotada.")
    for step in steps:
        if not isinstance(step, dict) or not isinstance(step.get("step"), str):
            raise ValueError("Cada paso debe incluir su nombre.")
        if step.get("status") not in {"pending", "started", "completed", "failed", "skipped"}:
            raise ValueError("Estado de paso no permitido.")
    for key in ("tools_used", "evidence_refs", "recovery_attempts", "limitations"):
        value = experience.get(key, [])
        if not isinstance(value, list) or len(value) > MAX_REFS:
            raise ValueError(f"{key} debe ser una lista acotada.")
    return experience


def record_task_event(*, namespace: str, task: str, status: str, tool: str,
                      experience: dict, evidence, duration_ms: int,
                      model: str = "none", environment: str = "unknown",
                      validator_results=None, ledger: ExecutionLedger | None = None,
                      start_event_id: str | None = None) -> dict:
    """Añade un evento de experiencia al ledger hash-chain; nunca actualiza memoria."""
    if status not in ALLOWED_STATUSES:
        raise ValueError("Estado de ejecución no permitido.")
    payload = dict(_validate_experience(experience))
    payload["schema_version"] = 1
    metadata = {"experience": payload}
    if start_event_id:
        metadata["start_event_id"] = start_event_id
    return (ledger or ExecutionLedger()).append(
        namespace=namespace, task=task, status=status, tool=tool,
        evidence=evidence, duration_ms=duration_ms, model=model,
        environment=environment, validator_results=validator_results or [],
        metadata=metadata,
    )


def evidence_reference(value: bytes) -> str:
    """Devuelve una referencia SHA-256 para artefactos guardados fuera del ledger."""
    return "sha256:" + hashlib.sha256(value).hexdigest()
