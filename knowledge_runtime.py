#!/usr/bin/env python3
"""Control por partes y generación del índice verificable de conocimiento.

El ingestor queda disponible desde el inicio, pero permanece inactivo hasta
recibir una solicitud explícita. No mantiene modelos residentes ni descarga
nada en segundo plano.
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
CONFIG = PROJECT / "config" / "knowledge_runtime.json"
LOCK = PROJECT / "data" / "knowledge_runtime.lock"
INDEX_JSON = PROJECT / "data" / "knowledge_index.json"
INDEX_MD = PROJECT / "KNOWLEDGE_INDEX.md"
FEATURES = {"library", "ingestor", "index"}
DEFAULTS = {
    "library": {"enabled": True, "description": "Consulta de biblioteca existente"},
    "ingestor": {"enabled": True, "description": "Disponible; se activa solo ante una solicitud explícita de un agente"},
    "index": {"enabled": True, "description": "Generación/verificación del inventario"},
}
LIMITS = {"max_parallel_jobs": 1, "embedding_batch_size": 1,
          "max_download_bytes": 10485760, "max_documents_per_run": 1,
          "idle_between_documents_seconds": 3}


def _now():
    return datetime.now(timezone.utc).isoformat()


def load_config():
    if not CONFIG.exists():
        return {"features": DEFAULTS, "limits": LIMITS}
    data = json.loads(CONFIG.read_text(encoding="utf-8"))
    if set(data.get("features", {})) - FEATURES:
        raise ValueError("Configuración contiene módulos desconocidos.")
    for name in FEATURES:
        data.setdefault("features", {}).setdefault(name, DEFAULTS[name].copy())
        if not isinstance(data["features"][name].get("enabled"), bool):
            raise ValueError(f"Interruptor inválido: {name}")
    limits = data.setdefault("limits", LIMITS.copy())
    for key, maximum in (("max_parallel_jobs", 1), ("embedding_batch_size", 4),
                         ("max_download_bytes", 10485760), ("max_documents_per_run", 4)):
        value = limits.get(key, LIMITS[key])
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= maximum:
            raise ValueError(f"Límite {key} debe estar entre 1 y {maximum}.")
    return data


def save_config(data):
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    temp = CONFIG.with_suffix(".json.tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with temp.open("rb") as stream:
        os.fsync(stream.fileno())
    os.replace(temp, CONFIG)


def set_feature(name, enabled):
    if name not in FEATURES:
        raise ValueError(f"Módulo desconocido: {name}")
    data = load_config()
    data["features"][name]["enabled"] = bool(enabled)
    save_config(data)
    return data


def require_enabled(name):
    data = load_config()
    if not data["features"][name]["enabled"]:
        raise RuntimeError(f"El módulo '{name}' está APAGADO. Actívalo explícitamente.")
    return data


def exclusive_job():
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    handle = LOCK.open("a+")
    try:
        if os.name == "nt":
            import msvcrt
            handle.seek(0, os.SEEK_END)
            if handle.tell() == 0:
                handle.write("0")
                handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except (BlockingIOError, OSError):
        handle.close()
        raise RuntimeError("Otro trabajo de conocimiento está activo; se evita concurrencia.")
    if os.name == "posix":
        try:
            os.nice(10)
        except OSError:
            pass
    return handle


def status():
    data = load_config()
    return {"features": data["features"], "limits": data["limits"],
            "lock_active": _lock_active()}


def _lock_active():
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("a+") as handle:
        try:
            if os.name == "nt":
                import msvcrt
                handle.seek(0, os.SEEK_END)
                if handle.tell() == 0:
                    handle.write("0")
                    handle.flush()
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            return False
        except (BlockingIOError, OSError):
            return True


def build_index():
    require_enabled("index")
    job = exclusive_job()
    try:
        from knowledge_library import initialize, database
        from knowledge_registry import resource_inventory
        initialize()
        resources = resource_inventory()
        with database() as db:
            totals = db.execute(
                "SELECT COUNT(*) AS chunks, COUNT(DISTINCT document_id) AS documents "
                "FROM knowledge_chunks"
            ).fetchone()
            spaces = [dict(row) for row in db.execute(
                "SELECT embedding_model, COUNT(*) AS chunks FROM knowledge_chunks "
                "GROUP BY embedding_model ORDER BY embedding_model"
            ).fetchall()]
            integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
        entries = []
        for row in resources:
            source_path = Path(row["source_path"])
            exists = source_path.is_file()
            actual_hash = None
            actual_size = None
            if exists:
                digest = hashlib.sha256()
                actual_size = 0
                with source_path.open("rb") as stream:
                    for block in iter(lambda: stream.read(1024 * 1024), b""):
                        digest.update(block)
                        actual_size += len(block)
                actual_hash = digest.hexdigest()
            entries.append({
                "resource_id": row["resource_id"], "title": row["title"],
                "source_path": row["source_path"], "canonical_uri": row["canonical_uri"],
                "resource_type": row["resource_type"], "area_id": row["area_id"],
                "topic_id": row["topic_id"], "subtopic_id": row["subtopic_id"],
                "sha256": row["current_sha256"], "actual_sha256": actual_hash,
                "file_size": row["file_size"], "actual_file_size": actual_size,
                "file_exists": exists,
                "hash_matches": bool(exists and actual_hash == row["current_sha256"]
                                     and actual_size == row["file_size"]),
                "versions": row["versions"], "processing_status": row["processing_status"],
                "validation_status": row["validation_status"],
                "classification_status": row["classification_status"],
            })
        payload = {
            "schema_version": 1, "generated_at": _now(),
            "database_integrity": integrity,
            "summary": {"registered_resources": len(entries),
                        "indexed_documents": totals["documents"],
                        "indexed_chunks": totals["chunks"],
                        "resource_files_verified": sum(1 for x in entries if x["hash_matches"]),
                        "resource_files_mismatched": sum(1 for x in entries if not x["hash_matches"])},
            "embedding_spaces": spaces, "resources": entries,
        }
        raw = json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
        INDEX_JSON.parent.mkdir(parents=True, exist_ok=True)
        temp = INDEX_JSON.with_suffix(".json.tmp")
        temp.write_text(raw, encoding="utf-8")
        with temp.open("rb") as stream:
            os.fsync(stream.fileno())
        os.replace(temp, INDEX_JSON)
        digest = hashlib.sha256(INDEX_JSON.read_bytes()).hexdigest()
        lines = [
            "# Índice verificable de conocimiento — CYBER_AI", "",
            f"- Generado (UTC): {payload['generated_at']}",
            f"- Recursos registrados: {len(entries)}",
            f"- Documentos indexados: {totals['documents']}",
            f"- Fragmentos indexados: {totals['chunks']}",
            f"- Archivos fuente con hash/tamaño coincidente: {payload['summary']['resource_files_verified']}",
            f"- Archivos fuente ausentes o modificados: {payload['summary']['resource_files_mismatched']}",
            f"- Integridad SQLite: **{integrity}**",
            f"- SHA-256 del índice JSON: `{digest}`", "",
            "## Espacios de embeddings", "",
            "| Espacio | Fragmentos |", "|---|---:|",
        ]
        lines += [f"| {x['embedding_model']} | {x['chunks']} |" for x in spaces]
        lines += ["", "## Recursos", "",
                  "| Área | Recurso | Tipo | Estado | SHA-256 |",
                  "|---|---|---|---|---|"]
        for item in entries:
            safe = lambda value: str(value or "").replace("|", "\\|").replace("\n", " ")
            lines.append("| " + " | ".join(safe(item[k]) for k in
                ("area_id", "title", "resource_type", "processing_status", "sha256")) + " |")
        INDEX_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return {"index_json": str(INDEX_JSON), "index_markdown": str(INDEX_MD),
                "sha256": digest, "summary": payload["summary"],
                "database_integrity": integrity}
    finally:
        job.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    switch = sub.add_parser("set")
    switch.add_argument("feature", choices=sorted(FEATURES))
    switch.add_argument("state", choices=("on", "off"))
    sub.add_parser("index")
    args = parser.parse_args()
    if args.command == "status":
        print(json.dumps(status(), ensure_ascii=False, indent=2))
    elif args.command == "set":
        result = set_feature(args.feature, args.state == "on")
        print(json.dumps(result["features"], ensure_ascii=False, indent=2))
    else:
        print(json.dumps(build_index(), ensure_ascii=False, indent=2))
        if load_config()["features"]["index"]["enabled"] and not INDEX_JSON.exists():
            raise SystemExit(2)


if __name__ == "__main__":
    main()
