# Auditoría inicial de ramas — 2026-11-30

## Alcance y método

- Repositorio: `Xero-29/CYBER_AI`.
- Rama base: `main`, HEAD `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- Se consultaron las 38 ramas remotas visibles y se comparó cada punta contra `main` con GitHub Compare.
- La tabla registra SHA de punta, divergencia, número de archivos reportados y volumen de cambios reportado por Compare.
- Este inventario es una auditoría de topología/diff, **no** una aprobación semántica o funcional. Los cambios de cada área aún requieren lectura de código, pruebas, revisión de dependencias y evidencia de ejecución.
- Compare reporta un máximo de 300 archivos en algunas líneas; esas filas se marcan como truncadas para no asumir que la lista devuelta es exhaustiva.

## Estado de protección

| Elemento | SHA / estado |
|---|---|
| `main` | `658a565acd0a5568bb56a1a7482f44260cd9efd1` |
| Perfil conservador E440 (commit preservado en main) | `554ec1cdd45de3bb0e0f24156b0a9a8ac19193da` |
| Documentación hardware E440 (HEAD de main) | `658a565acd0a5568bb56a1a7482f44260cd9efd1` |
| Snapshot remoto protegido | `f12c75e596a8075d3d89afd12b3f35655bc345a6` |
| PR #30 | Abierto, draft, no fusionado |
| Rama de consolidación | `codex/institutional-consolidation-2026-11-30`, creada desde main |
| PR #31 | Abierto, draft, no fusionado |

Los commits `554ec1c` y `658a565` están en la historia actual de `main`: Compare `554ec1c...main` devuelve un commit posterior y un único archivo añadido; `658a565...main` devuelve `identical`.

## Matriz de las 38 ramas

`Ahead/behind` se mide respecto a `main`. `Cambios` es la suma de adiciones y eliminaciones reportadas por Compare, no un indicador de calidad.

| Rama | Punta (SHA abreviado) | Ahead / behind | Archivos / cambios | Disposición preliminar |
|---|---:|---:|---:|---|
| `backup/main-before-cyber-ai-2026-11-17` | `7b5ed03` | 0 / 1060 | 0 / 0 | Referencia histórica; conservar, no integrar |
| `chore/remove-trading-dashboard` | `5c2f53d` | 1 / 1061 | 1 / 1178 | Elimina dashboard ajeno al alcance; no recuperar sin motivo |
| `codex/autonomous-skill-lab-2026-11-26` | `f2ddd46` | 274 / 2 | 271 / 29013 | Candidato Skill Lab; auditar runtime, sandbox y pruebas |
| `codex/cold-phase-baseline-2026-11-20` | `f46d15f` | 3 / 2 | 2 / 202 | Documentación de baseline; reconciliar vigencia |
| `codex/commercial-launch-mvp-2026-11-24` | `0c0ce33` | 218 / 2 | 264 / 28825 | Principalmente línea acumulada más plan comercial; separar docs de código |
| `codex/deep-research-library-2026-11-18` | `d0a3934` | 124 / 3 | 149 / 21377 | Candidato de biblioteca/investigación y validación de afirmaciones |
| `codex/foundations-ai-redteam-audit-remediation-2026-11-25` | `51eb3b7` | 224 / 2 | 264 / 28769 | Línea Foundations/AI Red Team; candidato, no aprobado |
| `codex/foundations-ai-redteam-benchmark-remediation-2026-11-25` | `1d51610` | 231 / 2 | 264 / 28828 | Revisión de benchmark/remediaciones; comparar con ramas posteriores |
| `codex/foundations-ai-redteam-executable-labs-2026-11-24` | `f7ed69e` | 217 / 2 | 263 / 28655 | Candidato de laboratorios; validar aislamiento y resultados |
| `codex/foundations-ai-redteam-remediation-2026-11-24` | `e7e0f4c` | 190 / 2 | 256 / 28237 | Iteración anterior de remediación; comparar contra sucesoras |
| `codex/foundations-risk-uncertainty-remediation-2026-11-25` | `28e7390` | 237 / 2 | 264 / 28715 | Candidato de ingeniería de riesgo/incertidumbre; validar laboratorio y controles |
| `codex/harden-progressive-learning-2026-11-30` | `393f0e7` | 452 / 2 | 300 / 29648 | Línea progresiva; diff truncado a 300 archivos, auditoría de árbol pendiente |
| `codex/hot-ingest-egress-hardening-2026-11-30` | `c7630bb` | 395 / 2 | 298 / 29583 | Candidato de ingestión/egress; revisar rutas, permisos y límites |
| `codex/integration-hash-locks-2026-11-17` | `38d376e` | 22 / 516 | 22 / 1014 | Iteración antigua y muy divergente; no integrar directamente |
| `codex/integration-hash-locks-2026-11-17-v2` | `04c001a` | 51 / 3 | 28 / 1004 | Candidato de locks/SBOM; verificar frente a requisitos actuales |
| `codex/local-snapshot-2026-11-30` | `f12c75e` | 471 / 2 | 300 / 29651 | Snapshot protegido; diff truncado, no usar como base de consolidación |
| `codex/ollama-qwen-thinking-probe-fix-2026-11-25` | `a70ac93` | 245 / 2 | 264 / 28760 | Candidato de compatibilidad/probes; revisar contra la línea más reciente |
| `codex/progressive-debate-learning-2026-11-30` | `b88f874` | 470 / 2 | 300 / 29651 | Última línea progresiva previa al snapshot; diff truncado |
| `codex/reconcile-knowledge-pr13-pr14-2026-11-20` | `888ac58` | 142 / 2 | 251 / 28072 | Reconciliación de conocimiento; comparar con Foundations/deep research |
| `codex/reconcile-main-security-audit-2026-11-18` | `c2a397c` | 2 / 3 | 10 / 624 | Reconciliación pequeña; revisar cambios puntuales |
| `codex/reconcile-metacognition-security-audit-2026-11-21` | `ec7dc20` | 265 / 576 | 81 / 9383 | Muy divergente; recuperar ideas aisladas, no merge |
| `codex/reconcile-pr11-pr12-2026-11-20` | `da589ef` | 31 / 2 | 31 / 1380 | Reconciliación de PRs; candidato para tests/regresiones |
| `codex/reconcile-security-integrity-2026-11-18` | `bee920a` | 151 / 3 | 55 / 3246 | Candidato de hardening; reconciliar con seguridad actual |
| `codex/security-integrity-audit` | `08eb506` | 538 / 576 | 120 / 15583 | Muy divergente; módulos de seguridad útiles requieren revisión individual |
| `codex/skill-lab-runtime-hardening-2026-11-29` | `91a71f4` | 377 / 2 | 293 / 29530 | Sucesora de Skill Lab; candidato principal de runtime, diff amplio |
| `dependabot/github_actions/actions/checkout-7.0.1` | `9522a6b` | 1 / 458 | 2 / 4 | Actualización major de CI; evaluar compatibilidad separada |
| `dependabot/github_actions/actions/setup-python-7.1.0` | `c8de9ce` | 1 / 458 | 2 / 4 | Actualización major de CI; evaluar compatibilidad separada |
| `dependabot/github_actions/actions/upload-artifact-7.0.2` | `b8332c3` | 1 / 575 | 2 / 4 | Actualización major de CI; evaluar compatibilidad separada |
| `dependabot/pip/ddgs-9.16.1` | `2dc2823` | 1 / 573 | 1 / 2 | Cambio puntual de dependencia; validar lock y tests |
| `dependabot/pip/openpyxl-gte-3.1.5-and-lt-4` | `caf2852` | 1 / 573 | 1 / 2 | Cambio puntual de dependencia; validar lock y tests |
| `dependabot/pip/pypdf-gte-7.1.0-and-lt-8` | `6a39e92` | 1 / 573 | 1 / 2 | Cambio mayor de dependencia; revisar compatibilidad documental |
| `dependabot/pip/python-docx-gte-1.2.0-and-lt-2` | `1499434` | 1 / 573 | 1 / 2 | Cambio puntual de dependencia; validar lock y tests |
| `dependabot/pip/python-pptx-gte-1.0.2-and-lt-2` | `cd434a0` | 1 / 573 | 1 / 2 | Cambio puntual de dependencia; validar lock y tests |
| `feature/institutional-extensibility-knowledge` | `a5d244b` | 13 / 1061 | 13 / 1612 | Arquitectura/manifestos/plugins; rama muy divergente, rescatar diseño selectivo |
| `feature/metacognitive-knowledge-access` | `2eabd92` | 18 / 0 | 11 / 561 | Candidato directo; revisar metacognición, bootstrap y embeddings |
| `feature/metacognitive-research-loop` | `48f2a8f` | 22 / 3 | 7 / 760 | Candidato de ciclo de investigación; combinar conceptos, no duplicar motores |
| `knowledge/develop-foundations` | `efa9108` | 312 / 3 | 135 / 27218 | Principal fuente Foundations/48 especialidades; no aprobar por volumen |
| `main` | `658a565` | 0 / 0 | 0 / 0 | Base protegida de la consolidación |

## Líneas de trabajo y decisiones preliminares

1. **Seguridad e integridad:** `codex/security-integrity-audit` y `codex/reconcile-security-integrity-2026-11-18` contienen módulos y cambios de integración que no están completos en main. Se compararán funciones y tests; no se copiarán archivos a ciegas.
2. **Conocimiento:** `knowledge/develop-foundations`, `codex/deep-research-library-2026-11-18`, `codex/reconcile-knowledge-pr13-pr14-2026-11-20` y las remediaciones Foundations/AI Red Team se tratarán como una línea acumulativa. Foundations primero, AI Red Team segundo, y después las otras 46 especialidades. Madurez teórica y operativa separadas.
3. **Metacognición:** `feature/metacognitive-knowledge-access` y `feature/metacognitive-research-loop` aportan conceptos complementarios; integrar una única ruta de acceso/investigación con verificación independiente.
4. **Skills/aprendizaje:** `codex/autonomous-skill-lab-2026-11-26`, `codex/skill-lab-runtime-hardening-2026-11-29`, `codex/hot-ingest-egress-hardening-2026-11-30`, `codex/harden-progressive-learning-2026-11-30` y `codex/progressive-debate-learning-2026-11-30` forman la línea reciente de desarrollo. Revisar secuencia, comportamiento y tests por etapa.
5. **Integración y dependencias:** hash locks/SBOM y Dependabot se evalúan después de definir un único conjunto de dependencias reproducible.
6. **Extensibilidad institucional:** conservar el diseño de taxonomía, manifiestos y descubrimiento si supera revisión de seguridad y compatibilidad; no fusionar su rama histórica completa.

## Corrección implementada en esta rama

Se encontró que `agent_runner.unload_other_models()` descargaba modelos sin exigir un checkpoint integral verificado. Se añadió:
- checkpoint local JSON con permisos POSIX privados, escritura temporal, `fsync`, reemplazo atómico y verificación SHA-256;
- registro de modelos activos vinculado al hash del checkpoint;
- bloqueo de descarga cuando falta el checkpoint, el registro está corrupto o los hashes no coinciden;
- comprobación posterior de que Ollama realmente retiró el modelo antes de borrar la referencia;
- persistencia del objetivo, contexto, mensajes, plan, decisiones, archivos/fuentes, resultados y pendientes antes de cambiar de modelo y tras cada respuesta;
- reconstrucción del registro SQLite desde el checkpoint SSD cuando falta o está desactualizado.

### Evidencia CI

Para el HEAD de esta rama en el momento de la prueba (`2895629fc5c2b63a89940860a637cf74a8239cc0`):
- Workflow **Python tests**, run `46520664016`: concluido con `success`; incluye `bash verify.sh`.
- Workflow **Docker sandbox**, run `46520663927`: concluido con `success`; construcción de imágenes, verificación completa y Ruff dentro del sandbox.

Esta evidencia corresponde a pruebas en CI Linux/CPython 3.12. No equivale a prueba en caliente con Ollama ni a medición en el ThinkPad.

## Pendientes de auditoría y aceptación

- Revisar semánticamente los módulos de seguridad, especialmente rutas, symlinks, permisos, egress, procesos, secretos y ejecución de herramientas.
- Revisar la totalidad de los diffs truncados y el árbol de archivos de las ramas extensas.
- Auditar la profundidad y trazabilidad de Foundations y AI Red Team; el material existente no demuestra aprobación experta.
- Auditar las 46 especialidades restantes y sus evaluaciones independientes.
- Reconciliar metacognición, runtime de conocimiento, aprendizaje progresivo y Skill Lab sin duplicar motores.
- Ejecutar pruebas negativas/adversariales de recuperación: checkpoint corrupto, disco lleno, interrupción durante escritura, sesión inexistente, cambio de modelo fallido, registro corrupto y recuperación tras reinicio.
- Verificar que todas las rutas de generación, embeddings y herramientas respeten el hard gate.
- Confirmar CI en el último SHA después de cualquier cambio posterior a `2895629`.
- Preparar instalación reproducible y paquete; solo después descargar el proyecto y probar en caliente en el equipo del usuario.

**Regla de aceptación:** ninguna rama ni especialidad se declara integrada/aprobada por su nombre, volumen de commits, cantidad de documentos o un único workflow verde. La aprobación requiere pruebas relevantes y evidencia reproducible.


## Seguimiento de auditoría — 2026-12-09

### Estado de la rama institucional

- Rama: `codex/institutional-consolidation-2026-11-30`.
- Base: `main` en `658a565acd0a5568bb56a1a7482f44260cd9efd1`; la rama conserva su trabajo aislado.
- PR #31: abierto, draft, sin fusionar.
- La auditoría de 10 líneas históricas relevantes confirma historias divergentes respecto a esta rama. Los conteos de Compare describen divergencia desde ancestros comunes; **no prueban equivalencia funcional ni integración**. La recuperación debe continuar por función, archivo, dependencia y pruebas, nunca por merge indiscriminado.

### Hallazgo: aislamiento de procesos

La revisión encontró una ruta Windows en `tool_adapters.py` que, ante timeout, terminaba únicamente el proceso principal mediante `process.kill()`, a pesar de que `process_isolation.py` bloquea plataformas sin Job Objects validados. Se eliminó esa degradación: los adaptadores locales ahora fallan cerrados fuera de POSIX y utilizan el ejecutor común con grupo de procesos. Se añadió una prueba que verifica que Windows no inicia el ejecutable.

Commits:
- `2a572d2e24c1cac02a733c0fe4baf6f1396983bf`: bloquear ejecución sin aislamiento validado.
- `17e819cec18d3499e383639e4f9dcad08b5681ca`: prueba de regresión.
- `8dfb741ec881dc2ee2105c8376261462bb3ca858`: limpieza del import que dejó de ser necesario.

### Hallazgo: madurez de las 48 especialidades

Auditoría directa de `knowledge/packs/manifest.json`:
- Especialidades declaradas: 48.
- Estado `authored_foundation_unverified`: 48.
- Estado `foundation_draft`: 48.
- Especialidades `expert_ready`: 0.
- Registros enlazados de fuentes, laboratorios y revisión independiente: 0.
- Fuentes externas verificadas declaradas: 0.

La presencia de un README por especialidad no equivale a profundidad profesional. Fundamentos y Red Team de IA siguen siendo las primeras prioridades, pero necesitan desarrollo técnico, fuentes trazables, laboratorios reproducibles y revisión independiente antes de cualquier aprobación.

Se incorporó `knowledge_pack_quality.py` al flujo de `verify.sh` para que la auditoría de calidad aparezca en la verificación global. Este informe no fuerza una aprobación artificial: los borradores se reportan como pendientes y no como expertos.

Commit de integración de la auditoría en el verificador: `d3fcc7b43416893217176b1bf2869ffe84b4985a`.

### CI de las correcciones

En `8dfb741ec881dc2ee2105c8376261462bb3ca858`, Python CI en push y PR concluyó correctamente. Docker sandbox para ese SHA estaba en ejecución al redactar esta actualización. El commit posterior `d3fcc7b` todavía requiere CI completa; no se declara validado hasta comprobar Python y Docker sobre el mismo HEAD.

### Pendientes que siguen abiertos

- Completar CI del HEAD más reciente.
- Revisar en profundidad recuperación/checkpoint, backup/restauración, SQLite, allowlist, integridad de binarios, sandbox, egress y redacción de secretos.
- Ejecutar auditoría técnica de Foundations y AI Red Team; ampliar después a las otras 46 especialidades.
- Comparar las funciones de las ramas históricas con el código institucional y registrar explícitamente qué se recupera, qué se descarta y por qué.
- No iniciar prueba en caliente ni fusionar PR #31 hasta cerrar los criterios de aceptación.



## Cierre de primera pasada de seguridad — 2026-12-09

### Hallazgo: registro de modelos activos y checkpoint pendiente

Se endureció `register_active_model` para impedir que una tarea nueva reemplace una generación anterior cuyo registro sigue `dirty` y cuyo hash no demuestra una escritura posterior del checkpoint. La misma tarea puede actualizar su checkpoint durante la generación; un registro dirty solo se reconcilia cuando el hash del checkpoint cambió tras una escritura verificada. Una tarea distinta solo puede reemplazar un registro anterior limpio o uno dirty cuyo checkpoint ya cambió.

Se añadieron pruebas para:
- Bloquear el reemplazo de una tarea anterior dirty sin checkpoint nuevo.
- Permitir el reemplazo después de una escritura confirmada.
- Bloquear la limpieza de una tarea dirty si el hash no cambió.
- Permitir reconciliar la misma tarea después de persistir la respuesta.
- Conservar el checkpoint anterior al cambiar la tarea.

La suite también reveló que dos pruebas de integración compartían el directorio real de checkpoints. Se aislaron con un directorio temporal propio; no se debilitó la política de producción.

Commits principales: `4c2c113d4cb5edb15bf19c6ec1cae2f499b98832`, `1e80497bf421a3bd6023e50011e42270851db4d4`, `5d9405d11af243e227a9aa226548b908ec7cfb05`, `0b39eeb0b5085fb0f853fc479da61bc59687da5e`, `e67291e24b2164b5f87d7e4699a5bd7adebe3e54` y `40c6bff415c30a93bf12822fa9ef2549268542d2`.

### Hallazgo: redacción de secretos

Se amplió la redacción de campos y asignaciones de credenciales comunes de AWS, Azure, Stripe, npm, PyPI, Docker, SendGrid y Twilio, tanto en estructuras como en texto de salida. Se añadieron regresiones para comprobar que los valores no aparecen en logs ni JSON sanitizado.

Commits: `324e0f2aea786fc54059d3db4e4b0b509257b71a` y `2f1042163b8f5edd64e6f8842a729db66a6f8a42`.

### Validación CI del HEAD 40c6bff

- Python push y PR: éxito.
- Suite global: 838 pruebas ejecutadas, 5 omitidas, 0 fallos.
- Regresiones dirigidas de sandbox runner y allowlist: éxito.
- `verify.sh`, auditorías de biblioteca, SBOM CycloneDX y procedencia: éxito.
- Docker sandbox: éxito; compilación de ambas imágenes, allowlist firmada temporal, verificación completa y Ruff dentro del sandbox endurecido.
- Run Python push: `48432115533`.
- Run Python PR: `48432123041`.
- Run Docker PR: `48432123081`.

### Estado del PR

PR #31 continúa abierto, draft y sin fusionar. HEAD validado en esta pasada: `40c6bff415c30a93bf12822fa9ef2549268542d2`. El PR contiene 123 commits y 60 archivos modificados. No se ha modificado `main`, ni se ha iniciado la prueba en caliente.

### Alcance que aún no está aprobado

Esta primera pasada corrige y valida fallos de aislamiento, recuperación y redacción. **No cierra la auditoría integral**. Continúan pendientes la revisión profunda de backup/restauración y SQLite, allowlist e integridad de binarios, egress y procedencia, así como la recuperación funcional por evidencia de las ramas históricas. Las 48 especialidades siguen en borrador; no se aprueba ninguna por presencia o longitud.



## Recuperación de biblioteca profunda — 2026-12-09

### Recuperación selectiva

Se recuperaron 52 archivos desde `codex/progressive-debate-learning-2026-11-30` (`b88f8742670a45182ed738b759e54ed5f6befcea`) por blob y ruta, sin fusionar esa rama. Incluyen estándares de investigación, protocolo de conocimiento en frío, Foundations, AI Red Team, laboratorios, pruebas y Skills candidatas. La procedencia está en `knowledge/deep_modules/RECOVERY_PROVENANCE_2026-12-09.json`.

El registro de fuentes se amplió de 68 a 226 entradas: 158 nuevas, 61 idénticas y 7 con metadatos históricos más detallados. Los siete registros anteriores quedaron preservados en `knowledge/research/source_registry_merge_conflicts_2026-12-09.json`. Se crearon registros acotados para Foundations (59 fuentes catalogadas) y AI Red Team (25). El catálogo no demuestra licencia ni verificación de contenido: el auditor estricto sigue contando cero fuentes verificadas.

### Validación de laboratorios recuperados

En el commit de código `3e5ec690e85594d6fe69a86a0dce52290b8d6984`:
- Python push y PR: éxito.
- Suite global: 877 pruebas ejecutadas, 5 omitidas, cero fallos.
- Foundations: 13 laboratorios sintéticos ejecutados y aprobados.
- Ingeniería de riesgos: `LAB-FND-14A` aprobado.
- AI Red Team: 9/9 casos sintéticos aprobados.
- Pruebas de `model_probe`: usan servidor HTTP local simulado; ninguna sonda remota ejecutada.
- Docker sandbox: éxito; Ruff también se ejecutó dentro del sandbox endurecido sobre el código y pruebas recuperadas.
- SBOM CycloneDX y procedencia: éxito.

Runs: Python push `48434084294`; Python PR `48434091234`; Docker PR `48434091208`.

### Madurez: sigue sin aprobación

El auditor de calidad mantiene 48/48 áreas en `foundation_draft`, 0 `expert_ready`. Aunque los laboratorios se ejecutan en CI, todavía no existe un registro de evidencia de laboratorio enlazado y firmado por pack. El registro de fuentes tampoco contiene evidencia de licencia/lectura suficiente y no hay revisión independiente firmada. Por eso los resultados de CI no se convierten automáticamente en aprobación de conocimiento experto.

El mapa histórico de Foundations registra 102 subtemas, 1.224 capas y 408 capacidades; 3 subtemas con desarrollo documental ampliado, 36 capas y 12 capacidades en progreso, cero aprobadas, T0/O0. AI Red Team conserva su madurez teórica y operativa separada.

### Estado del PR tras la recuperación

PR #31: abierto, draft, no fusionado; HEAD `3e5ec690e85594d6fe69a86a0dce52290b8d6984`; 126 commits, 122 archivos, 26.008 adiciones y 1.415 eliminaciones. No se modificó `main`, ni se inició la prueba en caliente.
