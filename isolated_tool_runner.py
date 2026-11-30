"""Ejecución YARA/TShark dentro de un contenedor Docker endurecido."""
import json
import os
import re
import shutil
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from binary_integrity import BinaryIntegrityError, hash_executable
from process_isolation import ProcessIsolationError, run_bounded_process
from secret_redaction import redact_sensitive_data, redact_text
from tool_adapters import ToolExecutionError, _confined_path, _hash_target
from tool_allowlist import verify_tool_allowed

PROJECT_ROOT = Path(__file__).resolve().parent
IMAGE_DEFAULT = "cyber-ai-analysis-sandbox:1.0"
MAX_OUTPUT = 2_000_000
MAX_DOCKER_OUTPUT = 4096


def _docker_image_id(docker, image, env=None):
    environment = env or {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
    }
    try:
        result = run_bounded_process(
            [docker, "image", "inspect", "--format", "{{.Id}}", image],
            cwd=str(PROJECT_ROOT), env=environment, timeout=15,
            max_output_bytes=MAX_DOCKER_OUTPUT,
        )
    except (ProcessIsolationError, OSError, ValueError) as error:
        raise ToolExecutionError(
            "No se pudo verificar de forma acotada la imagen de análisis."
        ) from error
    if (
        result["timed_out"] or result["output_truncated"]
        or result["returncode"] != 0
    ):
        raise ToolExecutionError(
            "No está construida o no se pudo verificar la imagen aislada. "
            "Ejecuta sh build-analysis-sandbox.sh."
        )
    value = result["stdout"].strip()
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", value):
        raise ToolExecutionError("Docker devolvió un identificador de imagen inválido.")
    return value.removeprefix("sha256:")


def _kill_container(docker, container_id, env):
    if not re.fullmatch(r"[0-9a-f]{64}", container_id or ""):
        return False
    try:
        result = run_bounded_process(
            [docker, "kill", container_id],
            cwd=str(PROJECT_ROOT), env=env, timeout=10,
            max_output_bytes=MAX_DOCKER_OUTPUT,
        )
    except (ProcessIsolationError, OSError, ValueError):
        return False
    return (
        not result["timed_out"]
        and not result["output_truncated"]
        and result["returncode"] == 0
        and result["output_capture_complete"] is True
    )


def _container_is_stopped(docker, container_id, env):
    if not re.fullmatch(r"[0-9a-f]{64}", container_id or ""):
        return False
    try:
        result = run_bounded_process(
            [docker, "inspect", "--format", "{{.State.Running}}", container_id],
            cwd=str(PROJECT_ROOT), env=env, timeout=10,
            max_output_bytes=MAX_DOCKER_OUTPUT,
        )
    except (ProcessIsolationError, OSError, ValueError):
        return False
    return (
        not result["timed_out"]
        and not result["output_truncated"]
        and result["returncode"] == 0
        and result["stdout"].strip().lower() == "false"
        and result["output_capture_complete"] is True
    )


def run_isolated_tool(
    tool_id, target, *, config_path=None, timeout=180, allow_external=False
):
    if os.name != "posix":
        raise ToolExecutionError(
            "El sandbox Docker de análisis está habilitado solo en sistemas POSIX; "
            "Windows queda bloqueado hasta su validación."
        )
    if tool_id not in {"yara", "tshark"}:
        raise ToolExecutionError("La herramienta no está habilitada para el sandbox Docker.")
    path = _confined_path(target, allow_external=allow_external)
    if tool_id == "tshark" and (
        not path.is_file() or path.suffix.lower() not in {".pcap", ".pcapng", ".cap"}
    ):
        raise ToolExecutionError("tshark requiere un archivo PCAP/PCAPNG/CAP.")
    rules = None
    if tool_id == "yara":
        if not config_path:
            raise ToolExecutionError("YARA requiere reglas locales explícitas.")
        rules = _confined_path(config_path, allow_external=allow_external)
        if not rules.is_file():
            raise ToolExecutionError("El archivo de reglas YARA debe ser un archivo regular.")
    if type(timeout) is not int or not 1 <= timeout <= 600:
        raise ToolExecutionError("Timeout aislado fuera de rango.")

    docker = shutil.which("docker")
    if not docker:
        raise ToolExecutionError("Docker no está instalado o no está en PATH; ejecución aislada bloqueada.")
    try:
        docker_provenance = hash_executable(docker)
    except (BinaryIntegrityError, OSError, ValueError) as error:
        raise ToolExecutionError("No se pudo verificar el binario Docker.") from error
    docker_allowlist = verify_tool_allowed("docker", docker_provenance["sha256"])
    docker = docker_provenance["resolved_path"]
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
    }
    image = os.environ.get("CYBER_AI_ANALYSIS_SANDBOX_IMAGE", IMAGE_DEFAULT)
    image_id = _docker_image_id(docker, image, env)
    image_allowlist = verify_tool_allowed(tool_id, image_id)

    before = _hash_target(path)
    started = time.monotonic()
    timestamp = datetime.now(timezone.utc).isoformat()
    if os.getuid() != 0:
        container_user = f"{os.getuid()}:{os.getgid()}"
    else:
        container_user = "65532:65532"

    with tempfile.TemporaryDirectory(prefix="cyber-ai-docker-") as cid_directory:
        cidfile = Path(cid_directory) / "container.cid"
        command = [
            docker, "run", "--rm", "--pull=never", "--cidfile", str(cidfile),
            "--network=none", "--read-only", "--cap-drop=ALL",
            "--security-opt=no-new-privileges", "--pids-limit=64",
            "--memory=1g", "--cpus=1.0", "--user=" + container_user,
            "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=64m",
            "--mount", "type=bind,src=" + str(path) + ",dst=" +
                ("/input" if path.is_dir() else "/input/target") + ",readonly",
        ]
        if rules is not None:
            command.extend([
                "--mount", "type=bind,src=" + str(rules) + ",dst=/rules/rules.yar,readonly",
            ])
        command.append("sha256:" + image_id)
        if tool_id == "yara":
            command.extend(["yara", "-r", "/rules/rules.yar", "/input"])
        else:
            command.extend(["tshark", "-r", "/input/target", "-T", "json"])

        try:
            capture = run_bounded_process(
                command, cwd=str(PROJECT_ROOT), env=env, timeout=timeout,
                max_output_bytes=MAX_OUTPUT,
            )
        except ProcessIsolationError as error:
            raise RuntimeError(
                "No se pudo capturar íntegramente la salida del sandbox."
            ) from error

        container_termination_confirmed = True
        if capture["timed_out"]:
            try:
                container_id = cidfile.read_text(encoding="ascii").strip()
            except (OSError, UnicodeError):
                container_id = ""
            container_termination_confirmed = (
                _kill_container(docker, container_id, env)
                and _container_is_stopped(docker, container_id, env)
            )

    after = _hash_target(path)
    modified = before != after
    try:
        docker_after = hash_executable(docker)["sha256"]
    except (BinaryIntegrityError, OSError, ValueError):
        docker_after = None
    docker_modified = docker_after != docker_provenance["sha256"]

    truncated = capture["output_truncated"]
    output_complete = capture["output_capture_complete"]
    status = (
        "timeout" if capture["timed_out"]
        else "output_incomplete" if truncated or not output_complete
        else "completed"
    )
    if not container_termination_confirmed:
        status = "isolation_error"
    if modified or docker_modified:
        status = "integrity_error"

    stdout = redact_text(capture["stdout"])
    stderr = redact_text(capture["stderr"])
    parsed = None
    if tool_id == "tshark" and not truncated and output_complete:
        try:
            parsed = json.loads(stdout) if stdout.strip() else None
        except json.JSONDecodeError:
            parsed = None

    elapsed = max(0, time.monotonic() - started)
    evidence = {
        "schema_version": "1.0",
        "tool": tool_id,
        "tool_version": image,
        "tool_binary_path": docker_provenance["resolved_path"],
        "tool_binary_sha256": docker_provenance["sha256"],
        "tool_binary_sha256_after": docker_after,
        "tool_binary_modified": docker_modified,
        "analysis_image": image,
        "analysis_image_sha256": image_id,
        "tool_allowlist": {
            "enforced": True,
            "docker": docker_allowlist,
            "analysis_image": image_allowlist,
        },
        "target": str(path),
        "target_sha256": before,
        "target_sha256_after": after,
        "target_modified": modified,
        "started_at": timestamp,
        "elapsed_seconds": round(elapsed, 3),
        "duration_ms": min(int(elapsed * 1000), (1 << 63) - 1),
        "status": status,
        "return_code": None if capture["timed_out"] else capture["returncode"],
        "accepted_exit_codes": [0],
        "tool_reported_success": (
            status == "completed"
            and capture["returncode"] == 0
            and output_complete is True
            and not truncated
            and container_termination_confirmed
            and not modified
            and not docker_modified
        ),
        "output_capture_complete": output_complete,
        "output_truncated": truncated,
        "output_limit_exceeded": truncated,
        "output_limit_termination_failed": False,
        "stdout_sha256": capture["stdout_sha256"],
        "stderr_sha256": capture["stderr_sha256"],
        "stdout_bytes": capture["stdout_bytes"],
        "stderr_bytes": capture["stderr_bytes"],
        "process_group_isolation_enforced": capture["process_group_isolation_enforced"],
        "process_tree_isolation_enforced": capture["process_tree_isolation_enforced"],
        "container_termination_confirmed": container_termination_confirmed,
        "stdout": stdout,
        "stderr": stderr,
        "parsed_json": redact_sensitive_data(parsed),
        "network_access": "disabled_by_docker_network_none",
        "network_isolation_enforced": True,
        "isolation": {
            "runtime": "docker", "image": image, "image_id": "sha256:" + image_id,
            "network": "none", "root_filesystem": "read_only",
            "target_mount": "read_only", "capabilities": "dropped_all",
            "no_new_privileges": True, "pids_limit": 64, "memory_limit": "1g",
            "cpu_limit": 1.0, "docker_socket_mounted": False,
        },
        "command": redact_sensitive_data(command[1:]),
    }
    return redact_sensitive_data(evidence)


__all__ = ["run_isolated_tool"]
