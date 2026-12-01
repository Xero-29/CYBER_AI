"""Transactional append-only execution evidence ledger for CYBER_AI."""
import hashlib
import json
import math
import os
import sqlite3
import stat
import unicodedata
import uuid
from itertools import islice
from datetime import datetime, timezone
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
DEFAULT_DB = PROJECT / "data" / "execution_ledger.sqlite3"
GENESIS = "0" * 64
MAX_FIELD = 16384
MAX_SQLITE_INTEGER = (1 << 63) - 1
MIN_SQLITE_INTEGER = -(1 << 63)
MAX_LABEL_LENGTH = 512
MAX_CLEAN_NODES = 10_000
MAX_CLEAN_BYTES = 8 * 1024 * 1024
MAX_CLEAN_KEY_LENGTH = 128
MAX_NESTING_DEPTH = 64
from secret_redaction import (
    SECRET_FIELD,
    redact_text as _redact_text,
    _unique_mapping_key,
)


class LedgerError(ValueError):
    pass


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _validate_identifier(name, value):
    """Validate bounded ledger identifiers and refuse credential-bearing labels."""
    if not isinstance(value, str):
        raise LedgerError(f"{name} debe ser texto.")
    normalized = value.strip()
    if (
        not normalized
        or len(normalized) > MAX_LABEL_LENGTH
        or any(
            unicodedata.category(character) in {"Cc", "Cf", "Cs"}
            for character in normalized
        )
    ):
        raise LedgerError(
            f"{name} debe ser texto no vacío, sin controles y de hasta {MAX_LABEL_LENGTH} caracteres."
        )
    if _redact_text(normalized) != normalized:
        raise LedgerError(f"{name} no puede contener credenciales ni material sensible.")
    return normalized


def _consume_clean_bytes(value, budget):
    try:
        size = len(value.encode("utf-8"))
    except UnicodeEncodeError as error:
        raise LedgerError("El contenido textual del ledger debe ser UTF-8 válido.") from error
    budget["bytes"] -= size
    if budget["bytes"] < 0:
        raise LedgerError(
            f"El contenido del ledger supera el límite global de {MAX_CLEAN_BYTES} bytes."
        )
    return value


def _clean(value, key="", _depth=0, _budget=None):
    """Redact and bound the complete object graph before hashing or persistence."""
    if _budget is None:
        _budget = {"nodes": MAX_CLEAN_NODES, "bytes": MAX_CLEAN_BYTES}
    _budget["nodes"] -= 1
    if _budget["nodes"] < 0:
        raise LedgerError(
            f"El contenido del ledger supera el límite global de {MAX_CLEAN_NODES} elementos."
        )
    if SECRET_FIELD.search(key):
        return _consume_clean_bytes("[REDACTED]", _budget)
    if _depth > MAX_NESTING_DEPTH:
        return _consume_clean_bytes("[REDACTED: nesting limit]", _budget)
    if value is None or isinstance(value, bool):
        return value
    if isinstance(value, int):
        if not MIN_SQLITE_INTEGER <= value <= MAX_SQLITE_INTEGER:
            raise LedgerError("El contenido numérico del ledger supera el rango entero de 64 bits.")
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise LedgerError("El contenido numérico del ledger debe ser finito.")
        return value
    if isinstance(value, bytes):
        bounded = value[: MAX_FIELD * 4].decode("utf-8", errors="replace")[:MAX_FIELD]
        return _consume_clean_bytes(_redact_text(bounded), _budget)
    if isinstance(value, str):
        return _consume_clean_bytes(_redact_text(value[:MAX_FIELD]), _budget)
    if isinstance(value, (list, tuple)):
        return [
            _clean(item, _depth=_depth + 1, _budget=_budget)
            for item in islice(value, 500)
        ]
    if isinstance(value, dict):
        cleaned = {}
        for index, (item_key, item) in enumerate(islice(value.items(), 500)):
            original_key = str(item_key)
            if (
                len(original_key) > MAX_CLEAN_KEY_LENGTH
                or any(
                    unicodedata.category(character) in {"Cc", "Cf", "Cs"}
                    for character in original_key
                )
            ):
                raise LedgerError(
                    f"Las claves del ledger deben tener hasta {MAX_CLEAN_KEY_LENGTH} caracteres y no contener controles."
                )
            safe_key = _unique_mapping_key(cleaned, _redact_text(original_key), index)
            _consume_clean_bytes(safe_key, _budget)
            cleaned[safe_key] = _clean(
                item, str(item_key), _depth + 1, _budget
            )
        return cleaned
    return _consume_clean_bytes(_redact_text(str(value)[:MAX_FIELD]), _budget)


def _digest(previous, payload):
    return hashlib.sha256((previous + "\n" + payload).encode("utf-8")).hexdigest()


class ExecutionLedger:
    """SQLite hash chain. Tamper-evident, not tamper-proof."""

    def __init__(self, path=None):
        configured_path = path if path is not None else os.environ.get("CYBER_AI_LEDGER_PATH", DEFAULT_DB)
        try:
            self.path = Path(os.path.abspath(os.fspath(configured_path)))
        except (TypeError, ValueError, OSError) as error:
            raise LedgerError("Ruta del ledger inválida.") from error
        self._secure_storage_path()
        self.initialize()

    def _secure_storage_path(self):
        """Keep the database, WAL and SHM inside a private, non-symlink directory."""
        for parent in reversed(self.path.parents):
            try:
                info = parent.lstat()
            except FileNotFoundError:
                continue
            if stat.S_ISLNK(info.st_mode) or not stat.S_ISDIR(info.st_mode):
                raise LedgerError("No se permiten rutas padre con symlinks o no-directorios.")

        try:
            self.path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        except OSError as error:
            raise LedgerError("No se pudo crear el directorio privado del ledger.") from error

        for parent in reversed(self.path.parents):
            try:
                info = parent.lstat()
            except OSError as error:
                raise LedgerError("No se pudo validar la ruta del ledger.") from error
            if stat.S_ISLNK(info.st_mode) or not stat.S_ISDIR(info.st_mode):
                raise LedgerError("No se permiten rutas padre con symlinks o no-directorios.")

        if os.name != "nt":
            parent_info = self.path.parent.stat()
            if parent_info.st_uid != os.geteuid():
                raise LedgerError(
                    "El directorio del ledger debe pertenecer al usuario efectivo del proceso."
                )
            parent_mode = stat.S_IMODE(parent_info.st_mode)
            if parent_mode & 0o077:
                raise LedgerError(
                    "El directorio del ledger debe ser privado (permisos 0700)."
                )

        flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY
        flags |= getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_CLOEXEC", 0)
        try:
            descriptor = os.open(self.path, flags, 0o600)
        except FileExistsError:
            pass
        except OSError as error:
            raise LedgerError("No se pudo crear el archivo privado del ledger.") from error
        else:
            os.close(descriptor)

        for candidate in (
            self.path,
            Path(f"{self.path}-wal"),
            Path(f"{self.path}-shm"),
        ):
            try:
                info = candidate.lstat()
            except FileNotFoundError:
                continue
            except OSError as error:
                raise LedgerError("No se pudo validar un archivo del ledger.") from error
            if stat.S_ISLNK(info.st_mode) or not stat.S_ISREG(info.st_mode):
                raise LedgerError(
                    "El ledger y sus archivos auxiliares deben ser archivos regulares, no symlinks."
                )
            if os.name != "nt":
                if info.st_uid != os.geteuid():
                    raise LedgerError(
                        "El ledger y sus archivos auxiliares deben pertenecer al usuario efectivo."
                    )
                if info.st_nlink != 1:
                    raise LedgerError(
                        "El ledger y sus archivos auxiliares no pueden tener enlaces duros."
                    )
            if os.name != "nt" and stat.S_IMODE(info.st_mode) & 0o077:
                try:
                    os.chmod(candidate, 0o600, follow_symlinks=False)
                except (OSError, NotImplementedError) as error:
                    raise LedgerError(
                        "No se pudieron restringir los permisos del ledger."
                    ) from error

    def connect(self, *, configure_wal=False):
        self._secure_storage_path()
        db = sqlite3.connect(str(self.path), timeout=30, isolation_level=None)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA busy_timeout=30000")
        # WAL mode is persistent for the database. Configure it during
        # initialization only; repeating this write-capable PRAGMA on every
        # reader/writer connection can contend with concurrent transactions.
        if configure_wal:
            db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=FULL")
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA secure_delete=ON")
        db.execute("PRAGMA foreign_keys=ON")
        return db

    def initialize(self):
        with self.connect(configure_wal=True) as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS execution_events (
                    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id TEXT NOT NULL UNIQUE, created_at TEXT NOT NULL,
                    namespace TEXT NOT NULL, task_fingerprint TEXT NOT NULL,
                    task TEXT NOT NULL,
                    status TEXT NOT NULL CHECK(status IN
                        ('started','completed','failed','timeout','denied','cancelled','interrupted')),
                    tool TEXT NOT NULL, tool_version TEXT NOT NULL,
                    model TEXT NOT NULL, environment TEXT NOT NULL,
                    duration_ms INTEGER NOT NULL CHECK(duration_ms >= 0),
                    cost_microunits INTEGER CHECK(cost_microunits IS NULL OR cost_microunits >= 0),
                    evidence_sha256 TEXT NOT NULL, validator_results TEXT NOT NULL,
                    metadata TEXT NOT NULL, previous_hash TEXT NOT NULL, event_hash TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_execution_task
                    ON execution_events(namespace, task_fingerprint, created_at);
                CREATE TRIGGER IF NOT EXISTS execution_events_no_update
                    BEFORE UPDATE ON execution_events BEGIN
                    SELECT RAISE(ABORT, 'execution ledger is append-only');
                END;
                CREATE TRIGGER IF NOT EXISTS execution_events_no_delete
                    BEFORE DELETE ON execution_events BEGIN
                    SELECT RAISE(ABORT, 'execution ledger is append-only');
                END;
            """)
        with self.connect() as db:
            schema = db.execute(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name='execution_events'"
            ).fetchone()
            if schema and "'interrupted'" not in schema["sql"]:
                db.executescript("""
                    BEGIN IMMEDIATE;
                    DROP TRIGGER IF EXISTS execution_events_no_update;
                    DROP TRIGGER IF EXISTS execution_events_no_delete;
                    DROP INDEX IF EXISTS idx_execution_task;
                    ALTER TABLE execution_events RENAME TO execution_events_legacy;
                    CREATE TABLE execution_events (
                        sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                        event_id TEXT NOT NULL UNIQUE, created_at TEXT NOT NULL,
                        namespace TEXT NOT NULL, task_fingerprint TEXT NOT NULL,
                        task TEXT NOT NULL,
                        status TEXT NOT NULL CHECK(status IN
                            ('started','completed','failed','timeout','denied','cancelled','interrupted')),
                        tool TEXT NOT NULL, tool_version TEXT NOT NULL,
                        model TEXT NOT NULL, environment TEXT NOT NULL,
                        duration_ms INTEGER NOT NULL CHECK(duration_ms >= 0),
                        cost_microunits INTEGER CHECK(cost_microunits IS NULL OR cost_microunits >= 0),
                        evidence_sha256 TEXT NOT NULL, validator_results TEXT NOT NULL,
                        metadata TEXT NOT NULL, previous_hash TEXT NOT NULL, event_hash TEXT NOT NULL
                    );
                    INSERT INTO execution_events SELECT * FROM execution_events_legacy;
                    DROP TABLE execution_events_legacy;
                    CREATE INDEX idx_execution_task
                        ON execution_events(namespace, task_fingerprint, created_at);
                    CREATE TRIGGER execution_events_no_update BEFORE UPDATE ON execution_events
                        BEGIN SELECT RAISE(ABORT, 'execution ledger is append-only'); END;
                    CREATE TRIGGER execution_events_no_delete BEFORE DELETE ON execution_events
                        BEGIN SELECT RAISE(ABORT, 'execution ledger is append-only'); END;
                    COMMIT;
                """)

    def append(self, *, namespace, task, status, tool, evidence, duration_ms,
               tool_version="unknown", model="none", environment="unknown",
               cost_microunits=None, validator_results=None, metadata=None,
               event_id=None):
        namespace = _validate_identifier("namespace", namespace)
        tool = _validate_identifier("tool", tool)
        if not isinstance(task, str):
            raise LedgerError("task debe ser texto.")
        if (
            not isinstance(status, str)
            or status not in {
                "started", "completed", "failed", "timeout",
                "denied", "cancelled", "interrupted",
            }
        ):
            raise LedgerError("Estado de ejecución no permitido.")
        if (
            isinstance(duration_ms, bool)
            or not isinstance(duration_ms, int)
            or not 0 <= duration_ms <= MAX_SQLITE_INTEGER
        ):
            raise LedgerError("duration_ms debe ser un entero entre 0 y 2^63-1.")
        if cost_microunits is not None and (
            isinstance(cost_microunits, bool)
            or not isinstance(cost_microunits, int)
            or not 0 <= cost_microunits <= MAX_SQLITE_INTEGER
        ):
            raise LedgerError("cost_microunits debe ser un entero entre 0 y 2^63-1.")
        clean_budget = {"nodes": MAX_CLEAN_NODES, "bytes": MAX_CLEAN_BYTES}
        safe_evidence = _clean(evidence, _budget=clean_budget)
        validators = _clean(validator_results or [], _budget=clean_budget)
        safe_metadata = _clean(metadata or {}, _budget=clean_budget)
        evidence_hash = hashlib.sha256(_canonical(safe_evidence).encode()).hexdigest()
        task = _redact_text(task.strip()[:MAX_FIELD])
        fingerprint = hashlib.sha256(task.casefold().encode()).hexdigest()
        event_id = (
            uuid.uuid4().hex
            if event_id is None
            else _validate_identifier("event_id", event_id)
        )
        created_at = datetime.now(timezone.utc).isoformat()
        db = self.connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            previous = db.execute(
                "SELECT event_hash FROM execution_events ORDER BY sequence DESC LIMIT 1"
            ).fetchone()
            previous_hash = previous["event_hash"] if previous else GENESIS
            payload = {
                "event_id": event_id, "created_at": created_at,
                "namespace": namespace.strip(), "task_fingerprint": fingerprint,
                "task": task, "status": status, "tool": tool.strip(),
                "tool_version": _redact_text(str(tool_version)[:256]), "model": _redact_text(str(model)[:256]),
                "environment": _redact_text(str(environment)[:512]), "duration_ms": duration_ms,
                "cost_microunits": cost_microunits, "evidence_sha256": evidence_hash,
                "validator_results": validators, "metadata": safe_metadata,
                "previous_hash": previous_hash,
            }
            event_hash = _digest(previous_hash, _canonical(payload))
            db.execute("""
                INSERT INTO execution_events (
                    event_id,created_at,namespace,task_fingerprint,task,status,tool,
                    tool_version,model,environment,duration_ms,cost_microunits,
                    evidence_sha256,validator_results,metadata,previous_hash,event_hash
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (event_id, created_at, namespace.strip(), fingerprint, task, status,
                  tool.strip(), payload["tool_version"], payload["model"],
                  payload["environment"], duration_ms, cost_microunits, evidence_hash,
                  _canonical(validators), _canonical(safe_metadata), previous_hash, event_hash))
            sequence = db.execute("SELECT last_insert_rowid()").fetchone()[0]
            db.commit()
            return {"sequence": sequence, "event_id": event_id, "status": status,
                    "evidence_sha256": evidence_hash, "previous_hash": previous_hash,
                    "event_hash": event_hash}
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    def reconcile_interrupted(self, *, namespace=None, stale_after_seconds=300):
        """Atomically close stale orphaned starts; call only after stopping workers."""
        if isinstance(stale_after_seconds, bool) or not isinstance(
            stale_after_seconds, (int, float)
        ):
            raise LedgerError("stale_after_seconds debe ser finito y no negativo.")
        try:
            stale_seconds = float(stale_after_seconds)
        except (OverflowError, ValueError) as error:
            raise LedgerError(
                "stale_after_seconds debe ser finito y no negativo."
            ) from error
        if not math.isfinite(stale_seconds) or stale_seconds < 0:
            raise LedgerError("stale_after_seconds debe ser finito y no negativo.")
        cutoff = datetime.now(timezone.utc).timestamp() - stale_seconds
        db = self.connect()
        reconciled = []
        try:
            db.execute("BEGIN IMMEDIATE")
            chain_rows = db.execute(
                "SELECT * FROM execution_events ORDER BY sequence"
            ).fetchall()
            previous_hash = GENESIS
            fields = ("event_id", "created_at", "namespace", "task_fingerprint", "task",
                      "status", "tool", "tool_version", "model", "environment",
                      "duration_ms", "cost_microunits", "evidence_sha256", "previous_hash")
            for expected, row in enumerate(chain_rows, 1):
                item = dict(row)
                if item["sequence"] != expected or item["previous_hash"] != previous_hash:
                    raise LedgerError("No se reconcilia un ledger con una cadena rota.")
                try:
                    payload = {key: item[key] for key in fields}
                    payload["validator_results"] = json.loads(item["validator_results"])
                    payload["metadata"] = json.loads(item["metadata"])
                    calculated = _digest(previous_hash, _canonical(payload))
                except (KeyError, TypeError, ValueError) as error:
                    raise LedgerError("No se puede verificar el ledger antes de reconciliar.") from error
                if calculated != item["event_hash"]:
                    raise LedgerError("No se reconcilia un ledger con un hash inválido.")
                previous_hash = item["event_hash"]

            query = "SELECT * FROM execution_events WHERE status='started'"
            params = ()
            if namespace is not None:
                query += " AND namespace=?"
                params = (namespace,)
            query += " ORDER BY sequence"
            starts = db.execute(query, params).fetchall()
            rows = db.execute(
                "SELECT metadata FROM execution_events WHERE status!='started'"
            ).fetchall()
            closed = set()
            for row in rows:
                try:
                    start_id = json.loads(row["metadata"]).get("start_event_id")
                except (TypeError, ValueError, AttributeError):
                    start_id = None
                if start_id:
                    closed.add(start_id)

            for start in starts:
                if start["event_id"] in closed:
                    continue
                try:
                    started_at = datetime.fromisoformat(start["created_at"]).timestamp()
                except (TypeError, ValueError, OverflowError) as error:
                    raise LedgerError("Fecha de inicio inválida; no se reconcilia.") from error
                if started_at > cutoff:
                    continue
                event_id = "interrupted-" + start["event_id"]
                created_at = datetime.now(timezone.utc).isoformat()
                metadata = {
                    "start_event_id": start["event_id"],
                    "recovered_by": "execution_ledger.reconcile_interrupted",
                    "original_started_at": start["created_at"],
                }
                evidence_hash = hashlib.sha256(_canonical({
                    "phase": "lifecycle_reconciliation",
                    "outcome": "unknown",
                    "reason": "start_event_has_no_terminal_record",
                }).encode("utf-8")).hexdigest()
                previous = db.execute(
                    "SELECT event_hash FROM execution_events ORDER BY sequence DESC LIMIT 1"
                ).fetchone()
                previous_hash = previous["event_hash"] if previous else GENESIS
                payload = {
                    "event_id": event_id, "created_at": created_at,
                    "namespace": start["namespace"],
                    "task_fingerprint": start["task_fingerprint"],
                    "task": start["task"], "status": "interrupted",
                    "tool": start["tool"], "tool_version": start["tool_version"],
                    "model": start["model"], "environment": start["environment"],
                    "duration_ms": 0, "cost_microunits": None,
                    "evidence_sha256": evidence_hash, "validator_results": [],
                    "metadata": metadata, "previous_hash": previous_hash,
                }
                event_hash = _digest(previous_hash, _canonical(payload))
                db.execute("""
                    INSERT INTO execution_events (
                        event_id,created_at,namespace,task_fingerprint,task,status,tool,
                        tool_version,model,environment,duration_ms,cost_microunits,
                        evidence_sha256,validator_results,metadata,previous_hash,event_hash
                    ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """, (
                    event_id, created_at, start["namespace"], start["task_fingerprint"],
                    start["task"], "interrupted", start["tool"], start["tool_version"],
                    start["model"], start["environment"], 0, None, evidence_hash,
                    "[]", _canonical(metadata), previous_hash, event_hash,
                ))
                sequence = db.execute("SELECT last_insert_rowid()").fetchone()[0]
                reconciled.append({
                    "sequence": sequence, "event_id": event_id,
                    "status": "interrupted", "previous_hash": previous_hash,
                    "event_hash": event_hash,
                })
                closed.add(start["event_id"])
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()
        return {"reconciled": len(reconciled), "events": reconciled}

    def verify(self):
        """Verifica integridad SQLite y cadena lógica sin propagar errores de corrupción."""
        try:
            with self.connect() as db:
                integrity = db.execute("PRAGMA quick_check").fetchall()
                if not integrity or any(row[0] != "ok" for row in integrity):
                    return {
                        "valid": False, "checked": 0,
                        "reason": "sqlite_integrity",
                    }
                rows = db.execute(
                    "SELECT * FROM execution_events ORDER BY sequence"
                ).fetchall()
        except sqlite3.DatabaseError:
            return {"valid": False, "checked": 0, "reason": "database_error"}

        previous = GENESIS
        fields = ("event_id", "created_at", "namespace", "task_fingerprint", "task",
                  "status", "tool", "tool_version", "model", "environment",
                  "duration_ms", "cost_microunits", "evidence_sha256", "previous_hash")
        for expected, row in enumerate(rows, 1):
            item = dict(row)
            if item["sequence"] != expected or item["previous_hash"] != previous:
                return {"valid": False, "checked": expected - 1,
                        "failed_sequence": expected, "reason": "chain_link"}
            try:
                payload = {key: item[key] for key in fields}
                payload["validator_results"] = json.loads(item["validator_results"])
                payload["metadata"] = json.loads(item["metadata"])
                calculated = _digest(previous, _canonical(payload))
            except (KeyError, TypeError, ValueError, json.JSONDecodeError):
                return {"valid": False, "checked": expected - 1,
                        "failed_sequence": expected, "reason": "malformed_payload"}
            if calculated != item["event_hash"]:
                return {"valid": False, "checked": expected - 1,
                        "failed_sequence": expected, "reason": "event_hash"}
            previous = item["event_hash"]
        return {"valid": True, "checked": len(rows), "head_hash": previous}

    def namespaces(self):
        """Lista namespaces que ya tienen eventos."""
        with self.connect() as db:
            rows = db.execute(
                "SELECT DISTINCT namespace FROM execution_events ORDER BY namespace"
            ).fetchall()
        return [row["namespace"] for row in rows]

    def history(self, *, namespace, limit=100):
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 1000:
            raise LedgerError("limit debe estar entre 1 y 1000.")
        with self.connect() as db:
            rows = db.execute(
                "SELECT sequence,event_id,created_at,task,task_fingerprint,status,tool,tool_version,model,"
                "environment,duration_ms,cost_microunits,evidence_sha256,validator_results,"
                "metadata,event_hash FROM execution_events WHERE namespace=? "
                "ORDER BY sequence DESC LIMIT ?", (namespace, limit)).fetchall()
        result = []
        for row in rows:
            item = dict(row)
            item["validator_results"] = json.loads(item["validator_results"])
            item["metadata"] = json.loads(item["metadata"])
            result.append(item)
        return result
