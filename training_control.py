#!/usr/bin/env python3
"""Control seguro de los modos de entrenamiento de CYBER_AI.

Este módulo administra interruptores y valida el permiso del motor LoRA.
Los modos sin motor implementado permanecen bloqueados.
"""
import argparse
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config" / "training.json"
VALID_MODES = {
    "supervised_finetuning",
    "preference_optimization",
    "online_learning",
}
IMPLEMENTED_MODES = {"supervised_finetuning"}


def load_config(path=CONFIG_PATH):
    source = Path(path)
    if source.is_symlink() or not source.is_file():
        raise ValueError("La configuración de entrenamiento no existe o no es regular.")
    data = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Versión de configuración de entrenamiento no compatible.")
    if not isinstance(data.get("master_enabled"), bool):
        raise ValueError("master_enabled debe ser booleano.")
    modes = data.get("modes")
    if not isinstance(modes, dict) or set(modes) != VALID_MODES:
        raise ValueError("La configuración debe declarar exactamente los modos admitidos.")
    for name, settings in modes.items():
        if not isinstance(settings, dict) or not isinstance(settings.get("enabled"), bool):
            raise ValueError(f"Interruptor inválido para {name}.")
    return data


def training_is_allowed(mode, path=CONFIG_PATH):
    if mode not in VALID_MODES:
        raise ValueError(f"Modo de entrenamiento desconocido: {mode}")
    if mode not in IMPLEMENTED_MODES:
        return False
    config = load_config(path)
    return bool(config["master_enabled"] and config["modes"][mode]["enabled"])


def set_training(*, enabled, mode=None, path=CONFIG_PATH):
    if not isinstance(enabled, bool):
        raise ValueError("enabled debe ser booleano.")
    if mode is not None and mode not in VALID_MODES:
        raise ValueError(f"Modo de entrenamiento desconocido: {mode}")
    if enabled and mode is not None and mode not in IMPLEMENTED_MODES:
        raise ValueError(f"El motor para {mode} todavía no está implementado; no se habilita.")
    target = Path(path)
    config = load_config(target)
    if mode is None:
        config["master_enabled"] = enabled
        if not enabled:
            for settings in config["modes"].values():
                settings["enabled"] = False
    else:
        config["modes"][mode]["enabled"] = enabled
        if enabled:
            config["master_enabled"] = True
        elif not any(item["enabled"] for item in config["modes"].values()):
            config["master_enabled"] = False

    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=target.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(config, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, target)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise
    return config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--enable", action="store_true", help="Habilitar el interruptor global.")
    action.add_argument("--disable", action="store_true", help="Apagar globalmente todos los entrenamientos.")
    action.add_argument("--status", action="store_true", help="Mostrar el estado sin modificarlo.")
    parser.add_argument("--mode", choices=sorted(VALID_MODES), help="Aplicar el cambio a un modo concreto.")
    parser.add_argument("--config", default=str(CONFIG_PATH))
    args = parser.parse_args()
    if args.enable or args.disable:
        config = set_training(enabled=args.enable, mode=args.mode, path=args.config)
    else:
        config = load_config(args.config)
    print(json.dumps(config, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
