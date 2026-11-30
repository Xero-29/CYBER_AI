# CYBER_AI

Sistema modular de investigación técnica y ciberseguridad con agentes LLM, biblioteca de conocimiento, memoria verificada, Skills, adaptadores de herramientas y registro auditable de ejecuciones.

> Estado: rama principal `main`. No es una versión certificada para producción. Algunas capacidades están implementadas pero requieren validación local; consulta [PROJECT_STATUS.md](PROJECT_STATUS.md).

## Requisitos

- Instalación con lock SHA-256 soportada actualmente: CPython 3.12.x, Linux x86_64 y glibc >= 2.26. Otras plataformas requieren locks específicos verificados.
- Git.
- Para agentes locales: Ollama instalado y ejecutándose.
- Para el sandbox: Docker Engine/CLI.
- Conexión a Internet solo para instalar dependencias, descargar modelos o usar proveedores remotos. Los escáneres locales no deben recibir acceso de red salvo autorización explícita.

El núcleo Python usa dependencias ligeras declaradas en `requirements.txt`. Ollama, Docker y las herramientas de seguridad son componentes externos opcionales.

## Descargar

```bash
git clone --branch main https://github.com/Xero-29/CYBER_AI.git
cd CYBER_AI
```

## Instalar dependencias Python

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements.lock
```

También puedes usar el instalador incluido:

```bash
bash setup.sh
source .venv/bin/activate
```

El instalador valida CPython 3.12.x, Linux x86_64 y glibc >= 2.26 antes de instalar con `--require-hashes`. Fuera de esa plataforma falla de forma cerrada; no reutilices hashes de otra arquitectura. No instala Ollama, Docker, modelos ni herramientas de seguridad.

## Comprobaciones iniciales

```bash
python cyber_ai.py --self-test
python -m compileall -q .
python -m unittest discover -s tests -v
python preflight.py
# O, en una sola ejecución local:
bash verify.sh
```

El preflight revisa Python, archivos, dependencias, herramientas opcionales y la integridad del ledger existente; no inicia servicios ni realiza llamadas de red. Las advertencias de Docker/Ollama/escáneres son opcionales según las funciones que quieras probar.

La suite automatizada no requiere conectar un modelo real; los tests de red y proveedores deben usar dobles/simulaciones salvo que un test indique expresamente lo contrario.

## Ejecutar el análisis de informes

```bash
python cyber_ai.py --report reports/mi_informe.txt
python cyber_ai.py --batch reports
```

## Ejecutar tareas desde la entrada principal

La entrada principal ya permite enviar una tarea al flujo de agentes:

```bash
python cyber_ai.py --ask "Audita la configuración de seguridad de mi aplicación"
# Flujo multiagente con supervisión independiente:
python cyber_ai.py --team "Investiga la arquitectura de seguridad de mi aplicación"
```

La ruta pasa por DIRECTOR y después por `agent_runner.py`. La recuperación de Skills y lecciones aprobadas se incorpora durante la ejecución; la biblioteca de conocimiento se consulta por defecto mediante ECO. Para usar esta ruta, configura un proveedor de chat y un proveedor de embeddings compatibles e indexa primero la biblioteca. Si necesitas ejecutar una consulta sin recuperación de conocimiento:

```bash
python cyber_ai.py --ask "Explica este hallazgo" --agent NEXO
python cyber_ai.py --ask "Explica este hallazgo" --no-knowledge
```

El flujo `--team` utiliza `team_orchestrator.py`, genera un plan de capacidades y herramientas candidatas ligado al informe del flujo, y supervisa las etapas contra el objetivo global. Opcionalmente ejecuta hasta tres adaptadores locales con confirmación, allowlist HMAC obligatoria, evidencia estructurada y registro en el ledger: La recuperación de conocimiento se activa por defecto en las etapas y revisiones, salvo que una etapa o el flujo la desactive expresamente en `config/workflows.json`. Para activar la ejecución local, primero configura la allowlist descrita en [docs/TOOL_ALLOWLIST.md](docs/TOOL_ALLOWLIST.md) y luego ejecuta:

```bash
python cyber_ai.py --team "Revisa la calidad y seguridad del código" --execute-tools --confirm-tool-execution --tool-target src
```

Solo se consideran adaptadores locales registrados; los que requieren red o aislamiento especial siguen bloqueados. El objetivo debe estar dentro del repositorio. La ejecución no se activa por defecto. La validación automática verifica integridad de hashes, allowlist, código de salida y ausencia de modificación del objetivo/binario; no demuestra por sí sola que cada hallazgo sea verdadero. Los resultados se entregan a los agentes como datos no confiables y quedan enlazados al informe y al ledger.

Los adaptadores host usan `HOME`/temporales efímeros y un entorno mínimo que no hereda las variables secretas del proceso invocador. Aun así comparten el UID y el acceso al sistema de archivos del usuario; no equivalen a un sandbox ni imponen aislamiento de red. Para objetivos no confiables utiliza el runner Docker y recuerda que Docker comparte el kernel.

## Biblioteca compartida y entrenamiento controlado

Los agentes recuperan conocimiento compartido por defecto; el orquestador permite desactivarlo por etapa. Consulta [docs/AGENT_LIBRARY_AND_TRAINING.md](docs/AGENT_LIBRARY_AND_TRAINING.md).

El dataset inicial contiene ejemplos sintéticos en estado `draft`; no son todavía material aprobado para entrenar. Valídalo con:

```bash
python training_dataset.py
python training_control.py --status
```

Todos los modos de entrenamiento están apagados por defecto. Para habilitar explícitamente solo el fine-tuning supervisado:

```bash
python training_control.py --enable --mode supervised_finetuning
```

Para apagar globalmente todos los entrenamientos:

```bash
python training_control.py --disable
```

Las tareas se capturan automáticamente como experiencias pendientes. Revisa lo que funcionó o falló, aporta evidencia y aprueba solo lo contrastado:

```bash
python experience_bank.py report
python experience_bank.py review TASK_ID --verdict failed --reviewer "revisor" --evidence "Prueba reproducible" --correction "Respuesta corregida"
python experience_bank.py approve TASK_ID --reviewer "curador" --evidence "Corrección contrastada"
python experience_bank.py export
```

El motor LoRA supervisado está en `training_engine.py`. Requiere dependencias opcionales y un modelo Hugging Face local (no un GGUF de Ollama):

```bash
python -m venv .venv-training
. .venv-training/bin/activate
pip install -r requirements-training.in
python training_engine.py preflight --model-path /ruta/local/modelo-huggingface
```

Solo después de reunir al menos 10 ejemplos aprobados y revisar el preflight, activa el entrenamiento. El adaptador se guarda aparte y los pesos base no se modifican. El motor DPO y el aprendizaje en línea aún no están implementados.

## Ejecutar agentes LLM locales

1. Instala Ollama siguiendo su documentación oficial y arranca el servicio.
2. Revisa `config/model_roles.json`: cada agente declara su modelo, proveedor y permisos.
3. Descarga únicamente el modelo que vayas a usar. Los nombres por defecto se encuentran en ese archivo; no es necesario descargar todos los modelos.
4. Consulta el estado y ejecuta una tarea:

```bash
ollama serve
# En otra terminal, descarga el modelo configurado para el agente que usarás:
ollama pull qwen3.5:4b-q4_K_M
python agent_runner.py status
python agent_runner.py ask NEXO "Analiza este problema y propone una metodología verificable."

# Exigir ledger antes de ejecutar y al registrar el resultado:
export CYBER_AI_LEDGER_REQUIRED=1
python agent_runner.py ask NEXO "Analiza este problema y propone una metodología verificable."
```

Si Ollama ya se ejecuta como servicio, no inicies una segunda instancia con `ollama serve`.

Para usar otro proveedor, configura su bloque en `config/model_roles.json`, activa `enabled` y proporciona la credencial mediante la variable de entorno declarada. Puedes enrutar por capacidad con `capability_providers` y configurar alternativas explícitas en `fallback_providers`; este fallback resuelve incompatibilidades de capacidad, no fallos transitorios de red. No guardes claves en Git. Para cualquier API no incluida de forma nativa, instala un adaptador como entry point `cyber_ai.providers`; el contrato está documentado en [docs/PROVIDER_PLUGIN_CONTRACT.md](docs/PROVIDER_PLUGIN_CONTRACT.md). Esto requiere un plugin compatible, no cambios en el núcleo.

```bash
export CYBER_AI_LLM_API_KEY="..."
```

Los proveedores remotos están deshabilitados por defecto. Anthropic no ofrece embeddings en este adaptador; usa un proveedor de embeddings compatible para indexar y recuperar vectores.

## Allowlist de ejecutables locales

Para validar ejecutables contra una lista aprobada, configura fuera del repositorio:

- `CYBER_AI_TOOL_ALLOWLIST_PATH`: ruta del manifiesto JSON firmado.
- `CYBER_AI_TOOL_ALLOWLIST_HMAC_KEY`: clave HMAC de al menos 32 bytes, custodiada fuera del repositorio.
- `CYBER_AI_TOOL_ALLOWLIST_REQUIRED=1`: bloquea la ejecución si la política no está configurada o el binario no coincide.

La allowlist está desactivada por compatibilidad si no se configura. En despliegues controlados activa el modo obligatorio y genera el manifiesto mediante un enrolamiento que verifique previamente el origen del binario. HMAC no es firma asimétrica ni reemplaza KMS/HSM. Consulta [docs/TOOL_ALLOWLIST.md](docs/TOOL_ALLOWLIST.md).

## Herramientas locales y sandbox

El inventario declara **21 herramientas**: **20 IDs** en `TOOL_SPECS` y Nuclei con runner remoto separado. De los 20 IDs, **17 adaptadores** se ejecutan directamente en el host (16 locales/offline y Nmap con autorización de red); **pip-audit** está registrado pero bloqueado por política de red; **YARA y TShark** usan un runner Docker aislado. Nmap no tiene aislamiento de egress impuesto por el sistema operativo y los adaptadores host no tienen sandbox general. OSV-Scanner y Grype requieren bases locales y ejecutan preflight read-only obligatorio antes del escaneo; OSV no ofrece fecha/esquema autoritativos en el layout documentado, mientras Grype valida metadatos y antigüedad. La presencia en el catálogo no significa que la herramienta esté instalada, que su base exista o que haya sido validada operacionalmente. Genera el informe con `python capability_inventory.py`.

Antes de usar OSV-Scanner o Grype, revisa las bases locales sin descargar ni actualizarlas:

```bash
python tool_database_preflight.py --json
```

Grype se bloquea si la base falta, es inválida o supera 14 días (configurable mediante `CYBER_AI_GRYPE_DB_MAX_AGE_DAYS`). OSV-Scanner valida presencia y estructura de sus archivos ZIP, pero su formato documentado no ofrece una fecha de construcción autoritativa; CYBER_AI no afirma que esté actualizado.

El registro de herramientas se encuentra en `tool_adapters.py`. Para ejecutar directamente un adaptador local:

```bash
python tool_executor.py --tool ruff --target tests/fixtures/sandbox_sample.py
python tool_executor.py --tool ruff --target tests/fixtures/sandbox_sample.py --execute
# Para exigir registro de inicio y resultado antes de permitir la ejecución:
python tool_executor.py --tool ruff --target tests/fixtures/sandbox_sample.py --execute --require-ledger
```

La ejecución real requiere `--execute`. Para el contenedor:

```bash
docker build -t cyber-ai-tool-sandbox:local -f sandbox/Dockerfile .
python sandbox_runner.py --tool ruff --target tests/fixtures/sandbox_sample.py --execute
```

La imagen Docker actual solo incluye Ruff y Bandit. Semgrep, Syft y Trivy están registrados, pero no disponibles dentro de esa imagen. Docker comparte el kernel del host y no equivale a una microVM; no ejecutes código hostil confiando únicamente en este aislamiento.

## Biblioteca de conocimiento offline y Skills

El repositorio incluye paquetes metodológicos propios en español para todas las especialidades del catálogo. Consulta `knowledge/packs/manifest.json` y `knowledge/packs/<area>/README.md`. Son una base inicial, no una enciclopedia ni sustituyen corpus especializados. Las referencias externas solo se descargan tras validar licencia, procedencia e integridad. Además, toda descarga real exige `CYBER_AI_KNOWLEDGE_EGRESS_PROXY` apuntando a un gateway de salida que aplique allowlist de hosts, pinning DNS y bloqueo de redes privadas; el descargador falla cerrado si no está configurado.

Después de configurar un proveedor con embeddings, valida e indexa la biblioteca offline:

```bash
python knowledge_bootstrap.py --dry-run
python knowledge_bootstrap.py
```

La primera orden valida rutas y hashes sin IA ni escrituras. La segunda genera embeddings con ECO, ingiere paquetes nuevos/modificados y registra hash y clasificación. El bootstrap es reanudable e idempotente; si cambia el proveedor/modelo de embeddings, vuelve a indexar los paquetes en el nuevo espacio vectorial.

Para reconstruir el índice textual FTS5 de una biblioteca existente sin generar embeddings:

```bash
python knowledge_bootstrap.py --rebuild-text-index
```

La recuperación combina búsqueda semántica y texto completo mediante Reciprocal Rank Fusion (RRF), respetando el aislamiento por tenant. Si SQLite no incluye FTS5, el sistema conserva el modo semántico. Para bibliotecas existentes, `--rebuild-text-index` reconstruye FTS5 verificando SHA-256 de cada fragmento.

Crea y verifica copias locales de las bases SQLite y archivos de datos. Detén los procesos que escriben en `data/` antes de copiar/restaurar:

```bash
python data_backup.py backup --destination /ruta/segura/cyber-ai-backup --confirm-quiesced
python data_backup.py verify --snapshot /ruta/segura/cyber-ai-backup
# La restauración conserva el directorio anterior como .pre-restore-*:
python data_backup.py restore --snapshot /ruta/segura/cyber-ai-backup --confirm-quiesced --confirm-replace
```

Para autenticar el manifiesto, inyecta `CYBER_AI_BACKUP_HMAC_KEY` desde un gestor de secretos (mínimo 32 bytes; no la guardes en Git). Si está configurada, los backups se firman automáticamente con HMAC-SHA256. Verifica y restaura exigiendo firma:

```bash
python data_backup.py verify --snapshot /ruta/segura/cyber-ai-backup --require-signature
python data_backup.py restore --snapshot /ruta/segura/cyber-ai-backup --confirm-quiesced --confirm-replace --require-signature
```

La verificación de un backup firmado requiere la misma clave. HMAC autentica el manifiesto frente a quien no controla la clave, pero **no cifra** los datos ni proporciona identidad individual, KMS/HSM o almacenamiento WORM. Sin clave configurada, el backup sigue siendo compatible con el modo anterior sin firma. Protege también el acceso al directorio de backups y conserva la clave fuera del host de origen. El formato limita cada snapshot a 50.000 archivos y un manifiesto de 16 MiB para acotar el coste de verificación; planifica un mecanismo de archivo separado para volúmenes mayores.

Genera un SBOM CycloneDX determinista a partir de las dependencias fijadas:

```bash
python sbom_generator.py --output reports/cyber-ai-sbom.cdx.json
```

El SBOM distingue dependencias directas y transitivas, registra el hash del lock y, en CI, incorpora SHA-256 de los wheels descargados y verificados contra el lock. Se generan SBOM separados para runtime, sandbox (Ruff/Bandit) y extractores documentales opcionales. Esto fija los artefactos usados para la plataforma del runner, pero no demuestra la procedencia upstream del publicador ni equivale a una firma upstream. Los generadores de locks/manifiestos rechazan metadatos `METADATA` de wheel superiores a 2 MiB para limitar la descompresión de entradas no confiables.

Para medir la recuperación por especialidad después de indexar, ejecuta el benchmark por defecto de 48 consultas (una por área). El conjunto de 12 consultas anteriores queda disponible como smoke test rápido:

```bash
python knowledge_eval.py --top-k 5 --output reports/knowledge-eval.json
# Smoke test reducido:
python knowledge_eval.py --dataset knowledge/evaluation/smoke_queries.jsonl --top-k 5
```

El informe calcula Recall@K, Precision@K y MRR@K. Los resultados dependen del modelo de embeddings y del contenido indexado; el benchmark no presupone que la calidad sea aceptable. Anthropic está integrado para chat, no para embeddings; si lo usas, configura además un proveedor compatible de embeddings.

## Regresión del Skillbook

Mantén un dataset JSONL versionado con consultas reales y los IDs de Skills activas que deben recuperarse. El benchmark verifica primero la integridad de cada historial y después mide Recall@K, Precision@K, MRR@K y hit rate sin incrementar los contadores de uso:

```bash
python skill_regression.py \
  --dataset knowledge/evaluation/skill_retrieval.jsonl \
  --top-k 5 \
  --min-recall 0.80 \
  --min-mrr 0.70 \
  --output reports/skill-regression.json
```

Cada línea del dataset debe ser un objeto JSON con exactamente `id`, `query` y `relevant_skill_ids`. Los IDs relevantes deben corresponder a Skills activas cuyo historial supere `verify-history`. El benchmark falla de forma cerrada ante IDs ausentes, Skills inactivas, historiales manipulados o datasets inválidos. Los umbrales son criterios configurables, no una certificación de calidad experta; el dataset debe ser curado y revisado por especialistas.

## Conocimiento y Skills

- Ingesta TXT, Markdown, HTML, CSV, JSON/JSONL y código: disponible con las dependencias base. PDF, DOCX, XLSX y PPTX requieren `python -m pip install --require-hashes -r requirements-documents.lock`. `requirements-documents.in` contiene las versiones directas; el lock documental está verificado para CPython 3.12.x/Linux x86_64/glibc >= 2.26. Otras plataformas requieren locks propios. Los PDF escaneados necesitan OCR externo; el importador no ejecuta OCR.
- Recuperación e indexación: revisa `knowledge_library.py`, `knowledge_embeddings.py` y `knowledge_reindex.py`.
- Fuentes externas: el catálogo requiere revisión de licencia y verificación antes de habilitar descargas.
- Skills: `propose_skill_from_ledger` crea candidatas no ejecutables; solo la promoción firmada por VERITAS las hace recuperables. El CLI `skillbook_cli.py` permite proponer desde un manifiesto ligado a dos ejecuciones, exportar el payload canónico para firma independiente, promover con firma y generar/aplicar rollback. El historial de versiones es append-only. Una coincidencia recuperada no concede permisos de ejecución.

Ejemplo de flujo (el manifiesto JSON contiene los campos requeridos por la API):

```bash
python skillbook_cli.py propose --manifest reports/skill-candidate.json
python skillbook_cli.py approval-payload --manifest reports/skill-candidate.json
# Un aprobador independiente firma el payload fuera del proceso de generación.
python skillbook_cli.py promote --manifest reports/skill-candidate.json --signature-file reports/veritas-signature.txt
```

No firmes automáticamente la salida del mismo agente que propuso la Skill. Mantén `CYBER_AI_VERITAS_APPROVAL_KEY` fuera del repositorio y delega su uso en un servicio o aprobador independiente.

Los extractores de Office validan el tamaño de los paquetes comprimidos, pero siguen procesando archivos en el proceso local; importa solo documentos confiables hasta que se ejecute la extracción en una sandbox dedicada.

Los ejecutores `tool_executor.py` y `task_runner.py` admiten `--require-ledger`: si el ledger no puede registrar el inicio o el resultado, la operación se bloquea o termina con código 3. `agent_runner.py` permite exigirlo con `CYBER_AI_LEDGER_REQUIRED=1`; `nuclei_scanner.scan_target` acepta `require_ledger=True`; `team_orchestrator.py` exige registrar inicio y resultado. Sin exigencia configurada, los ejecutores que lo permiten emiten advertencias y continúan. Los eventos `started` se enlazan a un evento terminal; no se usan como evidencia de éxito para promocionar Skills. Una excepción inesperada todavía puede dejar un inicio sin evento terminal.

Los datos locales, bases SQLite, historiales y reportes se guardan fuera del control de versiones mediante `.gitignore`. Haz copias de seguridad antes de borrar o recrear `data/`.

## Seguridad operativa

- Analiza únicamente activos propios o con autorización explícita y vigente.
- Los comandos de escaneo externo requieren autorización local específica; no uses un objetivo de terceros sin permiso.
- El modo dry-run es el predeterminado en los ejecutores.
- No introduzcas credenciales en prompts, reportes, logs o archivos versionados.
- Revisa manualmente los hallazgos; la salida de una herramienta o un modelo no confirma por sí sola una vulnerabilidad.
- El ledger local es tamper-evident, no tamper-proof. Para uso institucional requiere checkpoints firmados y almacenamiento inmutable independiente.
- Los datos locales no se sincronizan automáticamente al descargar el repositorio.

## Evidencia y diagnóstico

Consulta la integridad del ledger, el historial y ancla su cabeza con una clave externa:

```bash
export CYBER_AI_LEDGER_CHECKPOINT_KEY="secreto-de-al-menos-32-bytes-guardado-fuera-del-repo"
python ledger_checkpoint.py create --output /ruta/externa/checkpoint.json
python ledger_checkpoint.py verify --checkpoint /ruta/externa/checkpoint.json
```

Guarda los checkpoints fuera del host/volumen del ledger y protege la clave mediante un gestor de secretos o KMS. El HMAC local no sustituye WORM ni una identidad de operador independiente.

Consulta la integridad del ledger y el historial registrado:

```bash
python ledger_cli.py verify
python ledger_cli.py namespaces
python ledger_cli.py history --namespace local-tools
```

- `PROJECT_STATUS.md`: capacidades, limitaciones y brechas conocidas.
- `docs/THREAT_MODEL.md`: baseline STRIDE, límites de confianza, amenazas y pruebas de aceptación pendientes.
- `docs/EXECUTION_LEDGER.md`: modelo de evidencia y límites del ledger.
- `docs/CYBERSECURITY_KNOWLEDGE_ATLAS.md`: mapa de áreas y referencias catalogadas.
- `data/`: bases de conocimiento, memoria, Skills y eventos locales (no incluidos en el repositorio por defecto).
- `reports/`: resultados y evidencias generadas.

Al informar un fallo, conserva el comando, versión de Python, salida completa y el identificador de ejecución de CI si aplica.


## Simulación de coordinación multiagente

Antes de conectar o validar proveedores reales, puedes probar los contratos formales y el traspaso secuencial de contexto sin invocar modelos ni herramientas:

```bash
python agent_simulation.py --workflow investigacion --task "Simular una revisión técnica"
```

El informe se guarda en `reports/agent_simulations/`. Esta simulación comprueba estructura, prefijos, secciones y detención ante salidas inválidas; **no demuestra razonamiento ni calidad técnica de agentes reales**. Consulta `docs/AGENT_SIMULATION.md` para sus límites y uso desde pruebas.


## Auditoría de memoria y Skills

Comprueba de forma local y sin modelos reales la integridad del ledger, las referencias de las lecciones verificadas, las cadenas de versiones de Skills, las ejecuciones interrumpidas y las revisiones pendientes:

```bash
python learning_cycle_audit.py
python learning_cycle_audit.py --max-review-age-days 90 --output reports/learning_cycle_audit.json
```

La recuperación de memoria vuelve a comprobar los hashes y eventos originales en el ledger; la recuperación de Skills excluye metodologías cuyo historial o snapshot actual no sea íntegro. Consulta [docs/LEARNING_CYCLE_AUDIT.md](docs/LEARNING_CYCLE_AUDIT.md), [docs/LEARNING_MEMORY.md](docs/LEARNING_MEMORY.md) y [docs/SKILL_PROMOTION.md](docs/SKILL_PROMOTION.md).
