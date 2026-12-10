#!/usr/bin/env python3
"""Motor de experimentos reproducibles con ejecución solo en Docker sandbox endurecido.

Solo permite archivos test_*.py bajo tests/. Ejecutar requiere --execute y
un manifiesto HMAC firmado de herramientas. Los resultados no son un veredicto
general de seguridad y nunca modifican pesos del modelo.
"""

import argparse
import hashlib
import json
import os
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

import evidence_graph
from compressed_evidence import store_evidence
from process_isolation import ProcessIsolationError, run_bounded_process
import safe_io

PROJECT = Path(__file__).resolve().parent
MAX_TIMEOUT_SECONDS = 120
MAX_CAPTURE_BYTES = 12000
MAX_PROCESS_OUTPUT_BYTES = 512 * 1024
MAX_EVIDENCE_BYTES = 2 * 1024 * 1024
DEFAULT_SANDBOX_IMAGE = "cyber-ai-tool-sandbox:ci"


def validate_test_path(test_path):
    """Acepta únicamente archivos regulares test_*.py dentro de tests/."""
    project = PROJECT.resolve()
    tests_root = project / "tests"
    candidate = Path(test_path)
    if candidate.is_absolute() or ".." in candidate.parts:
        raise ValueError("El experimento debe usar una ruta relativa dentro de tests/.")
    candidate = project / candidate
    try:
        safe_io.read_regular_file(candidate, max_bytes=2 * 1024 * 1024)
        resolved = candidate.resolve(strict=True)
        relative = resolved.relative_to(tests_root)
    except (OSError, ValueError, safe_io.SafeWriteError) as error:
        raise ValueError("El objetivo no es un archivo regular dentro de tests/.") from error
    if not resolved.is_file() or resolved.suffix != ".py" or not resolved.name.startswith("test_"):
        raise ValueError("El objetivo debe ser un archivo existente test_*.py.")
    return resolved, (Path("tests") / relative).as_posix()


def build_plan(hypothesis, test_path, timeout=60):
    """Valida la hipótesis y prepara un plan de ejecución en Docker."""
    if not isinstance(hypothesis, str) or not hypothesis.strip():
        raise ValueError("La hipótesis es obligatoria.")
    if len(hypothesis) > 2000:
        raise ValueError("La hipótesis no puede superar 2000 caracteres.")
    if isinstance(timeout, bool) or not isinstance(timeout, int) or not 1 <= timeout <= MAX_TIMEOUT_SECONDS:
        raise ValueError(f"timeout debe ser un entero entre 1 y {MAX_TIMEOUT_SECONDS}.")
    _, relative_path = validate_test_path(test_path)
    image = os.environ.get("CYBER_AI_EXPERIMENT_SANDBOX_IMAGE", DEFAULT_SANDBOX_IMAGE).strip()
    if not image or len(image) > 255 or any(char.isspace() for char in image):
        raise ValueError("La referencia de imagen sandbox no es válida.")
    experiment_id = uuid.uuid4().hex
    return {
        "experiment_id": experiment_id,
        "status": "planned",
        "hypothesis": hypothesis.strip(),
        "test_path": relative_path,
        "timeout_seconds": timeout,
        "sandbox_image_reference": image,
        "execution_mode": "hardened_docker_sandbox",
        "command": [
            sys.executable,
            str(PROJECT / "sandbox_runner.py"),
            "--tool",
            "unittest",
            "--target",
            relative_path,
            "--image",
            image,
            "--timeout",
            str(timeout),
        ],
        "executed": False,
        "weights_modified": False,
        "security_conclusion": "not_determined_by_test_runner",
    }


def _summarize_stream(stream):
    """Calcula el hash de toda la salida y conserva solo sus últimos bytes."""
    stream.flush()
    stream.seek(0, os.SEEK_END)
    size = stream.tell()

    digest = hashlib.sha256()
    stream.seek(0)

    while True:
        chunk = stream.read(65536)
        if not chunk:
            break
        digest.update(chunk)

    stream.seek(max(0, size - MAX_CAPTURE_BYTES))
    tail = stream.read(MAX_CAPTURE_BYTES)

    return {
        "text": tail.decode("utf-8", errors="replace"),
        "sha256": digest.hexdigest(),
        "bytes": size,
        "truncated": size > MAX_CAPTURE_BYTES,
    }


def _interpret_outcome(status):
    """No confunde el resultado de pytest con un veredicto de seguridad."""
    interpretations = {
        "passed": (
            "Las pruebas terminaron correctamente. Esto solo respalda los "
            "casos examinados; no demuestra la ausencia general de "
            "vulnerabilidades."
        ),
        "failed": (
            "Una o más pruebas fallaron. Deben revisarse la aserción y "
            "la salida; un test fallido no demuestra por sí solo una "
            "vulnerabilidad."
        ),
        "timeout": (
            "La ejecución superó el tiempo permitido. El resultado es "
            "inconcluso: no confirma ni refuta la hipótesis."
        ),
        "execution_error": (
            "No se pudo iniciar pytest. No se obtuvo evidencia de una "
            "ejecución válida."
        ),
    }
    return interpretations[status]


def _sandbox_environment():
    """Construye un entorno mínimo y exige allowlist HMAC explícita."""
    allowlist_path = os.environ.get("CYBER_AI_TOOL_ALLOWLIST_PATH", "").strip()
    allowlist_key = os.environ.get("CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY", "")
    if not allowlist_path or len(allowlist_key) < 32:
        raise ValueError("La ejecución requiere una allowlist firmada y su clave HMAC.")
    allowlist_file = Path(allowlist_path)
    if not allowlist_file.is_file() or allowlist_file.is_symlink():
        raise ValueError("El manifiesto firmado de herramientas no está disponible.")
    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "HOME": os.environ.get("HOME", "/tmp"),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "PYTHONDONTWRITEBYTECODE": "1",
        "CYBER_AI_TOOL_ALLOWLIST_PATH": str(allowlist_file),
        "CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY": allowlist_key,
        "CYBER_AI_TOOL_ALLOWLIST_REQUIRED": "1",
    }
    docker_host = os.environ.get("DOCKER_HOST", "")
    if docker_host.startswith("unix://"):
        env["DOCKER_HOST"] = docker_host
    return env, allowlist_file


def _write_private_json(path, value):
    safe_io.ensure_private_directory(path.parent, create=True)
    safe_io.atomic_write_text(
        path,
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
    )


def run_experiment(*, hypothesis, test_path, timeout=60, execute=False, agent=None):
    """Ejecuta unittest exclusivamente en Docker sandbox endurecido."""
    plan = build_plan(hypothesis, test_path, timeout=timeout)
    plan["agent"] = agent
    if not execute:
        return plan

    env, allowlist_file = _sandbox_environment()
    allowlist_raw = safe_io.read_regular_file(allowlist_file, max_bytes=1024 * 1024)
    allowlist_sha256 = hashlib.sha256(allowlist_raw).hexdigest()
    evidence_root = PROJECT.parent / ".cyber-ai-experiment-evidence"
    safe_io.ensure_private_directory(evidence_root, create=True)
    evidence_dir = evidence_root / plan["experiment_id"]
    safe_io.ensure_private_directory(evidence_dir, create=True)

    command = list(plan["command"]) + [
        "--evidence-dir",
        str(evidence_dir),
        "--execute",
    ]
    sandbox_runner_sha256 = hashlib.sha256(
        safe_io.read_regular_file(PROJECT / "sandbox_runner.py", max_bytes=2 * 1024 * 1024)
    ).hexdigest()
    started = time.monotonic()
    capture = None
    tool_evidence = None
    error_message = None
    status = "execution_error"
    sandbox_evidence_ref = None
    sandbox_evidence_sha256 = None

    try:
        capture = run_bounded_process(
            command,
            cwd=PROJECT,
            env=env,
            timeout=timeout + 90,
            max_output_bytes=MAX_PROCESS_OUTPUT_BYTES,
            capture_tail=True,
        )
        if capture["timed_out"]:
            status = "timeout"
            error_message = f"Tiempo límite agotado: {timeout} segundos."
        elif capture["output_capture_complete"] is not True or capture["output_truncated"] is not False:
            status = "execution_error"
            error_message = "La salida del sandbox no se capturó íntegramente."
        else:
            tool_evidence = json.loads(capture["stdout"])
            if not isinstance(tool_evidence, dict):
                raise ValueError("La evidencia devuelta por el sandbox no es un objeto.")
            evidence_file = tool_evidence.get("evidence_file")
            if not isinstance(evidence_file, str) or not evidence_file.strip():
                raise ValueError("El adaptador no generó un archivo de evidencia.")
            evidence_name = Path(evidence_file).name
            if not evidence_name or evidence_name in {".", ".."}:
                raise ValueError("La ruta de evidencia del sandbox no es válida.")
            host_evidence_file = evidence_dir / evidence_name
            raw_evidence = safe_io.read_regular_file(host_evidence_file, max_bytes=MAX_EVIDENCE_BYTES)
            parsed_evidence = json.loads(raw_evidence.decode("utf-8"))
            if not isinstance(parsed_evidence, dict):
                raise ValueError("El archivo de evidencia del sandbox no es un objeto.")

            wrapper = {
                "schema_version": "1.0.0",
                "experiment_id": plan["experiment_id"],
                "recorded_at": datetime.now(timezone.utc).isoformat(),
                "image_reference": plan["sandbox_image_reference"],
                "target_relative": plan["test_path"],
                "sandbox_runner_sha256": sandbox_runner_sha256,
                "allowlist_manifest_sha256": allowlist_sha256,
                "sandbox_tool_evidence": parsed_evidence,
            }
            evidence_dir_in_repo = PROJECT / "reports" / "experiments" / "evidence"
            safe_io.ensure_private_directory(evidence_dir_in_repo, create=True)
            evidence_path = evidence_dir_in_repo / f"experiment_{plan['experiment_id']}.json"
            _write_private_json(evidence_path, wrapper)
            sandbox_evidence_ref = evidence_path.relative_to(PROJECT).as_posix()
            sandbox_evidence_sha256 = hashlib.sha256(
                safe_io.read_regular_file(evidence_path, max_bytes=MAX_EVIDENCE_BYTES)
            ).hexdigest()

            passed = (
                capture["returncode"] == 0
                and tool_evidence.get("status") == "completed"
                and tool_evidence.get("tool") == "unittest"
                and tool_evidence.get("return_code") == 0
                and tool_evidence.get("tool_reported_success") is True
                and tool_evidence.get("output_capture_complete") is True
                and tool_evidence.get("output_truncated") is False
                and tool_evidence.get("output_limit_exceeded") is False
                and tool_evidence.get("output_limit_termination_failed") is False
                and tool_evidence.get("target_modified") is False
                and tool_evidence.get("tool_binary_modified") is False
            )
            status = "passed" if passed else (
                "failed" if tool_evidence.get("status") == "failed" else "execution_error"
            )
            if not passed:
                error_message = "El adaptador sandbox no acreditó una ejecución íntegra y aprobada."
    except (OSError, ValueError, ProcessIsolationError, safe_io.SafeWriteError) as error:
        status = "execution_error"
        error_message = f"{type(error).__name__}: {str(error)[:500]}"

    elapsed = round(time.monotonic() - started, 3)
    stdout = (tool_evidence or {}).get("stdout", "")
    stderr = (tool_evidence or {}).get("stderr", "")
    report = {
        **plan,
        "status": status,
        "executed": True,
        "return_code": (tool_evidence or {}).get("return_code"),
        "elapsed_seconds": elapsed,
        "stdout": str(stdout)[-MAX_CAPTURE_BYTES:],
        "stdout_sha256": (tool_evidence or {}).get("stdout_sha256"),
        "stdout_bytes": (tool_evidence or {}).get("stdout_bytes"),
        "stdout_truncated": (tool_evidence or {}).get("stdout_truncated"),
        "stderr": str(stderr)[-MAX_CAPTURE_BYTES:],
        "stderr_sha256": (tool_evidence or {}).get("stderr_sha256"),
        "stderr_bytes": (tool_evidence or {}).get("stderr_bytes"),
        "stderr_truncated": (tool_evidence or {}).get("stderr_truncated"),
        "error": error_message,
        "outcome_interpretation": _interpret_outcome(status),
        "security_conclusion": "not_determined_by_test_runner",
        "weights_modified": False,
        "sandbox_execution": {
            "status": (tool_evidence or {}).get("status"),
            "mode": "hardened_docker_sandbox",
            "tool": "unittest",
            "image_reference": plan["sandbox_image_reference"],
            "sandbox_runner_sha256": sandbox_runner_sha256,
            "allowlist_manifest_sha256": allowlist_sha256,
            "evidence_ref": sandbox_evidence_ref,
            "evidence_sha256": sandbox_evidence_sha256,
            "tool_binary_sha256": (tool_evidence or {}).get("tool_binary_sha256"),
            "target_sha256": (tool_evidence or {}).get("target_sha256"),
        },
    }

    session_id = evidence_graph.create_session(
        name=f"Experimento {plan['experiment_id'][:8]}"
    )
    hypothesis_node = evidence_graph.add_node(
        kind="hypothesis",
        content=plan["hypothesis"],
        task_id=plan["experiment_id"],
        session_id=session_id,
        status="tested",
        metadata={
            "experiment_id": plan["experiment_id"],
            "test_path": plan["test_path"],
            "test_status": status,
            "execution_mode": "hardened_docker_sandbox",
        },
    )
    report["session_id"] = session_id
    report["hypothesis_node_id"] = hypothesis_node

    try:
        evidence = store_evidence(
            title=f"Resultado de experimento {plan['experiment_id'][:8]}",
            content=json.dumps(report, ensure_ascii=False, indent=2),
            session_id=session_id,
            task_id=plan["experiment_id"],
            kind="experiment_result",
            status=status,
            metadata={
                "experiment_id": plan["experiment_id"],
                "test_path": plan["test_path"],
                "elapsed_seconds": elapsed,
                "sandbox_execution": report["sandbox_execution"],
                "security_conclusion": "not_determined_by_test_runner",
            },
        )
        report["evidence_node_id"] = evidence["node_id"]
        report["compressed_block_id"] = evidence["block_id"]
        report["evidence_edge_id"] = evidence_graph.add_edge(
            hypothesis_node,
            "tested_by",
            evidence["node_id"],
            metadata={"experiment_id": plan["experiment_id"], "test_status": status},
        )
    except Exception as error:
        report["evidence_storage_warning"] = type(error).__name__

    report_dir = PROJECT / "reports" / "experiments"
    safe_io.ensure_private_directory(report_dir, create=True)
    report_path = report_dir / f"experiment_{plan['experiment_id']}.json"
    report["report_path"] = report_path.relative_to(PROJECT).as_posix()
    _write_private_json(report_path, report)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hypothesis", required=True, help="Hipótesis comprobable")
    parser.add_argument("--test", required=True, help="Archivo test_*.py dentro de tests/")
    parser.add_argument(
        "--timeout", type=int, default=60,
        help=f"Tiempo máximo en segundos (1-{MAX_TIMEOUT_SECONDS})",
    )
    parser.add_argument(
        "--execute", action="store_true",
        help="Ejecutar unittest en Docker sandbox y registrar evidencia",
    )
    args = parser.parse_args(argv)

    try:
        report = run_experiment(
            hypothesis=args.hypothesis,
            test_path=args.test,
            timeout=args.timeout,
            execute=args.execute,
        )
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    print(json.dumps(report, ensure_ascii=False, indent=2))

    if not args.execute:
        print("Plan validado: no se ejecutó ninguna prueba.")
        return 0

    # Código de salida de la herramienta distinto del resultado de la prueba.
    if report["status"] == "passed":
        return 0
    if report["status"] == "timeout":
        return 3
    if report["status"] == "execution_error":
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
