#!/usr/bin/env python3
"""Descarga e ingesta bajo demanda desde un catálogo curado y con salida restringida.

No rastrea la web, no sigue redirecciones y no descarga fuentes no aprobadas.
"""
import argparse
import hashlib
import http.client
import ipaddress
import json
import os
import re
import shutil
import socket
import ssl
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import knowledge_runtime as runtime

PROJECT = Path(__file__).resolve().parent
CATALOG = PROJECT / "knowledge" / "live_sources.json"
REQUEST_LOG = PROJECT / "data" / "knowledge_agent_requests.jsonl"
ALLOWED_SUFFIXES = {".txt", ".md", ".rst", ".html", ".htm", ".csv", ".json",
                    ".jsonl", ".pdf", ".docx", ".xlsx", ".pptx"}
ALLOWED_MIME = {"text/plain", "text/markdown", "text/html", "text/csv",
                "application/json", "application/pdf",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                "application/vnd.openxmlformats-officedocument.presentationml.presentation"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RuntimeError("Redirección HTTP bloqueada; registra y valida la URL final por separado.")


def _resolve_public_addresses(host, port=443):
    """Resuelve una vez y rechaza el host si CUALQUIER respuesta DNS no es pública."""
    try:
        records = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except socket.gaierror as error:
        raise RuntimeError(f"No se pudo resolver el host autorizado: {host}") from error
    addresses = []
    for record in records:
        raw_address = record[4][0].split("%", 1)[0]
        try:
            address = ipaddress.ip_address(raw_address)
        except ValueError as error:
            raise ValueError("DNS devolvió una dirección IP inválida.") from error
        if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped:
            address = address.ipv4_mapped
        if not address.is_global or address.is_multicast:
            raise ValueError(
                f"DNS del host autorizado devolvió una IP no pública: {address}"
            )
        addresses.append(str(address))
    unique = tuple(dict.fromkeys(addresses))
    if not unique:
        raise RuntimeError(f"El host autorizado no tiene direcciones A/AAAA utilizables: {host}")
    return unique


def _pinned_https_handler(addresses):
    """Conecta a una IP ya validada, manteniendo SNI y validación TLS del hostname original."""
    class PinnedHTTPSConnection(http.client.HTTPSConnection):
        def connect(self):
            if self._tunnel_host:
                raise RuntimeError("No se permite tunelizar el transporte HTTPS directo.")
            last_error = None
            for address in addresses:
                raw_socket = None
                try:
                    raw_socket = socket.create_connection(
                        (address, self.port), timeout=self.timeout,
                        source_address=self.source_address,
                    )
                    context = self._context or ssl.create_default_context()
                    self.sock = context.wrap_socket(raw_socket, server_hostname=self.host)
                    return
                except OSError as error:
                    last_error = error
                    if raw_socket is not None:
                        raw_socket.close()
            if last_error is not None:
                raise last_error
            raise RuntimeError("No hay direcciones IP públicas disponibles para conectar.")

    class PinnedHTTPSHandler(urllib.request.HTTPSHandler):
        def https_open(self, request):
            return self.do_open(
                PinnedHTTPSConnection, request, context=self._context
            )

    return PinnedHTTPSHandler(context=ssl.create_default_context())


def _load_catalog():
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    sources = data.get("sources")
    if not isinstance(sources, list):
        raise ValueError("El catálogo debe contener una lista 'sources'.")
    ids = [item.get("id") for item in sources if isinstance(item, dict)]
    if len(ids) != len(sources) or len(ids) != len(set(ids)):
        raise ValueError("El catálogo contiene entradas inválidas o IDs duplicados.")
    if any(not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", value)
           for value in ids):
        raise ValueError("Los IDs del catálogo deben ser identificadores simples de hasta 64 caracteres.")
    return sources


def _validate_source(item):
    required = ("id", "url", "title", "publisher", "license", "license_url",
                "license_status", "validation_status", "area_id", "category")
    for key in required:
        if not isinstance(item.get(key), str) or not item[key].strip():
            raise ValueError(f"Fuente sin campo obligatorio: {key}")
    if (item["license_status"] != "verified" or item["validation_status"] != "verified"
            or item["license"].strip().casefold() in {"unspecified", "unknown", "desconocida"}):
        raise ValueError("Fuente bloqueada: licencia identificada y validación deben estar verificadas.")
    parsed = urllib.parse.urlsplit(item["url"])
    hosts = item.get("allowed_hosts")
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password
            or parsed.port not in (None, 443)):
        raise ValueError("Solo se permiten URLs HTTPS estándar, sin credenciales ni puertos alternativos.")
    host = parsed.hostname.lower().rstrip(".")
    if host in {"localhost", "localhost.localdomain"} or host.endswith((".local", ".internal")):
        raise ValueError("No se permiten nombres locales o internos.")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        address = None
    if address is not None and not address.is_global:
        raise ValueError("No se permiten direcciones IP no públicas.")
    if not isinstance(hosts, list) or parsed.hostname.lower() not in {
        str(host).lower() for host in hosts
    }:
        raise ValueError("El host de la URL no está en la allowlist de la fuente.")
    suffix = Path(parsed.path).suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise ValueError(f"Extensión no permitida: {suffix or '(sin extensión)'}")
    expected = item.get("expected_sha256")
    if not isinstance(expected, str) or len(expected) != 64:
        raise ValueError("expected_sha256 obligatorio: fija el hash esperado antes de descargar.")
    try:
        int(expected, 16)
    except ValueError as error:
        raise ValueError("expected_sha256 debe ser hexadecimal.") from error
    if not isinstance(item.get("validation_evidence"), str) or not item["validation_evidence"].strip():
        raise ValueError("validation_evidence es obligatorio para el catálogo curado.")
    return parsed


def _download(item, parsed, destination, max_bytes):
    mode = os.environ.get("CYBER_AI_KNOWLEDGE_EGRESS_MODE", "proxy").strip().lower()
    if mode == "proxy":
        proxy = os.environ.get("CYBER_AI_KNOWLEDGE_EGRESS_PROXY", "").strip()
        if not proxy:
            raise RuntimeError("Falta CYBER_AI_KNOWLEDGE_EGRESS_PROXY; descarga bloqueada.")
        proxy_url = urllib.parse.urlsplit(proxy)
        if proxy_url.scheme not in {"http", "https"} or not proxy_url.hostname:
            raise ValueError("Gateway de salida inválido.")
        handlers = [urllib.request.ProxyHandler({"https": proxy}), NoRedirect()]
    elif mode == "direct":
        if os.environ.get("CYBER_AI_KNOWLEDGE_ALLOW_DIRECT_EGRESS") != "1":
            raise RuntimeError(
                "La salida directa requiere CYBER_AI_KNOWLEDGE_ALLOW_DIRECT_EGRESS=1."
            )
        addresses = _resolve_public_addresses(parsed.hostname, parsed.port or 443)
        handlers = [
            urllib.request.ProxyHandler({}),
            _pinned_https_handler(addresses),
            NoRedirect(),
        ]
    else:
        raise ValueError("CYBER_AI_KNOWLEDGE_EGRESS_MODE debe ser 'proxy' o 'direct'.")
    opener = urllib.request.build_opener(*handlers)
    request = urllib.request.Request(
        item["url"], headers={"User-Agent": "CYBER_AI-Knowledge-Ingest/1.0",
                              "Accept": ", ".join(sorted(ALLOWED_MIME))},
        method="GET",
    )
    digest = hashlib.sha256()
    total = 0
    with opener.open(request, timeout=20) as response:
        if response.status != 200:
            raise RuntimeError(f"HTTP no exitoso: {response.status}")
        final = urllib.parse.urlsplit(response.geturl())
        if (final.scheme != "https"
                or (final.hostname or "").lower().rstrip(".")
                != (parsed.hostname or "").lower().rstrip(".")
                or final.port not in (None, 443)
                or final.username or final.password):
            raise RuntimeError("El destino de la respuesta no coincide con el host autorizado.")
        mime = response.headers.get_content_type().lower()
        if mime not in ALLOWED_MIME:
            raise ValueError(f"Content-Type no permitido: {mime}")
        declared = response.headers.get("Content-Length")
        if declared and int(declared) > max_bytes:
            raise ValueError("La fuente supera el máximo de descarga configurado.")
        with destination.open("wb") as output:
            while True:
                block = response.read(64 * 1024)
                if not block:
                    break
                total += len(block)
                if total > max_bytes:
                    raise ValueError("La descarga excede el límite configurado.")
                digest.update(block)
                output.write(block)
            output.flush()
            os.fsync(output.fileno())
    actual = digest.hexdigest()
    expected = item.get("expected_sha256")
    if actual.lower() != expected.lower():
        destination.unlink(missing_ok=True)
        raise ValueError("SHA-256 descargado no coincide con expected_sha256.")
    if total == 0:
        raise ValueError("La fuente descargada está vacía.")
    return actual, total, mime


def ingest_source(source_id):
    config = runtime.require_enabled("ingestor")
    item = next((x for x in _load_catalog() if x["id"] == source_id), None)
    if item is None:
        raise ValueError(f"Fuente no encontrada en catálogo: {source_id}")
    parsed = _validate_source(item)
    job = runtime.exclusive_job()
    try:
        from knowledge_registry import (
            register_resource, resource_inventory, update_version_provenance,
            update_resource_classification, update_resource_processing_status,
        )
        from knowledge_ingest import ingest_document
        from knowledge_embeddings import expected_embedding_space
        from knowledge_library import document_chunk_count
        quarantine = PROJECT / "data" / "knowledge_quarantine"
        quarantine.mkdir(parents=True, exist_ok=True)
        suffix = Path(parsed.path).suffix.lower()
        source_dir = PROJECT / "data" / "knowledge_sources" / source_id
        source_dir.mkdir(parents=True, exist_ok=True)
        fd, name = tempfile.mkstemp(prefix="download-", suffix=suffix, dir=quarantine)
        os.close(fd)
        temporary_path = Path(name)
        path = None
        try:
            digest, size, mime = _download(
                item, parsed, temporary_path, config["limits"]["max_download_bytes"]
            )
            archive_path = source_dir / f"{digest}{suffix}"
            if archive_path.exists():
                temporary_path.unlink(missing_ok=True)
            else:
                os.replace(temporary_path, archive_path)
            path = source_dir / f"current{suffix}"
            current_temp = source_dir / f".current-{os.getpid()}{suffix}"
            shutil.copyfile(archive_path, current_temp)
            with current_temp.open("rb") as stream:
                os.fsync(stream.fileno())
            os.replace(current_temp, path)
            resource = register_resource(
                path, sha256=digest, file_size=size,
                resource_type="external_reference", title=item["title"],
                publisher=item["publisher"], canonical_uri=item["url"],
            )
            update_version_provenance(
                resource["version_id"], source_version=item.get("source_version"),
                published_at=item.get("published_at"), license=item["license"],
                license_url=item["license_url"], license_status="verified",
                provenance_uri=item["url"], provenance_evidence=item.get("validation_evidence", ""),
                validation_status="verified", validation_notes=item.get("validation_evidence", ""),
            )
            update_resource_classification(
                resource["resource_id"], area_id=item["area_id"],
                domain_id=item["area_id"], topic_id=item.get("topic_id", "external_reference"),
                subtopic_id=item.get("subtopic_id", "source"),
                classification_status="provisional",
                reason="Fuente externa validada en catálogo; clasificación provisional.",
            )
            if resource["status"] == "unchanged":
                previous = next((row for row in resource_inventory()
                                 if row["resource_id"] == resource["resource_id"]), None)
                if previous and previous["processing_status"] == "completed":
                    return {"status": "already_registered", "source_id": source_id,
                            "sha256": digest, "resource_id": resource["resource_id"]}
            update_resource_processing_status(resource["resource_id"], "processing")
            result = ingest_document(
                path, title=item["title"],
                category=item["category"], source=item["url"],
                license=item["license"], visibility="shared",
                tags=["external_source", item["area_id"], source_id],
                batch_size=config["limits"]["embedding_batch_size"],
                expected_embedding_model=expected_embedding_space("ECO"),
            )
            if result["chunks"] < 1 or document_chunk_count(result["document_id"]) < 1:
                raise RuntimeError("No se pudo verificar la publicación en la biblioteca.")
            update_resource_processing_status(resource["resource_id"], "completed")
            return {"status": "ingested", "source_id": source_id, "sha256": digest,
                    "bytes": size, "mime": mime, "chunks": result["chunks"],
                    "document_id": result["document_id"], "resource_id": resource["resource_id"]}
        except Exception:
            temporary_path.unlink(missing_ok=True)
            if path is not None and path.exists() and "resource" in locals():
                try:
                    update_resource_processing_status(resource["resource_id"], "failed")
                except Exception:
                    pass
            raise
    finally:
        job.close()


def _append_request_event(event):
    """Añade un evento JSONL completo y durable al registro de solicitudes."""
    REQUEST_LOG.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(event, ensure_ascii=False) + "\n").encode("utf-8")
    flags = os.O_APPEND | os.O_CREAT | os.O_WRONLY
    descriptor = os.open(REQUEST_LOG, flags, 0o600)
    try:
        remaining = memoryview(payload)
        while remaining:
            written = os.write(descriptor, remaining)
            if written <= 0:
                raise OSError("No se pudo completar la escritura del registro de ingesta.")
            remaining = remaining[written:]
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def request_from_agent(agent_name, source_id, reason):
    """Interfaz auditable para solicitudes de ingesta emitidas por agentes habilitados."""
    from model_memory_manager import load_config, resolve_agent

    name, agent = resolve_agent(agent_name, load_config())
    if not agent.get("enabled", True):
        raise RuntimeError(f"El agente {name} está deshabilitado.")
    if not isinstance(reason, str) or len(reason.strip()) < 8:
        raise ValueError("La solicitud del agente debe incluir una justificación de al menos 8 caracteres.")
    event = {"requested_at": runtime._now(), "requested_by": name,
             "agent_id": agent.get("id", name.lower()), "source_id": source_id,
             "reason": reason.strip()[:1000], "status": "requested"}
    _append_request_event(event)
    try:
        result = ingest_source(source_id)
    except Exception as error:
        event.update(status="failed", completed_at=runtime._now(),
                     error_type=type(error).__name__, error=str(error)[:1000])
        try:
            _append_request_event(event)
        except OSError as log_error:
            if hasattr(error, "add_note"):
                error.add_note(f"No se pudo persistir el estado fallido de la solicitud: {log_error}")
        raise
    event.update(status=result["status"], completed_at=runtime._now())
    _append_request_event(event)
    return {"requested_by": name, "reason": reason.strip(), **result}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    direct = sub.add_parser("ingest", help="Ingesta directa para pruebas administrativas")
    direct.add_argument("source_id")
    request = sub.add_parser("agent-request", help="Solicitud de ingesta emitida por un agente habilitado")
    request.add_argument("agent_name")
    request.add_argument("source_id")
    request.add_argument("--reason", required=True)
    args = parser.parse_args()
    if args.command == "agent-request":
        result = request_from_agent(args.agent_name, args.source_id, args.reason)
    else:
        result = ingest_source(args.source_id)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
