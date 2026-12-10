"""Runner argv-only para herramientas personalizadas aprobadas."""
import os
import shutil
import time
from datetime import datetime, timezone
from pathlib import Path

from process_isolation import ProcessIsolationError, run_bounded_process
from secret_redaction import redact_sensitive_data, redact_text
from tool_adapters import MAX_OUTPUT_BYTES, ToolExecutionError, _confined_path, _hash_binary, _hash_target
from tool_allowlist import verify_tool_allowed

PROJECT_ROOT = Path(__file__).resolve().parent


def run_custom_tool(spec, target, *, allow_external=False, timeout=None):
    if os.name != "posix":
        raise ToolExecutionError(
            "Las herramientas personalizadas requieren aislamiento de grupo POSIX; "
            "esta plataforma queda bloqueada hasta disponer de Job Objects."
        )
    tool_id = spec["id"]
    path = _confined_path(target, allow_external=allow_external)
    executable = shutil.which(spec["executable"])
    if not executable:
        candidate = Path(spec["executable"])
        if candidate.is_absolute() and candidate.is_file():
            executable = str(candidate)
    if not executable:
        raise ToolExecutionError("El ejecutable personalizado no está instalado o no se encuentra.")
    provenance = _hash_binary(executable)
    allowlist = verify_tool_allowed(tool_id, provenance["sha256"])
    executable = provenance["resolved_path"]
    argv = [arg.replace("{target}", str(path)) for arg in spec["argv"]]
    if any("{" in arg or "}" in arg for arg in argv):
        raise ToolExecutionError("Solo se permite el marcador {target} en argv.")
    limit = spec.get("timeout_seconds", 180) if timeout is None else timeout
    if type(limit) is not int or not 1 <= limit <= 600:
        raise ToolExecutionError("Timeout personalizado fuera de rango.")

    before = _hash_target(path)
    started = time.monotonic()
    command = [executable, *argv]
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "NO_COLOR": "1",
    }
    try:
        capture = run_bounded_process(
            command, cwd=str(PROJECT_ROOT), env=env, timeout=limit,
            max_output_bytes=MAX_OUTPUT_BYTES,
        )
    except ProcessIsolationError as error:
        raise RuntimeError(
            "La herramienta personalizada no produjo una captura de salida íntegra."
        ) from error

    after = _hash_target(path)
    try:
        binary_after = _hash_binary(executable)["sha256"]
    except ToolExecutionError:
        binary_after = None
    target_modified = before != after
    binary_modified = provenance["sha256"] != binary_after
    truncated = capture["output_truncated"]
    output_complete = capture["output_capture_complete"]
    status = (
        "timeout" if capture["timed_out"]
        else "output_incomplete" if truncated or not output_complete
        else "completed"
    )
    if target_modified or binary_modified:
        status = "integrity_error"
    accepted = spec.get("accepted_exit_codes", [0])
    return redact_sensitive_data({
        "schema_version": "1.0",
        "tool": tool_id,
        "tool_version": "custom-configured",
        "tool_binary_path": executable,
        "tool_binary_sha256": provenance["sha256"],
        "tool_binary_sha256_after": binary_after,
        "tool_binary_modified": binary_modified,
        "tool_allowlist": allowlist,
        "target": str(path),
        "target_sha256": before,
        "target_sha256_after": after,
        "target_modified": target_modified,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "status": status,
        "return_code": None if capture["timed_out"] else capture["returncode"],
        "accepted_exit_codes": accepted,
        "tool_reported_success": (
            not capture["timed_out"]
            and output_complete is True
            and not truncated
            and capture["returncode"] in accepted
            and not target_modified
            and not binary_modified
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
        "stdout": redact_text(capture["stdout"]),
        "stderr": redact_text(capture["stderr"]),
        "parsed_json": None,
        "command": redact_sensitive_data(argv),
        "network_access": "not_enforced",
        "network_isolation_enforced": False,
        "note": "Herramienta personalizada argv-only; el aislamiento de red no está impuesto por este runner.",
    })
