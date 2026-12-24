# Matriz de reconciliación de PR — 2026-12-20

## Alcance y método

Auditoría estática de metadatos GitHub y listas completas de archivos modificados. Base de referencia: `main` en `658a565acd0a5568bb56a1a7482f44260cd9efd1`.

Se compararon rutas modificadas por PR. La coincidencia de rutas identifica zonas de conflicto potencial, pero **no demuestra equivalencia funcional, duplicación semántica ni integración**. Ningún PR se considera integrado solo por tener archivos coincidentes o CI verde.

Rama de auditoría: `codex/consolidation-audit-matrix-2026-12-20`, creada desde `main`. No se modifica `main`, no se fusiona ningún PR y no se cambia el estado de los PR existentes.

## Estado de la base

- `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- Mensaje del commit: `Document ThinkPad E440 16GB sequential execution profile`.
- PR #31: abierta, Draft, mergeable según GitHub; head `83221b837f3177c274463b7147aee7144d169a97`; 158 commits por delante y 0 por detrás de `main`.
- CI de PR #31: Python tests y Docker sandbox terminaron `success` el 10 de diciembre de 2026, ambos sobre exactamente `83221b837f3177c274463b7147aee7144d169a97`. Esto valida ese SHA en CI, no prueba el estado de `main`, no equivale a ejecución local y no sustituye la revisión semántica del diff.
- El 20 de diciembre se ejecutó el workflow `Python tests` sobre `fbd2ccddac8ef2751b1a624b2bb27e13e12aff2c`, rama documental creada directamente desde el HEAD de `main` y cuyo único cambio respecto a `main` es este archivo de auditoría. El job `unit-tests` terminó `success`; el paso `Run complete local verification` terminó `success`; el log registra `Ran 615 tests in 2.699s`, `OK (skipped=1)`. Por identidad del árbol de código, esto valida el código de `main` en CI Python el 20 de diciembre, aunque el SHA probado es el commit documental de la rama de auditoría, no el SHA de `main` literal. También generó y subió un SBOM CycloneDX de 9 componentes y manifiesto de artefactos. Run: https://github.com/Xero-29/CYBER_AI/actions/runs/50639533950. El workflow Docker sandbox no se ejecutó en esta rama documental; su último resultado verde para PR #31 sigue siendo el del 10 de diciembre sobre `83221b837f3177c274463b7147aee7144d169a97`.

## Matriz de PR relevantes

| PR | Cambios listados | Rutas coincidentes con #31 | Clasificación provisional | Acción requerida |
|---|---:|---:|---|---|
| #31 | 151 | — | Candidata de consolidación, aún Draft | Auditoría semántica completa; no fusionar |
| #30 | 13 | 7 | Dependencia/solapamiento funcional probable | Reconciliar orquestación, aprendizaje progresivo y contratos antes de integrar |
| #20 | 11 | 0 | Línea independiente por rutas | Revisar interfaces y dependencias; cero coincidencias no prueba independencia arquitectónica |
| #17 | 31 | 11 | Solapamiento de seguridad/build | Comparar implementación efectiva, locks, SBOM, safe I/O, sandbox y workflows |
| #14 | 148 | 33 | Solapamiento amplio de conocimiento | Reconciliar Foundations/AI Red Team, fuentes, manifiestos, laboratorios y estándares |
| #13 | 149 | 10 | Solapamiento de conocimiento y verificación | Evitar integrar como paquete separado; revisar duplicación y procedencia |
| #12 | 10 | 2 | Solapamiento puntual con #31 | Revisar safe_io.py y test_safe_io.py frente a la versión consolidada |
| #11 | 28 | 9 | Solapamiento de cadena de suministro y sandbox | Comparar locks, SBOM, backup, evaluador y adaptadores con #17/#31 |
| #16 | 2 | 0 | Documentación de baseline | Reutilizar como evidencia histórica; no requiere integración funcional |

## Zonas de reconciliación detectadas

### 1. Seguridad, aislamiento y cadena de suministro: #11, #12, #17 y #31

Rutas coincidentes relevantes:
- `.github/workflows/docker-sandbox.yml`
- `.github/workflows/python-tests.yml`
- `data_backup.py`
- `knowledge_eval.py`
- `safe_io.py`
- `tests/test_safe_io.py`
- `tests/test_sandbox_runner.py`
- `tests/test_tool_adapters.py`
- `tool_adapters.py`

No seleccionar por número de PR. La candidata #31 ya contiene modificaciones en varias de estas rutas. Se necesita comparar contratos y comportamiento: locks reproducibles, hashes, SBOM, aislamiento, permisos, manejo de errores y cobertura de regresión.

### 2. Conocimiento: #13, #14 y #31

Coincidencias de #14 con #31 incluyen Foundations, AI Red Team, el manifiesto de packs, registros de fuentes y laboratorios. #13 también coincide en manifiestos, registros, documentación y `verify.sh`.

Riesgo: integrar documentación y registros de procedencia en paralelo puede crear afirmaciones contradictorias, fuentes duplicadas o evidencia que apunta a versiones distintas. La clasificación de especialidades como expert-ready debe seguir bloqueada hasta que se demuestre la evidencia exigida por el verificador.

### 3. Orquestación y aprendizaje: #30 y #31

Las siete rutas compartidas son:
- `experiment_engine.py`
- `progressive_learning.py`
- `team_orchestrator.py`
- `workflow_contracts.py`
- tres módulos de pruebas asociados.

La coincidencia afecta al núcleo de coordinación y no es un conflicto cosmético. Debe revisarse el orden de ejecución, contratos de etapa, feedback, persistencia, criterios de aceptación y pruebas antes de cualquier reconciliación.

### 4. Metacognición: #20

No comparte rutas modificadas con #31. Esto no demuestra que pueda integrarse sin conflictos de API, dependencias o arquitectura. Mantener como línea separada hasta verificar cómo conecta `metacognition.py`, `knowledge_bootstrap.py`, `knowledge_embeddings.py` y `llm_providers.py` con la arquitectura consolidada.

## Hallazgos de seguridad que permanecen abiertos

La inspección de `process_isolation.py` en el head de #31 confirma que:
- se crea un grupo POSIX separado y se termina ese grupo al agotar el tiempo;
- el propio módulo declara explícitamente que los descendientes que invoquen `setsid()` o `setpgid()` pueden escapar;
- `process_tree_isolation_enforced` se devuelve como `False`.

Por tanto, la capacidad demostrada es aislamiento por grupo de procesos, no confinamiento completo del árbol. No se debe describir como aislamiento fuerte de procesos. La siguiente investigación debe evaluar cgroups v2 o un límite de contenedor que abarque descendientes y verificar su comportamiento con pruebas adversariales. No se ha implementado ni probado cgroups v2 en esta auditoría.

También se inspeccionó `secret_redaction.py`: contiene una expresión regular para credenciales de URL y pruebas para URIs comunes y URLs firmadas. La revisión estática no demuestra una explotación ni una regresión de rendimiento; queda pendiente una prueba de rendimiento con entradas adversariales largas y casos de URL malformadas antes de cambiar el patrón.

## Investigación técnica: cgroups v2 y delegación

Consulta de documentación primaria del kernel Linux y systemd realizada el 21 de diciembre de 2026:

- La documentación del kernel describe la jerarquía de cgroups v2 y establece que un proceso hijo nace en el cgroup al que pertenece el proceso que lo crea. La pertenencia al cgroup no depende de la sesión POSIX, por lo que `setsid()`/`setpgid()` no son un mecanismo para salir de él. La migración entre cgroups depende de permisos sobre la jerarquía y sus archivos de control. Fuente: [Linux kernel — cgroup v2](https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/cgroup-v2.rst).
- systemd permite delegar un subárbol a un servicio o scope mediante `Delegate=`; el gestor conserva el control de la jerarquía superior y deja al delegado administrar su subárbol. La delegación debe configurarse explícitamente y no debe suponerse disponible en una sesión de usuario cualquiera. Fuente: [systemd.resource-control — Delegate=](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control).
- systemd documenta además el modelo de propiedad y delegación de subárboles. Fuente: [systemd — Control Group APIs and Delegation](https://systemd.io/CGROUP_DELEGATION/).

**Conclusión de diseño:** cgroups v2 es una solución técnicamente pertinente para agrupar descendientes y aplicar límites de recursos, pero no es por sí solo un sandbox completo. CYBER_AI necesitaría obtener un subárbol delegado y comprobar permisos/controladores disponibles; si no puede crear y administrar el cgroup de forma segura, la ejecución debe fallar cerrada o usar el runner Docker existente. No se debe intentar escribir en la jerarquía global ni mover procesos fuera del subárbol asignado por systemd.

**Pruebas necesarias antes de implementación:**
1. Detectar cgroup v2 unificado y la ruta efectiva del proceso mediante `/proc/self/cgroup`.
2. Comprobar delegación y permisos reales sin modificar la jerarquía del host.
3. Crear un subgrupo temporal dentro del subárbol propio; ejecutar padre, hijo, nieto y un descendiente que invoque `setsid()`.
4. Confirmar que todos permanecen en el cgroup esperado y que la terminación del cgroup elimina los descendientes.
5. Verificar limpieza incluso ante timeout, excepción, cancelación y fallo parcial.
6. Probar ausencia de delegación, controladores no disponibles y permisos insuficientes; todos deben bloquear la ruta cgroups sin degradar silenciosamente a aislamiento por grupo POSIX.
7. Medir límites de memoria/PIDs/CPU y verificar que no se altera el cgroup de la sesión ni procesos ajenos.

No se implementó cgroups v2 ni se ejecutaron pruebas del host en esta auditoría.

## Criterios de aceptación antes de integrar

1. Comparación semántica de cada archivo coincidente, no solo comparación de nombres.
2. Cada contrato compartido tiene una única implementación de referencia.
3. Ningún test, workflow o documento apunta a un SHA obsoleto sin indicarlo.
4. Pruebas negativas para timeout, descendientes, corrupción, rutas, symlinks, secretos y fallos de almacenamiento.
5. CI Python y Docker verdes sobre un único SHA candidato.
6. `verify.sh` ejecutado sobre ese mismo SHA.
7. Auditoría de procedencia y calidad del conocimiento sin elevar borradores a aprobados.
8. Informe de regresiones y rollback identificable por SHA.

## Próximo paso

Realizar auditoría semántica del bloque de seguridad compartido (#11/#12/#17/#31), empezando por `process_isolation.py`, `isolated_tool_runner.py`, `tool_adapters.py`, `safe_io.py` y sus pruebas. Prototipar cgroups v2 solo en una rama aislada y únicamente después de definir requisitos de compatibilidad, delegación y fallback fail-closed. No integrar ni fusionar todavía.

## Límites de esta auditoría

- `verify.sh` se ejecutó correctamente en GitHub Actions sobre la rama documental cuyo árbol de código es idéntico a `main`; no se ejecutó en el ThinkPad ni en un entorno local del usuario.
- No se ejecutaron modelos Ollama ni pruebas en el ThinkPad.
- No se verificó la semántica completa de los diffs de todos los PR.
- Los conteos de coincidencia son por ruta modificada y pueden omitir conflictos de API entre archivos distintos.
- Ningún cambio funcional se implementó en esta jornada.


## Hallazgo adicional de gobernanza — protección de main (2026-12-22)

La consulta de GitHub a `GET /repos/Xero-29/CYBER_AI/branches/main` devuelve `protected: false` y `protection.enabled: false`. Por tanto, a fecha de esta revisión, la rama principal no tiene protección de rama activa. Esto no demuestra por sí solo que cualquier usuario pueda escribir (los permisos del repositorio siguen aplicando), pero elimina una barrera técnica importante contra pushes directos y permite que la política de revisión/estado requerido no esté impuesta por branch protection.

**Riesgo:** una regla escrita en el procedimiento del proyecto («no modificar main») no equivale a una restricción aplicada por GitHub. Un error operativo o una credencial con permiso de escritura podría modificar `main` directamente.

**Recomendación:** configurar protección de `main` para exigir pull request, al menos una aprobación (si hay un segundo revisor disponible) y checks requeridos sobre el SHA candidato; bloquear force-push y eliminación. Si el proyecto no dispone de segundo revisor, aplicar como mínimo PR obligatorio, checks requeridos y bloqueo de force-push, documentando la limitación de revisión independiente. Esta configuración es un cambio administrativo reversible y no se aplicó durante esta auditoría.

## Evidencia de CI actualizada — 2026-12-22

El push del commit `a58a71b8992ba4ecd85419094c60c99832160bf1` a la rama de auditoría ejecutó `Python tests` (run 50825962201), con job `unit-tests` completado en `success`. Sus pasos incluyen `Run complete local verification`, captura de hashes de wheels, generación de SBOM CycloneDX y subida de procedencia. Esto vuelve a validar la suite Python y `verify.sh` sobre el árbol de código idéntico a `main`, ya que la rama de auditoría solo contiene el documento de matriz. No equivale a CI Docker ni a ejecución local/ThinkPad.

- Run: https://github.com/Xero-29/CYBER_AI/actions/runs/50825962201
- SHA probado: `a58a71b8992ba4ecd85419094c60c99832160bf1`
- Job: `unit-tests` — `success`
- Docker sandbox: no ejecutado en este run.

## Revisión de vigencia — 2026-12-24

Consulta remota realizada el 24 de diciembre de 2026:

- HEAD de `main` sigue en `658a565acd0a5568bb56a1a7482f44260cd9efd1`; el commit data del 22 de noviembre de 2026.
- La rama de auditoría sigue exactamente 4 commits por delante y 0 por detrás de `main`. La comparación confirma que los cuatro commits afectan únicamente a este documento; no hay cambios funcionales.
- PR #31 continúa abierto y en Draft; su head permanece en `83221b837f3177c274463b7147aee7144d169a97`, con base `main` en el SHA indicado arriba.
- Hay 28 PR abiertos en la consulta paginada actual.
- La ejecución Python más reciente encontrada sigue siendo run 51076337993, sobre SHA `56803350bf4e0f2584a986669a5903bf9ab7de22`, finalizada el 22 de diciembre con job `unit-tests` en `success`. Sus diez pasos, incluido `Run complete local verification`, terminaron correctamente. No se encontró una ejecución Python posterior en los 30 runs más recientes consultados.
- La ejecución de Actions más reciente asociada a `main` es run 51131276197, creada el 22 de diciembre, cuyo nombre es `github_actions in /. - Update #1813440414`; terminó `success`, pero no es el workflow `Python tests` ni el workflow `Docker sandbox`. No debe contarse como verificación de código.
- La lista de ramas devuelve `protected: false` para `main` y las ramas enumeradas. La consulta pública de rulesets devuelve una lista vacía. La lectura del endpoint clásico de protección fue rechazada con HTTP 403 por la integración; por ello no se pudo inspeccionar ese endpoint administrativo. La evidencia disponible indica que no hay protección visible aplicada a `main`, pero no se afirma acceso administrativo completo a toda la configuración.

### Decisión

No hay evidencia de cambios de código en `main` ni de una nueva ejecución de pruebas desde el 22 de diciembre. No se modificó la configuración de protección: aunque el repositorio API informa permisos de administración, la operación sería un cambio administrativo de política y requiere confirmación explícita del propietario. Mantener el aislamiento de ramas y no fusionar PR #31.

### Próxima comprobación técnica

Antes de implementar cgroups v2, obtener el resultado Docker más reciente para un SHA candidato único y completar la auditoría semántica de #11/#12/#17/#31. Para protección de `main`, aplicar PR obligatorio, checks requeridos y bloqueo de force-push/eliminación, con revisión independiente solo si existe un segundo revisor disponible.
