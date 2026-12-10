"""Durable, integrity-checked task checkpoints required before model unloads.

Checkpoints are stored locally with restrictive permissions. A model may be
unloaded by CYBER_AI only when its active task has a readable checkpoint whose
canonical payload hash verifies successfully.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
from pathlib import Path
from typing import Any

from safe_io import SafeWriteError, atomic_write_text, ensure_private_directory, read_regular_file

PROJECT = Path(__file__).resolve().parent
DEFAULT_ROOT = PROJECT / "data" / "recovery_checkpoints"
SCHEMA = "cyber-ai-recovery-checkpoint-v1"
REGISTRY_SCHEMA = "cyber-ai-active-model-registry-v1"
MAX_CHECKPOINT_BYTES = 64 * 1024 * 1024
_TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
_REQUIRED_FIELDS = {
    "task_id", "objective", "context", "messages", "plan", "decisions",
    "files", "results", "pending", "metadata",
}


class RecoveryCheckpointError(RuntimeError):
    """A recovery checkpoint is missing, unsafe, or cannot be verified."""


def _root_path(root: str | os.PathLike[str] | None) -> Path:
    path = Path(root) if root is not None else DEFAULT_ROOT
    path = Path(os.path.abspath(os.fspath(path)))
    try:
        return ensure_private_directory(path, create=True)
    except SafeWriteError as error:
        raise RecoveryCheckpointError(
            "La ruta de checkpoints no cumple las condiciones de almacenamiento privado."
        ) from error


def _validate_task_id(task_id: str) -> str:
    if not isinstance(task_id, str) or not _TASK_ID.fullmatch(task_id):
        raise RecoveryCheckpointError("task_id debe contener entre 1 y 128 caracteres seguros.")
    return task_id


def _canonical_json(value: Any) -> bytes:
    try:
        return json.dumps(
            value, ensure_ascii=False, sort_keys=True,
            separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise RecoveryCheckpointError("El checkpoint contiene datos que no se pueden serializar de forma segura.") from error


def _atomic_write(path: Path, content: bytes) -> None:
    if len(content) > MAX_CHECKPOINT_BYTES:
        raise RecoveryCheckpointError("El checkpoint supera el límite máximo de almacenamiento.")
    try:
        atomic_write_text(
            path,
            content.decode("utf-8"),
            mode=0o600,
            create_parents=False,
        )
        if read_regular_file(path, max_bytes=MAX_CHECKPOINT_BYTES) != content:
            raise RecoveryCheckpointError(
                "La verificación posterior a la escritura no coincide."
            )
    except RecoveryCheckpointError:
        raise
    except SafeWriteError as error:
        raise RecoveryCheckpointError(
            "No se pudo escribir y sincronizar el checkpoint de forma segura."
        ) from error


def _read_regular_file(path: Path) -> bytes:
    try:
        return read_regular_file(path, max_bytes=MAX_CHECKPOINT_BYTES)
    except SafeWriteError as error:
        raise RecoveryCheckpointError(
            "No existe un checkpoint legible, regular y privado para el modelo activo."
        ) from error


def save_recovery_checkpoint(
    task_id: str,
    payload: dict[str, Any],
    *,
    root: str | os.PathLike[str] | None = None,
) -> dict[str, Any]:
    """Persist the complete recovery payload, fsync it, and verify its hash."""
    task_id = _validate_task_id(task_id)
    if not isinstance(payload, dict):
        raise RecoveryCheckpointError("El contenido del checkpoint debe ser un objeto.")
    missing = sorted(_REQUIRED_FIELDS - payload.keys())
    if missing:
        raise RecoveryCheckpointError(f"Faltan campos obligatorios del checkpoint: {', '.join(missing)}.")
    if payload.get("task_id") != task_id:
        raise RecoveryCheckpointError("El task_id del contenido no coincide con el archivo.")
    for field in ("context", "plan", "decisions", "results", "metadata"):
        if not isinstance(payload.get(field), dict):
            raise RecoveryCheckpointError(f"{field} debe ser un objeto.")
    for field in ("messages", "files", "pending"):
        if not isinstance(payload.get(field), list):
            raise RecoveryCheckpointError(f"{field} debe ser una lista.")
    if not isinstance(payload.get("objective"), str) or not payload["objective"].strip():
        raise RecoveryCheckpointError("El objetivo original es obligatorio.")

    clean_payload = json.loads(_canonical_json(payload).decode("utf-8"))
    digest = hashlib.sha256(_canonical_json(clean_payload)).hexdigest()
    envelope = {"schema": SCHEMA, "payload": clean_payload, "sha256": digest}
    encoded = _canonical_json(envelope) + b"\n"
    directory = _root_path(root)
    destination = directory / f"{task_id}.json"
    _atomic_write(destination, encoded)
    restored = load_recovery_checkpoint(task_id, root=directory)
    if restored["sha256"] != digest or restored["payload"] != clean_payload:
        raise RecoveryCheckpointError("La comprobación de integridad del checkpoint falló.")
    return {"task_id": task_id, "path": str(destination), "sha256": digest, "verified": True}


def recovery_checkpoint_exists(
    task_id: str,
    *,
    root: str | os.PathLike[str] | None = None,
) -> bool:
    """Return whether a task checkpoint path exists; loading still verifies it."""
    task_id = _validate_task_id(task_id)
    directory = _root_path(root)
    path = directory / f"{task_id}.json"
    return path.exists() or path.is_symlink()


def load_recovery_checkpoint(
    task_id: str,
    *,
    root: str | os.PathLike[str] | None = None,
) -> dict[str, Any]:
    """Read a checkpoint and reject schema, content, or hash corruption."""
    task_id = _validate_task_id(task_id)
    directory = _root_path(root)
    raw = _read_regular_file(directory / f"{task_id}.json")
    try:
        envelope = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RecoveryCheckpointError("El checkpoint no contiene JSON válido.") from error
    if not isinstance(envelope, dict) or envelope.get("schema") != SCHEMA:
        raise RecoveryCheckpointError("El esquema del checkpoint no es compatible.")
    payload = envelope.get("payload")
    if not isinstance(payload, dict) or payload.get("task_id") != task_id:
        raise RecoveryCheckpointError("El contenido del checkpoint no corresponde a la tarea.")
    digest = hashlib.sha256(_canonical_json(payload)).hexdigest()
    stored_digest = envelope.get("sha256")
    if not isinstance(stored_digest, str) or not hmac.compare_digest(digest, stored_digest):
        raise RecoveryCheckpointError("El hash del checkpoint no coincide.")
    missing = _REQUIRED_FIELDS - payload.keys()
    if missing:
        raise RecoveryCheckpointError("El checkpoint está incompleto.")
    return {"payload": payload, "sha256": digest, "path": str(directory / f"{task_id}.json")}


def _registry_path(root: Path) -> Path:
    return root / "active_models.json"


def _read_registry(root: Path) -> dict[str, str]:
    path = _registry_path(root)
    try:
        raw = _read_regular_file(path)
    except RecoveryCheckpointError as error:
        if not path.exists() and not path.is_symlink():
            return {}
        raise error
    try:
        envelope = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RecoveryCheckpointError("El registro de modelos activos está dañado.") from error
    if not isinstance(envelope, dict) or envelope.get("schema") != REGISTRY_SCHEMA:
        raise RecoveryCheckpointError("El esquema del registro de modelos activos no es válido.")
    entries = envelope.get("models")
    if not isinstance(entries, dict):
        raise RecoveryCheckpointError("El registro de modelos activos no es válido.")
    cleaned = {}
    for model, entry in entries.items():
        if (
            not isinstance(model, str) or not model
            or not isinstance(entry, dict)
            or not isinstance(entry.get("task_id"), str)
            or not isinstance(entry.get("sha256"), str)
        ):
            raise RecoveryCheckpointError("El registro contiene una asociación inválida.")
        cleaned[model] = {
            "task_id": entry["task_id"],
            "sha256": entry["sha256"],
            "dirty": bool(entry.get("dirty", False)),
        }
    return cleaned


def _write_registry(root: Path, entries: dict[str, Any]) -> None:
    envelope = {"schema": REGISTRY_SCHEMA, "models": entries}
    _atomic_write(_registry_path(root), _canonical_json(envelope) + b"\n")
    if _read_registry(root) != entries:
        raise RecoveryCheckpointError("No se pudo verificar el registro de modelos activos.")


def register_active_model(
    model: str,
    task_id: str,
    checkpoint_sha256: str,
    *,
    root: str | os.PathLike[str] | None = None,
) -> None:
    """Associate a loaded model with a checkpoint that has just been verified."""
    if not isinstance(model, str) or not model.strip():
        raise RecoveryCheckpointError("El modelo activo no es válido.")
    saved = load_recovery_checkpoint(task_id, root=root)
    if not hmac.compare_digest(saved["sha256"], str(checkpoint_sha256)):
        raise RecoveryCheckpointError("El registro no coincide con el hash del checkpoint.")
    if saved["payload"]["metadata"].get("model") != model:
        raise RecoveryCheckpointError("El modelo del checkpoint no coincide con el modelo activo.")
    directory = _root_path(root)
    entries = _read_registry(directory)
    previous = entries.get(model)
    if previous:
        previous_checkpoint = load_recovery_checkpoint(
            previous["task_id"], root=directory
        )
        hashes_match = hmac.compare_digest(
            previous_checkpoint["sha256"], previous["sha256"]
        )
        same_task = previous.get("task_id") == task_id
        if previous.get("dirty", False) and hashes_match:
            raise RecoveryCheckpointError(
                "No se puede sustituir el registro: existe una generación sin checkpoint confirmado."
            )
        if not same_task and not previous.get("dirty", False) and not hashes_match:
            raise RecoveryCheckpointError(
                "No se puede sustituir el registro: el checkpoint anterior no coincide."
            )
        # Una misma tarea puede actualizar su checkpoint durante la generación.
        # Para otra tarea, solo se permite reemplazar un registro limpio o uno
        # dirty cuyo hash ya cambió tras una escritura confirmada.
        if previous_checkpoint["payload"]["metadata"].get("model") != model:
            raise RecoveryCheckpointError(
                "No se puede sustituir el registro: el checkpoint anterior pertenece a otro modelo."
            )
    entries[model] = {
        "task_id": task_id,
        "sha256": saved["sha256"],
        "dirty": False,
    }
    _write_registry(directory, entries)


def mark_active_model_dirty(
    model: str,
    task_id: str,
    *,
    root: str | os.PathLike[str] | None = None,
) -> None:
    """Mark a model unsafe to unload before sending the next generation request."""
    directory = _root_path(root)
    entries = _read_registry(directory)
    entry = entries.get(model)
    if not entry or entry.get("task_id") != task_id:
        raise RecoveryCheckpointError(
            "No se puede iniciar generación: el modelo no tiene checkpoint registrado."
        )
    saved = load_recovery_checkpoint(task_id, root=directory)
    if not hmac.compare_digest(saved["sha256"], entry["sha256"]):
        raise RecoveryCheckpointError(
            "No se puede iniciar generación: el checkpoint registrado no coincide."
        )
    entries[model] = {
        "task_id": task_id,
        "sha256": saved["sha256"],
        "dirty": True,
    }
    _write_registry(directory, entries)


def unregister_active_model(
    model: str,
    *,
    root: str | os.PathLike[str] | None = None,
) -> None:
    """Remove a model from the active registry only after a confirmed unload."""
    directory = _root_path(root)
    entries = _read_registry(directory)
    if model in entries:
        del entries[model]
        _write_registry(directory, entries)


def checkpoint_before_unload(
    active_models: list[str] | tuple[str, ...],
    target_model: str,
    *,
    root: str | os.PathLike[str] | None = None,
) -> list[dict[str, Any]]:
    """Fail closed unless every other active model has a verified recovery file."""
    directory = _root_path(root)
    entries = _read_registry(directory)
    verified = []
    reconciled_registry = False
    for model in active_models:
        if not isinstance(model, str) or not model or model == target_model:
            continue
        entry = entries.get(model)
        if entry is None:
            raise RecoveryCheckpointError(
                f"No se descargará {model}: no existe un checkpoint registrado. "
                "Guarda o cierra esa sesión manualmente antes de continuar."
            )
        saved = load_recovery_checkpoint(entry["task_id"], root=directory)
        hashes_match = hmac.compare_digest(saved["sha256"], entry["sha256"])
        if entry.get("dirty", False):
            # Si el hash cambió, el checkpoint fue escrito y verificado después
            # de marcar la generación como pendiente, pero el proceso pudo caer
            # antes de limpiar el registro. Si no cambió, la respuesta no quedó
            # confirmada en SSD y la descarga debe seguir bloqueada.
            if hashes_match:
                raise RecoveryCheckpointError(
                    f"No se descargará {model}: existe una generación sin checkpoint confirmado."
                )
            entry["sha256"] = saved["sha256"]
            entry["dirty"] = False
            reconciled_registry = True
        elif not hashes_match:
            raise RecoveryCheckpointError(
                f"No se descargará {model}: su checkpoint no coincide con el registro."
            )
        if saved["payload"]["metadata"].get("model") != model:
            raise RecoveryCheckpointError(f"No se descargará {model}: el checkpoint pertenece a otro modelo.")
        verified.append({"model": model, "task_id": entry["task_id"], "sha256": saved["sha256"]})
    if reconciled_registry:
        _write_registry(directory, entries)
    return verified


__all__ = [
    "RecoveryCheckpointError",
    "save_recovery_checkpoint",
    "load_recovery_checkpoint",
    "recovery_checkpoint_exists",
    "register_active_model",
    "mark_active_model_dirty",
    "unregister_active_model",
    "checkpoint_before_unload",
]
