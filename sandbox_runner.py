#!/usr/bin/env python3
"""Ejecuta adaptadores CYBER_AI dentro de un contenedor Docker endurecido."""
import argparse
import json
import os
import re
import secrets
import shutil
import sys
import tempfile
import uuid
from pathlib import Path

from binary_integrity import BinaryIntegrityError, hash_executable
from process_isolation import ProcessIsolationError, run_bounded_process
from safe_io import SafeWriteError, atomic_write_text, ensure_private_directory
from secret_redaction import redact_text
from tool_adapters import TOOL_SPECS, ToolExecutionError, _confined_path, PROJECT_ROOT
from tool_allowlist import (
    ToolAllowlistError,
    load_signed_tool_allowlist,
    sign_tool_allowlist,
    verify_tool_allowed,
)

DEFAULT_IMAGE = "cyber-ai-tool-sandbox:local"
SANDBOX_TOOLS = frozenset({"ruff", "unittest", "bandit"})
MAX_DOCKER_OUTPUT = 2_000_000
MAX_INSPECT_OUTPUT = 4096


def _docker_env():
    return {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
    }


def resolve_local_image_id(docker, image):
    try:
        result = run_bounded_process(
            [docker, "image", "inspect", "--format", "{{.Id}}", image],
            cwd=str(PROJECT_ROOT), env=_docker_env(), timeout=15,
            max_output_bytes=MAX_INSPECT_OUTPUT,
        )
    except (ProcessIsolationError, OSError, ValueError) as error:
        raise ToolExecutionError("No se pudo verificar la imagen Docker local.") from error
    if (
        result["timed_out"] or result["output_truncated"]
        or result["returncode"] != 0
    ):
        raise ToolExecutionError("La imagen Docker no existe localmente o no se pudo inspeccionar.")
    value = result["stdout"].strip()
    match = re.fullmatch(r"sha256:([0-9a-f]{64})", value)
    if not match:
        raise ToolExecutionError("Docker devolvió un identificador de imagen inválido.")
    return match.group(1)


def _prepare_runtime_allowlist(tool_id, docker, image):
    master_path = os.environ.get("CYBER_AI_TOOL_ALLOWLIST_PATH")
    master_key = os.environ.get("CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY")
    if not master_path or not master_key:
        raise ToolExecutionError(
            "El sandbox exige una allowlist maestra firmada para Docker, imagen y ejecutable."
        )
    try:
        master_tools = load_signed_tool_allowlist(
            master_path, master_key.encode("utf-8")
        )
        if tool_id not in master_tools:
            raise ToolExecutionError(
                f"La allowlist maestra no contiene el ejecutable aprobado para {tool_id}."
            )
        docker_provenance = hash_executable(docker)
        verify_tool_allowed("docker", docker_provenance["sha256"])
        image_id = resolve_local_image_id(docker, image)
        verify_tool_allowed("sandbox_image", image_id)
        ephemeral_key = secrets.token_hex(32)
        ephemeral_manifest = sign_tool_allowlist(
            {tool_id: master_tools[tool_id]},
            ephemeral_key.encode("utf-8"),
        )
    except ToolExecutionError:
        raise
    except (ToolAllowlistError, BinaryIntegrityError, OSError, ValueError) as error:
        raise ToolExecutionError(
            "La verificación de la política maestra del sandbox falló."
        ) from error
    return (
        docker_provenance["resolved_path"],
        docker_provenance["sha256"],
        image_id,
        ephemeral_key,
        ephemeral_manifest,
    )


def build_docker_command(
    tool_id, target, evidence_dir, image=DEFAULT_IMAGE, timeout=None, config=None,
    *, docker_path, allowlist_path,
):
    if os.name != "posix" or not hasattr(os, "getuid") or not hasattr(os, "getgid"):
        raise ToolExecutionError("El sandbox Docker requiere POSIX y UID/GID verificables.")
    if os.getuid() == 0:
        raise ToolExecutionError("El sandbox Docker no debe ejecutarse como root.")
    if tool_id not in TOOL_SPECS:
        raise ToolExecutionError("Herramienta no registrada.")
    if tool_id not in SANDBOX_TOOLS:
        raise ToolExecutionError(
            "La herramienta está registrada, pero no está instalada en la imagen sandbox."
        )
    if TOOL_SPECS[tool_id]["network"]:
        raise ToolExecutionError("La herramienta requiere red y está bloqueada por política.")
    if not isinstance(image, str) or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9._:/@-]{0,254}", image
    ):
        raise ToolExecutionError("Nombre de imagen Docker inválido.")
    if not isinstance(docker_path, str) or not Path(docker_path).is_absolute():
        raise ToolExecutionError("Ruta del ejecutable Docker inválida.")
    if type(timeout) is not int and timeout is not None:
        raise ToolExecutionError("El timeout debe ser un entero.")
    if timeout is not None and not 1 <= timeout <= 600:
        raise ToolExecutionError("El timeout debe estar entre 1 y 600 segundos.")

    target_path = _confined_path(target)
    relative_target = target_path.relative_to(PROJECT_ROOT).as_posix()
    evidence = Path(evidence_dir)
    allowlist = Path(allowlist_path)
    for candidate in (evidence, allowlist):
        if any(character in str(candidate) for character in (",", "\n", "\r")):
            raise ToolExecutionError("La ruta contiene caracteres no permitidos para Docker --mount.")
        if candidate.is_symlink():
            raise ToolExecutionError("Las rutas montadas no pueden ser enlaces simbólicos.")
    try:
        evidence = ensure_private_directory(evidence, create=True)
    except SafeWriteError as error:
        raise ToolExecutionError(
            "La carpeta de evidencias debe ser privada, regular y propiedad del usuario."
        ) from error
    evidence = evidence.resolve(strict=True)
    try:
        evidence.relative_to(PROJECT_ROOT.resolve())
    except ValueError:
        pass
    else:
        raise ToolExecutionError("La carpeta de evidencias debe estar fuera del repositorio.")
    if not allowlist.is_file():
        raise ToolExecutionError("El manifiesto efímero de allowlist no existe.")
    if os.name != "nt":
        info = allowlist.stat()
        if info.st_uid != os.geteuid() or (info.st_mode & 0o077):
            raise ToolExecutionError("El manifiesto efímero debe ser privado (0600).")
    allowlist = allowlist.resolve(strict=True)

    container_name = "cyber-ai-sandbox-" + uuid.uuid4().hex
    command = [
        docker_path, "run", "--rm",
        "--name", container_name,
        "--network=none",
        "--read-only",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--pids-limit=128",
        "--memory=1g",
        "--cpus=2",
        f"--user={os.getuid()}:{os.getgid()}",
        "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=64m",
        "--mount", f"type=bind,src={PROJECT_ROOT.resolve()},dst=/workspace,readonly",
        "--mount", f"type=bind,src={evidence},dst=/evidence",
        "--mount", f"type=bind,src={allowlist},dst=/evidence/tool-allowlist.json,readonly",
        "--workdir=/workspace",
        "--env", "CYBER_AI_EVIDENCE_DIR=/evidence",
        "--env", "CYBER_AI_LEDGER_PATH=/evidence/execution_ledger.sqlite3",
        "--env", "CYBER_AI_TOOL_ALLOWLIST_PATH=/evidence/tool-allowlist.json",
        "--env", "CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY",
        "--env", "CYBER_AI_TOOL_ALLOWLIST_REQUIRED=1",
        "--env", "CYBER_AI_SANDBOX_EXECUTION=1",
        "--env", "HOME=/tmp",
        "--env", "RUFF_NO_CACHE=1",
        image,
        "/workspace/tool_executor.py",
        "--tool", tool_id,
        "--target", relative_target,
        "--execute", "--require-ledger",
    ]
    if config:
        config_path = _confined_path(config)
        command.extend(["--config", config_path.relative_to(PROJECT_ROOT).as_posix()])
    if timeout is not None:
        command.extend(["--timeout", str(timeout)])
    return command


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tool", required=True, choices=sorted(TOOL_SPECS))
    parser.add_argument("--target", required=True)
    parser.add_argument("--evidence-dir", default="../cyber-ai-evidence")
    parser.add_argument("--image", default=DEFAULT_IMAGE)
    parser.add_argument("--timeout", type=int)
    parser.add_argument("--config")
    parser.add_argument("--execute", action="store_true", help="Confirma la ejecución Docker")
    args = parser.parse_args(argv)
    if not args.execute:
        print("Dry-run: añade --execute para ejecutar dentro del contenedor.")
        return 0
    if os.name != "posix" or os.getuid() == 0:
        print("El sandbox requiere un usuario POSIX no privilegiado.", file=sys.stderr)
        return 2
    docker = shutil.which("docker")
    if not docker:
        print("Docker CLI no está disponible.", file=sys.stderr)
        return 2

    container_name = None
    docker_sha_before = None
    try:
        docker_path, docker_sha_before, image_id, ephemeral_key, manifest = (
            _prepare_runtime_allowlist(args.tool, docker, args.image)
        )
        image_reference = args.image + "@sha256:" + image_id
        with tempfile.TemporaryDirectory(prefix="cyber-ai-allowlist-") as temp:
            temp_root = ensure_private_directory(temp, create=False)
            allowlist_path = temp_root / "tool-allowlist.json"
            atomic_write_text(
                allowlist_path,
                json.dumps(manifest, ensure_ascii=False, separators=(",", ":")),
                mode=0o600,
                create_parents=False,
            )
            command = build_docker_command(
                args.tool, args.target, args.evidence_dir, image_reference,
                timeout=args.timeout, config=args.config,
                docker_path=docker_path, allowlist_path=allowlist_path,
            )
            container_name = command[command.index("--name") + 1]
            effective_timeout = args.timeout or TOOL_SPECS[args.tool]["timeout"]
            env = _docker_env()
            env["CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY"] = ephemeral_key
            try:
                result = run_bounded_process(
                    command, cwd=str(PROJECT_ROOT), env=env,
                    timeout=effective_timeout + 60,
                    max_output_bytes=MAX_DOCKER_OUTPUT,
                )
            except ProcessIsolationError as error:
                raise ToolExecutionError(
                    "La captura del proceso Docker no fue íntegra."
                ) from error

            if result["stdout"]:
                print(redact_text(result["stdout"]), end="")
            if result["stderr"]:
                print(redact_text(result["stderr"]), file=sys.stderr, end="")

            if result["timed_out"]:
                cleanup_ok = True
                for cleanup in (
                    [docker_path, "kill", container_name],
                    [docker_path, "rm", "--force", container_name],
                ):
                    try:
                        cleanup_result = run_bounded_process(
                            cleanup, cwd=str(PROJECT_ROOT), env=_docker_env(),
                            timeout=10, max_output_bytes=MAX_INSPECT_OUTPUT,
                        )
                        if cleanup_result["timed_out"] or cleanup_result["returncode"] != 0:
                            cleanup_ok = False
                    except (ProcessIsolationError, OSError, ValueError):
                        cleanup_ok = False
                print(
                    "Timeout Docker; se solicitó terminar y eliminar el contenedor."
                    if cleanup_ok else
                    "Timeout Docker; no se pudo confirmar la eliminación del contenedor.",
                    file=__import__("sys").stderr,
                )
                return 124 if cleanup_ok else 125

            if (
                not result["output_capture_complete"]
                or result["output_truncated"]
            ):
                print("La salida Docker fue incompleta; no se acepta como evidencia.", file=__import__("sys").stderr)
                return 1

            try:
                docker_sha_after = hash_executable(docker_path)["sha256"]
            except (BinaryIntegrityError, OSError, ValueError):
                docker_sha_after = None
            if docker_sha_after != docker_sha_before:
                print("El binario Docker cambió durante la ejecución.", file=__import__("sys").stderr)
                return 2
            return result["returncode"]
    except (ToolExecutionError, SafeWriteError, OSError) as error:
        print("Ejecución denegada: " + str(error), file=__import__("sys").stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
