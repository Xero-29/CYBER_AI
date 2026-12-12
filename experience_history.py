#!/usr/bin/env python3
"""Consulta explicable del historial append-only y catálogo de playbooks CYBER_AI."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

from execution_ledger import ExecutionLedger

ROOT = Path(__file__).resolve().parent
PLAYBOOKS = ROOT / "task_playbooks" / "catalog.json"


def load_playbooks(path: Path = PLAYBOOKS) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("playbooks"), list):
        raise ValueError("Catálogo de playbooks inválido.")
    seen = set()
    for item in data["playbooks"]:
        for field in ("id", "name", "task_type", "goal", "steps", "input_example",
                      "expected_output", "acceptance", "failure_example"):
            if field not in item:
                raise ValueError(f"Playbook sin campo obligatorio: {field}")
        if item["id"] in seen:
            raise ValueError(f"ID de playbook duplicado: {item['id']}")
        seen.add(item["id"])
    return data


def summarize_history(events: list[dict]) -> dict:
    groups = defaultdict(lambda: {
        "attempts": 0, "completed": 0, "failed": 0, "timeout": 0,
        "denied": 0, "cancelled": 0, "interrupted": 0,
        "validated_successes": 0, "failure_classes": {}, "tools": set(),
        "models": set(), "durations_ms": [],
    })
    for event in events:
        metadata = event.get("metadata") or {}
        experience = metadata.get("experience") or {}
        task_type = experience.get("task_type") or "unclassified"
        item = groups[task_type]
        item["attempts"] += 1
        status = event.get("status")
        if status in item:
            item[status] += 1
        acceptance = experience.get("acceptance_results") or []
        if (status == "completed" and acceptance
                and all(isinstance(x, dict) and x.get("passed") is True for x in acceptance)):
            item["validated_successes"] += 1
        failure = experience.get("failure_class") or "unspecified"
        if status in {"failed", "timeout", "denied", "interrupted"}:
            item["failure_classes"][failure] = item["failure_classes"].get(failure, 0) + 1
        item["tools"].add(event.get("tool", "unknown"))
        item["models"].add(event.get("model", "unknown"))
        item["durations_ms"].append(event.get("duration_ms", 0))
    result = {}
    for task_type, item in sorted(groups.items()):
        durations = item.pop("durations_ms")
        item["tools"] = sorted(item["tools"])
        item["models"] = sorted(item["models"])
        item["average_duration_ms"] = round(sum(durations) / len(durations)) if durations else 0
        result[task_type] = item
    return result


def build_report(namespace: str, limit: int = 1000, ledger: ExecutionLedger | None = None) -> dict:
    ledger = ledger or ExecutionLedger()
    integrity = ledger.verify()
    if not integrity.get("valid"):
        raise RuntimeError(f"Ledger integrity check failed: {integrity}")
    events = ledger.history(namespace=namespace, limit=limit)
    return {
        "schema_version": 1,
        "namespace": namespace,
        "ledger_integrity": integrity,
        "events_returned": len(events),
        "summary_by_task_type": summarize_history(events),
        "events": events,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Historial de experiencia CYBER_AI.")
    sub = parser.add_subparsers(dest="command", required=True)
    show = sub.add_parser("report", help="Resumen verificable de ejecuciones.")
    show.add_argument("--namespace", required=True)
    show.add_argument("--limit", type=int, default=100)
    sub.add_parser("playbooks", help="Listar procedimientos y ejemplos.")
    detail = sub.add_parser("show-playbook", help="Mostrar un procedimiento completo.")
    detail.add_argument("playbook_id")
    args = parser.parse_args(argv)
    if args.command == "playbooks":
        data = load_playbooks()
        print(json.dumps([{"id": p["id"], "name": p["name"], "task_type": p["task_type"]}
                          for p in data["playbooks"]], ensure_ascii=False, indent=2))
    elif args.command == "show-playbook":
        data = load_playbooks()
        item = next((p for p in data["playbooks"] if p["id"] == args.playbook_id), None)
        if item is None:
            parser.error(f"Playbook desconocido: {args.playbook_id}")
        print(json.dumps(item, ensure_ascii=False, indent=2))
    else:
        if not 1 <= args.limit <= 1000:
            parser.error("--limit debe estar entre 1 y 1000")
        print(json.dumps(build_report(args.namespace, args.limit), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
