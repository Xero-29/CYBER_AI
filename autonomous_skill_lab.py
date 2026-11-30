#!/usr/bin/env python3
"""Ciclo experimental 9B -> agente pequeño -> sandbox -> diagnóstico -> revisión.

El primer perfil ejecutable es deliberadamente acotado a laboratorios Rust sin
dependencias externas. Los modelos nunca pueden emitir comandos de shell.
"""
import argparse
import hashlib
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from datetime import datetime, timezone
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_IMAGE = "cyber-ai-rust-skill-lab:local"
ALLOWED_FILES = {"Cargo.toml", "src/main.rs", "src/lib.rs"}
MAX_FILE_BYTES = 64 * 1024
MAX_RESPONSE_CHARS = 256 * 1024
DEFAULT_MAX_TOKENS = 2048
MAX_ROUNDS = 3
REPETITION_WINDOW = 1024


class LabError(RuntimeError):
    pass


def _log(message):
    print(f"[skill-lab] {message}", file=sys.stderr, flush=True)


def _json_object(text):
    if not isinstance(text, str):
        raise LabError("El modelo no devolvió texto.")
    try:
        value = json.loads(text)
    except json.JSONDecodeError as exc:
        raise LabError("La respuesta del modelo no es JSON válido.") from exc
    if not isinstance(value, dict):
        raise LabError("La respuesta del modelo debe ser un objeto JSON.")
    return value


def _has_repeated_suffix(content, *, window=REPETITION_WINDOW):
    """Detecta tres bloques consecutivos idénticos de tamaño significativo."""
    if len(content) < window * 3:
        return False
    last = content[-window:]
    return content[-window * 2:-window] == last and content[-window * 3:-window * 2] == last


def ollama_chat(model, messages, *, base_url=None, timeout=180, think=None,
                max_tokens=DEFAULT_MAX_TOKENS):
    """Llama a Ollama por NDJSON con límites duros de tiempo, tokens y tamaño."""
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or timeout <= 0:
        raise LabError("El timeout de Ollama debe ser positivo.")
    if isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or not 1 <= max_tokens <= 8192:
        raise LabError("max_tokens debe estar entre 1 y 8192.")
    base = (base_url or os.environ.get("CYBER_AI_OLLAMA_URL", "http://127.0.0.1:11434")).rstrip("/")
    if not re.fullmatch(r"http://(?:127\.0\.0\.1|localhost|\[::1\])(?::\d{1,5})?", base):
        raise LabError("Por seguridad, Ollama debe estar en loopback HTTP.")
    payload = {"model": model, "messages": messages, "stream": True, "keep_alive": 0,
               "format": "json", "options": {"temperature": 0.1, "num_predict": max_tokens}}
    if think is not None:
        payload["think"] = bool(think)
    request = urllib.request.Request(base + "/api/chat", data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    _log(f"Ollama {model}: solicitud iniciada; límite={timeout:.0f}s; tokens máximos={max_tokens}; streaming activo.")
    started = time.monotonic()
    deadline = started + timeout
    stop_heartbeat = threading.Event()

    def heartbeat():
        while not stop_heartbeat.wait(10):
            _log(f"Ollama {model}: stream activo ({time.monotonic() - started:.0f}s); límite duro {timeout:.0f}s.")

    heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
    heartbeat_thread.start()
    chunks, done, char_count, tail = [], False, 0, ""
    try:
        # El timeout de socket limita esperas inactivas; deadline limita también
        # streams que siguen transmitiendo datos sin terminar.
        with urllib.request.urlopen(request, timeout=timeout) as response:
            for raw_line in response:
                if time.monotonic() >= deadline:
                    raise LabError(f"Ollama superó el límite total de {timeout:.0f}s; stream cancelado.")
                if not raw_line.strip():
                    continue
                try:
                    event = json.loads(raw_line.decode("utf-8") if isinstance(raw_line, bytes) else raw_line)
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise LabError("Ollama devolvió un evento NDJSON inválido.") from exc
                if not isinstance(event, dict):
                    raise LabError("Ollama devolvió un evento de streaming inválido.")
                if event.get("error"):
                    raise LabError("Ollama: " + str(event["error"])[:500])
                message = event.get("message") or {}
                if isinstance(message, dict):
                    content = message.get("content")
                    if isinstance(content, str) and content:
                        char_count += len(content)
                        if char_count > MAX_RESPONSE_CHARS:
                            raise LabError(f"Ollama excedió el máximo de {MAX_RESPONSE_CHARS} caracteres; stream cancelado.")
                        chunks.append(content)
                        tail = (tail + content)[-REPETITION_WINDOW * 3:]
                        if _has_repeated_suffix(tail):
                            raise LabError("Ollama generó tres bloques consecutivos idénticos; posible repetición, stream cancelado.")
                        sys.stderr.write(content)
                        sys.stderr.flush()
                if event.get("done") is True:
                    done = True
                    break
    except urllib.error.HTTPError as exc:
        try:
            detail = exc.read().decode("utf-8", errors="replace")[:500]
        except OSError:
            detail = ""
        _log(f"Ollama {model}: HTTP {exc.code} tras {time.monotonic() - started:.1f}s.")
        raise LabError(f"Ollama HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        elapsed = time.monotonic() - started
        _log(f"Ollama {model}: error tras {elapsed:.1f}s.")
        if elapsed >= timeout:
            raise LabError(f"Ollama superó el límite total de {timeout:.0f}s; stream cancelado.") from exc
        raise LabError("No se pudo completar la llamada local a Ollama: " + str(exc)[:500]) from exc
    finally:
        stop_heartbeat.set()
        heartbeat_thread.join(timeout=1)
        sys.stderr.write("\n")
        sys.stderr.flush()
    if not done:
        raise LabError("Ollama cerró el stream sin evento done=true.")
    content = "".join(chunks)
    _log(f"Ollama {model}: respuesta completa en {time.monotonic() - started:.1f}s; {len(content)} caracteres; descarga solicitada.")
    return content

def validate_generated_files(files):
    if not isinstance(files, dict) or not files:
        raise LabError("El agente ejecutor no entregó un objeto files con archivos.")
    normalized = {}
    for name, content in files.items():
        if not isinstance(name, str) or name not in ALLOWED_FILES:
            raise LabError("Ruta generada fuera de la allowlist: " + str(name))
        if not isinstance(content, str) or not content.strip():
            raise LabError(f"Contenido vacío o inválido: {name}; cada valor de files debe ser el contenido textual completo del archivo.")
        if len(content.encode("utf-8")) > MAX_FILE_BYTES:
            raise LabError("Archivo demasiado grande: " + name)
        normalized[name] = content
    if "Cargo.toml" not in normalized or not ({"src/main.rs", "src/lib.rs"} & set(normalized)):
        raise LabError("El proyecto requiere Cargo.toml y al menos uno de src/main.rs o src/lib.rs.")

    manifest = normalized["Cargo.toml"]
    if not re.search(r"(?im)^\s*\[package\]\s*$", manifest):
        raise LabError("Cargo.toml debe contener una sección [package].")
    if re.search(r"(?im)^\s*\[[^\]\n]*(?:^|\.)\s*(?:dependencies|dev-dependencies|build-dependencies)\s*\]\s*$", manifest):
        raise LabError("No se permiten tablas de dependencias en este perfil offline.")
    if re.search(r"(?im)^\s*build\s*=", manifest):
        raise LabError("No se permiten build scripts.")

    try:
        import tomllib
    except ImportError:  # Python 3.10: validación estructural conservadora por regex.
        tomllib = None
    if tomllib is not None:
        try:
            parsed = tomllib.loads(manifest)
        except tomllib.TOMLDecodeError as exc:
            raise LabError(f"Cargo.toml no es TOML válido: {exc}") from exc
        package = parsed.get("package")
        if not isinstance(package, dict) or not package.get("name") or not package.get("version"):
            raise LabError("Cargo.toml requiere package.name y package.version.")
        forbidden = {"dependencies", "dev-dependencies", "build-dependencies", "build"}
        def reject_forbidden_tables(value, path="Cargo.toml"):
            if not isinstance(value, dict):
                return
            for key, nested in value.items():
                if key in forbidden:
                    raise LabError(f"No se permite {path}.{key} en el perfil offline.")
                reject_forbidden_tables(nested, f"{path}.{key}")
        reject_forbidden_tables(parsed)
    else:
        for key in ("name", "version"):
            if not re.search(rf'(?im)^\s*{key}\s*=\s*["\'][^"\']+["\']\s*$', manifest):
                raise LabError(f"Cargo.toml requiere package.{key}.")
    return normalized


def build_docker_command(workspace, *, image=DEFAULT_IMAGE, timeout=180, docker_bin="docker"):
    if not isinstance(image, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/@-]{0,254}", image):
        raise LabError("Nombre de imagen Docker inválido.")
    if isinstance(timeout, bool) or not isinstance(timeout, int) or not 10 <= timeout <= 600:
        raise LabError("Timeout fuera del rango permitido (10-600 s).")
    path = Path(workspace).resolve(strict=True)
    if not path.is_dir() or path.is_symlink():
        raise LabError("Workspace inválido.")
    return [
        docker_bin, "run", "--rm",
        "--name", "cyber-ai-rust-lab-" + os.urandom(8).hex(),
        "--network=none", "--read-only", "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--pids-limit=96", "--memory=1g", "--cpus=2",
        f"--user={os.getuid()}:{os.getgid()}",
        "--tmpfs", "/tmp:rw,nosuid,nodev,exec,size=512m",
        "--mount", f"type=bind,src={path},dst=/workspace",
        "--workdir=/workspace",
        "--env", "HOME=/tmp",
        "--env", "CARGO_HOME=/tmp/cargo-home",
        "--env", "CARGO_TARGET_DIR=/tmp/cargo-target",
        "--env", "CARGO_NET_OFFLINE=true",
        image, "test", "--offline", "--manifest-path", "/workspace/Cargo.toml",
    ]


def run_rust_lab(files, *, image=DEFAULT_IMAGE, timeout=180, docker_bin="docker", memory_path=None):
    if not shutil.which(docker_bin):
        raise LabError("Docker no está instalado o no está disponible en PATH.")
    safe_files = validate_generated_files(files)
    with tempfile.TemporaryDirectory(prefix="cyber-ai-skill-lab-") as temp:
        workspace = Path(temp)
        for name, content in safe_files.items():
            destination = workspace / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")
        command = build_docker_command(
            workspace, image=image, timeout=timeout, docker_bin=docker_bin,
        )
        container_name = command[command.index("--name") + 1]
        _log(f"Sandbox: iniciando contenedor aislado para {', '.join(sorted(safe_files))}.")
        started = time.monotonic()
        output_lines = []
        try:
            process = subprocess.Popen(
                command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                errors="replace", bufsize=1,
            )
            events = queue.Queue()

            def forward_output():
                try:
                    for line in process.stdout:
                        events.put(line)
                finally:
                    events.put(None)

            reader = threading.Thread(target=forward_output, daemon=True)
            reader.start()
            stream_closed = False
            deadline = started + timeout + 30
            while not stream_closed:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(command, timeout + 30)
                try:
                    item = events.get(timeout=min(1.0, remaining))
                except queue.Empty:
                    if process.poll() is not None and not reader.is_alive():
                        break
                    continue
                if item is None:
                    stream_closed = True
                    continue
                _log("docker | " + item.rstrip())
                output_lines.append(item)
                if len(output_lines) > 500:
                    output_lines.pop(0)
            return_code = process.wait(timeout=5)
        except subprocess.TimeoutExpired as exc:
            if "process" in locals() and process.poll() is None:
                process.kill()
                process.wait()
            for cleanup in (
                [docker_bin, "kill", container_name],
                [docker_bin, "rm", "--force", container_name],
            ):
                try:
                    subprocess.run(cleanup, capture_output=True, text=True, check=False, timeout=10)
                except (OSError, subprocess.TimeoutExpired):
                    pass
            raise LabError("El sandbox superó el timeout; se solicitó eliminar el contenedor.") from exc
        except OSError as exc:
            raise LabError("No se pudo iniciar Docker: " + str(exc)[:400]) from exc
        elapsed = round(time.monotonic() - started, 3)
        _log(f"Sandbox: finalizó con código {return_code} en {elapsed:.1f}s.")
        output = "".join(output_lines)
        return {
            "status": "passed" if return_code == 0 else "failed",
            "return_code": return_code,
            "duration_seconds": elapsed,
            "stdout": output[-12000:],
            "stderr": "",
            "files": sorted(safe_files),
            "validator": "docker_cargo_test_offline",
            "network": "disabled",
        }

def _ask_json(model, system, user, *, base_url=None, timeout=180, think=None, max_tokens=DEFAULT_MAX_TOKENS):
    raw = ollama_chat(
        model,
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        base_url=base_url, timeout=timeout, think=think, max_tokens=max_tokens,
    )
    try:
        return _json_object(raw)
    except LabError as exc:
        preview = raw[:1200].replace("\\n", " ") if isinstance(raw, str) else repr(raw)[:1200]
        raise LabError(
            f"El modelo {model} no devolvió un objeto JSON válido. "
            f"Error: {exc}. Respuesta recibida: {preview}"
        ) from exc


def _memory_tokens(value):
    return {token.lower() for token in re.findall(r"[a-zA-Z0-9_+-]{3,}", value)}

def load_skill_memory(task, path, *, limit=3):
    """Recupera candidatos previos como referencias no confiables, nunca como permisos."""
    memory_file = Path(path)
    if not memory_file.is_file():
        return []
    query = _memory_tokens(task)
    ranked = []
    try:
        lines = memory_file.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    for line in lines[-500:]:
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(item, dict) or item.get("status") != "candidate_only":
            continue
        procedure = item.get("procedure", [])
        text_value = str(item.get("task", "")) + " " + " ".join(procedure if isinstance(procedure, list) else [])
        tokens = _memory_tokens(text_value)
        score = len(query & tokens) / max(1, len(query))
        if score >= 0.2:
            ranked.append((score, item))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in ranked[:limit]]

def persist_skill_candidate(task, procedure, planner_model, executor_model, path):
    """Guarda una metodología como candidata no verificada; no la activa ni ejecuta."""
    if not isinstance(procedure, list) or not procedure or len(procedure) > 30:
        return None
    clean = [str(step)[:1000] for step in procedure if isinstance(step, str) and step.strip()]
    if not clean:
        return None
    record = {
        "schema_version": "1.0", "status": "candidate_only",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "task": task[:4000], "procedure": clean,
        "planner_model": planner_model, "executor_model": executor_model,
    }
    canonical = json.dumps(record, sort_keys=True, ensure_ascii=False)
    record["candidate_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    memory_file = Path(path)
    memory_file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(memory_file.parent, 0o700)
    descriptor = os.open(memory_file, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    os.chmod(memory_file, 0o600)
    with os.fdopen(descriptor, "a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    return record["candidate_sha256"]

def run_learning_cycle(task, *, planner_model="qwen3.5:9b",
                       executor_model="qwen2.5-coder:7b-instruct-q6_K",
                       image=DEFAULT_IMAGE, max_rounds=2, base_url=None,
                       timeout=180, docker_bin="docker", memory_path=None):
    if not isinstance(task, str) or not task.strip() or len(task) > 4000:
        raise LabError("La tarea debe contener entre 1 y 4000 caracteres.")
    if isinstance(max_rounds, bool) or not isinstance(max_rounds, int) or not 1 <= max_rounds <= MAX_ROUNDS:
        raise LabError("max_rounds debe estar entre 1 y 3.")
    history = []
    memory_path = Path(memory_path) if memory_path else ROOT / "data" / "autonomous_skill_lab" / "skill_candidates.jsonl"
    remembered = load_skill_memory(task, memory_path)
    _log(f"Inicio del ciclo; planificador={planner_model}; ejecutor={executor_model}; rondas={max_rounds}.")
    _log(f"Memoria: {len(remembered)} candidatos recuperados como referencias no confiables.")
    _log(f"Fase 1: planificación con {planner_model}.")
    plan = _ask_json(
        planner_model,
        "Eres el planificador técnico de CYBER_AI. Diseña una demostración educativa y defensiva "
        "en Rust. No solicites explotación real, robo de secretos ni objetivos externos. "
        "Devuelve JSON con objective, hypothesis, acceptance_criteria y safety_notes. "
        "No incluyas comandos ejecutables. Si el índice es usize, nunca propongas un índice "
        "negativo: usa usize::MAX para probar un índice fuera de rango.",
        task, base_url=base_url, timeout=timeout, think=True, max_tokens=768,
    )
    for round_number in range(1, max_rounds + 1):
        _log(f"Fase 2: generación de artefactos, ronda {round_number}/{max_rounds}, modelo {executor_model}.")
        execution = _ask_json(
            executor_model,
            "Eres el agente ejecutor y aprendiz de CYBER_AI. Convierte la especificación en un "
            "proyecto Rust mínimo que demuestre la hipótesis de forma segura. Devuelve exclusivamente "
            "un objeto JSON con files, procedure y expected_result. files debe ser un objeto: cada "
            "clave es una ruta permitida y cada valor es una cadena con el contenido COMPLETO del "
            "archivo; nunca uses null, resúmenes ni cadenas vacías. Cargo.toml debe incluir [package], "
            "name = \"safe_lab\", version = \"0.1.0\" y edition = \"2021\"; no incluyas "
            "ninguna tabla de dependencias ni clave build. Rutas admitidas: Cargo.toml, src/main.rs, "
            "src/lib.rs. No incluyas build.rs, comandos shell, acceso a red, secretos ni otras rutas. "
            "Incluye pruebas unitarias relevantes. Para índices usize usa usize::MAX como índice "
            "fuera de rango; nunca un índice negativo. procedure debe ser una lista de pasos textuales "
            "y expected_result una cadena.",
            json.dumps({"task": task, "plan": plan, "previous_attempts": history, "relevant_skill_candidates": remembered}, ensure_ascii=False),
            base_url=base_url, timeout=timeout, max_tokens=2048,
        )
        try:
            if not isinstance(execution, dict):
                raise LabError("La salida del ejecutor debe ser un objeto JSON.")
            files = validate_generated_files(execution.get("files"))
        except LabError as exc:
            _log(f"Validación de artefactos: FAIL — {exc}")
            evidence = {"status": "failed", "error": str(exc), "phase": "artifact_validation"}
        else:
            _log("Validación de artefactos: PASS; se inicia Cargo test dentro de Docker.")
            try:
                evidence = run_rust_lab(
                    files, image=image, timeout=min(timeout, 600), docker_bin=docker_bin,
                )
            except LabError as exc:
                _log(f"Sandbox: INCONCLUSIVE — {exc}")
                evidence = {"status": "inconclusive", "error": str(exc), "phase": "sandbox_execution"}
        _log(f"Ronda {round_number}: evidencia {evidence.get('status', 'unknown')}.")
        attempt = {
            "round": round_number,
            "procedure": execution.get("procedure"),
            "expected_result": execution.get("expected_result"),
            "evidence": evidence,
        }
        history.append(attempt)
        if evidence.get("status") == "passed":
            break
        if round_number < max_rounds:
            _log(f"Fase 3: revisión de evidencia con {planner_model}; el ejecutor ya terminó.")
            plan = _ask_json(
                planner_model,
                "Eres el planificador de CYBER_AI. Analiza el fallo observado, identifica la causa "
                "sin inventar evidencia y revisa la hipótesis o el diseño. Devuelve el mismo esquema "
                "JSON. No propongas comandos ejecutables.",
                json.dumps({"task": task, "previous_plan": plan, "attempts": history}, ensure_ascii=False),
                base_url=base_url, timeout=timeout, think=True, max_tokens=768,
            )

    passed = bool(history and history[-1]["evidence"].get("status") == "passed")
    candidate_hash = persist_skill_candidate(task, history[-1].get("procedure"), planner_model, executor_model, memory_path) if passed else None
    _log("Ciclo finalizado: " + ("PASS; candidato guardado sin promoción automática." if passed else "sin candidato elegible."))
    return {
        "schema_version": "1.0",
        "status": "passed" if passed else (
            "failed" if history and history[-1]["evidence"].get("status") == "failed"
            else "inconclusive"
        ),
        "task": task,
        "planner_model": planner_model,
        "executor_model": executor_model,
        "plan": plan,
        "attempts": history,
        "skill_candidate": {
            "status": "candidate_only" if candidate_hash else "not_eligible",
            "candidate_sha256": candidate_hash,
            "memory_path": str(memory_path) if candidate_hash else None,
            "reused_candidates": len(remembered),
            "promotion_rule": "No se promociona automáticamente: requiere repetición independiente y revisión externa.",
            "procedure": history[-1].get("procedure") if history else None,
        },
        "limitations": [
            "El modelo pequeño no modifica sus pesos; aprende y reutiliza procedimientos externos versionados.",
            "La prueba inicial solo compila y ejecuta proyectos Rust sin dependencias en un contenedor aislado.",
            "Un cargo test exitoso demuestra los tests generados, no la verdad general de la hipótesis.",
            "La promoción de skills requiere validación independiente y no ocurre en este prototipo.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True)
    parser.add_argument("--planner-model", default=os.environ.get("CYBER_AI_PLANNER_MODEL", "qwen3.5:9b"))
    parser.add_argument("--executor-model", default=os.environ.get("CYBER_AI_EXECUTOR_MODEL", "qwen2.5-coder:7b-instruct-q6_K"))
    parser.add_argument("--image", default=os.environ.get("CYBER_AI_RUST_LAB_IMAGE", DEFAULT_IMAGE))
    parser.add_argument("--max-rounds", type=int, default=2)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--output", default="reports/skill_lab/latest.json")
    parser.add_argument("--memory-path", default="data/autonomous_skill_lab/skill_candidates.jsonl")
    args = parser.parse_args(argv)
    try:
        result = run_learning_cycle(
            args.task, planner_model=args.planner_model, executor_model=args.executor_model,
            image=args.image, max_rounds=args.max_rounds, timeout=args.timeout,
            memory_path=ROOT / args.memory_path,
        )
        output = ROOT / args.output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["status"] == "passed" else 1
    except KeyboardInterrupt:
        failure = {"schema_version": "1.0", "status": "interrupted",
                   "error": "Ejecución interrumpida por el usuario.",
                   "phase": "runtime_or_model", "created_at": datetime.now(timezone.utc).isoformat()}
        try:
            output = ROOT / args.output
            output.parent.mkdir(parents=True, exist_ok=True)
            temporary = output.with_name(output.name + ".tmp")
            temporary.write_text(json.dumps(failure, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
            os.replace(temporary, output)
        except OSError as write_error:
            _log(f"No se pudo persistir el informe de interrupción: {write_error}")
        print(json.dumps(failure, ensure_ascii=False, indent=2))
        return 130
    except (LabError, OSError, ValueError) as exc:
        failure = {"schema_version": "1.0", "status": "inconclusive", "error": str(exc),
                   "phase": "runtime_or_model", "created_at": datetime.now(timezone.utc).isoformat()}
        try:
            output = ROOT / args.output
            output.parent.mkdir(parents=True, exist_ok=True)
            temporary = output.with_name(output.name + ".tmp")
            temporary.write_text(json.dumps(failure, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            os.replace(temporary, output)
        except OSError as write_error:
            _log(f"No se pudo persistir el informe de error: {write_error}")
        print(json.dumps(failure, ensure_ascii=False, indent=2))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
