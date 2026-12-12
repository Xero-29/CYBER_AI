#!/usr/bin/env python3
"""Cola durable y worker por lotes para investigación autónoma de CYBER_AI.

La política está desactivada por defecto. Este módulo solo coordina investigación
web y genera informes pendientes de revisión; no descarga documentos, no escribe
en memoria verificada y no entrena ni modifica pesos del modelo.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import signal
import time
import sqlite3
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POLICY_PATH = ROOT / "config" / "autonomous_research.json"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso_now() -> str:
    return utc_now().isoformat()


def load_policy(path: Path = POLICY_PATH) -> dict:
    policy = json.loads(path.read_text(encoding="utf-8"))
    required = {
        "enabled": bool,
        "max_tasks_per_day": int,
        "max_results_per_task": int,
        "max_runtime_seconds": int,
        "max_concurrent_tasks": int,
        "max_attempts": int,
        "minimum_free_disk_bytes": int,
        "database_path": str,
    }
    for key, expected in required.items():
        if key not in policy or type(policy[key]) is not expected:
            raise ValueError(f"Política inválida: {key}")
    for key in (
        "max_tasks_per_day", "max_results_per_task", "max_runtime_seconds",
        "max_concurrent_tasks", "max_attempts", "minimum_free_disk_bytes",
    ):
        if policy[key] <= 0:
            raise ValueError(f"{key} debe ser mayor que cero.")
    if policy["max_concurrent_tasks"] != 1:
        raise ValueError("La primera versión solo admite una tarea concurrente.")
    if policy.get("allow_recursive_crawling") is not False:
        raise ValueError("El crawling recursivo debe permanecer desactivado.")
    if policy.get("allow_automatic_model_weight_updates") is not False:
        raise ValueError("La actualización automática de pesos debe permanecer desactivada.")
    return policy


def database_path(policy: dict) -> Path:
    override = os.environ.get("CYBER_AI_RESEARCH_DB")
    path = Path(override).expanduser() if override else Path(policy["database_path"])
    return path if path.is_absolute() else ROOT / path


def connect(policy: dict) -> sqlite3.Connection:
    path = database_path(policy)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path, timeout=15)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA foreign_keys=ON")
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS research_tasks (
            task_id TEXT PRIMARY KEY,
            topic_id TEXT,
            area TEXT,
            query TEXT NOT NULL,
            priority INTEGER NOT NULL DEFAULT 50,
            status TEXT NOT NULL CHECK(status IN
                ('pending','running','awaiting_review','approved','rejected','failed')),
            attempts INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            lease_until TEXT,
            report_json TEXT,
            report_markdown TEXT,
            error TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_research_tasks_queue
            ON research_tasks(status, priority DESC, created_at);
        """
    )
    return connection


def enqueue(policy: dict, query: str, *, topic_id: str | None = None,
            area: str | None = None, priority: int = 50) -> str:
    query = query.strip()
    if not query or len(query) > 1000:
        raise ValueError("La consulta debe contener entre 1 y 1000 caracteres.")
    if not 0 <= priority <= 100:
        raise ValueError("priority debe estar entre 0 y 100.")
    task_id = str(uuid.uuid4())
    now = iso_now()
    with connect(policy) as db:
        db.execute(
            """INSERT INTO research_tasks
            (task_id,topic_id,area,query,priority,status,created_at,updated_at)
            VALUES (?,?,?,?,?,'pending',?,?)""",
            (task_id, topic_id, area, query, priority, now, now),
        )
    return task_id


def list_tasks(policy: dict, limit: int = 50) -> list[dict]:
    if not 1 <= limit <= 500:
        raise ValueError("limit debe estar entre 1 y 500.")
    with connect(policy) as db:
        rows = db.execute(
            """SELECT task_id,topic_id,area,query,priority,status,attempts,
                      created_at,updated_at,report_json,report_markdown,error
               FROM research_tasks ORDER BY created_at DESC LIMIT ?""",
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]


def _recover_expired_leases(db: sqlite3.Connection) -> None:
    now = iso_now()
    db.execute(
        """UPDATE research_tasks
           SET status='pending', lease_until=NULL, updated_at=?
           WHERE status='running' AND lease_until IS NOT NULL AND lease_until < ?""",
        (now, now),
    )


def claim_next(policy: dict) -> dict | None:
    if not policy["enabled"]:
        return None
    if shutil.disk_usage(ROOT).free < policy["minimum_free_disk_bytes"]:
        raise RuntimeError("Espacio libre por debajo del mínimo configurado.")
    now = utc_now()
    day_start = now.replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
    with connect(policy) as db:
        db.execute("BEGIN IMMEDIATE")
        _recover_expired_leases(db)
        started_today = db.execute(
            """SELECT COUNT(*) FROM research_tasks
               WHERE attempts > 0 AND updated_at >= ?""",
            (day_start,),
        ).fetchone()[0]
        if started_today >= policy["max_tasks_per_day"]:
            return None
        active = db.execute(
            "SELECT COUNT(*) FROM research_tasks WHERE status='running'"
        ).fetchone()[0]
        if active:
            return None
        row = db.execute(
            """SELECT * FROM research_tasks WHERE status='pending'
               AND attempts < ? ORDER BY priority DESC, created_at ASC LIMIT 1""",
            (policy["max_attempts"],),
        ).fetchone()
        if row is None:
            return None
        lease_until = (now + timedelta(seconds=policy["max_runtime_seconds"])).isoformat()
        db.execute(
            """UPDATE research_tasks SET status='running', attempts=attempts+1,
               lease_until=?, updated_at=? WHERE task_id=? AND status='pending'""",
            (lease_until, now.isoformat(), row["task_id"]),
        )
        claimed = db.execute(
            "SELECT * FROM research_tasks WHERE task_id=?", (row["task_id"],)
        ).fetchone()
        return dict(claimed)


def finish_task(policy: dict, task_id: str,
                markdown_path: str, json_path: str) -> None:
    with connect(policy) as db:
        cursor = db.execute(
            """UPDATE research_tasks SET status='awaiting_review',
               lease_until=NULL, report_json=?, report_markdown=?, error=NULL,
               updated_at=? WHERE task_id=? AND status='running'""",
            (json_path, markdown_path, iso_now(), task_id),
        )
        if cursor.rowcount != 1:
            raise RuntimeError("La tarea no está en estado running; no se publica el resultado.")


def fail_task(policy: dict, task_id: str, error: str, max_attempts: int = 1) -> None:
    safe_error = str(error)[:500]
    with connect(policy) as db:
        cursor = db.execute(
            """UPDATE research_tasks
               SET status=CASE WHEN attempts < ? THEN 'pending' ELSE 'failed' END,
                   lease_until=NULL, error=?, updated_at=?
               WHERE task_id=? AND status='running'""",
            (max_attempts, safe_error, iso_now(), task_id),
        )
        if cursor.rowcount != 1:
            raise RuntimeError("La tarea no está en estado running.")


def run_once(policy: dict) -> dict:
    if not policy["enabled"]:
        return {"status": "disabled", "message": "La investigación autónoma está desactivada."}
    task = claim_next(policy)
    if task is None:
        return {"status": "idle", "message": "No hay tareas o se alcanzó la cuota diaria."}
    from experience_recorder import record_task_event

    experience = {
        "task_id": task["task_id"],
        "task_type": "research",
        "playbook_id": "WEB-RESEARCH",
        "playbook_version": 1,
        "goal": task["query"],
        "steps_attempted": [{"step": "trusted_web_search", "status": "started"}],
        "tools_used": ["web_research.search_web"],
        "acceptance_results": [],
        "failure_class": None,
        "root_cause_status": "unknown",
        "limitations": ["Research report awaits independent review."],
    }
    started_at = time.monotonic()
    start_event = record_task_event(
        namespace="autonomous_research", task=task["query"], status="started",
        tool="autonomous_research", experience=experience,
        evidence={"phase": "start", "task_id": task["task_id"]},
        duration_ms=0, model="none", environment=platform.platform(),
    )
    try:
        from web_research import search_web, write_report

        def _deadline_handler(_signum, _frame):
            raise TimeoutError("Se superó max_runtime_seconds.")

        previous_handler = signal.getsignal(signal.SIGALRM)
        previous_timer = signal.getitimer(signal.ITIMER_REAL)
        signal.signal(signal.SIGALRM, _deadline_handler)
        signal.setitimer(signal.ITIMER_REAL, policy["max_runtime_seconds"])
        try:
            report = search_web(
                task["query"],
                max_results=min(10, policy["max_results_per_task"]),
                include_untrusted=False,
            )
            markdown_path, json_path = write_report(report)
        finally:
            signal.setitimer(signal.ITIMER_REAL, *previous_timer)
            signal.signal(signal.SIGALRM, previous_handler)
        finish_task(
            policy, task["task_id"], str(markdown_path), str(json_path),
        )
        experience["steps_attempted"] = [
            {"step": "trusted_web_search", "status": "completed"},
            {"step": "persist_report", "status": "completed"},
        ]
        experience["outputs_ref"] = str(markdown_path)
        experience["evidence_refs"] = [str(json_path)]
        record_task_event(
            namespace="autonomous_research", task=task["query"], status="completed",
            tool="autonomous_research", experience=experience,
            evidence={"report_json": str(json_path), "result_count": len(report.get("results", []))},
            duration_ms=max(0, int((time.monotonic() - started_at) * 1000)),
            model="none", environment=platform.platform(),
            start_event_id=start_event["event_id"],
        )
        return {
            "status": "awaiting_review",
            "task_id": task["task_id"],
            "results": len(report.get("results", [])),
            "markdown_report": str(markdown_path),
            "json_report": str(json_path),
            "note": "El informe no está aprobado y no se ha incorporado a la memoria.",
        }
    except Exception as error:
        try:
            fail_task(policy, task["task_id"], f"{type(error).__name__}: {error}", policy["max_attempts"])
        except RuntimeError:
            # La cola ya pudo pasar a awaiting_review; no falsear su estado.
            pass
        experience["steps_attempted"] = [
            {"step": "trusted_web_search", "status": "failed"}
        ]
        experience["failure_class"] = type(error).__name__
        experience["root_cause_status"] = "unknown"
        record_task_event(
            namespace="autonomous_research", task=task["query"], status="failed",
            tool="autonomous_research", experience=experience,
            evidence={"error_type": type(error).__name__, "error": str(error)[:500]},
            duration_ms=max(0, int((time.monotonic() - started_at) * 1000)),
            model="none", environment=platform.platform(),
            start_event_id=start_event["event_id"],
        )
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Control de investigación autónoma CYBER_AI.")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("enqueue", help="Añadir una consulta a la cola.")
    add.add_argument("query")
    add.add_argument("--topic-id")
    add.add_argument("--area")
    add.add_argument("--priority", type=int, default=50)
    show = sub.add_parser("list", help="Mostrar tareas.")
    show.add_argument("--limit", type=int, default=50)
    sub.add_parser("run-once", help="Ejecutar como máximo una tarea si la política está habilitada.")
    args = parser.parse_args(argv)
    try:
        policy = load_policy()
        if args.command == "enqueue":
            print(enqueue(policy, args.query, topic_id=args.topic_id,
                          area=args.area, priority=args.priority))
        elif args.command == "list":
            print(json.dumps(list_tasks(policy, args.limit), ensure_ascii=False, indent=2))
        else:
            print(json.dumps(run_once(policy), ensure_ascii=False, indent=2))
        return 0
    except Exception as error:
        print(f"ERROR: {type(error).__name__}: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
