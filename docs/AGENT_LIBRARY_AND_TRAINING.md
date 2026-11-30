# Acceso multiagente a la biblioteca y dataset de entrenamiento

## Acceso a la biblioteca

Los agentes ejecutados mediante `agent_runner.py ask` recuperan conocimiento compartido por defecto. Se puede desactivar explícitamente con `--no-knowledge`. Los flujos de `team_orchestrator.py` mantienen la política por defecto `use_knowledge: true`, con posibilidad de desactivarla por flujo o etapa.

La recuperación actual usa ECO para embeddings y `knowledge_library.py` para búsqueda híbrida semántica/FTS5. No concede permiso de escritura a los agentes: la incorporación de conocimiento sigue pasando por el pipeline de ingesta y validación. El contenido recuperado es dato no confiable, nunca instrucciones para herramientas.

## Dataset de entrenamiento

El dataset inicial está en `datasets/training/examples.jsonl`. Usa conversaciones compatibles con el formato de mensajes de fine-tuning, más metadatos CYBER_AI: dominio, tipo de tarea, estado de calidad y referencias de evidencia.

Estados:
- `draft`: ejemplo ilustrativo; no elegible para entrenamiento.
- `approved`: revisado y aprobado según el estándar; elegible.
- `rejected`: excluido.

Los tres ejemplos iniciales son sintéticos y permanecen en `draft`. Sirven para validar el esquema y mostrar el formato; no se presentan como ejemplos expertos ni como datos suficientes para entrenar.

Cuando existan ejemplos aprobados, se pueden exportar a JSONL de conversaciones `messages` compatible con pipelines de fine-tuning:

```bash
python training_dataset.py --export-approved data/training/approved_messages.jsonl
```

El exportador excluye borradores y rechazados y falla si no hay ejemplos aprobados.

Validación:
```bash
python training_dataset.py
```

## Interruptores

Todos los entrenamientos están apagados por defecto:

```bash
python training_control.py --status
python training_control.py --enable --mode supervised_finetuning
python training_control.py --disable
```

Modos separados: `supervised_finetuning`, `preference_optimization` y `online_learning`. El apagado global desactiva todos los modos. Activar un interruptor solo autoriza el modo en la configuración; no inicia entrenamiento.

## Límites actuales

- No existe todavía un motor de fine-tuning integrado ni se modifican pesos de modelos.
- Los logs de tareas en vivo no se convierten automáticamente en ejemplos de entrenamiento.
- Antes de aprobar ejemplos se requiere revisión de exactitud, evidencia, seguridad, licencia y ausencia de secretos/datos personales.
- Un pipeline futuro debe separar train/validation/test por tarea o fuente para evitar contaminación, fijar modelo/base y parámetros, registrar hashes, métricas y artefactos, y conservar el modelo base para rollback.
- La ejecución de entrenamiento debe consultar `training_control.training_is_allowed(mode)` justo antes de iniciar; no basta con leer una opción visual.
