#!/usr/bin/env python3
"""Motor local de fine-tuning supervisado mediante Transformers + PEFT/LoRA.

Entrena adaptadores sobre modelos Hugging Face locales. No entrena modelos GGUF
directamente, no descarga modelos y nunca modifica los pesos base.
"""
import argparse
import fcntl
import hashlib
import inspect
import json
import os
import platform
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from training_control import CONFIG_PATH, load_config, training_is_allowed
from training_dataset import load_dataset

ROOT = Path(__file__).resolve().parent
TRAINING_RUN_LOG = ROOT / "data" / "training_runs.jsonl"
# El motor es estrictamente offline: no permite que Transformers consulte hubs remotos.
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"


def _sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _model_parameter_estimate(config):
    hidden = getattr(config, "hidden_size", None) or getattr(config, "n_embd", None)
    layers = getattr(config, "num_hidden_layers", None) or getattr(config, "n_layer", None)
    intermediate = (getattr(config, "intermediate_size", None)
                    or getattr(config, "n_inner", None)
                    or (4 * hidden if isinstance(hidden, int) else None))
    vocab = getattr(config, "vocab_size", None)
    if not all(isinstance(value, int) and value > 0 for value in (hidden, layers, intermediate, vocab)):
        return None
    # Estimación conservadora para bloques decoder; no sustituye al recuento real.
    return int(layers * (4 * hidden * hidden + 2 * hidden * intermediate) + vocab * hidden)


def _resolve_local_model(model_path):
    path = Path(model_path).expanduser()
    if path.is_symlink() or not path.is_dir():
        raise ValueError("El modelo base debe ser un directorio local regular.")
    path = path.resolve()
    if not (path / "config.json").is_file() or (path / "config.json").is_symlink():
        raise ValueError("No se encuentra config.json del modelo local.")
    weight_files = (
        "model.safetensors", "pytorch_model.bin",
        "model.safetensors.index.json", "pytorch_model.bin.index.json",
    )
    if not any((path / name).is_file() and not (path / name).is_symlink()
               for name in weight_files):
        raise ValueError("No se encuentran pesos locales del modelo (safetensors o PyTorch).")
    tokenizer_files = ("tokenizer.json", "tokenizer_config.json", "tokenizer.model",
                       "spiece.model", "vocab.json")
    if not any((path / name).is_file() and not (path / name).is_symlink()
               for name in tokenizer_files):
        raise ValueError("No se encuentran archivos locales del tokenizer.")
    return path


def _available_memory_bytes():
    try:
        pages = os.sysconf("SC_AVPHYS_PAGES")
        page_size = os.sysconf("SC_PAGE_SIZE")
        return int(pages * page_size)
    except (AttributeError, OSError, ValueError):
        return None


def preflight(model_path, *, config_path=CONFIG_PATH, dataset_path=None):
    config = load_config(config_path)
    engine = config.get("engine") or {}
    model_dir = _resolve_local_model(model_path)
    dataset_file = Path(dataset_path or config.get("dataset", {}).get("path", "datasets/training/examples.jsonl"))
    if not dataset_file.is_absolute():
        dataset_file = ROOT / dataset_file
    examples = load_dataset(dataset_file)
    approved = [item for item in examples if item["quality_status"] == "approved"]
    minimum = int(engine.get("min_approved_examples", 10))
    if len(approved) < minimum:
        raise ValueError(f"Dataset insuficiente: {len(approved)} ejemplos aprobados; se requieren al menos {minimum}.")
    try:
        import transformers
        from transformers import AutoConfig
    except ImportError as error:
        raise RuntimeError("Falta el extra de entrenamiento: instala requirements-training.in.") from error
    model_config = AutoConfig.from_pretrained(
        str(model_dir), local_files_only=True, trust_remote_code=False
    )
    estimated = _model_parameter_estimate(model_config)
    maximum = int(engine.get("max_parameters", 350000000))
    if estimated is None:
        raise ValueError("No se puede estimar el tamaño del modelo; se bloquea el entrenamiento por seguridad.")
    if estimated > maximum:
        raise ValueError(
            f"Modelo estimado en {estimated:,} parámetros; límite configurado {maximum:,}. "
            "Aumentarlo requiere revisar primero la RAM disponible."
        )
    available_memory = _available_memory_bytes()
    estimated_ram = int(estimated * 4 * 3.5 + 512 * 1024 * 1024)
    if available_memory is not None and available_memory < estimated_ram:
        raise ValueError(
            f"RAM disponible insuficiente: {available_memory // (1024 ** 3)} GiB; "
            f"estimación conservadora de entrenamiento: {estimated_ram // (1024 ** 3)} GiB."
        )
    return {
        "ready": True,
        "backend": engine.get("backend", "huggingface_peft_lora"),
        "model_path": str(model_dir),
        "model_type": getattr(model_config, "model_type", "unknown"),
        "estimated_parameters": estimated,
        "max_parameters": maximum,
        "available_memory_bytes": available_memory,
        "estimated_training_memory_bytes": estimated_ram,
        "approved_examples": len(approved),
        "minimum_examples": minimum,
        "dataset_path": str(dataset_file),
        "dataset_sha256": _sha256(dataset_file),
        "transformers_version": transformers.__version__,
        "training_enabled": training_is_allowed("supervised_finetuning", config_path),
        "base_weights_modified": False,
        "network_downloads": False,
    }


class _ConversationDataset:
    def __init__(self, examples, tokenizer, max_length):
        import torch
        self.rows = []
        skipped = []
        for item in examples:
            messages = item["messages"]
            prompt_messages = messages[:-1]
            try:
                prompt_ids = tokenizer.apply_chat_template(
                    prompt_messages, tokenize=True, add_generation_prompt=True
                )
                full_ids = tokenizer.apply_chat_template(
                    messages, tokenize=True, add_generation_prompt=False
                )
            except Exception as error:
                raise ValueError("El tokenizer no pudo aplicar su chat_template; no se usará un formato improvisado.") from error
            if hasattr(prompt_ids, "tolist"):
                prompt_ids = prompt_ids.tolist()
            if hasattr(full_ids, "tolist"):
                full_ids = full_ids.tolist()
            if not isinstance(prompt_ids, list) or not isinstance(full_ids, list):
                raise ValueError("El tokenizer devolvió IDs con formato inesperado.")
            if len(full_ids) > max_length or len(prompt_ids) >= len(full_ids):
                skipped.append(item.get("id", "unknown"))
                continue
            if full_ids[:len(prompt_ids)] != prompt_ids:
                raise ValueError("El chat_template no conserva el prefijo de prompt; se bloquea el enmascarado.")
            labels = [-100] * len(prompt_ids) + list(full_ids[len(prompt_ids):])
            if not any(value != -100 for value in labels):
                skipped.append(item.get("id", "unknown"))
                continue
            self.rows.append({
                "input_ids": list(full_ids),
                "attention_mask": [1] * len(full_ids),
                "labels": labels,
            })
        if not self.rows:
            raise ValueError("Ningún ejemplo cabe en max_sequence_length o conserva tokens de respuesta.")
        self.skipped = skipped

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, index):
        return self.rows[index]


def _split_examples(examples):
    import random
    ordered = list(examples)
    random.Random(20261130).shuffle(ordered)
    count = len(ordered)
    test_count = max(1, round(count * 0.1))
    validation_count = max(1, round(count * 0.1))
    train_count = count - test_count - validation_count
    if train_count < 2:
        raise ValueError("Se requieren al menos 10 ejemplos aprobados para separar train/validation/test.")
    return (
        ordered[:train_count],
        ordered[train_count:train_count + validation_count],
        ordered[train_count + validation_count:],
    )


def _train_impl(*, model_path, output_dir=None, config_path=CONFIG_PATH, dataset_path=None):
    if not training_is_allowed("supervised_finetuning", config_path):
        raise PermissionError("Fine-tuning desactivado. Activa explícitamente supervised_finetuning.")
    report = preflight(model_path, config_path=config_path, dataset_path=dataset_path)
    config = load_config(config_path)
    engine = config["engine"]
    dataset_file = Path(report["dataset_path"])
    examples = [item for item in load_dataset(dataset_file) if item["quality_status"] == "approved"]
    train_examples, validation_examples, test_examples = _split_examples(examples)

    try:
        import torch
        import transformers
        import peft
        from transformers import (
            AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments, TrainerCallback,
        )
        from peft import LoraConfig, TaskType, get_peft_model
    except ImportError as error:
        raise RuntimeError("Faltan dependencias opcionales. Instala requirements-training.in.") from error

    model_dir = Path(report["model_path"])
    output_root = Path(output_dir or engine.get("output_root", "artifacts/training"))
    if not output_root.is_absolute():
        output_root = ROOT / output_root
    if output_root.is_symlink() or output_root.parent.is_symlink():
        raise ValueError("La ruta de salida no puede contener enlaces simbólicos.")
    output_root.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + report["dataset_sha256"][:10]
    run_dir = output_root / run_id
    run_dir.mkdir(mode=0o700, exist_ok=False)

    threads = int(engine.get("cpu_threads", 2))
    torch.set_num_threads(max(1, min(threads, 8)))
    tokenizer = AutoTokenizer.from_pretrained(
        str(model_dir), local_files_only=True, trust_remote_code=False
    )
    if tokenizer.pad_token_id is None:
        if tokenizer.eos_token_id is None:
            raise ValueError("El tokenizer no tiene pad_token ni eos_token.")
        tokenizer.pad_token = tokenizer.eos_token
    max_length = int(engine.get("max_sequence_length", 1024))
    train_data = _ConversationDataset(train_examples, tokenizer, max_length)
    validation_data = _ConversationDataset(validation_examples, tokenizer, max_length)
    test_data = _ConversationDataset(test_examples, tokenizer, max_length)

    model = AutoModelForCausalLM.from_pretrained(
        str(model_dir), local_files_only=True, trust_remote_code=False,
        torch_dtype=torch.float32, low_cpu_mem_usage=True,
    )
    model.config.use_cache = False
    target_modules = engine.get("target_modules", ["q_proj", "v_proj"])
    if not isinstance(target_modules, list) or not target_modules:
        raise ValueError("target_modules debe ser una lista no vacía.")
    model = get_peft_model(model, LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        r=int(engine.get("lora_rank", 8)),
        lora_alpha=int(engine.get("lora_alpha", 16)),
        lora_dropout=float(engine.get("lora_dropout", 0.05)),
        target_modules=target_modules,
        bias="none",
    ))
    if hasattr(model, "enable_input_require_grads"):
        model.enable_input_require_grads()
    model.print_trainable_parameters()

    class CausalCollator:
        def __call__(self, features):
            batch = tokenizer.pad(
                [{"input_ids": item["input_ids"], "attention_mask": item["attention_mask"]}
                 for item in features],
                padding=True, return_tensors="pt",
            )
            max_batch = batch["input_ids"].shape[1]
            labels = [item["labels"] + [-100] * (max_batch - len(item["labels"]))
                      for item in features]
            batch["labels"] = torch.tensor(labels, dtype=torch.long)
            return batch

    arguments = {
        "output_dir": str(run_dir / "checkpoints"),
        "num_train_epochs": float(engine.get("epochs", 1)),
        "per_device_train_batch_size": 1,
        "per_device_eval_batch_size": 1,
        "gradient_accumulation_steps": 8,
        "learning_rate": float(engine.get("learning_rate", 0.0002)),
        "warmup_ratio": 0.03,
        "weight_decay": 0.01,
        "logging_steps": 1,
        "save_strategy": "epoch",
        "load_best_model_at_end": True,
        "metric_for_best_model": "eval_loss",
        "greater_is_better": False,
        "save_total_limit": 2,
        "report_to": [],
        "dataloader_num_workers": 0,
        "dataloader_pin_memory": False,
        "gradient_checkpointing": True,
        "max_grad_norm": 1.0,
        "seed": 20261130,
        "data_seed": 20261130,
        "optim": "adamw_torch",
    }
    signature = inspect.signature(TrainingArguments).parameters
    arguments["eval_strategy" if "eval_strategy" in signature else "evaluation_strategy"] = "epoch"
    if "use_cpu" in signature:
        arguments["use_cpu"] = True
    elif "no_cuda" in signature:
        arguments["no_cuda"] = True
    trainer_args = TrainingArguments(**arguments)
    trainer_kwargs = {
        "model": model,
        "args": trainer_args,
        "train_dataset": train_data,
        "eval_dataset": validation_data,
        "data_collator": CausalCollator(),
    }
    if "processing_class" in inspect.signature(Trainer).parameters:
        trainer_kwargs["processing_class"] = tokenizer
    else:
        trainer_kwargs["tokenizer"] = tokenizer
    class TrainingSwitch(TrainerCallback):
        def __init__(self):
            self.disabled = False

        def on_step_end(self, args, state, control, **kwargs):
            if not training_is_allowed("supervised_finetuning", config_path):
                self.disabled = True
                control.should_training_stop = True
            return control

    training_switch = TrainingSwitch()
    trainer_kwargs["callbacks"] = [training_switch]
    trainer = Trainer(**trainer_kwargs)
    train_result = trainer.train()
    if training_switch.disabled or not training_is_allowed("supervised_finetuning", config_path):
        raise RuntimeError("Entrenamiento interrumpido porque se apagó el interruptor global.")
    validation_metrics = trainer.evaluate(eval_dataset=validation_data, metric_key_prefix="validation")
    test_metrics = trainer.evaluate(eval_dataset=test_data, metric_key_prefix="holdout_test")
    adapter_dir = run_dir / "adapter"
    trainer.save_model(str(adapter_dir))
    tokenizer.save_pretrained(str(adapter_dir))

    manifest = {
        "schema": "cyber-ai-lora-training-run-v1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "completed",
        "backend": "huggingface_transformers_peft_lora",
        "base_model_path": str(model_dir),
        "base_model_config_sha256": _sha256(model_dir / "config.json"),
        "base_weights_modified": False,
        "adapter_path": str(adapter_dir),
        "dataset_path": str(dataset_file),
        "dataset_sha256": report["dataset_sha256"],
        "approved_examples": len(examples),
        "split": {
            "train_ids": [item["id"] for item in train_examples],
            "validation_ids": [item["id"] for item in validation_examples],
            "holdout_test_ids": [item["id"] for item in test_examples],
            "skipped_overlength_train": train_data.skipped,
            "skipped_overlength_validation": validation_data.skipped,
            "skipped_overlength_test": test_data.skipped,
        },
        "hyperparameters": {
            "epochs": arguments["num_train_epochs"],
            "learning_rate": arguments["learning_rate"],
            "sequence_length": max_length,
            "lora_rank": engine.get("lora_rank", 8),
            "lora_alpha": engine.get("lora_alpha", 16),
            "target_modules": target_modules,
            "device": "cpu",
        },
        "metrics": {
            "train": train_result.metrics,
            "validation": validation_metrics,
            "holdout_test": test_metrics,
        },
        "software": {
            "python": platform.python_version(),
            "torch": torch.__version__,
            "transformers": transformers.__version__,
            "peft": peft.__version__,
        },
    }
    manifest_path = run_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"status": "completed", "run_dir": str(run_dir), "adapter_dir": str(adapter_dir),
            "manifest": str(manifest_path), "metrics": manifest["metrics"]}


def _record_training_run(record):
    TRAINING_RUN_LOG.parent.mkdir(parents=True, exist_ok=True)
    lock_path = TRAINING_RUN_LOG.with_suffix(".jsonl.lock")
    if lock_path.is_symlink() or TRAINING_RUN_LOG.is_symlink():
        raise OSError("El registro de entrenamientos no puede ser un enlace simbólico.")
    flags = os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(lock_path, flags, 0o600)
    with os.fdopen(fd, "r+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        fd = os.open(TRAINING_RUN_LOG, os.O_CREAT | os.O_APPEND | os.O_WRONLY |
                     getattr(os, "O_NOFOLLOW", 0), 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        fcntl.flock(lock, fcntl.LOCK_UN)


def train(*, model_path, output_dir=None, config_path=CONFIG_PATH, dataset_path=None):
    started = datetime.now(timezone.utc).isoformat()
    try:
        result = _train_impl(
            model_path=model_path, output_dir=output_dir,
            config_path=config_path, dataset_path=dataset_path,
        )
        _record_training_run({
            "schema": "cyber-ai-training-run-event-v1",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "started_at": started,
            "status": "completed",
            "backend": "huggingface_transformers_peft_lora",
            "model_path": str(model_path),
            "run_dir": result.get("run_dir"),
            "metrics": result.get("metrics"),
        })
        return result
    except Exception as error:
        try:
            _record_training_run({
                "schema": "cyber-ai-training-run-event-v1",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "started_at": started,
                "status": "failed",
                "backend": "huggingface_transformers_peft_lora",
                "model_path": str(model_path),
                "error_type": type(error).__name__,
                "error": str(error)[:2000],
            })
        except OSError:
            pass
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    pre = sub.add_parser("preflight", help="Validar modelo local y dataset sin entrenar.")
    pre.add_argument("--model-path", required=True)
    pre.add_argument("--dataset")
    pre.add_argument("--config", default=str(CONFIG_PATH))
    run = sub.add_parser("train", help="Ejecutar fine-tuning supervisado LoRA.")
    run.add_argument("--model-path", required=True)
    run.add_argument("--dataset")
    run.add_argument("--output-dir")
    run.add_argument("--config", default=str(CONFIG_PATH))
    args = parser.parse_args()
    if args.command == "preflight":
        result = preflight(args.model_path, config_path=args.config, dataset_path=args.dataset)
    else:
        result = train(model_path=args.model_path, output_dir=args.output_dir,
                       config_path=args.config, dataset_path=args.dataset)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
