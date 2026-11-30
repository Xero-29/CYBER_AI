#!/usr/bin/env python3
"""Registro de resultados útiles y fallidos para curación humana y aprendizaje.

Las ejecuciones se capturan como pendientes. Solo un revisor puede clasificarlas
y aprobarlas para construir datasets; el registro nunca entrena pesos por sí solo.
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TASK_LOG = ROOT / "data" / "agent_tasks.jsonl"
EXPERIENCE_LOG = ROOT / "data" / "experience_feedback.jsonl"
DATASET = ROOT / "datasets" / "training" / "examples.jsonl"
MAX_RECORD_BYTES = 512 * 1024


def _now():
    return datetime.now(timezone.utc).isoformat()


def _safe_text(value, limit=12000):
    text = str(value or "").strip()
    text = re.sub(r"-----BEGIN [^-]*PRIVATE KEY-----.*?-----END [^-]*PRIVATE KEY-----",
                  "[REDACTED PRIVATE KEY]", text, flags=re.S)
    text = re.sub(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+", "Bearer [REDACTED]", text)
    text = re.sub(r"(?i)\b(api[_-]?key|access[_-]?token|refresh[_-]?token|password|passwd|secret)\b\s*([:=])\s*(\"[^\"]*\"|'[^']*'|[^\s,;]+)",
                  r"\1\2[REDACTED]", text)
    text = re.sub(r"(?i)(https?://)[^/@\s:]+:[^/@\s]+@", r"\1[REDACTED]@", text)
    return text[:limit]


def _read_jsonl(path):
    path = Path(path)
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("La ruta contiene un enlace simbólico.")
    if not path.exists():
        return []
    if not path.is_file():
        raise ValueError("La ruta no es un archivo regular.")
    items = []
    with path.open("rb") as stream:
        for number, raw in enumerate(stream, 1):
            if len(raw) > MAX_RECORD_BYTES:
                raise ValueError(f"Registro excesivo en línea {number}.")
            if not raw.strip():
                continue
            try:
                item = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                raise ValueError(f"JSONL corrupto en línea {number}.") from error
            if isinstance(item, dict):
                items.append(item)
    return items


def _append(event, path=EXPERIENCE_LOG):
    path = Path(path)
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("La ruta del registro contiene un enlace simbólico.")
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_suffix(path.suffix + ".lock")
    if lock_path.is_symlink():
        raise ValueError("El lock no puede ser un enlace simbólico.")
    flags = os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(lock_path, flags, 0o600)
    with os.fdopen(fd, "r+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        fd = os.open(path, os.O_CREAT | os.O_APPEND | os.O_WRONLY |
                     getattr(os, "O_NOFOLLOW", 0), 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as output:
            output.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
            output.flush()
            os.fsync(output.fileno())
        fcntl.flock(lock, fcntl.LOCK_UN)


def _latest_by_task(events):
    latest = {}
    for event in events:
        task_id = event.get("task_id")
        if isinstance(task_id, str) and task_id:
            latest.setdefault(task_id, []).append(event)
    return latest


def capture_task(task_id, *, task_log=TASK_LOG, experience_log=EXPERIENCE_LOG):
    if not isinstance(task_id, str) or not task_id.strip():
        raise ValueError("task_id obligatorio.")
    tasks = [item for item in _read_jsonl(task_log) if item.get("task_id") == task_id]
    if not tasks:
        raise ValueError("No existe una ejecución con ese task_id en agent_tasks.jsonl.")
    task = tasks[-1]
    events = _read_jsonl(experience_log)
    current = _latest_by_task(events).get(task_id, [])
    if any(item.get("event") in {"reviewed", "approved"} for item in current):
        return {"captured": False, "reason": "task_already_reviewed", "task_id": task_id}
    response = _safe_text(task.get("response", ""), 12000)
    previous_capture = next((item for item in reversed(current) if item.get("event") == "captured"), None)
    response_hash = hashlib.sha256(response.encode()).hexdigest()
    if previous_capture and previous_capture.get("response_sha256") == response_hash:
        return {"captured": False, "reason": "same_result_already_captured", "task_id": task_id}
    prompt = _safe_text(task.get("task", ""), 8000)
    if not prompt:
        raise ValueError("La ejecución no conserva la tarea original.")
    event = {
        "schema": "cyber-ai-experience-v1",
        "event": "captured",
        "task_id": task_id,
        "timestamp": _now(),
        "agent": _safe_text(task.get("agent"), 128),
        "model": _safe_text(task.get("model"), 256),
        "generation_status": _safe_text(task.get("generation_status") or task.get("done_reason"), 64),
        "task_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "response_sha256": response_hash,
        "task": prompt,
        "response": response,
        "review_status": "pending",
        "outcome": None,
    }
    _append(event, experience_log)
    return {"captured": True, "task_id": task_id, "review_status": "pending"}


def capture_failure(task_id, task, error, *, experience_log=EXPERIENCE_LOG):
    """Registra fallos de ejecución del agente aunque no exista respuesta generada."""
    if not isinstance(task_id, str) or not task_id.strip():
        raise ValueError("task_id obligatorio.")
    prompt = _safe_text(task, 8000)
    if not prompt:
        raise ValueError("La tarea original es obligatoria.")
    current = _latest_by_task(_read_jsonl(experience_log)).get(task_id, [])
    if any(item.get("event") in {"reviewed", "approved"} for item in current):
        return {"captured": False, "reason": "task_already_reviewed", "task_id": task_id}
    response = ""
    response_hash = hashlib.sha256(response.encode()).hexdigest()
    previous_capture = next((item for item in reversed(current) if item.get("event") == "captured"), None)
    if previous_capture and previous_capture.get("generation_status") == "execution_failed" and previous_capture.get("response_sha256") == response_hash:
        return {"captured": False, "reason": "same_failure_already_captured", "task_id": task_id}
    _append({
        "schema": "cyber-ai-experience-v1",
        "event": "captured",
        "task_id": task_id,
        "timestamp": _now(),
        "agent": "unknown",
        "model": "unknown",
        "generation_status": "execution_failed",
        "failure_reason": _safe_text(error, 2000),
        "task_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "response_sha256": response_hash,
        "task": prompt,
        "response": response,
        "review_status": "pending",
        "outcome": None,
    }, experience_log)
    return {"captured": True, "task_id": task_id, "review_status": "pending",
            "generation_status": "execution_failed"}


def review_task(task_id, *, verdict, evidence, reviewer, correction=None,
                experience_log=EXPERIENCE_LOG):
    if verdict not in {"works", "failed"}:
        raise ValueError("verdict debe ser works o failed.")
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise ValueError("Se requiere reviewer.")
    if not isinstance(evidence, str) or not evidence.strip():
        raise ValueError("Se requiere evidencia concreta.")
    if verdict == "failed" and (not isinstance(correction, str) or not correction.strip()):
        raise ValueError("Para un fallo se requiere una respuesta o procedimiento corregido.")
    records = _latest_by_task(_read_jsonl(experience_log)).get(task_id, [])
    captured_event = next((item for item in reversed(records) if item.get("event") == "captured"), None)
    if captured_event is None:
        raise ValueError("Primero captura la ejecución.")
    if verdict == "works" and not captured_event.get("response"):
        raise ValueError("No se puede marcar como exitosa una ejecución sin respuesta.")
    if any(item.get("event") == "approved" for item in records):
        raise ValueError("Una experiencia aprobada es inmutable; crea una nueva ejecución para corregirla.")
    event = {
        "schema": "cyber-ai-experience-v1",
        "event": "reviewed",
        "task_id": task_id,
        "timestamp": _now(),
        "outcome": verdict,
        "reviewer": _safe_text(reviewer, 128),
        "evidence": _safe_text(evidence, 4000),
        "correction": _safe_text(correction, 12000) if correction else None,
    }
    _append(event, experience_log)
    return {"reviewed": True, "task_id": task_id, "outcome": verdict}


def approve_task(task_id, *, reviewer, evidence, experience_log=EXPERIENCE_LOG):
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise ValueError("Se requiere reviewer.")
    if not isinstance(evidence, str) or not evidence.strip():
        raise ValueError("Se requiere evidencia de aprobación.")
    records = _latest_by_task(_read_jsonl(experience_log)).get(task_id, [])
    captured = next((item for item in reversed(records) if item.get("event") == "captured"), None)
    review = next((item for item in reversed(records) if item.get("event") == "reviewed"), None)
    if not captured or not review or review.get("outcome") not in {"works", "failed"}:
        raise ValueError("La experiencia necesita una revisión works/failed antes de aprobarse.")
    if any(item.get("event") == "approved" for item in records):
        return {"approved": False, "reason": "already_approved", "task_id": task_id}
    if review.get("outcome") == "failed" and not review.get("correction"):
        raise ValueError("No se aprueba un fallo sin corrección.")
    _append({
        "schema": "cyber-ai-experience-v1",
        "event": "approved",
        "task_id": task_id,
        "timestamp": _now(),
        "reviewer": _safe_text(reviewer, 128),
        "evidence": _safe_text(evidence, 4000),
    }, experience_log)
    return {"approved": True, "task_id": task_id, "outcome": review["outcome"]}


def experience_report(experience_log=EXPERIENCE_LOG):
    grouped = _latest_by_task(_read_jsonl(experience_log))
    counts = {"pending": 0, "works": 0, "failed": 0, "approved": 0}
    items = []
    for task_id, records in grouped.items():
        captured = next((item for item in reversed(records) if item.get("event") == "captured"), None)
        review = next((item for item in reversed(records) if item.get("event") == "reviewed"), None)
        approved = any(item.get("event") == "approved" for item in records)
        if review:
            counts[review["outcome"]] += 1
        elif captured:
            counts["pending"] += 1
        if approved:
            counts["approved"] += 1
        if captured:
            items.append({
                "task_id": task_id,
                "generation_status": captured.get("generation_status"),
                "outcome": review.get("outcome") if review else "pending",
                "approved": approved,
            })
    return {"tasks": len(grouped), "counts": counts, "items": items[-50:]}


def export_approved_to_dataset(*, dataset=DATASET, experience_log=EXPERIENCE_LOG):
    """Agrega experiencias aprobadas al dataset sin duplicar IDs ni aprobar borradores."""
    grouped = _latest_by_task(_read_jsonl(experience_log))
    existing = _read_jsonl(dataset)
    by_id = {item.get("id"): item for item in existing}
    added = 0
    for task_id, records in grouped.items():
        captured = next((item for item in records if item.get("event") == "captured"), None)
        review = next((item for item in reversed(records) if item.get("event") == "reviewed"), None)
        approved = any(item.get("event") == "approved" for item in records)
        if not captured or not review or not approved:
            continue
        identifier = "experience-" + hashlib.sha256(task_id.encode()).hexdigest()[:20]
        if identifier in by_id:
            continue
        answer = review.get("correction") if review["outcome"] == "failed" else captured["response"]
        example = {
            "id": identifier,
            "domain": "cybersecurity:reviewed_experience",
            "task_type": "corrected_task" if review["outcome"] == "failed" else "successful_task",
            "quality_status": "approved",
            "outcome": review["outcome"],
            "source_task_id": task_id,
            "reviewer": next((item.get("reviewer") for item in reversed(records)
                              if item.get("event") == "approved"), review.get("reviewer")),
            "review_evidence": review.get("evidence", ""),
            "rejected_response": (
                captured.get("response") or
                ("La ejecución falló: " + str(captured.get("failure_reason") or "sin detalle"))
            ) if review["outcome"] == "failed" else None,
            "messages": [
                {"role": "system", "content": "Resuelve la tarea con rigor. Distingue evidencia de inferencia y no inventes resultados."},
                {"role": "user", "content": captured["task"]},
                {"role": "assistant", "content": answer},
            ],
            "evidence_refs": ["experience_task:" + task_id],
        }
        by_id[identifier] = example
        added += 1
    if not added:
        return {"added": 0, "total": len(existing), "reason": "no_new_approved_experiences"}
    target = Path(dataset)
    if target.is_symlink() or target.parent.is_symlink():
        raise ValueError("El dataset no puede contener enlaces simbólicos.")
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.name + ".tmp")
    if temporary.exists() or temporary.is_symlink():
        raise ValueError("Existe un archivo temporal; no se sobrescribe.")
    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(temporary, flags, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as output:
            for item in by_id.values():
                output.write(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n")
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary, target)
    except Exception:
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass
        raise
    return {"added": added, "total": len(by_id), "dataset": str(target)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    capture = sub.add_parser("capture")
    capture.add_argument("task_id")
    review = sub.add_parser("review")
    review.add_argument("task_id")
    review.add_argument("--verdict", choices=("works", "failed"), required=True)
    review.add_argument("--evidence", required=True)
    review.add_argument("--reviewer", required=True)
    review.add_argument("--correction")
    approve = sub.add_parser("approve")
    approve.add_argument("task_id")
    approve.add_argument("--reviewer", required=True)
    approve.add_argument("--evidence", required=True)
    sub.add_parser("report")
    export = sub.add_parser("export")
    export.add_argument("--dataset", default=str(DATASET))
    args = parser.parse_args()
    if args.command == "capture":
        result = capture_task(args.task_id)
    elif args.command == "review":
        result = review_task(args.task_id, verdict=args.verdict, evidence=args.evidence,
                             reviewer=args.reviewer, correction=args.correction)
    elif args.command == "approve":
        result = approve_task(args.task_id, reviewer=args.reviewer, evidence=args.evidence)
    elif args.command == "report":
        result = experience_report()
    else:
        result = export_approved_to_dataset(dataset=args.dataset)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
