#!/usr/bin/env python3
"""Descargador verificable y reanudable de conocimientos para CYBER_AI.

La descarga está deshabilitada por defecto en el catálogo. Las fuentes
habilitadas solo pueden usar HTTPS público, sin proxies implícitos del entorno
ni redirecciones HTTP de ningún tipo. Toda descarga real exige un gateway de salida
explícito que aplique allowlist, resolución DNS segura y bloqueo de redes privadas;
el cliente valida DNS, pero no puede eliminar por sí solo la ventana TOCTOU.
"""
import argparse
try:
    import fcntl
except ImportError:  # Windows: module remains importable, downloads fail closed.
    fcntl = None
import hashlib
import ipaddress
import json
import os
import re
import socket
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests
from safe_io import (
    SafeWriteError,
    atomic_write_text,
    ensure_private_directory,
    open_private_file,
    read_regular_file,
    read_regular_text,
)
from secret_redaction import redact_sensitive_data, redact_text

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "data/knowledge_sources/download_catalog.json"
MANIFEST = ROOT / "data/knowledge_sources/download_manifest.json"
BASE = ROOT / "data/knowledge_base"
MAX_BYTES = 2 * 1024**3
HEADERS = {"User-Agent": "CYBER_AI-Knowledge-Downloader/1.0"}
TIMEOUT = (5, 30)
ALLOWED_CONTENT_TYPES = (
    "text/html", "text/plain", "application/pdf",
    "application/x-pdf", "application/octet-stream",
)


def now():
    return datetime.now(timezone.utc).isoformat()


def load_json(path, default):
    if path.is_symlink():
        raise ValueError(f"No se permiten enlaces simbólicos en archivos JSON: {path}")
    if not path.exists():
        return default
    try:
        data = json.loads(read_regular_text(path, max_bytes=2 * 1024 * 1024))
    except (OSError, ValueError, SafeWriteError) as error:
        raise ValueError(f"No se pudo leer un JSON regular y seguro: {path}") from error
    if not isinstance(data, dict):
        raise ValueError(f"El archivo JSON debe contener un objeto: {path}")
    return data


def save_json(path, data):
    atomic_write_text(
        path,
        json.dumps(redact_sensitive_data(data), ensure_ascii=False, indent=2) + "\n",
        create_parents=True,
    )


def sha256(path):
    digest = hashlib.sha256()
    with open_private_file(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def used_bytes():
    if not BASE.exists():
        return 0
    total = 0
    for path in BASE.rglob("*"):
        if path.is_symlink():
            raise ValueError("La biblioteca contiene enlaces simbólicos; descarga bloqueada.")
        if path.is_file():
            total += path.stat().st_size
    return total


def _safe_destination(item, *, create=True):
    item_id = item.get("id")
    folder = item.get("folder")
    filename = item.get("filename")
    if not isinstance(item_id, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", item_id):
        raise ValueError("ID de recurso inválido.")
    if not isinstance(folder, str) or not folder or Path(folder).is_absolute():
        raise ValueError("Carpeta de destino inválida.")
    folder_parts = Path(folder).parts
    if any(part in {"", ".", ".."} for part in folder_parts):
        raise ValueError("La carpeta no puede salir de la biblioteca.")
    if not isinstance(filename, str) or filename in {"", ".", ".."} or Path(filename).name != filename:
        raise ValueError("Nombre de archivo inválido.")
    if "/" in filename or "\\" in filename:
        raise ValueError("El nombre de archivo no puede contener rutas.")
    if BASE.is_symlink():
        raise ValueError("La biblioteca base no puede ser un enlace simbólico.")
    if create:
        try:
            base = ensure_private_directory(BASE, create=True).resolve(strict=True)
        except SafeWriteError as error:
            raise ValueError("La biblioteca base no cumple la política de directorios privados.") from error
    else:
        base = BASE.resolve(strict=False)
    if not base.is_relative_to(ROOT.resolve()):
        raise ValueError("La biblioteca base escapa del repositorio.")
    target_dir = base
    for part in folder_parts:
        target_dir = target_dir / part
        if target_dir.is_symlink():
            raise ValueError("No se permiten enlaces simbólicos en el destino.")
    if create:
        try:
            resolved_dir = ensure_private_directory(target_dir, create=True).resolve(strict=True)
        except SafeWriteError as error:
            raise ValueError("El directorio de destino no cumple la política de privacidad.") from error
    else:
        resolved_dir = target_dir.resolve(strict=False)
    if not resolved_dir.is_relative_to(base):
        raise ValueError("El destino escapa de la biblioteca.")
    destination = resolved_dir / filename
    if destination.is_symlink():
        raise ValueError("El archivo de destino no puede ser un enlace simbólico.")
    return destination


def _validate_public_https(url, expected_host=None, *, resolve=True):
    if not isinstance(url, str) or any(ch.isspace() for ch in url):
        raise ValueError("URL de descarga inválida.")
    parsed = urlparse(url)
    try:
        port = parsed.port
    except ValueError as error:
        raise ValueError("Puerto URL inválido.") from error
    host = (parsed.hostname or "").rstrip(".").lower()
    if (
        parsed.scheme != "https" or not host or parsed.username or parsed.password
        or port not in (None, 443) or not parsed.path.startswith("/")
    ):
        raise ValueError("Solo se permiten URLs HTTPS públicas en el puerto 443.")
    if expected_host is not None and host != expected_host:
        raise ValueError("La redirección a otro host está bloqueada.")
    try:
        literal = ipaddress.ip_address(host)
    except ValueError:
        literal = None
    if literal is not None:
        raise ValueError("No se permiten direcciones IP literales.")
    if not resolve:
        return host
    try:
        addresses = {entry[4][0] for entry in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)}
    except OSError as error:
        raise ValueError("No se pudo resolver el host de la fuente.") from error
    if not addresses:
        raise ValueError("El host no tiene direcciones resolubles.")
    for address in addresses:
        ip = ipaddress.ip_address(address.split("%", 1)[0])
        if not ip.is_global:
            raise ValueError("La fuente resuelve a una dirección no pública.")
    return host


def _request_public_resource(session, url):
    original_host = _validate_public_https(url)
    _validate_public_https(url, expected_host=original_host)
    response = session.get(
        url,
        headers=HEADERS,
        stream=True,
        timeout=TIMEOUT,
        allow_redirects=False,
    )
    if response.status_code in {301, 302, 303, 307, 308}:
        response.close()
        raise ValueError("Las redirecciones HTTP están deshabilitadas.")
    response.raise_for_status()
    return response


def _validated_egress_proxy():
    """Exige un gateway que aplique allowlist y protección contra DNS rebinding."""
    value = os.environ.get("CYBER_AI_KNOWLEDGE_EGRESS_PROXY", "").strip()
    if not value:
        raise ValueError(
            "Descarga bloqueada: configura CYBER_AI_KNOWLEDGE_EGRESS_PROXY "
            "con un proxy de salida que aplique allowlist y pinning DNS."
        )
    parsed = urlparse(value)
    try:
        port = parsed.port
    except ValueError as error:
        raise ValueError("Proxy de salida inválido.") from error
    if (
        parsed.scheme not in {"https", "http"} or not parsed.hostname
        or parsed.username or parsed.password or parsed.query or parsed.fragment
        or (port is not None and not 1 <= port <= 65535)
    ):
        raise ValueError("Proxy de salida inválido.")
    if parsed.scheme == "http":
        host = parsed.hostname.lower().rstrip(".")
        try:
            loopback = ipaddress.ip_address(host).is_loopback
        except ValueError:
            loopback = host == "localhost"
        if not loopback:
            raise ValueError("Un proxy HTTP sin TLS solo se permite en loopback.")
    return value


def _validate_download_approval(item, host):
    """Exige hash, host confiable y aprobación de licencia respaldada por archivo."""
    expected = item.get("expected_sha256")
    if not isinstance(expected, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", expected):
        raise ValueError("Toda descarga aprobada requiere expected_sha256 de 64 caracteres.")
    allowed_hosts = item.get("allowed_hosts")
    if (
        not isinstance(allowed_hosts, list)
        or not allowed_hosts
        or any(
            not isinstance(value, str)
            or value != value.lower().rstrip(".")
            or not re.fullmatch(r"[a-z0-9.-]{1,253}", value)
            or ".." in value
            for value in allowed_hosts
        )
        or host not in allowed_hosts
    ):
        raise ValueError("El host no está en la allowlist específica del recurso.")

    source_id = item.get("source_registry_id")
    trusted = load_json(ROOT / "config" / "trusted_sources.json", {})
    sources = trusted.get("sources", [])
    source = next(
        (
            value for value in sources
            if isinstance(value, dict) and value.get("id") == source_id
        ),
        None,
    )
    if not isinstance(source, dict):
        raise ValueError("El recurso no referencia una fuente registrada y confiable.")
    domains = source.get("domains")
    if not isinstance(domains, list) or not any(
        isinstance(domain, str)
        and (host == domain.lower().rstrip(".") or host.endswith("." + domain.lower().rstrip(".")))
        for domain in domains
    ):
        raise ValueError("El host no pertenece al dominio de la fuente registrada.")

    if (
        item.get("license_status") != "approved"
        or not isinstance(item.get("license"), str)
        or not item["license"].strip()
        or not isinstance(item.get("publisher"), str)
        or not item["publisher"].strip()
        or not isinstance(item.get("reviewed_by"), str)
        or not item["reviewed_by"].strip()
        or not isinstance(item.get("verification_evidence"), str)
        or not item["verification_evidence"].strip()
    ):
        raise ValueError("La licencia y su revisión deben estar aprobadas explícitamente.")
    verified_at = item.get("verified_at")
    try:
        timestamp = datetime.fromisoformat(
            verified_at.replace("Z", "+00:00")
        ) if isinstance(verified_at, str) else None
    except ValueError as error:
        raise ValueError("verified_at debe ser una fecha ISO-8601 con zona horaria.") from error
    if timestamp is None or timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError("verified_at debe ser una fecha ISO-8601 con zona horaria.")

    evidence_ref = item.get("license_evidence_path")
    evidence_digest = item.get("license_evidence_sha256")
    evidence_path = Path(evidence_ref) if isinstance(evidence_ref, str) else Path("/")
    if (
        not isinstance(evidence_ref, str)
        or not evidence_ref.strip()
        or evidence_path.is_absolute()
        or ".." in evidence_path.parts
        or not isinstance(evidence_digest, str)
        or not re.fullmatch(r"[a-fA-F0-9]{64}", evidence_digest)
    ):
        raise ValueError("Falta la evidencia verificable de aprobación de licencia.")
    try:
        evidence = read_regular_file(
            ROOT / evidence_path, max_bytes=1024 * 1024
        )
    except (OSError, SafeWriteError) as error:
        raise ValueError("El archivo de evidencia de licencia no es seguro o no existe.") from error
    if not hashlib.sha256(evidence).hexdigest().lower() == evidence_digest.lower():
        raise ValueError("El hash de la evidencia de licencia no coincide.")
    return expected


def download(item, manifest, dry_run=False):
    if item.get("verified_for_download") is not True:
        return "not_verified"
    proxy = None if dry_run else _validated_egress_proxy()
    destination = _safe_destination(item, create=not dry_run)
    url = item.get("url")
    safe_url = redact_text(url)
    host = _validate_public_https(url, resolve=not dry_run)
    expected = _validate_download_approval(item, host)
    limit = item.get("max_bytes", 20 * 1024**2)
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= MAX_BYTES:
        raise ValueError("max_bytes debe estar entre 1 byte y 2 GiB.")

    item_id = item["id"]
    state = manifest["resources"].get(item_id)
    if state is None:
        state = {} if dry_run else manifest["resources"].setdefault(item_id, {
            "status": "pending", "url": safe_url, "updated_at": now(),
        })
    if destination.exists() and state.get("sha256") == expected:
        if sha256(destination).lower() == expected.lower():
            state.update(status="downloaded", updated_at=now())
            return "already_verified"

    if dry_run:
        print(f"[SIMULACIÓN] {item_id}: {safe_url}")
        return "dry_run"

    session = requests.Session()
    session.trust_env = False
    session.proxies = {"https": proxy}
    response = None
    temp = None
    descriptor = None
    try:
        response = _request_public_resource(session, url)
        content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        if content_type not in ALLOWED_CONTENT_TYPES:
            raise ValueError(f"Tipo de contenido no permitido: {content_type}")
        raw_length = response.headers.get("Content-Length")
        if raw_length:
            try:
                declared = int(raw_length)
            except ValueError as error:
                raise ValueError("Content-Length inválido.") from error
            if declared < 0 or declared > limit:
                raise ValueError("El archivo supera el tamaño máximo permitido.")

        try:
            ensure_private_directory(destination.parent, create=True)
        except SafeWriteError as error:
            raise ValueError("El directorio de descarga no es privado.") from error
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{destination.name}.",
            suffix=".part",
            dir=str(destination.parent),
        )
        temp = Path(temporary_name)
        initial_used = used_bytes()
        received = 0
        with os.fdopen(descriptor, "wb") as stream:
            descriptor = None
            for block in response.iter_content(64 * 1024):
                if not block:
                    continue
                received += len(block)
                if received > limit:
                    raise ValueError("Se superó el límite del recurso.")
                if initial_used + received > MAX_BYTES:
                    raise ValueError("Se alcanzó el límite global de 2 GB.")
                stream.write(block)
            stream.flush()
            os.fsync(stream.fileno())

        if received < 100:
            raise ValueError("Respuesta demasiado pequeña para ser un recurso.")
        if destination.suffix.lower() == ".pdf" or content_type in {"application/pdf", "application/x-pdf"}:
            with temp.open("rb") as check:
                if b"%PDF-" not in check.read(1024):
                    raise ValueError("El contenido no tiene una cabecera PDF válida.")

        digest = sha256(temp)
        if digest.lower() != expected.lower():
            raise ValueError("El SHA-256 descargado no coincide con el esperado.")
        if destination.is_symlink() or (destination.exists() and not destination.is_file()):
            raise ValueError("El destino cambió y dejó de ser un archivo regular.")
        ensure_private_directory(destination.parent, create=False)
        os.replace(temp, destination)
        temp = None
        if hasattr(os, "O_DIRECTORY"):
            directory_fd = os.open(destination.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(directory_fd)
            finally:
                os.close(directory_fd)
    except Exception:
        if temp is not None:
            temp.unlink(missing_ok=True)
        raise
    finally:
        if descriptor is not None:
            os.close(descriptor)
        if response is not None:
            response.close()
        session.close()

    state.update({
        "status": "downloaded",
        "url": safe_url,
        "final_host": host,
        "file": str(destination.relative_to(ROOT)),
        "bytes": received,
        "sha256": sha256(destination),
        "expected_sha256": expected.lower(),
        "content_type": content_type,
        "source_registry_id": item["source_registry_id"],
        "license_status": item["license_status"],
        "downloaded_at": now(),
        "updated_at": now(),
    })
    return "downloaded"


def _run(args):

    catalog = load_json(CATALOG, {"areas": [], "resources": []})
    manifest = load_json(MANIFEST, {
        "version": 1, "created_at": now(), "updated_at": now(),
        "global_limit_bytes": MAX_BYTES, "resources": {},
    })
    if not isinstance(manifest.get("resources"), dict) or any(
        not isinstance(value, dict) for value in manifest["resources"].values()
    ):
        raise ValueError("El manifiesto no contiene un mapa de recursos válido.")

    resources = catalog.get("resources", [])
    if not isinstance(resources, list):
        raise ValueError("El catálogo debe contener una lista de recursos.")
    invalid_resources = sum(not isinstance(item, dict) for item in resources)
    errors = invalid_resources
    if invalid_resources:
        print(f"Recursos inválidos omitidos: {invalid_resources}")
    resources = [item for item in resources if isinstance(item, dict)]
    if args.area:
        resources = [item for item in resources if item.get("area_id") == args.area]

    verified_count = sum(1 for item in resources if item.get("verified_for_download") is True)
    print(f"Recursos en catálogo: {len(resources)}")
    print(f"Fuentes verificadas: {verified_count}")
    print(f"Espacio usado por la biblioteca: {used_bytes() / 1024**2:.1f} MB")
    print(f"Límite de descarga: {MAX_BYTES / 1024**3:.1f} GB")

    for item in resources:
        if not isinstance(item, dict):
            print("[ERROR] Recurso inválido en catálogo")
            continue
        item_id = item.get("id")
        if not isinstance(item_id, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", item_id):
            errors += 1
            print("[ERROR] Recurso con ID inválido")
            continue
        safe_id = redact_text(item_id)
        if item.get("verified_for_download") is not True:
            print(f"[NO VERIFICADO] {safe_id}: se omite")
            continue
        state = manifest["resources"].get(item_id, {})
        if state.get("status") == "downloaded":
            print(f"[OMITIDO] {safe_id}: ya descargado")
            continue
        if state.get("status") == "failed" and not args.retry_failed:
            print(f"[PENDIENTE DE REINTENTO] {safe_id}")
            continue
        try:
            result = download(item, manifest, args.dry_run)
            print(f"[{result.upper()}] {safe_id}")
        except Exception as error:
            errors += 1
            safe_error = redact_text(str(error))
            if not args.dry_run:
                manifest["resources"].setdefault(item_id, {}).update({
                    "status": "failed", "error": safe_error, "updated_at": now(),
                })
            print(f"[ERROR] {safe_id}: {safe_error}")
        finally:
            if not args.dry_run:
                manifest["updated_at"] = now()
                save_json(MANIFEST, manifest)
            time.sleep(0.3)

    if args.dry_run:
        print("\nSimulación finalizada; no se modificó el manifiesto.")
    else:
        print(f"\nRegistro actualizado: {MANIFEST}")
    return 1 if errors else 0


def main(argv=None):
    if fcntl is None:
        raise RuntimeError(
            "La descarga con bloqueo interproceso requiere POSIX; operación bloqueada."
        )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--area", help="Descargar solo un identificador de área")
    parser.add_argument("--retry-failed", action="store_true")
    args = parser.parse_args(argv)

    lock_path = MANIFEST.with_suffix(MANIFEST.suffix + ".lock")
    try:
        ensure_private_directory(lock_path.parent, create=True)
        with open_private_file(lock_path, "a+") as lock:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            try:
                return _run(args)
            finally:
                fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
    except SafeWriteError as error:
        raise RuntimeError("No se pudo asegurar el bloqueo privado del manifiesto.") from error


