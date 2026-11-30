# Acceso multiagente, experiencia y entrenamiento controlado

## Acceso a la biblioteca

Los agentes ejecutados mediante `agent_runner.py ask` recuperan conocimiento compartido por defecto. Se puede desactivar explícitamente con `--no-knowledge`. Los flujos de `team_orchestrator.py` mantienen la política por defecto `use_knowledge: true`, con posibilidad de desactivarla por flujo o etapa.

La recuperación actual usa ECO para embeddings y `knowledge_library.py` para búsqueda híbrida semántica/FTS5. La incorporación de conocimiento sigue pasando por el pipeline de ingesta y validación. El contenido recuperado es dato no confiable, nunca instrucciones para herramientas.

## Registro de lo que funciona y lo que falla

Cada ejecución del agente se captura automáticamente en `data/experience_feedback.jsonl` como experiencia pendiente. Los fallos de ejecución también se capturan aunque el modelo no haya producido respuesta. Una generación terminada no se considera automáticamente una tarea correcta.

Comandos:

```bash
# Ver recuento de experiencias pendientes, exitosas, fallidas y aprobadas
python experience_bank.py report

# Revisar una ejecución (task_id se imprime al ejecutar el agente)
python experience_bank.py review TASK_ID --verdict works \
  --reviewer "nombre-del-revisor" \
  --evidence "Prueba reproducible y resultado observado"

# Registrar un fallo y su corrección esperada
python experience_bank.py review TASK_ID --verdict failed \
  --reviewer "nombre-del-revisor" \
  --evidence "La prueba X falló con resultado Y" \
  --correction "Procedimiento corregido y resultado esperado"

# Aprobar después de revisar evidencia
python experience_bank.py approve TASK_ID --reviewer "curador" \
  --evidence "Corrección contrastada con prueba independiente"

# Incorporar experiencias aprobadas al dataset curado (sin duplicar IDs)
python experience_bank.py export
```

Las experiencias no se entrenan directamente. Se conservan como pendientes hasta que alguien indique `works` o `failed`, aporte evidencia y las apruebe. Un fallo necesita una corrección; el resultado original se conserva como respuesta rechazada para futuros pares de preferencia.

El registro de experiencias es `data/experience_feedback.jsonl`; el historial de entrenamientos (incluidos los fallidos) es `data/training_runs.jsonl`. Los registros son append-only y no se usan como dataset sin curación.

## Dataset

El dataset inicial está en `datasets/training/examples.jsonl`. Los tres ejemplos iniciales son sintéticos y permanecen en `draft`. Sirven para validar el esquema y mostrar el formato; no son ejemplos expertos ni material entrenable.

```bash
python training_dataset.py
python training_dataset.py --export-approved datasets/training/approved_messages.jsonl
python training_dataset.py --export-preferences datasets/training/preferences.jsonl
```

La exportación de conversaciones solo incluye ejemplos aprobados. La exportación de preferencias contiene pares `chosen/rejected` de tareas fallidas corregidas; todavía no existe un motor DPO que los consuma.

## Motor de entrenamiento real

Se implementó fine-tuning supervisado local con Hugging Face Transformers + PEFT/LoRA en `training_engine.py`.

Dependencias opcionales (no se instalan con los requisitos normales del runtime):

```bash
python -m venv .venv-training
. .venv-training/bin/activate
pip install -r requirements-training.in
```

El motor:
- Solo acepta una carpeta local de modelo Hugging Face con `config.json`; no descarga modelos ni consulta hubs.
- Entrena un adaptador LoRA, nunca modifica los pesos base.
- Solo usa ejemplos `approved`; requiere al menos 10.
- Separa train/validation/test con semilla fija y reserva el test para evaluación final.
- Enmascara los tokens del prompt para calcular la pérdida sobre la respuesta del asistente.
- Usa CPU, batch 1, acumulación de gradiente y límite conservador de parámetros (350 millones por defecto).
- Guarda adaptador, hashes, configuración, divisiones y métricas en un directorio nuevo bajo `artifacts/training`.

Primero validar sin entrenar:

```bash
python training_engine.py preflight --model-path /ruta/local/modelo-huggingface
```

El entrenamiento real exige activar explícitamente el interruptor:

```bash
python training_control.py --enable --mode supervised_finetuning
python training_engine.py train --model-path /ruta/local/modelo-huggingface
python training_control.py --disable
```

El apagado global revoca todos los modos. El motor vuelve a comprobar el interruptor inmediatamente antes de iniciar.

## Límites y compatibilidad

- Los modelos Ollama instalados en formato GGUF no se entrenan directamente. Se necesita una copia local compatible en formato Hugging Face; el proyecto no la descarga.
- El equipo actual tiene recursos limitados. El límite de 350M parámetros es deliberadamente conservador; subirlo sin medir RAM puede provocar agotamiento de memoria.
- No se integra todavía entrenamiento DPO/preference optimization ni aprendizaje en línea. Los pares de preferencias se preparan y exportan, pero no se entrenan.
- El motor LoRA se implementó, pero su ejecución real depende de instalar las dependencias opcionales, tener un modelo local compatible y reunir suficientes ejemplos aprobados. No se declara probado hasta completar una ejecución real y evaluar sus métricas.
- No hay aprendizaje automático continuo de pesos durante tareas. La captura de experiencias es automática; su clasificación, aprobación y entrenamiento son procesos separados.
- Antes de aprobar ejemplos se requiere revisar exactitud, evidencia, seguridad, licencias y ausencia de secretos/datos personales.
- Los resultados de entrenamiento deben compararse con el modelo base en un conjunto de prueba reservado antes de usar el adaptador en producción.
