#!/usr/bin/env python3
"""Validador de ejemplos de entrenamiento conversacional en formato JSONL."""
import argparse
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_DATASET = ROOT / "datasets" / "training" / "examples.jsonl"
MAX_DATASET_BYTES = 16 * 1024 * 1024
MAX_LINE_BYTES = 256 * 1024
MAX_EXAMPLES = 10000
ROLES = {"system", "user", "assistant"}


def load_dataset(path=DEFAULT_DATASET):
    source = Path(path)
    if source.is_symlink() or not source.is_file():
        raise ValueError("El dataset debe ser un archivo regular, no un symlink.")
    if source.stat().st_size > MAX_DATASET_BYTES:
        raise ValueError("El dataset supera 16 MiB.")
    examples, seen = [], set()
    with source.open("rb") as stream:
        for line_number, raw in enumerate(stream, 1):
            if len(raw) > MAX_LINE_BYTES:
                raise ValueError(f"Línea {line_number} supera 256 KiB.")
            if not raw.strip():
                continue
            try:
                item = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                raise ValueError(f"JSONL inválido en línea {line_number}.") from error
            required_fields = {
                "id", "domain", "task_type", "quality_status", "messages", "evidence_refs"
            }
            optional_fields = {
                "outcome", "source_task_id", "reviewer", "review_evidence", "rejected_response"
            }
            if (not isinstance(item, dict) or not required_fields.issubset(item)
                    or set(item) - required_fields - optional_fields):
                raise ValueError(f"Línea {line_number}: esquema de ejemplo incorrecto.")
            identifier = item["id"]
            if not isinstance(identifier, str) or not identifier.strip() or identifier in seen:
                raise ValueError(f"ID ausente o duplicado en línea {line_number}.")
            if not isinstance(item["domain"], str) or not item["domain"].strip():
                raise ValueError(f"Dominio inválido en línea {line_number}.")
            if not isinstance(item["task_type"], str) or not item["task_type"].strip():
                raise ValueError(f"task_type inválido en línea {line_number}.")
            if (not isinstance(item["quality_status"], str)
                    or item["quality_status"] not in {"draft", "approved", "rejected"}):
                raise ValueError(f"quality_status inválido en línea {line_number}.")
            messages = item["messages"]
            if not isinstance(messages, list) or len(messages) < 2:
                raise ValueError(f"Se requieren al menos dos mensajes en línea {line_number}.")
            roles = []
            for message in messages:
                if (not isinstance(message, dict) or set(message) != {"role", "content"}
                        or not isinstance(message["role"], str)
                        or message["role"] not in ROLES
                        or not isinstance(message["content"], str)
                        or not message["content"].strip()):
                    raise ValueError(f"Mensaje inválido en línea {line_number}.")
                roles.append(message["role"])
            if "user" not in roles or "assistant" not in roles or roles[-1] != "assistant":
                raise ValueError(f"Se requiere entrada user y respuesta assistant en línea {line_number}.")
            refs = item["evidence_refs"]
            if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref.strip() for ref in refs):
                raise ValueError(f"evidence_refs inválido en línea {line_number}.")
            if "outcome" in item and (not isinstance(item["outcome"], str) or item["outcome"] not in {"works", "failed"}):
                raise ValueError(f"outcome inválido en línea {line_number}.")
            for field in ("source_task_id", "reviewer", "review_evidence"):
                if field in item and (not isinstance(item[field], str) or not item[field].strip()):
                    raise ValueError(f"{field} inválido en línea {line_number}.")
            if "rejected_response" in item and item["rejected_response"] is not None and not isinstance(item["rejected_response"], str):
                raise ValueError(f"rejected_response inválido en línea {line_number}.")
            if item["quality_status"] == "approved" and "outcome" in item:
                if not item.get("reviewer") or not item.get("review_evidence"):
                    raise ValueError(f"Ejemplo aprobado sin revisor/evidencia en línea {line_number}.")
                if item["outcome"] == "failed" and not item.get("rejected_response"):
                    raise ValueError(f"Corrección de fallo sin respuesta rechazada en línea {line_number}.")
            seen.add(identifier)
            examples.append(item)
            if len(examples) > MAX_EXAMPLES:
                raise ValueError("El dataset supera 10.000 ejemplos.")
    if not examples:
        raise ValueError("El dataset está vacío.")
    return examples


def dataset_report(path=DEFAULT_DATASET):
    examples = load_dataset(path)
    counts = {state: sum(item["quality_status"] == state for item in examples)
              for state in ("draft", "approved", "rejected")}
    return {
        "dataset": str(path),
        "examples": len(examples),
        "quality_status": counts,
        "trainable_examples": counts["approved"],
        "training_ready": counts["approved"] > 0,
    }


def export_approved_dataset(source=DEFAULT_DATASET, destination=None):
    """Exporta solo conversaciones aprobadas al formato estándar messages JSONL."""
    examples = load_dataset(source)
    approved = [item for item in examples if item["quality_status"] == "approved"]
    if not approved:
        raise ValueError("No hay ejemplos aprobados; no se genera un dataset de entrenamiento.")
    if destination is None:
        raise ValueError("Se requiere una ruta de salida explícita.")
    target = Path(destination)
    if target.exists() and target.is_symlink():
        raise ValueError("La salida no puede ser un enlace simbólico.")
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=target.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            for item in approved:
                stream.write(json.dumps({"messages": item["messages"]}, ensure_ascii=False) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, target)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise
    return {"exported": len(approved), "path": str(target)}


def export_preference_dataset(source=DEFAULT_DATASET, destination=None):
    """Exporta pares chosen/rejected de experiencias fallidas corregidas."""
    examples = load_dataset(source)
    pairs = []
    for item in examples:
        if item["quality_status"] != "approved" or item.get("outcome") != "failed":
            continue
        chosen = item["messages"][-1]["content"]
        rejected = item.get("rejected_response")
        prompt = item["messages"][:-1]
        if rejected and chosen and prompt:
            pairs.append({"prompt": prompt, "chosen": chosen, "rejected": rejected,
                          "source_task_id": item.get("source_task_id")})
    if not pairs:
        raise ValueError("No hay pares de preferencia aprobados.")
    if destination is None:
        raise ValueError("Se requiere una ruta de salida explícita.")
    target = Path(destination)
    if target.exists() and target.is_symlink():
        raise ValueError("La salida no puede ser un enlace simbólico.")
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=target.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            for pair in pairs:
                stream.write(json.dumps(pair, ensure_ascii=False) + "\\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, target)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise
    return {"exported_pairs": len(pairs), "path": str(target)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", default=str(DEFAULT_DATASET))
    parser.add_argument("--export-approved", help="Exportar solo ejemplos aprobados a JSONL messages.")
    parser.add_argument("--export-preferences", help="Exportar pares chosen/rejected aprobados.")
    args = parser.parse_args()
    if args.export_approved and args.export_preferences:
        parser.error("Usa solo una modalidad de exportación.")
    if args.export_approved:
        result = export_approved_dataset(args.dataset, args.export_approved)
    elif args.export_preferences:
        result = export_preference_dataset(args.dataset, args.export_preferences)
    else:
        result = dataset_report(args.dataset)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
