# Estado vigente — 2026-12-02 (revisión final de egress y esquema de fuentes)

- HEAD de código/documentación previo a este registro: `a4e7ed6ec5115fe833604d5a0b411c6ee5de15e4`.
- Se corrigió el alcance del control de puertos: el puerto 443 se exige al **destino HTTPS**, no al proxy. El gateway remoto HTTPS puede usar cualquier puerto válido configurado (por ejemplo, 8443); el proxy HTTP continúa limitado a loopback. Regresión existente: proxy remoto HTTPS en 8443 aceptado y destino de investigación en 8443 rechazado.
- El handler de descarga `MandatoryProxyHandler` fuerza el proxy explícito, no consulta `NO_PROXY` y rechaza HTTP. El contenido HTML se descarta si supera `MAX_PAGE_BYTES`; se lee un byte adicional para detectar exceso en lugar de analizar contenido truncado.
- El registro `trusted_sources.json` exige `schema_version: 1`, limita a 512 fuentes y valida esquema cerrado, ID, nombre, dominio, prioridad 1–3, categorías y limitaciones. Rechaza campos inesperados, duplicados, controles C0/C1 y metadatos sobredimensionados antes de cualquier petición de red. La configuración vigente del repositorio tiene 16 fuentes y cumple la nueva validación estructural.
- Regresiones de proxy, puertos, respuesta sobredimensionada, esquema, metadatos y límites están en `tests/test_web_research_security.py`. Una comprobación aislada de Python confirmó que `NO_PROXY=*` no evita el túnel HTTPS y que HTTP se rechaza; no equivale a ejecutar la suite del repositorio.
- No se ejecutaron pruebas locales del proyecto: este entorno no dispone de checkout. Los workflows de SHA intermedios se cancelaron al avanzar la rama; no se reutilizan. Se requieren Python Tests y Docker Sandbox completados sobre el HEAD final después de este registro, con revisión de jobs y pasos.
- Comparación exacta antes del registro: `main` `658a565acd0a5568bb56a1a7482f44260cd9efd1`; rama de trabajo 563 commits exclusivos y `main` 576 exclusivos; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. La premisa de un único commit exclusivo de `main` no corresponde al estado remoto. No se hizo merge, rebase, cherry-pick ni modificación de `main`.
- PR #2 sigue cerrada y fusionada en `478c6ddc676221e4c07b8c5780f127bc5a9e749e`; no hay PR abierta para esta rama ni se crea una duplicada. PR #31 y las líneas #30/#29/#28 siguen independientes.
- GitHub informa `protected=false` tanto para esta rama como para `main`; no se cambiaron reglas de protección ni required checks. La biblioteca sigue con 48 áreas y 0 `expert_ready`.
- Pendientes externos: gateway real con DNS pinning, bloqueo de destinos privados, certificados y auditoría; KMS/HSM, cifrado/WORM/offsite de backups; ACL/Job Objects Windows; microVM y pruebas de escape; IdP/MFA; observabilidad central; pruebas de carga/restauración y revisión independiente. La calidad de las 48 áreas sigue requiriendo fuentes primarias, claims trazables, laboratorios reproducibles y validación experta.

---

# Estado vigente — 2026-12-02 (egress obligatorio y validación estricta del registro de fuentes)

- HEAD de código/documentación previo a este registro: `9c28273fd9e512106ac31c321e33fb89b100fcfb`.
- **Egress:** el `ProxyHandler` estándar puede llamar a `proxy_bypass()`; `NO_PROXY` podía omitir el gateway. [180cddd](https://github.com/Xero-29/CYBER_AI/commit/180cddd95f48640f9bd225d9dc6ad01b10b2b8ab) añade `MandatoryProxyHandler`, que fuerza el túnel HTTPS por el proxy explícito, ignora `NO_PROXY` y rechaza HTTP. [e9fedb0](https://github.com/Xero-29/CYBER_AI/commit/e9fedb04ab3954515888051758d340408108111d) añade regresiones. Se limita el destino HTTPS al puerto 443 y se rechazan respuestas HTML mayores de `MAX_PAGE_BYTES` leyendo un byte adicional antes de descartar.
- **Registro de fuentes:** [4c65a71](https://github.com/Xero-29/CYBER_AI/commit/4c65a71bfec81415e1023333f6eee806f7588e44) valida el esquema de cada fuente, nombres, niveles enteros 1–3, categorías, limitaciones y campos desconocidos; limita a 512 fuentes. [a143937](https://github.com/Xero-29/CYBER_AI/commit/a143937a0db5127a1658965382fafd98360d661e) exige `schema_version: 1` explícito. Regresiones en [642dd8a](https://github.com/Xero-29/CYBER_AI/commit/642dd8adc323c0715a06eae8879d53db87f98516), [0b5d737](https://github.com/Xero-29/CYBER_AI/commit/0b5d737c0ec136cc7d46fd3d79eb7c247170e2ac), [6d5f19c](https://github.com/Xero-29/CYBER_AI/commit/6d5f19caabd98e18c9b9fd2611dbd4f2fb7c9ad5). Documentación en [16de572](https://github.com/Xero-29/CYBER_AI/commit/16de57253010e57b210a56454f6d10bd3804d02b) y [9c28273](https://github.com/Xero-29/CYBER_AI/commit/9c28273fd9e512106ac31c321e33fb89b100fcfb).
- Se ejecutó una comprobación aislada con Python de `MandatoryProxyHandler`: con `NO_PROXY=*` el request HTTPS queda dirigido al proxy configurado y las peticiones HTTP se rechazan. **No es la suite del repositorio.** No hay checkout local; las pruebas unitarias/globales no se ejecutaron en este entorno.
- Los workflows de los commits intermedios fueron cancelados al avanzar la rama. Los checks del HEAD anterior `0d3612c` también estaban cancelados. Se requiere Python Tests y Docker Sandbox concluidos sobre el HEAD final posterior a este registro; revisar jobs y pasos completos antes de afirmar éxito.
- Comparación antes de este registro: `main` `658a565acd0a5568bb56a1a7482f44260cd9efd1`; 561 commits exclusivos de esta rama y 576 exclusivos de `main`; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. La hipótesis de un único commit exclusivo de `main` es incorrecta. No se hizo merge, rebase, cherry-pick ni modificación de `main`.
- PR #2 sigue cerrada y fusionada en `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. La búsqueda por head encuentra únicamente esa PR histórica; no hay PR abierta para esta rama. PR #31 y PR #30/#29/#28 y anteriores son ramas independientes; no se duplican ni integran aquí.
- GitHub informa `protected=false` para la rama y `main`. No se alteraron reglas de protección ni required checks. La biblioteca mantiene 48 áreas y 0 `expert_ready`; la evidencia primaria, la cobertura exhaustiva, laboratorios reproducibles y revisión independiente siguen pendientes.
- Pendiente externo de egress: el handler obliga a usar el proxy localmente, pero el pinning DNS, bloqueo de destinos privados, validación de certificados, límites y trazabilidad deben demostrarse en el gateway real. También siguen pendientes KMS/HSM, cifrado/WORM/offsite de backups, ACL/Job Objects Windows, microVM y pruebas de escape, IdP/MFA, observabilidad central, pruebas de carga/restauración y revisión independiente.

---

# Estado vigente — 2026-12-02 (egress web obligatorio y límites de respuesta)

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`. HEAD de código/documentación previo a este registro: `16de57253010e57b210a56454f6d10bd3804d02b`.
- Hallazgo de seguridad: el `urllib.request.ProxyHandler` estándar llama a `proxy_bypass()`; una variable `NO_PROXY`/ `no_proxy` que coincida con el host puede omitir el gateway configurado y abrir una conexión directa. Eso contradecía el requisito de salida obligatoria por gateway.
- Corrección en `web_research.py` ([180cddd](https://github.com/Xero-29/CYBER_AI/commit/180cddd95f48640f9bd225d9dc6ad01b10b2b8ab)): `MandatoryProxyHandler` sobrescribe los manejadores HTTP/HTTPS, fuerza `Request.set_proxy()` para destinos HTTPS y no consulta `NO_PROXY`; rechaza peticiones HTTP. La descarga de páginas sigue exigiendo un proxy explícito y el control de redirecciones por dominio registrado.
- Reducción de superficie de red: `trusted_domain_for_url()` acepta solo HTTPS en puerto 443 (explícito o predeterminado), no puertos alternativos.
- Límite de respuesta: la descarga lee como máximo `MAX_PAGE_BYTES + 1` y descarta respuestas que exceden el límite; ya no interpreta silenciosamente un prefijo truncado como página completa.
- Regresiones ([e9fedb0](https://github.com/Xero-29/CYBER_AI/commit/e9fedb04ab3954515888051758d340408108111d)): handler que ignora `NO_PROXY=*`, rechazo de HTTP, rechazo de puerto 8443, aceptación de 443 y respuesta HTML sobredimensionada. Documentación actualizada en [16de572](https://github.com/Xero-29/CYBER_AI/commit/16de57253010e57b210a56454f6d10bd3804d02b).
- Pruebas locales: no ejecutadas; este entorno no tiene checkout ni runtime del repositorio. No se afirma que las regresiones hayan pasado. Los runs del SHA anterior `0d3612ce4da7e105714b8cc2c1780b822d893d72` terminaron `cancelled`; no validan esta corrección. Los commits intermedios de esta iteración tampoco se consideran evidencia de CI.
- Validación pendiente: ejecutar/revisar Python Tests y Docker Sandbox sobre el HEAD que resulte de este registro, con todos los jobs y pasos completados. El run debe corresponder exactamente al SHA final; no se reutilizan checks anteriores.
- Comparación actual antes del registro: `main` `658a565acd0a5568bb56a1a7482f44260cd9efd1`; rama de trabajo 552 commits exclusivos y `main` 576 commits exclusivos; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. La premisa de un único commit exclusivo de `main` no coincide con el historial remoto. No se hizo merge, rebase, cherry-pick ni modificación de `main`.
- PR #2: cerrada y fusionada en `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. La búsqueda por head solo encuentra esa PR histórica; no hay PR abierta para esta rama ni se crea una duplicada. PR #31 y las PR #30/#29/#28 y anteriores son líneas de trabajo separadas.
- GitHub informa `protected=false` para la rama y para `main`. No se cambió la protección ni los required checks porque esa configuración afecta el flujo de contribución y exige decisión administrativa explícita.
- Pendiente externo: demostrar el pinning DNS, allowlist de destinos, bloqueo de redes privadas, certificados, límites y auditoría del gateway real. El handler fuerza el proxy localmente, pero no implementa ni certifica el gateway.

---

# Estado vigente — 2026-12-01 (límites globales y validación del ledger)

- Revisión adicional de redacción ([8bd10f2](https://github.com/Xero-29/CYBER_AI/commit/8bd10f22c17b85e43b90c501789c6713f31e1b41)): se amplió la detección de tokens con prefijos Stripe (secret/restricted/webhook), GitLab (personal/deploy/runner), npm, PyPI y Hugging Face; se añade account_key al registro de campos sensibles. Regresión en tests/test_secret_redaction.py. El detector sigue siendo finito y no sustituye un gestor de secretos ni cubre credenciales arbitrarias sin formato reconocible.
- Adaptadores locales ([810642b](https://github.com/Xero-29/CYBER_AI/commit/810642b17df08ded67c663c48f4b1b7b08ecbd9c)): tool_adapters._hash_binary() ahora delega en binary_integrity.hash_executable(), que abre un descriptor no-follow, valida identidad/tamaño/mtime antes y después de leer y limita el tamaño máximo. Se elimina la ruta de hashing por Path.open() que no comprobaba estabilidad del descriptor. Se añadieron pruebas de delegación y fallo cerrado.
- Revisión del ledger detectó que los límites previos de 500 elementos se aplicaban por contenedor: un objeto profundamente ramificado podía superar ampliamente el tamaño esperado aun respetando el límite por mapa/lista. La función _clean() ahora consume un presupuesto global de 10.000 nodos y 8 MiB UTF-8 compartido por evidencia, resultados de validadores y metadatos antes de iniciar la transacción; también rechaza claves de metadatos mayores de 128 caracteres o con controles.
- Se rechazan float no finitos e enteros fuera de rango signed 64-bit en evidencia/metadatos, evitando serializaciones inválidas o cargas numéricas desproporcionadas.
- namespace, tool y event_id ahora requieren texto acotado (512 caracteres), sin controles/formato Unicode ni material que active la redacción de credenciales. Se rechazan esos valores en lugar de persistir etiquetas transformadas que romperían búsquedas por namespace o referencias de evento.
- Código y regresiones: [7a8cef0](https://github.com/Xero-29/CYBER_AI/commit/7a8cef0eafb7f30d6ea1ae827d2bac06b44dd34e); [627db0a](https://github.com/Xero-29/CYBER_AI/commit/627db0ad6177cfe11e5c96cb6ff1e95c7906710a) corrige el fixture de control y formato; [ca4c831](https://github.com/Xero-29/CYBER_AI/commit/ca4c831fb34aff67f57e84225efbe4666ad6a738) verifica el presupuesto compartido entre los tres campos; [dc294a3](https://github.com/Xero-29/CYBER_AI/commit/dc294a35277cdc0cce949fcb47bd6fa48bb745e7) incorpora el límite agregado de 8 MiB; [9bb746a](https://github.com/Xero-29/CYBER_AI/commit/9bb746ad300b74505456da45e0eaf1d3ce006635) limita longitud y controles de claves de metadatos. Se añaden regresiones para árboles anidados, bytes agregados, claves malformadas, NaN/±Inf, enteros fuera de rango, IDs con secretos/control y estados no hashables.
- Pruebas locales: no ejecutadas; esta sesión no dispone de checkout/entorno Python del repositorio. No se afirma que las regresiones hayan pasado.
- Estado de revisión de GitHub: no hay PR abierta cuyo head sea esta rama; PR #2 está cerrada y fusionada en `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. GitHub informa `protected=false` para la rama de trabajo. `main` tampoco informa protección. La rama queda sin integración automática y sin PR duplicada.
- CI de este cambio debe validarse en el HEAD final exacto después de la actualización documental. Los resultados de SHA anteriores no se trasladan automáticamente.
- Integración (comparación de HEAD `af05368b25118fe56b464c77647380035c03bb0c`): `main` permanece en `658a565acd0a5568bb56a1a7482f44260cd9efd1`; la rama de trabajo tiene 548 commits exclusivos y `main` tiene 576, con ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. La hipótesis de un único commit exclusivo de `main` no coincide con el historial remoto actual. Se preservan los 576 commits de `main`; no se hace merge, rebase ni cherry-pick.
- PR #2 permanece cerrada y fusionada en 478c6ddc676221e4c07b8c5780f127bc5a9e749e. No existe PR abierta cuyo head sea esta rama. La rama informa protected=false; la lectura de reglas de protección requiere permisos administrativos no disponibles para esta conexión. No se modifica main.

---

# Estado vigente — 2026-11-29 (corrección del bloque de creación de backup)

- Revisión del commit `f0129833d4be694888bf31841628f39a320a9ac9` detectó una indentación sobrante en el cuerpo del bucle `create_backup()` tras sustituir `os.walk` por `_iter_tree_entries()`. Se corrige antes de aceptar cualquier resultado de CI; el SHA anterior no debe considerarse validado.
- No cambia el diseño del recorrido incremental ni sus límites. El nuevo HEAD requiere checks completos y pruebas de creación/verificación/restauración.

---

# Estado vigente — 2026-11-29 (enumeración incremental de backups y cobertura de redacción)

- Hallazgo de seguridad: cuatro recorridos de `data_backup.py` usaban `os.walk`, que materializa los nombres de cada directorio antes de que el límite de 100.000 entradas pudiera aplicarse. Un directorio individual muy ancho podía consumir memoria de forma desproporcionada.
- Corrección: se centralizó `_iter_tree_entries()` con `os.scandir` incremental, límite aplicado por entrada, rechazo de symlinks/reparse points/archivos especiales/hardlinks y comprobación de identidad de directorios antes y después de recorrerlos. Se usa en validación de permisos, verificación de snapshots, creación y sincronización de directorios del backup.
- Regresión: un directorio sintético ancho demuestra que la enumeración se detiene exactamente al observar la primera entrada por encima del límite; los errores de `scandir` fallan cerrados. Se actualizaron las pruebas que antes simulaban errores de `os.walk`.
- Se añadió cobertura para el alias corto `sig` en asignaciones de texto y JSON; la expresión de producción ya usaba el límite de palabra correcto y no necesitó modificación.
- Documentación actualizada en `docs/BACKUP_RESTORE_SECURITY.md`.
- Base de esta actualización: HEAD `7b176ecc767c3eb5121d5a366735e691a8b0450e`; `main` `658a565acd0a5568bb56a1a7482f44260cd9efd1`. Comparación actual: **536 commits exclusivos de la rama y 576 exclusivos de main**, ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No se hace merge, rebase ni cherry-pick.
- PR #2 continúa cerrada y fusionada (`478c6ddc676221e4c07b8c5780f127bc5a9e749e`); no existe PR abierta para esta rama. La rama sigue sin protección.
- Los checks del SHA base se están reintentando, pero no validan este nuevo commit. Se deben revisar los checks del HEAD resultante; no se declara CI verde aquí. No hay checkout local disponible para ejecutar la suite en este entorno.

---

# Estado vigente — 2026-11-28 (ledger y recuperación de backups)

- La inspección del ledger encontró dos defectos concretos: `_clean()` materializaba todos los pares de un diccionario antes de truncar a 500; además mantenía una lista local de campos secretos que omitía `signature`/`sig` frente al registro compartido de redacción.
- Corrección: la sanitización del ledger reutiliza `SECRET_FIELD` de `secret_redaction.py` y consume como máximo 500 pares con `itertools.islice`, sin materializar mapas completos. Regresiones cubren firmas y un mapping de 10.000 entradas.
- En restauración de backups, si fallaba la publicación y también el rollback, el error no indicaba la ruta de la copia anterior. Ahora identifica el tipo de ambos fallos y la ruta preservada; si el rename de rollback ocurrió pero falló el `fsync`, lo declara sin afirmar durabilidad. Regresión simula ambos fallos.
- Documentación actualizada: `docs/EXECUTION_LEDGER.md` y `docs/BACKUP_RESTORE_SECURITY.md`.
- El HEAD previo `a26226db79808c8e894749f380eadaa853bceac7` tenía Python Tests [46160788795](https://github.com/Xero-29/CYBER_AI/actions/runs/46160788795) y Docker Sandbox [46160788833](https://github.com/Xero-29/CYBER_AI/actions/runs/46160788833) en `in_progress` al iniciar este cambio. Sus resultados no validan el nuevo HEAD; se requieren runs nuevos.
- No se ejecutaron pruebas locales: no hay checkout del repositorio en este entorno. No se integró con `main`; la divergencia sigue siendo amplia y se conserva íntegra.

---

# Estado vigente — 2026-11-28 (corrección de sintaxis de regresiones)

- El commit [e63adbf](https://github.com/Xero-29/CYBER_AI/commit/e63adbf779a90a57ccd2faf7f07a5e983126697f) incorporó la validación estricta de credenciales y los límites de catálogo.
- Python Tests [46160634646](https://github.com/Xero-29/CYBER_AI/actions/runs/46160634646) y Docker Sandbox [46160634647](https://github.com/Xero-29/CYBER_AI/actions/runs/46160634647) concluyeron `failure` sobre ese SHA. Ambos se detuvieron en la comprobación de sintaxis Python antes de ejecutar las pruebas: una continuación de línea en el nuevo test `test_plugin_api_ps_catalog_is_bounded_and_validated` contenía una barra invertida duplicada. No hubo una regresión funcional demostrada porque la suite no llegó a ejecutarse.
- Corrección: se sustituyó la continuación de línea por context managers anidados. No cambia el código de producción.
- El nuevo HEAD requiere dos workflows nuevos y completos. No se reutiliza el resultado fallido ni se declara CI verde.
- No se ejecutaron pruebas locales: no hay checkout del repositorio en este entorno.

---

# Estado vigente — 2026-11-28 (validación de credenciales y catálogos de proveedores)

> Corrección de configuración y límites de recursos. Los checks anteriores no validan el nuevo HEAD.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD inspeccionado antes de este cambio: `d3d9928f49e38d00bd614cd592f2935df74afd5d`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- Comparación exacta antes del cambio: **533 commits exclusivos de esta rama y 576 exclusivos de `main`**; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No existe un único commit exclusivo de `main`: hay 576. No se hizo merge, rebase, cherry-pick ni modificación de `main`.
- PR #2 está cerrada y fusionada mediante `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No hay PR abierta cuyo head sea esta rama; no se crea otra PR.
- GitHub informa `protected=false`; no hay protección activa de rama.
- En el HEAD base `d3d9928`, Python Tests [46159271852](https://github.com/Xero-29/CYBER_AI/actions/runs/46159271852) y Docker Sandbox [46159271848](https://github.com/Xero-29/CYBER_AI/actions/runs/46159271848) estaban `in_progress`; no se reutilizan como evidencia para el nuevo HEAD.
- No hay checkout local del repositorio disponible en este entorno; no se afirma ejecución local.

## Correcciones implementadas en esta actualización

- `requires_api_key` ahora exige un booleano real. Valores como `null`, `0`, `1` o cadenas no pueden alterar silenciosamente el requisito de autenticación.
- `api_key_env`, cuando está presente, se valida como identificador ASCII de variable de entorno antes de consultar el entorno. Se rechazan tipos incorrectos, nombres vacíos, caracteres de control, espacios, guiones, nombres Unicode y longitudes superiores a 128 caracteres.
- Las credenciales ausentes o compuestas solo por espacios se rechazan; el valor secreto no se normaliza ni se incluye en mensajes de error.
- Los catálogos de `api/ps` y `api/tags` quedan limitados a 10.000 elementos; cada elemento debe contener un nombre válido de máximo 256 caracteres y no duplicado. Se rechazan respuestas malformadas antes de entregarlas al ejecutor.
- Se reutilizan límites comunes para `installed_models()` y se rechazan nombres duplicados.
- Regresiones añadidas para configuración de credenciales, catálogos inválidos, duplicados y exceso de elementos. Documentación actualizada en `docs/PROVIDER_PLUGIN_CONTRACT.md` y `docs/AI_PROVIDER_CONFIGURATION.md`.

## Pendiente

- Ejecutar y revisar Python Tests y Docker Sandbox sobre el SHA exacto de este commit; exigir ambos `completed/success` y revisar jobs/steps.
- Pruebas locales en el ThinkPad: no ejecutadas en esta sesión por ausencia de checkout/runtime.
- Infraestructura: protección de rama y required checks; KMS/HSM, custodia/rotación, WORM/offsite, cifrado y simulacros de restauración; ACL Windows/Job Objects; aislamiento microVM y pruebas de escape; gateway de egress con DNS pinning; IdP/MFA, observabilidad central, carga/soak y revisión independiente.
- Biblioteca de conocimientos: 48 áreas y 0 `expert_ready`; siguen pendientes lectura integral y licencia/procedencia de fuentes, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

---

# Estado vigente — 2026-11-28 (controles de redacción, autorización y enumeración de objetivos)

> Registro de esta iteración. La validación CI debe completarse sobre el HEAD final que contiene este registro; ningún check de un SHA anterior se reutiliza.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD de código y regresiones antes de este registro: `985278aba82f472c89ae18ade1e4d12b8c11e936`. Commits de esta iteración: [432a3d5](https://github.com/Xero-29/CYBER_AI/commit/432a3d597defac53bd93e44dbff5656f02e0c7ee), [d993f17](https://github.com/Xero-29/CYBER_AI/commit/d993f177d7efec52f63d7637d39af609dd6213ce) y [985278a](https://github.com/Xero-29/CYBER_AI/commit/985278aba82f472c89ae18ade1e4d12b8c11e936).
- `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`. Comparación tras el último commit de código: **487 adelante / 576 detrás**, ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No existe un único commit exclusivo de `main`: existen 576 commits exclusivos. No se intentó merge, rebase ni cherry-pick.
- La API de ramas informa `protected=false`: no hay protección activa. PR #2 está cerrada y fusionada mediante `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No existe PR abierta con head `codex/security-integrity-audit`; las PRs de conocimiento/laboratorio permanecen en ramas separadas y Draft.
- Los workflows de los HEAD intermedios fueron cancelados al avanzar la rama. Solo se aceptarán checks concluidos sobre el HEAD final de este registro.
- No hay checkout local disponible en este entorno; no se afirma ejecución local.

## Correcciones implementadas

- **Redacción sin pérdida de evidencia:** el helper de claves saneadas busca sufijos libres hasta evitar que una clave literal preparada sobrescriba otra entrada. `ExecutionLedger._clean()` reutiliza el mismo helper. Regresiones en redacción general y persistencia SQLite.
- **Autorización IPv6:** se rechaza explícitamente el rango site-local obsoleto `FEC0::/10`; `is_global` por sí solo no es suficiente para excluir ese rango. Se añadió una prueba de denegación con grant explícito para `http://[fec0::1]`.
- **Enumeración de herramientas:** Hadolint, ShellCheck y Actionlint ya no usan `Path.rglob` sin límites para construir argumentos. El recorrido incremental limita entradas/archivos, rechaza symlinks, puntos de reanálisis y hardlinks, verifica la identidad de directorios y compara la huella del objetivo antes/después de preparar la lista. Una mutación durante la preparación bloquea el lanzamiento.
- Regresiones añadidas para colisiones de claves, IPv6 site-local, límite de entradas, directorios enlazados y mutación del objetivo antes de iniciar el proceso.
- Documentación actualizada en `docs/EXECUTION_LEDGER.md`, `docs/EXECUTION_AUTHORIZATION.md` y `docs/TOOL_ALLOWLIST.md`.

## Pendiente de validación y operación

- Confirmar Python Tests y Docker Sandbox `completed/success` sobre el SHA final de esta actualización; revisar todos los jobs y pasos. No declarar verde si faltan checks, están cancelados o corresponden a otro SHA.
- Ejecutar la suite local en el ThinkPad después de descargar el HEAD final; este entorno no tiene checkout/runtime del repositorio.
- Backups: cifrado, KMS/HSM, custodia/rotación, WORM/offsite y simulacros reales de restauración/DR.
- Plataforma: ACL NTFS y Job Objects; cgroups/namespaces o microVM con pruebas de escape; gateway de egress con DNS pinning.
- Operación: RBAC/IdP/MFA, branch protection/required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; siguen pendientes fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

# Estado vigente — 2026-11-27 (estabilidad del directorio raíz de objetivos)

> Registro de este corte. Los workflows del nuevo HEAD deben concluir antes de declarar validación.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD inspeccionado antes de este cambio: `cc2967fbf81ac5fb2802ce90af7e04585a7af675`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- En ese HEAD: **479 commits exclusivos de esta rama y 576 exclusivos de `main`**; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. Este commit añade uno: nuevo total **480 adelante / 576 detrás**. No existe un único commit exclusivo de `main`; no integrar, rebasar ni hacer cherry-pick directo.
- PR #2 está cerrado y fusionado (merge `478c6ddc676221e4c07b8c5780f127bc5a9e749e`). No hay PR abierto para esta rama; no crear uno duplicado.
- La rama no tiene protección (`protected=false`); branch protection y required checks necesitan configuración administrativa.
- Los checks de commits anteriores no validan este nuevo HEAD. Se deben inspeccionar los nuevos runs y sus jobs/steps por SHA exacto.
- No hay checkout local disponible en este entorno; no se afirma ejecución local.

## Corrección implementada

- Hallazgo residual: el recorrido incremental comprobaba los directorios encontrados, pero no comparaba inicialmente el directorio raíz con la identidad observada antes de comenzar el escaneo. Un reemplazo del root entre la primera inspección y el escaneo podía pasar inadvertido si no cambiaba ningún archivo.
- Corrección: el estado inicial del root se registra desde el primer lstat y se compara al enumerar y al terminar el hash.
- Regresión: sustituir el directorio raíz durante el escaneo debe invalidar la huella, incluso si el directorio sustituto está vacío.
- Se conservan los límites de 20.000 entradas/10.000 archivos, el escaneo incremental, el rechazo de errores/symlinks/hardlinks y el orden determinista.
- No se modificó `main`, no se hizo merge/rebase/force-push y PR #2 no se alteró.

## Pendiente de validación y operación

- Ejecutar Python Tests y Docker Sandbox sobre el nuevo SHA exacto; exigir ambos `completed/success` y revisar todos los jobs/steps.
- Backups: cifrado, KMS/HSM, custodia/rotación, WORM/offsite y simulacros reales de restauración/DR.
- Plataforma: ACL NTFS y Job Objects; cgroups/namespaces o microVM con pruebas de escape; gateway de egress con DNS pinning.
- Operación: RBAC/IdP/MFA, branch protection/required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; siguen pendientes fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

---

# Estado vigente — 2026-11-27 (enumeración incremental y acotada de objetivos)

> Registro de este corte. Los checks deben terminar sobre el nuevo HEAD exacto.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD inspeccionado antes de este cambio: `13dcba266cd3c579958c44e41645f579070f0eb4`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- En ese HEAD: **478 commits exclusivos de esta rama y 576 exclusivos de `main`**, ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. Este commit añade uno: nuevo total **479 adelante / 576 detrás**. No hay un único commit exclusivo de `main`; no integrar, rebasar ni hacer cherry-pick directo.
- El HEAD de `main` documenta el perfil secuencial del ThinkPad E440 y forma parte de sus 576 commits exclusivos.
- PR #2 está cerrado y fusionado (merge `478c6ddc676221e4c07b8c5780f127bc5a9e749e`). No hay PR abierto para esta rama; no crear uno duplicado.
- La rama no tiene protección (`protected=false`); branch protection y required checks requieren configuración administrativa.
- En el HEAD previo `13dcba2`, Python Tests [46028821265](https://github.com/Xero-29/CYBER_AI/actions/runs/46028821265) y Docker Sandbox [46028821411](https://github.com/Xero-29/CYBER_AI/actions/runs/46028821411) estaban `pending`; no validan este nuevo HEAD.
- No hay checkout local disponible en este entorno; no se afirma ejecución local.

## Corrección implementada

- Hallazgo: aunque `os.walk` imponía un límite después de recibir cada lote, materializaba previamente todos los nombres de un directorio. Un único directorio con millones de entradas aún podía consumir memoria antes de aplicar el límite.
- Corrección: el recorrido ahora usa `os.scandir` incremental y corta al superar 20.000 entradas o 10.000 archivos; rechaza enlaces/archivos especiales, conserva orden determinista de hash y vuelve a verificar estado/identidad de directorios al finalizar.
- Regresiones: exceso de entradas y error sintético de `scandir` deben fallar cerrados; se mantienen pruebas de hardlinks, symlinks, integridad y límites de bytes.
- Se conservan las correcciones de captura íntegra en [4406bfe](https://github.com/Xero-29/CYBER_AI/commit/4406bfe4d8b030faeda68114f29e5db5a6377580) y de validación de manifiestos en [d5ae56e](https://github.com/Xero-29/CYBER_AI/commit/d5ae56ecb00071b06619b402c50de1f052b81f0d). Documentación actualizada en `docs/TOOL_ALLOWLIST.md`.
- No se modificó `main`, no se hizo merge/rebase/force-push y PR #2 no se alteró.

## Pendiente de validación y operación

- Ejecutar Python Tests y Docker Sandbox sobre el nuevo SHA exacto; exigir ambos `completed/success` y revisar todos los jobs/steps.
- Backups: cifrado, KMS/HSM, custodia/rotación, WORM/offsite y simulacros reales de restauración/DR.
- Plataforma: ACL NTFS y Job Objects; cgroups/namespaces o microVM con pruebas de escape; gateway de egress con DNS pinning.
- Operación: RBAC/IdP/MFA, branch protection/required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; siguen pendientes fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

---

# Estado vigente — 2026-11-27 (enumeración acotada de objetivos de análisis)

> Registro de este corte. Los checks del nuevo HEAD deben terminar antes de atribuir éxito.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD inspeccionado antes de este cambio: `d5ae56ecb00071b06619b402c50de1f052b81f0d`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- En ese HEAD, la comparación exacta era **477 commits exclusivos de esta rama y 576 exclusivos de `main`**, con ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. Este commit añade uno más: el nuevo HEAD queda **478 adelante y 576 detrás**. No existe un único commit exclusivo de `main`; no integrar, rebasar ni hacer cherry-pick directo.
- El HEAD de `main` documenta el perfil secuencial del ThinkPad E440, pero forma parte de sus 576 commits exclusivos desde el ancestro común.
- PR #2 está cerrado y fusionado (merge `478c6ddc676221e4c07b8c5780f127bc5a9e749e`). No hay PR abierto para esta rama; no crear uno duplicado.
- GitHub informa `protected=false` para la rama. Branch protection y required checks necesitan configuración administrativa.
- En el HEAD previo `d5ae56e`, Python Tests [46028464982](https://github.com/Xero-29/CYBER_AI/actions/runs/46028464982) y Docker Sandbox [46028465083](https://github.com/Xero-29/CYBER_AI/actions/runs/46028465083) estaban `pending`; no validan el nuevo HEAD. Se requieren runs nuevos.
- No hay checkout local disponible en este entorno; no se afirma ejecución local.

## Corrección implementada

- Hallazgo: `_hash_target()` materializaba y ordenaba todo `path.rglob("*")` antes de aplicar el límite de 10.000 archivos. Una estructura con muchos directorios vacíos podía consumir memoria/CPU sin alcanzar ese límite; además, los errores de recorrido no tenían un callback explícito de fallo cerrado.
- Corrección: se reemplaza por `os.walk` con `onerror` estricto, límite de 20.000 entradas y 10.000 archivos, ordenación determinista de rutas y comprobación posterior del estado/identidad de los directorios para detectar cambios durante el análisis.
- Regresiones: límite total de entradas y error sintético de enumeración deben fallar cerrados. Se conserva la cobertura de hardlinks, symlinks, cambios de objetivo y límites de bytes.
- Se mantiene la corrección de captura de stdout/stderr en [4406bfe](https://github.com/Xero-29/CYBER_AI/commit/4406bfe4d8b030faeda68114f29e5db5a6377580) y la validación escalable de manifiestos en [d5ae56e](https://github.com/Xero-29/CYBER_AI/commit/d5ae56ecb00071b06619b402c50de1f052b81f0d).
- Documentación actualizada en `docs/TOOL_ALLOWLIST.md`. No se modificó `main`, no se hizo merge/rebase/force-push y PR #2 no se alteró.

## Pendiente de validación y operación

- Ejecutar Python Tests y Docker Sandbox sobre el nuevo SHA exacto; exigir ambos `completed/success` y revisar todos los jobs/steps.
- Backups: cifrado, KMS/HSM, custodia/rotación, WORM/offsite y simulacros reales de restauración/DR.
- Plataforma: ACL NTFS y Job Objects; cgroups/namespaces o microVM con pruebas de escape; gateway de egress con DNS pinning.
- Operación: RBAC/IdP/MFA, branch protection/required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; siguen pendientes fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

---

# Estado vigente — 2026-11-27 (validación escalable de manifiestos de backup)

> Registro de este corte. El nuevo HEAD requiere validación completa; no se reutilizan checks de commits anteriores.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD inspeccionado antes de este cambio: `b49e2ddf123c870885ecf5c92f19372a60483f83`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- Divergencia exacta: **474 commits exclusivos de esta rama y 576 exclusivos de `main`**; ancestro común: `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No existe un único commit exclusivo de `main`. No integrar, rebasar ni hacer cherry-pick directo.
- PR #2 está cerrado y fusionado (merge `478c6ddc676221e4c07b8c5780f127bc5a9e749e`). No hay PR abierto para esta rama; no se crea uno duplicado.
- La rama sigue sin protección (`protected=false`). Required checks y protección necesitan configuración administrativa.
- La corrección de captura íntegra de stdout/stderr está en [4406bfe](https://github.com/Xero-29/CYBER_AI/commit/4406bfe4d8b030faeda68114f29e5db5a6377580). Los checks anteriores no validan el HEAD que resulte de este corte.
- No hay checkout local del repositorio en este entorno; no se afirma ejecución local.

## Corrección implementada

- Hallazgo: `_validate_manifest()` recorría el conjunto creciente de rutas por cada entrada para detectar prefijos archivo/directorio. Con el límite permitido de 50.000 archivos, el trabajo podía crecer cuadráticamente y consumir CPU al verificar un manifiesto no confiable.
- Corrección: se elimina el escaneo repetido. Las colisiones exactas se rechazan al recolectar; las colisiones de prefijo, archivo/directorio, mayúsculas/minúsculas y Unicode se validan en el recorrido único posterior de `_validate_portable_file_paths()`.
- Regresión: se comprueba que los conflictos archivo/directorio se rechacen independientemente del orden de las rutas; se conserva la prueba de conjuntos grandes y colisiones Unicode/case-fold.
- Documentación actualizada en `docs/BACKUP_RESTORE_SECURITY.md`. La corrección de rendimiento no cambia el esquema ni relaja la validación de rutas.
- No se modificó `main`, no se hizo merge/rebase/force-push y PR #2 no se alteró.

## Pendiente de validación y operación

- Ejecutar Python Tests y Docker Sandbox sobre el nuevo SHA exacto; ambos deben concluir `completed/success` y todos los jobs/steps deben terminar correctamente.
- Backups: cifrado, KMS/HSM, custodia/rotación de claves, WORM/offsite y simulacros reales de restauración/DR.
- Plataforma: ACL NTFS y Job Objects; cgroups/namespaces o microVM con pruebas de escape; gateway de egress con DNS pinning.
- Operación: RBAC/IdP/MFA, branch protection/required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; siguen pendientes fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

---

# Estado vigente — 2026-11-27 (captura fail-closed de salida de adaptadores)

> Registro de este corte. El commit documental cambia el HEAD y exige validar ese SHA exacto en ambos workflows.

## Estado del repositorio

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD de implementación inspeccionado: `4406bfe4d8b030faeda68114f29e5db5a6377580`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- Comparación exacta: **474 commits exclusivos de esta rama y 576 exclusivos de `main`**; ancestro común: `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No existe un único commit exclusivo de `main`: el historial contiene 576 commits desde el ancestro común. El HEAD actual de `main` documenta el perfil secuencial del ThinkPad E440, pero no es el único cambio pendiente. No integrar, rebasar ni hacer cherry-pick directo.
- PR #2 está cerrado y fusionado; merge commit `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No existe PR abierto asociado a esta rama y no se crea uno duplicado.
- GitHub informa `protected=false` para la rama. La protección y los required checks requieren configuración administrativa.
- Para el commit de implementación `4406bfe`, Python Tests [46028092241](https://github.com/Xero-29/CYBER_AI/actions/runs/46028092241) estaba `pending` y Docker Sandbox [46028092285](https://github.com/Xero-29/CYBER_AI/actions/runs/46028092285) `in_progress`. Ninguno se considera éxito ni valida el nuevo commit documental.
- No hay checkout local del repositorio en este entorno; no se afirma ejecución local de las pruebas.

## Corrección implementada

- Hallazgo: el lector de stdout/stderr de `tool_adapters.py` solo capturaba `OSError` y `ValueError`. Una excepción de otra clase (por ejemplo `RuntimeError` de un wrapper) o un bloque de tipo no válido podía terminar el hilo sin registrar el fallo y dejar evidencia parcial sin invalidar.
- Corrección en commit [4406bfe](https://github.com/Xero-29/CYBER_AI/commit/4406bfe4d8b030faeda68114f29e5db5a6377580): el lector captura cualquier `Exception`, marca el stream como fallido y no conserva el mensaje de excepción, que podría contener datos sensibles. La ejecución falla cerrada si no se completan ambos streams.
- Regresión en `tests/test_tool_adapters.py`: verifica errores `OSError`, `RuntimeError` y bloques no binarios. `process_isolation.py` ya tenía captura amplia de errores de lectura y su propia regresión.
- No se modificó `main`, no se hizo merge/rebase/force-push y PR #2 no se alteró.

## Pendiente de validación y operación

- Ejecutar Python Tests y Docker Sandbox sobre el HEAD documental resultante; exigir ambos workflows `completed/success` y revisar todos sus jobs/steps.
- Backups: cifrado, KMS/HSM, custodia/rotación de claves, WORM/offsite y simulacros reales de restauración/DR.
- Plataforma: ACL NTFS y Job Objects; cgroups/namespaces o microVM con pruebas de escape; gateway de egress con DNS pinning.
- Operación: RBAC/IdP/MFA, branch protection/required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; siguen pendientes fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

---

# Estado vigente — 2026-11-27 (integridad de captura de adaptadores y ledger)

> Registro de este corte; los checks del nuevo HEAD deben concluir antes de declarar validación.

- HEAD antes del cambio: `6ec8cce751102c1ae3800fedf9f37cee542dfadc`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- La comparación sigue siendo `codex/security-integrity-audit` 473 commits adelante y 576 detrás de `main`, con ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No existe un solo commit exclusivo de `main`; son 576. No integrar ni reescribir el historial.
- PR #2 sigue cerrado y fusionado (merge `478c6ddc676221e4c07b8c5780f127bc5a9e749e`). No hay PR abierto para esta rama y no se crea uno duplicado.
- Python Tests [46024203009](https://github.com/Xero-29/CYBER_AI/actions/runs/46024203009) y Docker Sandbox [46024202889](https://github.com/Xero-29/CYBER_AI/actions/runs/46024202889) estaban `in_progress` sobre `6ec8cce`; no validan el HEAD posterior.
- Hallazgo adicional: `tool_adapters.py` mantenía un drenaje de stdout/stderr independiente de `process_isolation.py`. También ignoraba errores de lectura y podía devolver evidencia `completed` con contadores parciales. El ledger no exigía una señal explícita de captura completa.
- Corrección: los dos lectores deben terminar sin error; los errores de lectura, lectores bloqueados y lectores no creados invalidan la ejecución. La salida por encima del límite total declara captura incompleta; el truncamiento de almacenamiento por stream sigue diferenciándose del drenaje completo. El adaptador devuelve `output_capture_complete` y el executor/ledger exige `true` además de los flags de truncamiento en todos los caminos de éxito.
- Regresiones: fallo sintético de lectura en el adaptador, indicador de captura completa en el proceso, salida truncada vs. límite total y rechazo de evidencia con captura incompleta en el ledger.
- Documentación: actualizado `docs/EXECUTION_LEDGER.md`. No hay checkout local en este entorno; el intento de clonación no pudo resolver GitHub. No se afirma ejecución local.
- No se modificó `main`, no se hizo merge/rebase/force-push y no se alteró PR #2.

## Pendiente

- Ejecutar Python Tests y Docker Sandbox sobre el nuevo SHA exacto y comprobar todos los jobs `completed/success`.
- Mantener como bloqueos externos: cifrado/KMS/HSM y backups WORM/offsite/DR; ACL NTFS y Job Objects; cgroups/namespaces o microVM; DNS pinning/egress gateway; RBAC/IdP/MFA; branch protection/required checks; observabilidad central y soak tests; validación independiente de la biblioteca.

---

# Estado vigente — 2026-11-27 (captura íntegra de salida de procesos)

> Registro de este corte. La evidencia de CI se atribuye exclusivamente al SHA exacto ejecutado.

## Estado del repositorio antes del cambio

- Repositorio: `Xero-29/CYBER_AI`; rama de trabajo: `codex/security-integrity-audit`.
- HEAD inspeccionado: `2dd37c48b9f36d69bc7279cd349b526d65f3f630`; `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- Ancestro común: `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. Comparación exacta: **472 commits exclusivos de la rama y 576 exclusivos de `main`**. La API de comparación devuelve como máximo 250 commits en su colección, pero sus contadores `ahead_by=472` y `behind_by=576` confirman la divergencia completa. No hay un único commit exclusivo de `main`; no hacer merge, rebase ni cherry-pick directo.
- PR #2 está cerrado y fusionado desde 2026-11-17; merge commit `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No se crea un PR duplicado.
- No existe PR abierto asociado a esta rama. Los PRs #17, #18 y #20–#28 son ramas independientes y no se modifican aquí.
- GitHub informa `protected=false` para la rama. La configuración de protección/required checks sigue siendo administrativa.
- Antes de este cambio, Python Tests [46021850791](https://github.com/Xero-29/CYBER_AI/actions/runs/46021850791) y Docker Sandbox [46021850732](https://github.com/Xero-29/CYBER_AI/actions/runs/46021850732) estaban `in_progress` para `2dd37c4`; no son evidencia para el nuevo HEAD. Runs anteriores del mismo corte terminaron cancelados por commits posteriores.
- No hay checkout local del repositorio en este entorno; no se afirma ejecución local de la suite.
- No se modificó `main`, no se hizo merge/rebase/force-push y no se alteró PR #2.

## Corrección implementada en este corte

- `process_isolation.py`: los lectores concurrentes de stdout/stderr ya no silencian errores de lectura. Si falla la lectura/cierre de un stream o un lector permanece bloqueado después de la limpieza, la ejecución falla con `ProcessIsolationError` en vez de devolver hashes/bytes parciales como evidencia completa.
- Añade `output_capture_complete: true` únicamente a los resultados que completaron ambos streams sin errores.
- `tests/test_process_isolation.py`: añade una regresión con un stream simulado que falla al leer; la función debe rechazar la evidencia incompleta. La prueba de salida normal comprueba además el nuevo indicador.
- Resultado de CI para el nuevo SHA: pendiente de GitHub Actions; no se declara éxito antes de que ambos workflows concluyan.

## Pendiente real

- Confirmar Python Tests y Docker Sandbox en el HEAD nuevo, con todos los jobs `completed/success`.
- Backups: siguen sin cifrado; faltan KMS/HSM, custodia/rotación, WORM/offsite y simulacros reales RPO/RTO/restore.
- Windows: ACL NTFS y Job Objects no están implementados; la ejecución local no POSIX falla cerrada. Contención fuerte requiere cgroups/namespaces o microVM y pruebas de escape.
- Red: falta transporte con DNS pinning/egress gateway; por ahora se admiten IP literales autorizadas.
- Operación: RBAC/IdP/MFA, protección de rama y required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; fuentes primarias, licencias/procedencia, laboratorios reproducibles, datasets expertos y revisión independiente siguen pendientes.
- La rama no está lista para producción ni para integración con `main`.

---

# Estado vigente — 2026-11-27 (límites y enumeración segura de backups)

> Registro escrito antes de que terminen los workflows de este SHA. La evidencia de CI siempre se atribuye al SHA exacto ejecutado.

## Repositorio, ramas, PRs y workflows

- Repositorio: `Xero-29/CYBER_AI`; rama de trabajo: `codex/security-integrity-audit`.
- HEAD antes de este registro: `aa2502ebe8878c7e648535c1e125c693172f349d`. Este registro crea un nuevo SHA y exige volver a validar el HEAD resultante.
- `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`; ancestro común: `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`.
- Divergencia antes de este registro: **471 commits exclusivos de esta rama y 576 exclusivos de `main`**. No existe un único commit exclusivo de `main`; no hacer merge, rebase ni cherry-pick directo.
- PR #2 está cerrado y fusionado desde 2026-11-17; merge commit `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No se crea un PR duplicado.
- No existe un PR abierto asociado a `codex/security-integrity-audit`. Los PRs de conocimiento/experimentos #17, #18 y #20–#28 son ramas separadas; no se modifican desde esta rama.
- La rama de trabajo y `main` aparecen sin protección; la consulta de rulesets no devuelve reglas. Required checks y protección de rama requieren configuración administrativa.
- Python Tests [46021508936](https://github.com/Xero-29/CYBER_AI/actions/runs/46021508936) y Docker Sandbox [46021508896](https://github.com/Xero-29/CYBER_AI/actions/runs/46021508896) estaban `in_progress` para `09ee130`; este registro los supersede. No se consideran evidencia del SHA que resulte.
- En `7fc7254` ambos workflows anteriores terminaron cancelled durante `Run complete local verification`; no hay un resultado success reutilizable.
- No hay checkout local del repositorio en este entorno. No se afirma ejecución local de `verify.sh` ni de la suite.
- No se modificó `main`, no se hizo merge/rebase/force-push y no se alteró PR #2.

## Correcciones implementadas en este corte

- `data_backup.py`: se compara la identidad completa de la ruta del árbol de datos antes y después de `resolve(strict=True)`; un cambio durante la resolución falla cerrado.
- Portabilidad: las colisiones se detectan tras `casefold()` y normalización Unicode NFD; se rechazan nombres canónicamente equivalentes aunque tengan secuencias Unicode distintas.
- Límite de recursos: creación, verificación y restauración imponen un máximo agregado de **50 GiB**. Las copias normales se detienen al consumir el presupuesto restante; SQLite comprueba `page_count × page_size` antes del snapshot y vuelve a comprobar el tamaño generado.
- Enumeración: se limita cada árbol a **100.000 entradas**, se limita el número real de archivos verificados y todos los recorridos `os.walk` convierten errores de enumeración en errores de backup; no se acepta una copia parcial por directorios inaccesibles.
- Permisos POSIX: además de excluir grupo/otros, los directorios deben ser recorribles/legibles por el propietario y los archivos legibles por el propietario.
- `secret_redaction.py`: `client_secret` y `clientSecret` se tratan como claves sensibles durante la redacción estructurada; se añade regresión anidada para impedir que credenciales OAuth queden expuestas.
- Regresiones añadidas: alias Unicode de archivos/directorios, sustitución de ruta durante `resolve`, límites agregados de bytes, presupuesto SQLite, directorios privados no legibles, errores de enumeración y límites de entradas. El caso de directorio no legible admite el rechazo por permisos o por fallo de recorrido, según los privilegios del runner.
- Documentación actualizada en `docs/BACKUP_RESTORE_SECURITY.md`.
- Commits de implementación: [ff7fa15](https://github.com/Xero-29/CYBER_AI/commit/ff7fa158ac4a7e5891d90775b13ea40673e265b4), [cb9e4fc](https://github.com/Xero-29/CYBER_AI/commit/cb9e4fc1256c9350cb7d2b111bef9d84b03949f5), [7869093](https://github.com/Xero-29/CYBER_AI/commit/7869093214c679ea2904be7376fc4a688830a5d8), [239eef8](https://github.com/Xero-29/CYBER_AI/commit/239eef8e9d1fcac1dd1978ca189ace4760a7a33a), [c0deda2](https://github.com/Xero-29/CYBER_AI/commit/c0deda27a92a1c2f7fbb246817abd69ad934ea54), [aa2502e](https://github.com/Xero-29/CYBER_AI/commit/aa2502ebe8878c7e648535c1e125c693172f349d).

## Pendiente real

- Ejecutar Python Tests y Docker Sandbox completos sobre el SHA posterior a este registro; no se declara CI verde hasta que ambos concluyan `completed/success`.
- El backup no está cifrado (`encrypted: false`); HMAC no aporta confidencialidad. Siguen pendientes KMS/HSM, custodia/rotación de claves, cifrado, WORM/offsite y simulacros reales RPO/RTO/restore.
- ACL NTFS/Windows, Job Objects, contención cgroups/namespaces o microVM y egress gateway con DNS pinning requieren implementación/validación específica de plataforma e infraestructura.
- Faltan RBAC/IdP/MFA, protección de rama y required checks, observabilidad central, pruebas de carga/soak y revisión independiente.
- Biblioteca: 48 áreas, 0 `expert_ready`; fuentes primarias, licencias/procedencia, laboratorios reproducibles, datasets expertos y revisión independiente siguen siendo evidencia pendiente.
- No está listo para producción ni para la validación final del usuario mientras CI no esté verde y las pruebas/decisiones externas sigan abiertas.

---
# Registro histórico — 2026-11-26 (quiescencia API y rutas portables de backup)

> Ningún estado pending, in_progress o cancelled equivale a éxito. La evidencia CI se atribuye únicamente al SHA exacto que ejecutó.

## Repositorio, ramas, PRs y workflows

- Repositorio: Xero-29/CYBER_AI; rama de trabajo: codex/security-integrity-audit.
- HEAD antes de este registro: c03a34baca6a8926f6f43e5824eb3687b6f85187. Este registro añade un commit documental; los workflows deben validar el nuevo SHA que resulte.
- main: 658a565acd0a5568bb56a1a7482f44260cd9efd1; ancestro común: cae816d6037b56f017c2fbdbb3e98ef00df58c1d.
- Comparación exacta antes de este registro: **463 commits exclusivos de esta rama y 576 exclusivos de main**. No existe un único commit exclusivo de main; el grafo contiene 576 commits desde el ancestro común. No hacer merge, rebase ni cherry-pick directo. Se preservan los cambios de main, incluidos 387104756d0f8307c39a46a1ea2df07671bd81c9, 554ec1cdd45de3bb0e0f24156b0a9a8ac19193da y 658a565acd0a5568bb56a1a7482f44260cd9efd1.
- PR #2 está **cerrado y fusionado**; merge commit 478c6ddc676221e4c07b8c5780f127bc5a9e749e. Su head era cae816d6037b56f017c2fbdbb3e98ef00df58c1d. No se crea un PR duplicado.
- No existe un PR abierto asociado a codex/security-integrity-audit. Siguen abiertos, entre otros, los PRs de conocimiento #17, #18 y #20–#27; #21–#27 forman una cadena separada. No se modifica ni duplica ese trabajo.
- GitHub informa protected=false para la rama y la consulta de rulesets devuelve una lista vacía. La rama no tiene protección/required checks configurados; habilitarlos requiere una decisión administrativa. El endpoint de detalle de protección no está accesible para esta integración.
- Python Tests [45860830923](https://github.com/Xero-29/CYBER_AI/actions/runs/45860830923) y Docker Sandbox [45860830917](https://github.com/Xero-29/CYBER_AI/actions/runs/45860830917) estaban pending sobre c03a34b; este commit documental los supersede. Los runs [45860813911](https://github.com/Xero-29/CYBER_AI/actions/runs/45860813911) y [45860813899](https://github.com/Xero-29/CYBER_AI/actions/runs/45860813899) de 737ae9a terminaron cancelled. Los runs [45860473187](https://github.com/Xero-29/CYBER_AI/actions/runs/45860473187) y [45860473422](https://github.com/Xero-29/CYBER_AI/actions/runs/45860473422) de 18bdc91 seguían in_progress y serán superseded; no se reutiliza ninguno como evidencia del nuevo HEAD.
- No hay checkout local del repositorio en este entorno y git ls-remote no pudo resolver github.com. No se afirma ejecución local de verify.sh ni de la suite.
- No se modificó main, no se hizo merge/rebase/force-push y no se alteró PR #2.

## Correcciones implementadas en este corte

- data_backup.py: create_backup() ahora exige confirm_quiesced=True como booleano explícito en la API, no solo en la CLI. La CLI pasa la confirmación únicamente después de recibir --confirm-quiesced. Esto evita que una llamada programática omita accidentalmente la precondición de escritores detenidos.
- Rutas de backup: _safe_relative() rechaza caracteres de Alternate Data Streams de Windows, nombres de dispositivos reservados, caracteres de control, componentes con punto/espacio final y longitudes de componente no portables.
- Portabilidad estructural: la creación y verificación del backup rechazan colisiones case-insensitive de archivos, directorios con grafía distinta que se fusionarían en Windows y conflictos archivo/directorio. La validación usa conjuntos de prefijos, con coste lineal respecto al número de rutas y su profundidad, no comparaciones cuadráticas entre todos los archivos.
- Regresiones añadidas en tests/test_data_backup.py: confirmación API estricta, nombres reservados, caracteres inválidos, colisiones por case-fold de archivos/directorios, conflictos archivo/directorio y un manifiesto sintético de 5.000 rutas; se conserva la cobertura de hashes, firmas, SQLite, symlinks y restauración.
- Documentación actualizada en docs/BACKUP_RESTORE_SECURITY.md para reflejar el nuevo contrato de API y la política de rutas portables.
- Commits de este corte: [554dab7](https://github.com/Xero-29/CYBER_AI/commit/554dab72c602955b6761f489faf4476a96d9c9a4), [0857c39](https://github.com/Xero-29/CYBER_AI/commit/0857c3950395b009dc7511267cd0e6a1ec411cfc), [38ece35](https://github.com/Xero-29/CYBER_AI/commit/38ece3567fb4e2206ada2a7d904fbd214359ca6a), [3173f2d](https://github.com/Xero-29/CYBER_AI/commit/3173f2dde77228139ca3102da141c6e3f5cacd93), [8b95779](https://github.com/Xero-29/CYBER_AI/commit/8b95779b3e0c8905ab45f630e5ba1e3e16d7cf11), [3bf3678](https://github.com/Xero-29/CYBER_AI/commit/3bf367824ee5caf7b655bed627e2288f302a490c), [737ae9a](https://github.com/Xero-29/CYBER_AI/commit/737ae9a3f21d7c25de92ff3e597946e8875b3b52), [c03a34b](https://github.com/Xero-29/CYBER_AI/commit/c03a34baca6a8926f6f43e5824eb3687b6f85187).

## Controles que ya estaban implementados y se mantienen

- Backups: snapshot SQLite, manifiesto firmado HMAC opcional solo con override explícito, hashes, apertura sin seguir symlinks, validación de árbol privado, fsync de archivos/directorios POSIX y publicación/restauración con preservación del directorio anterior.
- Ledger: SQLite con trusted_schema=OFF, secure_delete=ON, foreign_keys=ON, WAL y synchronous=FULL; cadena hash local y eventos de inicio/resultado.
- Proveedores IA: límites de solicitud/respuesta JSON de 16 MiB, rechazo de JSON no válido y transporte con política de redirecciones restringida.
- Ejecución de herramientas: allowlist HMAC, huella del binario/objetivo, salida acotada, entorno mínimo, grupos POSIX y sandbox Docker con --network=none, --read-only, --cap-drop=ALL, no-new-privileges, límites de procesos/memoria/CPU e imagen fijada por ID.
- Autorización de red: deny-by-default, permiso exacto por IP literal/acción/ID/ticket/expiración, sin dominios hasta disponer de DNS pinning.

## Validación y límites pendientes

- El nuevo HEAD necesita Python Tests y Docker Sandbox completos sobre el SHA exacto, incluidas las dos pasadas de verify.sh, los locks de dependencias, SBOM CycloneDX/provenance y Ruff dentro del contenedor. No se declara CI verde hasta que ambos workflows concluyan en success.
- El backup no está cifrado (encrypted: false); HMAC no da confidencialidad. Faltan KMS/HSM, custodia y rotación de claves, cifrado, WORM/offsite y simulacros RPO/RTO.
- La quiescencia sigue siendo una atestación del operador: el sistema no puede demostrar que todos los escritores externos estén detenidos. Restauración en host limpio, pérdida de clave, disco lleno, corrupción y caída de almacenamiento requieren pruebas reales.
- POSIX process groups no contienen descendientes que escapen con setsid/setpgid; faltan cgroups/namespaces o microVM. Windows requiere Job Objects y validación ACL NTFS. La consulta de protección de rama tampoco puede configurarse desde este flujo.
- El runner host no impone egress; falta gateway con DNS pinning y política de salida. Faltan RBAC/IdP/MFA, observabilidad central, pruebas de carga/soak/fallo físico y revisión independiente.
- Biblioteca: 48 áreas, 0 expert_ready, 48 foundation_draft; no promover sin fuentes primarias leídas, licencias/procedencia, claims trazables, laboratorios reproducibles, datasets expertos y revisión independiente.

**Conclusión:** el contrato de backup por API, la portabilidad estructural de rutas y la escalabilidad del validador quedan reforzados con regresiones. La rama sigue divergida de main y sin PR propio; CI del nuevo HEAD aún debe completarse. No está lista para la validación final del usuario ni para producción.

---
# Estado vigente — 2026-11-24 (corte de seguridad y persistencia)

> Cada resultado CI se atribuye al SHA exacto ejecutado. Los commits documentales posteriores requieren su propia validación.

## Repositorio, ramas y PRs

- Repositorio: `Xero-29/CYBER_AI`; rama: `codex/security-integrity-audit`.
- HEAD de código/documentación antes de este registro: `32d32ce0dd313ec77fa7e8951cad3ae774f41df3`. Este registro cambia el HEAD y vuelve a disparar ambos workflows.
- `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`; ancestro común: `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`.
- Divergencia exacta antes de este registro: **362 commits exclusivos de la rama y 576 exclusivos de `main`**. No hay base segura para merge/rebase directo.
- Se preservan los commits recientes de `main`: `387104756d0f8307c39a46a1ea2df07671bd81c9` (bucle metacognitivo), `554ec1cdd45de3bb0e0f24156b0a9a8ac19193da` (perfil secuencial de modelos) y `658a565acd0a5568bb56a1a7482f44260cd9efd1` (perfil de hardware). No existe un único commit exclusivo de `main` en el grafo completo: hay 576 desde el ancestro común.
- PR #2: **cerrado y fusionado**, merge `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No se crea un PR duplicado.
- PR #17: abierto, Draft; head `da589efa5a46fb496c1c02c58fda717ddba604d0`; Python Tests y Docker Sandbox concluyeron success.
- PR #18: abierto, Draft y apilado sobre #17; head `888ac5863eea9554202f9dd66baf6024344e1200`. Unit tests y Windows allowlist smoke pasan, pero las matrices Foundations Python 3.11/3.12/3.13 fallan porque el runner difiere de `results.json` comprometido ([run 44803535878](https://github.com/Xero-29/CYBER_AI/actions/runs/44803535878)). No integrar hasta reconciliar evidencia reproducible.
- PR #20: abierto, Draft, rama `feature/metacognitive-knowledge-access`, head `2eabd925cf8cc01433b3d7fea324dcc5e43d7257`, base `main`. Python Tests y Docker Sandbox fallan ([45239646872](https://github.com/Xero-29/CYBER_AI/actions/runs/45239646872), [45239646954](https://github.com/Xero-29/CYBER_AI/actions/runs/45239646954)): dos regresiones en `tests/test_ollama_embedding_compatibility.py` esperan un `ProxyHandler` para localhost/loopback y reciben cero. Es una rama separada; no se modificó.
- No hay PR abierto asociado a `codex/security-integrity-audit`. No se ejecutó merge, rebase, cherry-pick, force-push ni escritura en `main`. Cualquier reconciliación debe hacerse en rama separada y con revisión de tres vías.

## Correcciones implementadas

- `web_research.load_sources()` rechaza claves JSON duplicadas en cualquier nivel y constantes no estándar `NaN`/`Infinity`; evita interpretaciones ambiguas de la política de dominios confiables.
- La CLI de investigación web rechaza `--max-results` fuera de 1–10; ya no recorta silenciosamente valores negativos o excesivos.
- `safe_io.atomic_write_text()` rechaza en POSIX modos que concedan permisos a grupo/otros o bits de ejecución, incluso si el llamador los solicita explícitamente. Los usos internos encontrados emplean el modo privado predeterminado o `0600`.
- Regresiones para claves JSON duplicadas en raíz/objetos anidados, valores no finitos, límites CLI 0/11/-1 y modos POSIX `0640`, `0644`, `0700`, `0755`. Se comprueba que no se cree el archivo ante un modo inseguro.
- Documentación actualizada en `docs/WEB_RESEARCH_EGRESS.md` y `docs/SECURE_FILE_OUTPUTS.md`.
- Commits: [87167cc](https://github.com/Xero-29/CYBER_AI/commit/87167cc22c3956f5514498e48b53d347a04e9cd7), [2cdb492](https://github.com/Xero-29/CYBER_AI/commit/2cdb492c9268190ec13de66d918e609ab3229f49), [854d8fd](https://github.com/Xero-29/CYBER_AI/commit/854d8fd435deb5558968cbc72a76a71ce9abde87), [b26386c](https://github.com/Xero-29/CYBER_AI/commit/b26386c33d886e3304ba39daa68ecd534e64cad3), [f2f85c1](https://github.com/Xero-29/CYBER_AI/commit/f2f85c1edb5946135678be7a3220bc2d166eaeb5), [726d8a3](https://github.com/Xero-29/CYBER_AI/commit/726d8a375d1598c55342bada1bb03011cf900545), [32d32ce](https://github.com/Xero-29/CYBER_AI/commit/32d32ce0dd313ec77fa7e8951cad3ae774f41df3).

## CI y evidencia

- En el HEAD exacto `32d32ce0dd313ec77fa7e8951cad3ae774f41df3`: Python Tests [45414075079](https://github.com/Xero-29/CYBER_AI/actions/runs/45414075079) y Docker Sandbox [45414074990](https://github.com/Xero-29/CYBER_AI/actions/runs/45414074990), ambos **completed/success**.
- Ambos jobs ejecutaron **747 pruebas, 4 omitidas**. Python completó verificación base y con extractores documentales; Docker completó build, verificación y Ruff dentro del contenedor.
- SBOM/provenance artifact [14930107760](https://github.com/Xero-29/CYBER_AI/actions/runs/45414075079/artifacts/14930107760): tres CycloneDX con 9/8/9 componentes para core/sandbox/documentos. Evidencia sandbox [14930467281](https://github.com/Xero-29/CYBER_AI/actions/runs/45414074990).
- La evidencia del adaptador conserva `network_isolation_enforced=false`; el comando Docker aplica `--network=none`, pero el campo falso impide presentar el ledger como demostración de aislamiento de red del host. No se eleva ese indicador a “enforced”.
- Este commit de estado dispara nuevos workflows. No se reutilizan los resultados de `32d32ce` para el SHA que se cree ahora; hay que consultar ambos runs del HEAD resultante.
- No hay checkout local del repositorio en este entorno; no se afirma ejecución local de `verify.sh`.

## Pendiente real

- Verificar Python Tests y Docker Sandbox del HEAD de este registro y revisar sus logs/artefactos.
- Reconciliar la divergencia únicamente en rama independiente, preservando los 576 commits exclusivos de `main`; no hacer integración automática.
- Resolver las fallas de reproducibilidad de PR #18 y las dos pruebas de proxy/loopback de PR #20 en sus respectivas ramas antes de integrarlas; no duplicar su trabajo en esta rama.
- Biblioteca: 48 áreas, 0 `expert_ready`, 48 `foundation_draft`. Faltan fuentes primarias leídas, licencias verificadas, trazabilidad claim-to-source, laboratorios reproducibles, datasets expertos y revisión independiente.
- Aislamiento host: el grupo POSIX no impide que descendientes escapen con `setsid/setpgid`; faltan cgroups/namespaces o microVM. Windows requiere Job Objects y validación de ACL. El runner host no impone egress.
- Operación externa: gateway con DNS pinning y política de egress demostrada, KMS/HSM y rotación, RBAC/IdP/MFA, cifrado y backups WORM/offsite, restauración DR con RPO/RTO, observabilidad central, pruebas de carga/soak/fallo físico y validación de proveedores reales.

**Conclusión:** el endurecimiento de investigación web y escritura atómica tiene regresiones y dos workflows exitosos sobre `32d32ce`. La divergencia, la biblioteca y el aislamiento/operación siguen abiertos. El proyecto todavía no está listo para la validación final del usuario.

---

# Registro histórico — 2026-11-23 (auditoría incremental)

> Estado de la rama de trabajo. La evidencia de CI siempre se vincula al SHA exacto; un resultado de otro commit no se reutiliza.

## Repositorio, ramas y PRs

- Repositorio: `Xero-29/CYBER_AI`; rama de trabajo: `codex/security-integrity-audit`.
- HEAD de código/pruebas: `fbc4e0df1ed57331245b9d434b90800cb9d1c270`; HEAD documental actual antes de este registro: `565314e874e77cb1fa96c4bdeb3f20644042c080` (dos commits de estado sin cambios de código).
- `main`: `658a565acd0a5568bb56a1a7482f44260cd9efd1`; ancestro común: `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`.
- Comparación exacta antes de este registro: **353 commits exclusivos de la rama y 576 exclusivos de `main`**. Este commit documental elevará la rama a 354 exclusivos; no hay base segura para merge/rebase directo.
- No existe un único commit exclusivo de `main` en el grafo completo: son 576 desde el ancestro común. La secuencia reciente que debe preservarse es `387104756d0f8307c39a46a1ea2df07671bd81c9` (bucle metacognitivo), `554ec1cdd45de3bb0e0f24156b0a9a8ac19193da` (perfil de modelos) y `658a565acd0a5568bb56a1a7482f44260cd9efd1` (perfil de hardware). No se copió ni descartó ninguno.
- PR #2 está **cerrado y fusionado**; merge commit `478c6ddc676221e4c07b8c5780f127bc5a9e749e`. No se crea PR duplicado.
- No hay PR abierto para esta rama. PR #17 sigue abierto; los runs asociados consultados son Python tests [44795901916](https://github.com/Xero-29/CYBER_AI/actions/runs/44795901916) y Docker sandbox [44795901820](https://github.com/Xero-29/CYBER_AI/actions/runs/44795901820), ambos success. PR #18 sigue abierto y apilado sobre #17, HEAD `888ac5863eea9554202f9dd66baf6024344e1200`; no se encontraron runs para ese HEAD. El último run conocido de #18 corresponde al SHA anterior `2ea257bdf75ce53905299e2571b8b5ea6d82b705`, no al actual.
- PR #11/#12 cubren locks/SBOM y reconciliación de activos; #13/#14/#18 cubren biblioteca. Se conservaron sin cambios. No se ejecutó merge, rebase, cherry-pick, force-push ni escritura en `main`.
- La protección de rama no pudo verificarse con los permisos/endpoints disponibles; no se afirma que esté configurada.

## Correcciones de seguridad y durabilidad

- `web_research.py`: consulta validada antes de cargar política o contactar proveedores; texto no vacío, máximo 1.000 caracteres, rechazo de controles C0/C1 antes de recortar espacios; `max_results` entero estricto 1–20; `include_untrusted` booleano real. URLs de resultados limitadas a 4.096 caracteres y sin controles.
- `load_sources()` ya no usa `Path.read_text()` sobre la política de confianza: lee con `safe_io.read_regular_file`, comprueba identidad/tipo, rechaza symlinks/puntos de reanálisis y hardlinks en POSIX, y limita el JSON a 1 MB.
- `safe_io.atomic_write_text()`: en POSIX publica el archivo con `os.replace` relativo a un descriptor de directorio verificado y sincroniza el directorio padre después de sincronizar el contenido. La publicación falla si no se puede confirmar la sincronización; Windows sigue sin ACL verificadas.
- Regresiones nuevas: consultas/URLs malformadas y grandes, controles C0/C1 al inicio/interior/final, política de confianza enlazada/FIFO/sobredimensionada y fsync del directorio con rename relativo a `dir_fd`.
- Documentación actualizada en `docs/WEB_RESEARCH_EGRESS.md` y `docs/SECURE_FILE_OUTPUTS.md`.
- Commits de código: [3577933](https://github.com/Xero-29/CYBER_AI/commit/357793381efd0410af2958a23a0b738417d539f8), [42d428b](https://github.com/Xero-29/CYBER_AI/commit/42d428bd843230c7d2b26ba9ced0987707ae35a6), [e3dae9d](https://github.com/Xero-29/CYBER_AI/commit/e3dae9dd94075de620cd834910a0f197083087b7), [9d7cf32](https://github.com/Xero-29/CYBER_AI/commit/9d7cf32d234c73357dc218c71b7bd63ed907b510), [c4e01f8](https://github.com/Xero-29/CYBER_AI/commit/c4e01f895d8d8f85933202913f8c7a28d5ba82d4), [5801af0](https://github.com/Xero-29/CYBER_AI/commit/5801af031d27331b7711683e7ea3bf7ed56ff310).
- Commits de regresiones: [ab50b81](https://github.com/Xero-29/CYBER_AI/commit/ab50b815280bfbc5b4783b8f34caed57d17ee814), [3280ef5](https://github.com/Xero-29/CYBER_AI/commit/3280ef5271c4b963e634d3417b83fb9ebf5f4eb1), [c3644dc](https://github.com/Xero-29/CYBER_AI/commit/c3644dc338cf820e2976abae8e3c2ae5df2e29bc), [a72c1bb](https://github.com/Xero-29/CYBER_AI/commit/a72c1bb170f7854b76d83fa571dac094356c463a), [9a50403](https://github.com/Xero-29/CYBER_AI/commit/9a5040372c857af0e2807b4bba60d1480884aeb1), [fbc4e0d](https://github.com/Xero-29/CYBER_AI/commit/fbc4e0df1ed57331245b9d434b90800cb9d1c270).
- Commits documentales: [8c940c9](https://github.com/Xero-29/CYBER_AI/commit/8c940c912692f7d6608efac174312a5c62867537), [c202572](https://github.com/Xero-29/CYBER_AI/commit/c202572d9c6317cd7aa8d58128c8034cf2c41435), [51a143e](https://github.com/Xero-29/CYBER_AI/commit/51a143e8a605fea4a96ed4298f4ab512e7115b15), [2b55510](https://github.com/Xero-29/CYBER_AI/commit/2b555106dd28421339baaea3c63671dde33c0724).

## CI, SBOM y evidencia exacta

- En el HEAD `fbc4e0df1ed57331245b9d434b90800cb9d1c270`, **Python tests** [45212327951](https://github.com/Xero-29/CYBER_AI/actions/runs/45212327951) terminó **success**; job `unit-tests`, **744 tests, 4 skipped**, incluyendo verificación de locks y generación de SBOM.
- En el mismo SHA, **Docker sandbox** [45212327718](https://github.com/Xero-29/CYBER_AI/actions/runs/45212327718) terminó **success**; job `sandbox-smoke`, **744 tests, 4 skipped**, Ruff terminó con código 0 y la evidencia se subió.
- SBOM/provenance artifact [14837780058](https://github.com/Xero-29/CYBER_AI/actions/runs/45212327951) contiene tres CycloneDX 1.5: core (9 componentes), sandbox (8) y documentos (9), sin PURLs duplicados en cada SBOM. Los tres manifiestos de artefactos enlazan hashes de wheels con sus respectivos locks; provenance identifica el commit `fbc4e0d` y el run `45212327951`.
- Evidencia sandbox artifact [14837475478](https://github.com/Xero-29/CYBER_AI/actions/runs/45212327718) contiene ledger SQLite (2 eventos start/completed enlazados por hash) y evidencia Ruff. El ejecutable Ruff figura aprobado por allowlist firmada. La evidencia del adaptador indica `network_isolation_enforced=false`; el workflow ejecutó el contenedor con `--network=none`, pero eso no demuestra aislamiento de red de procesos ejecutados directamente en el host.
- El HEAD documental `136d55cb96362e3aceb09bd55603d7a54a4006a9` también quedó validado: Python tests [45212740299](https://github.com/Xero-29/CYBER_AI/actions/runs/45212740299) y Docker sandbox [45212740665](https://github.com/Xero-29/CYBER_AI/actions/runs/45212740665), ambos **completed/success** sobre ese SHA; cada job registró 744 tests y 4 skipped.
- Artefactos del HEAD `136d55`: SBOM/provenance [14836558131](https://github.com/Xero-29/CYBER_AI/actions/runs/45212740299) y evidencia sandbox [14837151793](https://github.com/Xero-29/CYBER_AI/actions/runs/45212740665). La provenance identifica el commit exacto. Los tres SBOM CycloneDX 1.5 contienen 9/8/9 componentes y no tienen PURLs duplicados; los manifiestos enlazan 9/8/9 wheels con los hashes de los locks. La evidencia incluye ledger de dos eventos con cadena enlazada y Ruff aprobado por allowlist.
- El HEAD documental `565314e874e77cb1fa96c4bdeb3f20644042c080` también pasó sus checks exactos: Python tests [45213005278](https://github.com/Xero-29/CYBER_AI/actions/runs/45213005278) y Docker sandbox [45213004957](https://github.com/Xero-29/CYBER_AI/actions/runs/45213004957), ambos **completed/success**; los jobs reportaron 744 tests y 4 skipped.
- Artefactos del HEAD `565314`: SBOM/provenance [14836388359](https://github.com/Xero-29/CYBER_AI/actions/runs/45213005278) y evidencia sandbox [14837600344](https://github.com/Xero-29/CYBER_AI/actions/runs/45213004957). La provenance enlaza el SHA exacto; el ejecutable Ruff figura aprobado por allowlist y la evidencia conserva la cadena del ledger.
- Este nuevo commit documental vuelve a disparar workflows; **no se declara CI verde para su SHA hasta consultar sus propios runs**.
- No hay checkout local de este repositorio en el entorno; no se afirma que se ejecutara `verify.sh` localmente.

## Pendiente real

- Verificar Python tests y Docker sandbox sobre el nuevo HEAD documental; revisar logs/artefactos de ese SHA.
- Reconciliar la divergencia únicamente en una rama separada con revisión de tres vías; preservar los 576 commits exclusivos de `main`, en particular `3871047`, `554ec1c` y `658a565`. No integrar directamente los 351/576 commits.
- La biblioteca sigue en **48 áreas, 0 expert_ready y 48 foundation_draft**. Faltan lectura de fuentes primarias, licencias verificadas, evidencia claim-to-source, laboratorios reproducibles, datasets expertos y revisión independiente firmada por canal confiable.
- Pendiente externo/operacional: gateway real con DNS pinning y egress controlado; Job Objects/ACL Windows y cgroups/namespaces o microVM; KMS/HSM, rotación y custodia; cifrado y backups WORM/offsite; RBAC/IdP/MFA; pruebas DR/RPO/RTO, carga y fallos físicos; proveedores reales y revisión disciplinar independiente.

**Conclusión:** el HEAD de código/pruebas `fbc4e0d` tiene Python y Docker CI exitosos y artefactos SBOM/evidencia revisados. El HEAD documental que genera este registro aún debe pasar sus propios checks. El proyecto no está listo para la validación final del usuario: quedan trabajo de ingeniería e integración que puede realizarse sin intervención externa. `main` permanece intacta.


# Estado de ingeniería y auditoría — 2026-11-21

**Repositorio:** \`Xero-29/CYBER_AI\`  
**Rama de trabajo:** \`codex/security-integrity-audit\`  
**HEAD de código antes de este registro:** \`dcfba05d15501cd597b012676d36ffec743bfe80\`  
**main verificado:** \`387104756d0f8307c39a46a1ea2df07671bd81c9\`  
**Ancestro común:** \`cae816d6037b56f017c2fbdbb3e98ef00df58c1d\`

## Estado de ramas e integración

- La comparación actual \`main...codex/security-integrity-audit\` está **divergida: 238 commits exclusivos de la rama y 574 exclusivos de main**. No es seguro integrar esta rama mediante un merge/rebase directo.
- Desde el corte anterior, \`main\` avanzó de \`9bab38f2092bcc46a0c1cf14eb3d79cdbba387ea\` a \`387104756d0f8307c39a46a1ea2df07671bd81c9\` con un commit nuevo: **\`feat: add metacognitive research loop\`**. Añade \`metacognition.py\`, \`researcher_agent.py\`, \`director.py\`, \`config/model_roles.json\`, documentación y pruebas. Se conserva íntegro; no se ha copiado ni descartado.
- Hay **un commit nuevo de main desde la revisión anterior**, pero no un único commit exclusivo de main en el grafo completo: desde el ancestro común hay 574 commits exclusivos de main.
- La rama separada \`codex/reconcile-main-security-audit-2026-11-18\` (HEAD \`c2a397caf36f2661b6f0307168a0a24eee2f6d38\`) está 2 commits por delante y 1 por detrás de main, con base común \`9bab38f2092bcc46a0c1cf14eb3d79cdbba387ea\`. Es un port selectivo de activos, no una reconciliación completa de la rama de auditoría. No se fusionó.
- PR #2 está **cerrado y fusionado** desde el 2026-11-17; HEAD de aquel PR \`cae816d6037b56f017c2fbdbb3e98ef00df58c1d\`, merge commit \`478c6ddc676221e4c07b8c5780f127bc5a9e749e\`. No representa el HEAD actual.
- PR #11, #12, #13, #14, #16, #17 y #18 siguen abiertos en draft. #11/#12 cubren locks, SBOM y portabilidad selectiva; #13/#14 la biblioteca; #16 la línea base de conocimiento; #17 reconcilia #11/#12 y #18 reconcilia #13/#14. PR #18 usa #17 como base. No hay PR abierto asociado a la rama actual y no se creó uno duplicado.
- No se ejecutó merge, rebase, cherry-pick, force-push ni escritura en \`main\`. La integración requiere una rama separada, revisión de conflictos de tres vías y pruebas de regresión de ambos lados.

## Correcciones implementadas en este corte

- **Redacción de secretos:** \`secret_redaction.py\` reconoce valores entrecomillados con comillas escapadas y credenciales de URI con esquemas distintos de HTTP (por ejemplo, PostgreSQL). Las regresiones exigen JSON parseable y ausencia del valor secreto. Commits: [\`1a84813\`](https://github.com/Xero-29/CYBER_AI/commit/1a84813bfdfaacaea764576457c7ff42f8e25706), [\`8ba92e7\`](https://github.com/Xero-29/CYBER_AI/commit/8ba92e7d6c2d2812b9267d672ca8aaa49543ed1d).
- **Backups/restauración:** \`data_backup.py\` rechaza ancestros symlink/reparse, directorios no confiables o modificables por terceros (salvo padres sticky propiedad de root), y comprueba identidad de rutas de origen, snapshot y destino antes de publicar. Valida directorios reparse dentro del árbol, archivos regulares, estabilidad de origen y que el destino no aparezca durante la operación. Se añadieron regresiones para ancestros symlink, padres escribibles y restauración. Commits: [\`80d2d79\`](https://github.com/Xero-29/CYBER_AI/commit/80d2d798e4cf1e6f57131e47a7f92150baca8081), [\`09308dd\`](https://github.com/Xero-29/CYBER_AI/commit/09308ddef623438c63890ce06a179137636cfd94), [\`abc0bd0\`](https://github.com/Xero-29/CYBER_AI/commit/abc0bd0da6e3c3d2dba98bc916eb9670f0887c19).
- **Autorización de objetivos:** \`execution_policy.py\` exige que los directorios padre y ancestros del archivo de autorizaciones pertenezcan a root o al usuario efectivo; los permisos de escritura de grupo/otros siguen bloqueados salvo el caso sticky de root. \`nuclei_scanner.py\` revalida antes de lanzar, durante cada ciclo de supervisión y antes de aceptar resultados; \`task_runner.py\` revalida antes de lanzar y al finalizar, descartando resultados si el permiso caducó o fue revocado. Se añadieron regresiones de propiedad y revocación, y se actualizó la guía. Commits: [\`81d81e7\`](https://github.com/Xero-29/CYBER_AI/commit/81d81e71ee32f79c789ba46005b970a77f0f061e), [\`cef8f7a\`](https://github.com/Xero-29/CYBER_AI/commit/cef8f7ac63370b87d5f0678a1f6d3c768c5d03a0), [\`a44f2ae\`](https://github.com/Xero-29/CYBER_AI/commit/a44f2ae7dc8801819cc3d4d3057c7d1552343e85), [\`ac17137\`](https://github.com/Xero-29/CYBER_AI/commit/ac17137d580a3916d81b95581c642f27581f3fe8), [\`c76b6e1\`](https://github.com/Xero-29/CYBER_AI/commit/c76b6e103632a27018ec4894a577119cc5f28a33), [\`f9f0586\`](https://github.com/Xero-29/CYBER_AI/commit/f9f058656e4d4dc7bca035b91d8785f4373ac88e), [\`8ea23c1\`](https://github.com/Xero-29/CYBER_AI/commit/8ea23c1d1b5d8408a19b7d03175382b894770237), [\`a7a4964\`](https://github.com/Xero-29/CYBER_AI/commit/a7a496410429456304cec998fa5883649c59ac02), [\`3a0056e\`](https://github.com/Xero-29/CYBER_AI/commit/3a0056e3858f4573627eedb50935400a349ddbcc), [\`9cc586e\`](https://github.com/Xero-29/CYBER_AI/commit/9cc586e45dd3b3f2d585b6711e97187daaf57ce6), [\`dcfba05\`](https://github.com/Xero-29/CYBER_AI/commit/dcfba05d15501cd597b012676d36ffec743bfe80).
- **Ejecución de adaptadores:** las sondas de versión usan grupo de procesos POSIX, timeout de 5 s y salida máxima de 8 KiB; las herramientas trabajan desde un directorio temporal, no desde la raíz del repositorio. La evidencia valida la ruta antes de crearla, rechaza ancestros symlink y destinos externos no autorizados, y no cambia permisos de directorios existentes compartidos ni de la raíz del repositorio. Commits: [\`38b816d\`](https://github.com/Xero-29/CYBER_AI/commit/38b816d5d1e879447eb2dfd44797ba41af310d96), [\`b256b9a\`](https://github.com/Xero-29/CYBER_AI/commit/b256b9a4878bfe913072796d279516957588cb6e), [\`3440999\`](https://github.com/Xero-29/CYBER_AI/commit/34409998adcfeb6fa8d61826395720ee432f1a3e), [\`1350417\`](https://github.com/Xero-29/CYBER_AI/commit/1350417772a15b06a4d5ed2438e5cbc12ac1cc43), [\`c0d7f84\`](https://github.com/Xero-29/CYBER_AI/commit/c0d7f841a06e380b57ed6a46e5260a987a51f4f9), [\`44d81bb\`](https://github.com/Xero-29/CYBER_AI/commit/44d81bb6d7adc6b35cefdb36529b060daab59f68), [\`8018446\`](https://github.com/Xero-29/CYBER_AI/commit/801844631c1bcd88e8b3c02afd5a570133a37d0d), [\`21692dc\`](https://github.com/Xero-29/CYBER_AI/commit/21692dc2772e288dc53404c5d1e7b92b37e5ac1d), [\`196f501\`](https://github.com/Xero-29/CYBER_AI/commit/196f501e262ac40407791643e59dfbbc5763eabd), [\`a880157\`](https://github.com/Xero-29/CYBER_AI/commit/a880157a4d1caeeaf4a965c8f64dca6aa7e11710).
- **Aislamiento de procesos:** \`process_isolation.py\` valida tipos y contenido de argumentos, \`cwd\` y variables de entorno; limita la captura total a un máximo duro de 64 MiB. Se añadieron pruebas de entradas malformadas y de límites. Commits: [\`aed8f66\`](https://github.com/Xero-29/CYBER_AI/commit/aed8f661f1b03e54cbed3dde8376a56a89859187), [\`350d3ae\`](https://github.com/Xero-29/CYBER_AI/commit/350d3aeff2fdf613ba0649dd37411629894b40e9).

## CI y pruebas del HEAD exacto

- El último CI exitoso conocido sigue siendo el del SHA anterior \`4a19e2ffa04522de1aee03ad741d182f1478948d\`: Python Tests **641 aprobadas, 4 omitidas** (run [44766960784](https://github.com/Xero-29/CYBER_AI/actions/runs/44766960784)); Docker Sandbox **641 aprobadas, 4 omitidas y Ruff aislado** (run [44766960550](https://github.com/Xero-29/CYBER_AI/actions/runs/44766960550)).
- Esos runs **no validan** los commits nuevos de este corte. El HEAD actual al registrar este estado es \`dcfba05d15501cd597b012676d36ffec743bfe80\`.
- Python Tests está configurado para ejecutarse en cada push a cualquier rama; Docker Sandbox se ejecuta en push a \`codex/security-integrity-audit\`. Para el HEAD actual, la integración disponible no devuelve runs de push y los estados de commit consultables están vacíos. **No se declara CI verde** hasta obtener ambos checks terminados y exitosos para el SHA exacto.
- No hay checkout local del repositorio en este entorno; el intento de clonación no pudo completar el acceso de red. No se afirma que se haya ejecutado \`verify.sh\` localmente. La lógica de los controles nuevos se revisó de forma aislada, pero eso no sustituye la suite del proyecto.

## Límites de implementación que siguen abiertos

- Las correcciones nuevas de redacción, backup, autorización, adaptadores y proceso necesitan pasar la suite completa en CI. Las ACL de Windows todavía no se verifican.
- Las herramientas locales siguen ejecutándose en el host POSIX con HOME/TMP/cwd efímeros y grupo de procesos; esto **no** es sandbox de filesystem ni control de egress. Una herramienta comprometida puede acceder a otros archivos del usuario y a la red. No marcar como aislamiento completo.
- Windows: la ejecución de herramientas permanece cerrada hasta implementar y validar Job Objects.
- POSIX: el grupo de procesos no contiene descendientes que creen otra sesión/grupo. Para código hostil se requieren cgroups/namespaces o microVM; Docker comparte kernel.
- El aislamiento de red/egress de adaptadores host y Nuclei requiere políticas de firewall/gateway y pruebas reales. La autorización actual no autentica criptográficamente al aprobador ni verifica tickets externos.
- Backup local: se verifican hashes y se puede firmar con HMAC, pero no cifra ni equivale a WORM/offsite. Custodia de claves, cifrado, retención y recuperación DR requieren infraestructura externa.
- Ledger hash-chain local no es anclaje externo. KMS/HSM, RBAC/IdP/MFA, segregación de funciones y almacenamiento inmutable siguen pendientes.
- Proveedores LLM/embeddings necesitan pruebas contra servicios reales de política de datos, cuotas, latencia, coste, fallos y continuidad.
- Los 48 dominios de conocimiento no equivalen a validación científica. Las fuentes primarias, licencias, afirmaciones claim-to-source, laboratorios ejecutados y revisión experta siguen pendientes; los módulos no se consideran aprobados por estructura o volumen.

## Próxima secuencia de ingeniería

1. Obtener y verificar Python Tests y Docker Sandbox sobre el HEAD final exacto; revisar logs y corregir fallos antes de declarar verde.
2. Continuar auditoría estática de adaptadores, ejecución de herramientas, proveedores, almacenamiento, observabilidad y recuperación; añadir regresiones ante cada defecto reproducible.
3. Preparar la reconciliación en una rama separada, preservando explícitamente el commit \`3871047\` y los cambios de ambos lados. No integrar los 238/574 commits sin inventario de conflictos y validación.
4. Mantener bloqueadas las capacidades que dependen de Job Objects, cgroups/microVM, egress, KMS/HSM, RBAC, WORM/offsite, ACL Windows y proveedores reales hasta completar las pruebas externas.
5. Mantener la biblioteca en estado de borrador donde no haya referencias y evidencia verificables; no elevar madurez teórica ni operativa por documentación.

**Conclusión de este corte:** se corrigieron defectos reproducibles en redacción de secretos, rutas de backup, propiedad de la política de autorización, ejecución de sondas de herramientas, publicación de evidencia, límites de procesos y revocación de permisos de escaneo. La rama sigue divergida, el HEAD actual aún no tiene CI exacto verificable y la auditoría estática continúa. **No está lista para la validación final del usuario y no requiere intervención suya en este momento.**

---

## Registro histórico

Los bloques siguientes documentan estados y validaciones de iteraciones anteriores. Si alguna cifra, pendiente o afirmación contradice esta cabecera, prevalece el estado verificado de esta sección superior.

# Estado actual verificado — 2026-11-17

**HEAD verificado:** `b2477cff69e72b2576656b9e2b5ae4841547b667`  
**Rama:** `codex/security-integrity-audit`  
**Comparación con main:** 357 commits adelante, 0 detrás (comparación directa con el HEAD de main consultado).  
**CI de este HEAD:** Python tests — [success, 377 pruebas](https://github.com/Xero-29/CYBER_AI/actions/runs/43997370392); Docker sandbox — [success](https://github.com/Xero-29/CYBER_AI/actions/runs/43997363886).  
**PR #2:** abierto, en borrador; no fusionado. `main` no fue modificado.

## Cambio de seguridad de esta iteración

- `knowledge_audit.py` ahora rechaza rutas absolutas, traversal y symlinks en el manifiesto; no sigue directorios raíz symlink durante el inventario.
- Los manifiestos ausentes o inválidos producen diagnósticos en vez de interrumpir abruptamente la auditoría.
- La auditoría SQLite abre la base en modo solo lectura y devuelve un diagnóstico si el esquema no es válido.
- `tests/test_knowledge_audit.py` añade cobertura para rutas externas, symlinks de archivo/directorio, manifiestos inválidos y lectura SQLite.
- Validación de este cambio: 377 pruebas Python y Docker sandbox aprobados en el SHA exacto indicado arriba.

**Límite:** esto cierra una brecha del auditor local; no cierra las brechas institucionales de KMS/HSM, cifrado, WORM, RBAC, microVM, proveedores reales, evaluación experta de fuentes ni recuperación ante pérdida de host. Las secciones históricas siguientes documentan iteraciones anteriores; si contradicen este bloque, prevalece la evidencia del HEAD aquí indicado.

---

# Estado real y plan de cierre de CYBER_AI

**Actualizado:** 2026-11-17  
**Rama:** codex/security-integrity-audit
**CI:** Actions fijadas por SHA, checkout v5/setup-python v6/upload-artifact v5 (Node 24)  
**Base:** main (sin merge ni despliegue)

## Avance de esta iteración

## Recuperación transaccional del ledger — 2026-11-17

- `execution_ledger.py`: se incorpora el estado terminal `interrupted` y una reconciliación atómica de inicios sin evento terminal correlacionado por `metadata.start_event_id`.
- La reconciliación verifica la cadena hash completa dentro de la transacción antes de escribir. Si hay secuencias, enlaces o hashes inválidos, aborta sin añadir eventos.
- Los eventos recuperados declaran `outcome: unknown`; no se atribuye éxito ni fallo al trabajo que pudo quedar ejecutándose. Los IDs deterministas y la transacción evitan cierres duplicados o carreras entre reconciliadores.
- CLI: `python ledger_cli.py reconcile --confirm-no-active-runs` (opcional `--namespace NOMBRE` y `--older-than-seconds 300`). Exige confirmación de que los trabajadores están detenidos y omite inicios recientes por defecto; no se ejecuta automáticamente al iniciar el sistema.
- Pruebas añadidas: recuperación idempotente, no duplicación cuando ya existe terminal, migración de esquema antiguo y rechazo de reconciliación sobre cadena corrupta.
- **Límite:** solo se reconcilian inicios con `start_event_id` correlacionable y más antiguos que el umbral configurado. La CLI exige confirmar que no hay ejecuciones activas. Esto registra el estado desconocido en el ledger; no recupera procesos del sistema operativo, resultados perdidos ni datos de almacenamiento físicamente dañado.
- **CI del código:** Python tests — [success](https://github.com/Xero-29/CYBER_AI/actions/runs/43996430032) y Docker sandbox — [success](https://github.com/Xero-29/CYBER_AI/actions/runs/43996436845), ambos en `2fe9ede3d5d2c49bbc45551ee9d0325893bc6b25`. La actualización documental posterior vuelve a disparar CI y debe validarse por separado.


## Corrección de trazabilidad de ejecuciones (16-11-2026)

- `tool_executor.py`: el evento terminal se intenta escribir en `finally` cuando existe evento inicial; captura excepciones inesperadas y clasifica el resultado como fallido/denegado/timeout/completado. Con `--require-ledger`, un fallo al persistir el resultado devuelve código no cero.
- `task_runner.py`: las excepciones inesperadas posteriores al inicio generan un resultado fallido y se intenta cerrar el evento en el ledger.
- `agent_runner.py`: un guard externo a la implementación detecta un evento inicial sin terminal asociado y añade un evento fallido ante excepciones no controladas, evitando duplicar cierres ya registrados.
- Se añadieron pruebas unitarias para las rutas de excepción, denegación, fallo de ledger y prevención de cierres duplicados.
- **Estado de validación:** cambios publicados en la rama de auditoría; no se declara CI aprobado hasta disponer de resultados de GitHub Actions para el HEAD actual. Esta corrección no resuelve por sí sola el anclaje externo WORM/KMS ni la identidad criptográfica del aprobador.

El ledger incorpora eventos `started` y terminales, con migración transaccional de bases existentes que conserva eventos y hashes. `tool_executor.py`, `task_runner.py` y `agent_runner.py` enlazan inicio/resultado y cierran excepciones capturables; admiten fail-closed mediante `--require-ledger` o `CYBER_AI_LEDGER_REQUIRED=1`. `nuclei_scanner.scan_target` admite `require_ledger=True`; `team_orchestrator.py` exige registrar inicio y resultado. Tras dos ejecuciones supervisadas correctas de la misma tarea, `team_orchestrator.py` propone automáticamente una Skill candidata basada en las etapas del flujo y los IDs del ledger. Las propuestas ignoran eventos `started`; la candidata no es ejecutable hasta revisión/firma VERITAS externa. Un apagado abrupto, pérdida del almacenamiento o fallo del propio ledger todavía puede impedir el cierre; el hash-chain local no sustituye un anclaje WORM externo.

`knowledge_eval.py` mide Recall@K, Precision@K y MRR@K con un benchmark por defecto de 48 consultas sintéticas (una por especialidad) y un smoke test reducido de 12. La biblioteca incorpora recuperación híbrida FTS5 + vectores con Reciprocal Rank Fusion (RRF), filtro de namespace/tenant y reconstrucción verificable del índice textual. Si SQLite no tiene FTS5, se conserva la recuperación semántica. La calidad aún debe medirse con embeddings reales y conjuntos revisados por expertos; faltan umbrales por dominio y evaluaciones validadas por especialistas.

La integración de proveedores ahora exige declarar capacidades reales para plugins; valida chat/embeddings/model_listing, selecciona proveedores por capacidad y permite fallbacks configurados cuando un proveedor no tiene la capacidad solicitada. Se añadieron endpoints por defecto seguros para proveedores nativos. El fallback de configuración no cubre fallos de red, cuotas o errores durante una petición.

Se reforzó el bootstrap de la biblioteca offline: IDs deterministas por ruta y SHA-256, bloqueo entre procesos, rechazo de rutas absolutas/traversal/symlinks, estados `processing/completed/failed`, reanudación tras fallos y prevención de duplicados. La indexación identifica el espacio vectorial del proveedor ECO y reindexa el contenido cuando cambia el modelo/proveedor, evitando mezclar vectores incompatibles en las búsquedas. Se añadieron pruebas de reintento, rutas, fallos y espacios de embeddings.

El descargador ahora exige `CYBER_AI_KNOWLEDGE_EGRESS_PROXY` para cualquier descarga real; sin gateway configurado falla antes de resolver el destino o abrir conexiones. El gateway debe imponer allowlist de hosts, pinning DNS y bloqueo de redes privadas. Esto no sustituye la validación de seguridad del proxy externo.

Se amplió `tool_adapters.py` con comandos locales acotados para Checkov, detect-secrets, Hadolint, ShellCheck, actionlint, kube-linter, YARA (requiere reglas locales) y TShark (solo PCAP/PCAPNG). El inventario distingue herramientas catalogadas, adaptadores registrados y binarios realmente disponibles. La presencia de un adaptador no implica que el binario esté instalado; las herramientas activas de red siguen fuera de esta ejecución local.

Se incorpora execution_ledger.py: registro SQLite transaccional append-only de ejecuciones con namespace, huella de tarea, estado, herramienta/versión, modelo, entorno, duración, coste opcional, resultados de validadores y hash SHA-256 de evidencia. Incluye cadena hash verificable, redacción de campos con nombres sensibles y bloqueo ordinario de UPDATE/DELETE. Se añaden pruebas específicas.

Límite: es evidencia tamper-evident, no almacenamiento WORM ni prueba criptográfica de identidad. Existe `ledger_checkpoint.py` para anclajes HMAC; falta desplegar la clave y almacenar checkpoints en un sistema independiente (KMS/HSM/WORM), además de pruebas operativas de restauración. La captura de inicio/resultado y el cierre de excepciones capturables están implementados en los ejecutores principales descritos arriba; los fallos abruptos del proceso o del almacenamiento aún pueden dejar eventos `started` abiertos. El modo fail-closed es opt-in en tool_executor, task_runner, nuclei_scanner y agent_runner; team_orchestrator lo exige en su ruta normal. No existe una política global obligatoria para todo el sistema. La propuesta automática de Skills ya se activa tras dos flujos supervisados correctos y revisión independiente; la activación sigue bloqueada hasta firma VERITAS externa. La promoción automática, KMS/HSM, regresión y obsolescencia siguen pendientes.

## Validación más reciente

- Commit `c2b7d65ed4b4a2510bd3065d1b6f102a38b5f5e7`: GitHub Actions Python tests **success**, 336 pruebas; Docker sandbox **success**.
- Commit `53b04787ca0b84865e81ad70ea9256cdca30adc5`: Python tests **success** y Docker sandbox **success**.
- Commit `05986653249dcdb77df39082fffeadb5657e75df`: Python tests **success** y Docker sandbox **success**.
- La validación CI no equivale a pruebas con Ollama/proveedores remotos, objetivos reales autorizados, cargas adversariales ni aislamiento microVM.

## Capacidades existentes (no equivalen a cierre institucional)

- Inventario de 21 herramientas, selección explicable y 14 especificaciones de adaptador; 11 tienen ejecución local acotada; YARA y TShark requieren aislamiento aún no disponible y pip-audit permanece bloqueado por red. El inventario expone `execution_ready` y `requires_isolation` para no confundir adaptador con permiso de ejecución. El inventario separa registro, disponibilidad del binario y cobertura de adaptador.
- Sandbox Docker endurecido con timeout del cliente y limpieza forzada del contenedor ante timeout; comparte kernel y no es aislamiento para malware hostil.
- Atlas de 48 áreas y 138 referencias externas catalogadas; además, 48 paquetes metodológicos propios incluidos offline. Las referencias externas no están descargadas ni ingeridas.
- Biblioteca SQLite con fragmentos comprimidos, SHA-256, metadatos, separación shared/tenant y búsqueda semántica.
- Ingestión transaccional (publicación de todos los fragmentos en una única transacción), límite de 2 MiB por fragmento y descompresión acotada de TXT/Markdown, HTML, CSV, JSON/JSONL y código; extractores opcionales PDF/DOCX/XLSX/PPTX con límites de tamaño, expansión ZIP y extracción incremental acotada para evitar acumulación descontrolada de texto. OCR de PDF escaneado y ejecución aislada de extractores siguen pendientes. Catálogo, descubrimiento y downloader con manifiesto serializado por lock; dry-run sin DNS ni escrituras. La descarga ahora falla cerrada antes de resolver DNS si no hay proxy de salida explícito; la garantía contra DNS rebinding depende de que el gateway configurado implemente allowlist, pinning DNS y bloqueo de redes privadas.
- Reindexación con staging, backup y publicación transaccional.
- Proveedores Ollama, OpenAI-compatible, Anthropic chat y Gemini chat/embeddings, con extensiones instalables mediante entry points `cyber_ai.providers`; HTTP solo en loopback, HTTPS remoto y redirecciones bloqueadas para proteger credenciales.
- Skillbook con propuestas automáticas de candidatas tras dos ejecuciones supervisadas independientes, activación solo con firma HMAC VERITAS, versiones inmutables y exclusión de candidatas de la búsqueda ejecutable. La clave sigue siendo un secreto operativo externo, no una identidad de modelo.
- Memoria de lecciones con HMAC VERITAS vinculado a dos ejecuciones con revisiones objetivas de un agente revisor distinto y hashes del ledger, validación de firma al leer, aislamiento por namespace, lock y permisos 0600. El registro directo se bloquea; las lecciones v1 sin firma se ignoran. HMAC no autentica por sí solo la identidad del modelo.
- Dependencias base fijadas en `requirements.lock` para instalaciones repetibles (sin hashes de artefactos; la verificación de procedencia/hash queda pendiente).
- `preflight.py` para revisar dependencias, configuración, herramientas opcionales y ledger local sin iniciar servicios ni usar red.
- `sbom_generator.py` genera SBOM CycloneDX 1.5 determinista desde los requirements fijados, separa dependencias directas/transitivas y registra el hash del lock. No inventa hashes de artefactos ni relaciones transitivas no declaradas.
- `ledger_checkpoint.py` firma/verifica con HMAC la cabeza de la cadena del ledger; sirve para anclar checkpoints fuera del host. Requiere clave externa y almacenamiento separado; no es WORM.
- `data_backup.py` crea snapshots SQLite consistentes, copia archivos con confirmación de procesos detenidos, verifica SHA-256 y restaura conservando el directorio anterior. No cifra ni firma el backup.
- `docs/THREAT_MODEL.md` contiene el baseline STRIDE, límites de confianza, amenazas y pruebas de aceptación para revisión independiente.
- CLI `ledger_cli.py` para verificar integridad, listar namespaces y consultar historial.
- Ledger de ejecuciones: registra respuestas, ejecuciones locales, timeouts, denegaciones y revisiones objetivas independientes. Los eventos `started` y terminales se enlazan en `tool_executor.py`, `task_runner.py`, `nuclei_scanner.py`, `agent_runner.py` y `team_orchestrator.py`. Los dos primeros admiten `--require-ledger`; Nuclei admite `require_ledger=True`; agent_runner usa `CYBER_AI_LEDGER_REQUIRED=1`; team_orchestrator falla si no registra inicio o resultado. La base existente se migra al esquema nuevo conservando filas y hashes. `ledger_checkpoint.py` crea/verifica anclajes HMAC de la cabeza del ledger para guardarlos fuera del host; la clave debe permanecer en gestor externo y el almacenamiento WORM/identidad independiente siguen pendientes. El cierre ante apagados abruptos o fallos del ledger no está garantizado; el ciclo de aprobación y regresión de Skills aún requiere infraestructura externa.

## Avance de biblioteca offline

- Catálogo ampliado a 48 especialidades.
- 48 paquetes propios en español incluidos en `knowledge/packs/`; 48 ampliados con guías de dominio, metodología, controles, laboratorio y criterios de evaluación. No equivalen a corpus experto exhaustivo ni a documentación oficial de fabricantes.
- Las referencias externas siguen pendientes de licencia/procedencia y no se declaran descargadas ni ingeridas.

- `knowledge_bootstrap.py` valida e indexa paquetes offline con ECO. El dry-run no requiere IA. La ingestión real requiere un proveedor con embeddings configurado. El proceso es reanudable, idempotente y detecta cambios de espacio vectorial para reindexar. No se inicia automáticamente por conectar un chat.

## Pendientes de cierre

1. **Ejecución y aprendizaje:** probar en CI el cierre de excepciones en los ejecutores; cubrir apagados abruptos y fallos de almacenamiento con recuperación/reconciliación; almacenar artefactos en repositorio controlado; desplegar checkpoints firmados externamente (CLI HMAC implementada; falta clave/almacenamiento independiente); costes reales por proveedor; retención y privacidad.
2. **Skills verificadas:** provisionar firma desde KMS/HSM o servicio independiente; cerrar el circuito de aprobación independiente, pruebas de regresión automáticas por versión, rollback probado y detección de obsolescencia.
3. **Biblioteca documental:** validar extractores PDF/Office en fixtures adversariales y sandbox; OCR cuando aplique; deduplicación/versionado; evaluación de recuperación con embeddings reales y especialistas; ANN/performance a escala; citas por fragmento; revisión de licencias/procedencia.
4. **Herramientas:** completar adaptadores según utilidad y riesgo, fijar versiones e imágenes por digest, añadir hashes verificables de artefactos y procedencia completa; existe SBOM CycloneDX inicial basado en el lock, pero no sustituye hashes ni attestation. No habilitar herramientas de red sin política explícita; el downloader aún requiere mitigación externa del riesgo DNS rebinding.
5. **Sandbox:** Docker solo para código confiable/acotado; microVM/VM desechable requiere infraestructura externa y pruebas de aislamiento; gestión de secretos y permisos.
6. **IA:** contrato de capacidades común, embeddings equivalentes, detección de capacidades, selección/fallback de modelos, pruebas de compatibilidad y gestión segura de credenciales.
7. **Operación institucional:** existe baseline STRIDE en `docs/THREAT_MODEL.md`, pero requiere revisión independiente contra el despliegue; faltan RBAC, auditoría inmutable externa, cifrado de backups, almacenamiento externo/WORM y restauración operacional probada (existe backup local con hashes, no cifrado), retención, redacción, migraciones, concurrencia, observabilidad y pruebas de carga.

## Criterio de cierre

No declarar el sistema completo ni certificado hasta que cada brecha tenga código, pruebas automatizadas, evidencia reproducible y validación operacional. No descargar indiscriminadamente el atlas, no ejecutar herramientas de red por defecto y no promover Skills por respuestas plausibles.

## Revisión de integración adicional (16-11-2026)

- Comparación directa con `main`: rama de auditoría **298 commits ahead / 1 behind**; estado GitHub `diverged`.
- El único commit exclusivo de `main` es `7b5ed033f1f6461b5780a10ac4ada67a444b93e5` (`fix: repair sandbox policy tests`), que modifica `tests/test_sandbox_runner.py`.
- La versión de ese test en la rama de auditoría ya contiene las comprobaciones de ese commit y añade regresiones para el ledger obligatorio, allowlist de herramientas de sandbox, timeout del proceso Docker, imagen fijada por digest y validación de rutas de evidencia. Por tanto, no se debe reemplazar la versión de la rama por el archivo más antiguo de `main`.
- La divergencia se mantiene explícita; no se ha hecho merge ni force-push. Antes de integrar, revisar el grafo completo y confirmar que no existen otros efectos del commit exclusivo fuera del archivo comparado.
- Revisión del flujo de excepciones: la firma de `_run_agent_impl` coloca `task_id` en el quinto argumento posicional; el wrapper lo propaga en esa posición o como keyword, y la correlación se realiza por `metadata.task_id`, no por el prompt redactado.
- **CI de la rama durante esta revisión: no verificado** (las consultas de ejecuciones asociadas a PR y estados combinados devolvieron listas vacías para los commits consultados). Los resultados CI históricos indicados arriba no deben interpretarse como validación del HEAD actual.

## Verificación de cierre — 2026-11-16 (actualización)

- Se verificó que el commit `d325796f2732a5a6fb7bb34d39f8b7a2cb494e0c` existe en GitHub y añade pruebas para validar la duración reportada por adaptadores y el fallback monotónico.
- Se inspeccionó `tool_executor.py`: `_duration_ms` acepta únicamente números finitos no booleanos y no negativos; ante evidencia inválida usa el reloj monotónico local.
- **CI de ese commit: no verificado.** Las consultas de ejecuciones asociadas al commit y de estados combinados no devolvieron ejecuciones ni estados. Esto no demuestra éxito ni fallo; no se debe marcar como verde.
- La rama sigue divergida respecto de `main`: 301 commits por delante y 1 por detrás según la comparación consultada. No se hizo merge ni force-push.
- La ejecución de la suite completa, Docker, proveedores externos, restauración y pruebas de aislamiento deben confirmarse mediante ejecuciones reproducibles. Los resultados históricos no sustituyen la validación del HEAD actual.
- No se declara cierre institucional: permanecen las dependencias de infraestructura y validación externa enumeradas en este documento.


## Cierre incremental y evidencia CI — 2026-11-16

- HEAD de esta validación: `9e08af07c88b34aacf21ac43ca3dfc265022d53d` (`test: cover restore destination safety and missing parents`).
- GitHub Actions para ese SHA:
  - [Python tests — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43921744002). Instalación, validación de sintaxis y paso `Run complete local verification` completados correctamente.
  - [Docker sandbox — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43921743898). Construcción de imagen, verificación completa, Ruff dentro del sandbox y carga de evidencia completados correctamente.
- `data_backup.py`: el manifiesto ahora exige esquema y metadatos coherentes, entradas con tipo/tamaño/SHA-256 válidos, rutas POSIX canónicas, tipos de archivo permitidos y coincidencia exacta entre archivos declarados y existentes. Rechaza rutas duplicadas/conflictivas, symlinks, archivos extra y el uso de `manifest.json` como entrada.
- Restauración: rechaza destinos que se solapan con el backup y crea directorios padre ausentes antes de preparar el reemplazo. La restauración sigue requiriendo escritores detenidos y confirmación explícita para sustituir datos.
- Se añadieron pruebas para manifiestos manipulados, archivos no declarados, rutas no canónicas, symlinks, destinos solapados y restauración en directorios nuevos.
- **Límite persistente:** los backups siguen sin cifrado ni firma criptográfica externa. La protección de integridad SHA-256 detecta alteraciones respecto del manifiesto, pero no autentica el origen si un atacante puede reemplazar ambos. La clave/almacenamiento externo, WORM y pruebas de recuperación operacional siguen pendientes.
- Comparación actual con `main`: `codex/security-integrity-audit` está divergida, **306 commits adelante y 1 detrás**. El commit exclusivo de `main` sigue siendo `7b5ed033f1f6461b5780a10ac4ada67a444b93e5`; no se hizo merge ni force-push.
- La evidencia CI anterior sustituye la anotación histórica de “CI no verificado” solo para el SHA indicado. No demuestra compatibilidad con proveedores remotos, aislamiento microVM, recuperación ante pérdida física, cifrado/KMS ni certificación institucional.


## Validación de Skillbook y HEAD actualizado — 2026-11-16

- HEAD de código validado: `ece33eb64ee9de098fbf63d7147122107f65b3a0`.
- Se corrigió la promoción repetida de una Skill: la aprobación firmada conserva la huella del payload y una repetición idéntica devuelve la Skill/version ya activada, sin crear una segunda Skill activa. La prueba cubre la repetición y confirma que el historial sigue siendo `proposed → approved`.
- CI para ese SHA:
  - [Python tests — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43922107708). El paso de verificación completa terminó correctamente.
  - [Docker sandbox — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43922107770). Construcción, verificación completa, Ruff en el sandbox y carga de evidencia terminaron correctamente.
- Comparación con `main` después de estos commits: **310 commits adelante / 1 detrás**, estado `diverged`. Se mantiene la decisión de no hacer merge ni force-push sin resolver el commit exclusivo de `main`.
- Esta validación confirma las suites y el sandbox CI del código de esta revisión; no sustituye pruebas operacionales con proveedores remotos, despliegue KMS/HSM/WORM, cifrado de backups, microVM ni pruebas de recuperación ante fallos físicos.


## Integridad autenticada y restauración resistente a TOCTOU — 2026-11-16

- HEAD de código validado: `2350069ab15597cac0699a49ea084163a8265892`.
- `data_backup.py` admite firma HMAC-SHA256 opcional del manifiesto mediante `CYBER_AI_BACKUP_HMAC_KEY` (mínimo 32 bytes). Cuando existe la clave, los backups se firman automáticamente; `verify` y `restore` aceptan `--require-signature`. Una copia firmada no se valida si falta la clave o no coincide. El modo sin firma sigue disponible para compatibilidad.
- La restauración vuelve a comprobar la huella del manifiesto después de la verificación y calcula tamaño/SHA-256 de cada archivo copiado antes de publicar el directorio restaurado. Esto detecta cambios de origen entre verificación y copia (TOCTOU).
- README actualizado con el flujo de firma, verificación y restauración. HMAC no cifra, no equivale a identidad individual ni sustituye KMS/HSM, rotación de claves o almacenamiento WORM.
- Prueba de regresión que muta el archivo de origen entre verificación y copia; la restauración debe abortar y conservar intacto el directorio de datos existente.
- CI para este SHA:
  - [Python tests — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43922727386): verificación completa, **352 pruebas**.
  - [Docker sandbox — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43922727384): build, verificación completa, Ruff dentro del sandbox y carga de evidencia.
- Comparación actual con `main`: **316 commits adelante / 1 detrás**, estado `diverged`. No se ha fusionado ni sobrescrito `main`.
- Pendiente externo: provisionar y custodiar la clave HMAC desde un gestor de secretos, definir rotación/recuperación, habilitar cifrado de backup y almacenar copias/checkpoints fuera del host. No declarar restauración institucional hasta ejecutar simulacros reales de pérdida y recuperación.


## Auditoría de proveedores y procedencia — 2026-11-16

- HEAD de código validado: `08d5f51e133908e3d6586af6cc29102ccc47e505`.
- `llm_providers.py`: se valida el timeout (finito, mayor que cero y máximo 600 s), la estructura de respuesta normalizada, la cantidad de embeddings solicitados, dimensiones/valores finitos y contadores de uso no negativos. Se añadieron pruebas de límites y respuestas malformadas.
- Nuevo `knowledge_provenance.py`: auditoría de IDs, URLs HTTPS, editor declarado, licencia/evidencia, compuerta de descarga y fechas/intervalos de revisión. `verify.sh` lo ejecuta y `docs/KNOWLEDGE_PROVENANCE.md` documenta los criterios.
- Resultado del catálogo actual: **138 referencias externas, 0 aprobadas/revisadas por este control, 276 hallazgos pendientes, 0 errores estructurales y 0 vencidas**. No se marcan como confiables ni descargables por defecto. Las referencias necesitan revisión real de licencia, procedencia y vigencia.
- CI de este SHA:
  - [Python tests — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43957123521): verificación completa, **365 pruebas**.
  - [Docker sandbox — success](https://github.com/Xero-29/CYBER_AI/actions/runs/43957123616): build, verificación completa, Ruff dentro del sandbox y carga de evidencia.
- La historia se reconcilió con el commit exclusivo de `main` mediante un commit de merge que conserva el árbol de la rama auditada. Comparación: **327 commits adelante / 0 detrás**. PR #2 queda mergeable/clean, pero sigue draft y no se fusionó en `main`.
- Esto no certifica proveedores reales, seguridad jurídica del corpus, KMS/HSM, cifrado/WORM, microVM, RBAC, recuperación ante pérdida de host ni carga/estrés operacional. Esas pruebas requieren servicios, infraestructura y revisión humana externos.



## Trabajo de cierre adicional — 2026-11-16

- HEAD de la rama: `b5974450f8341a30d5197707cf2997296b4d2223`.
- Se añadieron `.github/dependabot.yml` para proponer actualizaciones semanales de dependencias Python y GitHub Actions, `SECURITY.md` con canal/proceso de reporte responsable y `docs/RELEASE_GATES.md` con criterios verificables de build, seguridad, conocimiento/IA, resiliencia y autorización de release.
- La rama no tiene protección habilitada (`protected=false`); branch protection y required checks siguen siendo una configuración administrativa pendiente. No se activaron porque el acceso disponible no permite garantizar que los permisos de administración estén concedidos.
- PR #2 permanece abierto y en draft; no se fusionó.
- CI disparada por los cambios: para el commit `60148e426e9e1c61edcd543de9320d213f1bd97b`, Python tests estaba `in_progress` y Docker sandbox `queued` al momento de esta actualización. Los resultados verdes del SHA anterior `4dfca8889ab84bd0345dce80dd084f95faecec16` no validan los nuevos archivos ni el HEAD actual.
- Dependabot solo crea propuestas; no aprueba ni fusiona actualizaciones automáticamente.
- No se ha añadido una licencia: es una decisión legal del propietario del repositorio, no algo que deba inventarse.
- El lock `requirements.lock` sigue sin hashes de artefactos. Añadir hashes no verificados sería inseguro; debe generarse desde un entorno de resolución confiable y fijarse para todas las plataformas objetivo.
- Próximas brechas implementables: hash-locked reproducible con verificación de artefactos, pruebas de estrés/concurrencia automatizadas, política de release y cobertura adicional de fallo abrupto. Las brechas que dependen de servicios/decisiones externas siguen abiertas: KMS/HSM, cifrado y rotación, WORM externo, RBAC/IdP, microVM, licencias y restauración real.


## Endurecimiento adicional — 2026-11-17

- `preflight.py` ahora comprueba permisos privados de `data/` y subdirectorios, rechaza symlinks en el árbol de datos y verifica que archivos locales sensibles (claves, secretos, credenciales y tokens) no sean accesibles por grupo/otros. `setup.sh` aplica permisos 0700 a directorios de datos existentes sin seguir un symlink en la raíz; los workflows preparan los permisos del checkout antes del preflight.
- Skillbook: se añadió revocación/deprecación explícita de Skills activas mediante aprobación HMAC VERITAS vinculada a Skill, versión actual y motivo. La revocación crea versión append-only y excluye la Skill de la recuperación ejecutable.
- Backups: se añadieron pruebas para symlink de archivo, traversal, manipulación del manifiesto firmado y limpieza de staging ante fallo de publicación atómica.
- Se añadieron pruebas para permisos de directorios de datos, subdirectorios y claves locales.
- La primera ejecución CI detectó que los directorios de datos del checkout tenían permisos 0755; se corrigió el flujo de instalación/CI para aplicar 0700 antes del preflight. En el HEAD `7a09cb065309f6a13982268505116a45d7dd5596`, Python tests y Docker sandbox finalizaron correctamente: [Python CI](https://github.com/Xero-29/CYBER_AI/actions/runs/44101897656) y [Docker CI](https://github.com/Xero-29/CYBER_AI/actions/runs/44101883529).
- Persisten las brechas externas: KMS/HSM, RBAC/IdP/MFA, almacenamiento WORM/offsite, cifrado y recuperación real de backups, microVM, proveedores IA reales, revisión de licencias/corpus, carga/DR y revisión independiente.


## Cobertura adicional de resiliencia y operación de Skills — 2026-11-17

- Skill revocation también está disponible desde `skillbook_cli.py` mediante `deprecate-payload` y `deprecate`; la aprobación se vincula a la versión actual y al motivo, y una aprobación obsoleta no se puede reutilizar.
- Ledger: se añadieron pruebas de fallo SQLite después del intento de inserción y de IDs duplicados; ambas verifican rollback sin eventos parciales y preservación de la cadena SHA-256.
- Estas pruebas simulan fallos transaccionales; no equivalen a ensayos físicos de disco lleno, corrupción del sistema de archivos o pérdida de host.

## Endurecimiento adicional implementable por código (17-11-2026)

- **Ledger:** `verify()` ejecuta primero `PRAGMA quick_check` y después valida la cadena SHA-256. Devuelve diagnósticos estructurados ante errores SQLite o JSON de eventos malformado, en lugar de propagar una excepción inesperada. Se añadieron pruebas para payload JSON corrupto y ejecución del chequeo SQLite.
- **Ingestión Office:** el validador de paquetes DOCX/XLSX/PPTX rechaza entradas ZIP que sean symlinks, nombres duplicados, entradas cifradas y cargas VBA/macros, además de los controles existentes de traversal, tamaño y ratio de compresión. Se añadieron fixtures adversariales.
- **Skillbook:** la promoción firmada de una Skill que no tenga candidata previa ahora comprueba duplicados e inserta la Skill y su primera versión dentro de la misma transacción `BEGIN IMMEDIATE`. Evita la ventana de carrera que podía crear Skills duplicadas ante aprobaciones concurrentes.
- **Límite de validación:** los cambios están publicados en esta rama. No se consideran aprobados hasta que terminen los workflows del HEAD final. `quick_check` detecta corrupción estructural SQLite, pero no reemplaza restauración desde backup ni un checkpoint externo contra truncamiento deliberado.

- **Pruebas adicionales del ledger:** se cubre contención por bloqueo SQLite (writer ocupado) y diagnóstico ante un archivo de base de datos ilegible. Se comprueba que el intento bloqueado no deja eventos parciales y que la cadena previa permanece válida.
- **Skillbook concurrente:** prueba con dos promociones HMAC simultáneas; ambas deben devolver el mismo ID y dejar una sola Skill y una sola versión inicial.
- **Estado CI:** pendiente de finalización para el HEAD que incorpora estas pruebas.
- **Citas PDF:** la extracción conserva marcadores `[PDF page N]` dentro del texto para que los fragmentos recuperados mantengan la referencia de página; se añadió una prueba con lector PDF simulado. No se ha añadido OCR: sigue siendo una dependencia externa opcional.
- **Revisión de Skills:** añadido `list_skills_due_for_review(max_age_days)` y CLI `python skillbook_cli.py review-due --max-age-days 180`. Identifica Skills activas cuya última aprobación/actualización superó la antigüedad configurada o tiene timestamp inválido. Es una alerta de revisión; no caduca ni revoca automáticamente una Skill, porque la revocación sigue exigiendo aprobación HMAC VERITAS.

## Validación final de esta iteración — 17-11-2026

**HEAD de código validado:** `0e702e4cc41cac0112dd236863940b3630096616`.

- Python tests: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44103957939
- Docker sandbox: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44103959685
- Se ejecutó la verificación completa, generación de SBOM y procedencia; el workflow Docker construyó la imagen, ejecutó la verificación completa y Ruff dentro del sandbox.
- Los tests nuevos incluidos en este HEAD cubren integridad SQLite, payload corrupto, writer ocupado, archivo SQLite ilegible, archivos Office adversariales, marcadores de página PDF, promoción concurrente de Skills y detección de Skills que requieren revisión.
- **Alcance:** CI verde no equivale a validación operacional, auditoría externa ni certificación institucional. No se han probado KMS/HSM, WORM/offsite, microVM, OCR real, proveedores IA con credenciales ni recuperación ante pérdida de host.

## Endurecimiento implementable adicional — 17-11-2026

- **Procedencia de herramientas locales:** cada adaptador calcula SHA-256 del binario real resuelto, registra ruta/version/hash en la evidencia y vuelve a calcular el hash al finalizar. Si el ejecutable desaparece o cambia durante la ejecución, la evidencia queda marcada como `integrity_error` y no se considera exitosa. Esto mejora trazabilidad, pero no reemplaza firma de proveedor, verificación de origen ni aislamiento.
- **Skillbook:** nuevo `verify_skill_history(skill_id)` y CLI `python skillbook_cli.py verify-history --skill-id ID`. Comprueba secuencia continua de versiones, identidad de snapshots y coherencia de la versión vigente con el último snapshot; excluye contadores operacionales de uso.
- **Artefactos de dependencias:** `dependency_artifact_manifest.py` inspecciona wheels descargados, verifica que sus nombres/versiones coincidan con `requirements.lock` y calcula SHA-256. El workflow Python genera este manifiesto y lo integra en los campos `hashes` del SBOM CycloneDX para los wheels de la plataforma CI.
- **Límite de reproducibilidad:** los hashes registrados describen los artefactos obtenidos en esa ejecución/plataforma; no son todavía hashes fijados en `requirements.lock` ni aseguran equivalencia para todos los sistemas operativos/arquitecturas. No se inventaron hashes. La fijación multiplataforma requiere resolver y revisar artefactos para cada plataforma soportada.
- **Pruebas añadidas:** cambio de binario durante ejecución, historial de Skills discontinuo/manipulado, validación de manifiestos de wheels y hashes SBOM.

## Cierre de brechas implementables por código — 17-11-2026

- **Hashes de ejecutables:** los adaptadores calculan SHA-256 del binario resuelto antes y después de ejecutar. La evidencia incluye ruta, versión y hashes; si cambia o desaparece, el estado pasa a `integrity_error`. El ejecutor registra los validadores de salida e integridad como fallidos, aunque el proceso devuelva código 0.
- **Historial de Skills con hash chain:** cada snapshot versionado queda enlazado mediante SHA-256 al anterior. `verify_skill_history` comprueba continuidad de versiones, hashes de cadena, identidad de snapshots y coincidencia del estado actual. La migración convierte historiales antiguos al nuevo formato; la migración no puede demostrar que los datos previos a ella nunca hubieran sido manipulados.
- **CLI de verificación:** `python skillbook_cli.py verify-history --skill-id ID` devuelve código distinto de cero si el historial no supera los controles.
- **Dependencias:** el workflow Python descarga wheels correspondientes a las versiones fijadas, calcula SHA-256, verifica cobertura/versiones contra `requirements.lock` e integra hashes en el SBOM CycloneDX. Se publica el SBOM junto con el manifiesto de procedencia del build.
- **Límite de lock:** los hashes corresponden a artefactos de la plataforma de CI de esa ejecución. No equivalen a hashes obligatorios comprometidos en el lock para todos los sistemas/arquitecturas; no se inventaron hashes ni se habilitó una falsa garantía de reproducibilidad multiplataforma.
- **Pruebas:** CI ejecutó la suite completa, verificación de procedencia, generación SBOM con hashes y construcción/ejecución del sandbox Docker.

### Evidencia CI del HEAD de código

- HEAD: `defa615b7ff46bf36b3382d4396bc1082ce1ab29`.
- Python tests + wheel manifest + SBOM: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44106180565
- Docker sandbox + Ruff aislado: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44106180427
- Artefacto SBOM/procedencia publicado: `cyber-ai-sbom-defa615b7ff46bf36b3382d4396bc1082ce1ab29`.
- Comparación actual con `main`: 427 commits adelante, 0 detrás. PR #2 sigue abierto como draft; no se ha fusionado.

## Validación adicional de crash y protección de evidencias — 17-11-2026

- **Crash real de proceso simulado:** prueba que inicia una ejecución del ledger en un subproceso y termina abruptamente con `os._exit`; un nuevo proceso reconcilia el evento `started` como `interrupted`, conserva la cadena y confirma idempotencia. Es una simulación reproducible de terminación abrupta, no de fallo físico de disco/host.
- **Evidencias de herramientas:** directorio privado 0700 en POSIX, archivos 0600, creación exclusiva sin seguir symlinks, nombre de herramienta validado, flush/fsync y limpieza del archivo ante fallo de escritura. Se añadieron pruebas de permisos y rutas simbólicas/identificadores maliciosos.
- **CI del HEAD exacto:** `c552c104a44fa85b962d92601fb214a7f65295ff`.
  - Python tests, preflight, suite completa, manifiesto SHA-256 de wheels y SBOM CycloneDX: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44107141259
  - Docker build, suite completa y Ruff dentro del sandbox: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44107141220
- Comparación con `main`: 435 commits adelante, 0 detrás. PR #2 abierto como draft, no fusionado.

## Aclaraciones finales de seguridad de ejecución — 17-11-2026

- **Egress local:** los adaptadores host no aíslan la red del proceso. La evidencia lo declara explícitamente como `network_access: not_enforced` y `network_isolation_enforced: false`. Bloquear adaptadores que requieren red no impide que un binario local intente conexiones. El runner Docker usa `--network=none` para las herramientas instaladas en esa imagen (actualmente Ruff y Bandit); no generalizar ese aislamiento a los adaptadores ejecutados directamente en host.
- **Publicación de evidencia:** escritura en archivo temporal privado, flush/fsync, publicación por reemplazo atómico y fsync del directorio en POSIX. Archivos 0600 y directorios 0700 en POSIX; Windows requiere ACL privadas que el código no configura por sí solo.
- **HEAD de código y documentación validado:** `7fab89000660664a3fe16d61ca43f0fdda5efda8`.
  - Python suite + preflight + hashes de wheels + SBOM: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44107553414
  - Docker build + suite completa + Ruff en sandbox sin red: **success** — https://github.com/Xero-29/CYBER_AI/actions/runs/44107553436
- **Límite:** el runner Docker solo cubre herramientas incluidas en la imagen. Los demás adaptadores no heredan automáticamente aislamiento de red ni microVM.

## Diagnóstico de evaluación de conocimientos — 2026-11-24

- Se comparó el código de la rama con `main`. El archivo `knowledge_global_coverage_audit.py` y su matriz `knowledge/research/global_coverage_matrix.json` están en `main`, pero no existen en `codex/security-integrity-audit`. Por tanto, el informe local de 336 requisitos temáticos/432 artefactos no corresponde al conjunto de herramientas versionado en esta rama; no se deben copiar sus contadores ni modificar estados de esa matriz como si fueran evidencia de calidad.
- La rama sí contiene `knowledge_pack_quality.py`, que evalúa directamente los 48 paquetes del manifiesto `knowledge/packs/manifest.json`: secciones técnicas, fuentes verificadas y hashes de evidencia, ejecución de laboratorio con artefacto y revisión independiente Ed25519 ligada a los hashes exactos.
- Se amplió cada fila del informe con `readiness_blockers`: `pack_missing_or_unsafe`, `missing_required_sections`, `verified_sources_below_minimum`, `lab_evidence_missing_or_unverified` e `independent_review_missing_or_untrusted`. El auditor no promueve automáticamente estados ni acepta volumen de texto como aprobación.
- Se añadieron regresiones para comprobar que las 48 áreas actuales muestran bloqueos concretos, que un fixture completamente evidenciado y firmado no presenta bloqueos, y que una fuente con licencia pendiente mantiene el bloqueo de fuentes.
- Se documentó la diferencia entre ingesta e indexación (`knowledge_bootstrap.py`) y evaluación de calidad (`knowledge_pack_quality.py`). Que 240 documentos aparezcan como “sin cambios” no demuestra calidad semántica ni aprobación experta.
- Comandos locales de diagnóstico:
  - `python3 knowledge_pack_quality.py --json`
  - `python3 knowledge_pack_quality.py --area foundations --json`
  - `python3 knowledge_pack_quality.py --require-expert-ready` (debe devolver código 1 mientras existan áreas pendientes; código 2 indica manifiesto inválido).
- Commits de esta iteración: [9cdcade](https://github.com/Xero-29/CYBER_AI/commit/9cdcade3e970797e059b17356f914901734a927f), [e1c04e9](https://github.com/Xero-29/CYBER_AI/commit/e1c04e92e076d2c6305a8fbcc1257b5d70a45780), [8afa8fe](https://github.com/Xero-29/CYBER_AI/commit/8afa8feec8a34d853d60051119f08f4b3d44b377).
- Estos commits todavía requieren workflows concluidos sobre el HEAD final de la rama. No se ejecutaron pruebas locales en este entorno y no se afirma CI verde para estos commits.
- Estado de integración consultado: rama `codex/security-integrity-audit` divergida de `main` (363 commits exclusivos de la rama y 576 exclusivos de `main`; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`). PR #2 sigue cerrado y fusionado. PR #17, #18 y #20 permanecen abiertos en sus ramas respectivas; no se creó un PR duplicado ni se modificó `main`.

## Resultados locales del evaluador de conocimientos y corrección de métricas — 2026-11-24

- El usuario ejecutó en un clon limpio las 11 pruebas de `test_knowledge_pack_quality.py`: todas pasaron. La auditoría reportó 48/48 áreas como `foundation_draft`, 0 expert-ready, cero fuentes verificadas y secciones requeridas ausentes. El caso `foundations` mostró siete secciones faltantes, 0 fuentes, sin laboratorio validado y sin revisión independiente confiable.
- El resultado reveló una ambigüedad del informe: `awaiting_external_evidence_count=0` solo contaba áreas cuya estructura editorial ya estaba completa. No contaba áreas `foundation_draft` que además carecían de fuentes, laboratorio y revisión.
- Corrección en esta rama: cada área ahora informa `external_evidence_pending`; el resumen separa `external_evidence_pending_count`, `source_evidence_pending_count`, `lab_evidence_pending_count` e `independent_review_pending_count`. La CLI diferencia borradores de áreas con evidencia externa pendiente. Se conserva `awaiting_external_evidence_count` con su semántica estricta (estructura completa pero evidencia pendiente).
- Se añadieron regresiones para el estado real de las 48 áreas, un fixture experto completamente evidenciado y el caso de una fuente pendiente de licencia.
- Commits: [8e4b51b](https://github.com/Xero-29/CYBER_AI/commit/8e4b51b09a8f1a3c7d5299c5684c534cc82ed248), [8804fab](https://github.com/Xero-29/CYBER_AI/commit/8804fabad87de96fd1405e1c03d30b328d73589f), [246660f](https://github.com/Xero-29/CYBER_AI/commit/246660ffeffd473a368266ce9051f217889b4f44).
- Pruebas locales del cambio nuevo: no ejecutadas por el entorno remoto de edición. Deben ejecutarse en el clon local. CI del HEAD final aún no confirmado; no declarar checks verdes.
- Auditoría de integración: rama `codex/security-integrity-audit` tiene 367 commits exclusivos y está 576 commits detrás de `main`; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No se ha intentado integrar ni modificar `main`. PRs abiertos existentes #20, #18, #16, #17, #14 y #13 entre otros; no se creó PR duplicado. PR #2 se mantiene cerrado/fusionado según la inspección anterior.


## Verificación local confirmada del HEAD de conocimiento — 2026-11-24

- El usuario confirmó que el clon local quedó exactamente en `f5d5db43fef8008a71cee8639cc1f0a1d953ee00` mediante `git rev-parse HEAD` después de `git pull --ff-only`.
- En ese HEAD, `python3 -m unittest discover -s tests -p 'test_knowledge_pack_quality.py' -v` ejecutó 11 pruebas y todas pasaron.
- La CLI reportó: 48 áreas; 0 expert-ready; 48 borradores; 48 con evidencia externa pendiente; 48 con bloqueo de fuentes; 48 con bloqueo de laboratorio; 48 con revisión independiente pendiente. `--json` confirmó los mismos contadores y `errors: []`.
- El contador `awaiting_external_evidence_count=0` se mantiene deliberadamente con su definición estricta: solo áreas con estructura editorial completa y evidencia externa pendiente. No contradice `external_evidence_pending_count=48`, que incluye también los borradores incompletos.
- Esta ejecución verifica el comportamiento del evaluador y las regresiones, no la calidad sustantiva de la biblioteca. Ninguna especialidad está aprobada: las 48 siguen en `foundation_draft`, con 0 fuentes verificadas y sin evidencia de laboratorio ni revisión independiente.
- GitHub no reportó status checks ni workflow runs asociados a este HEAD en la consulta realizada. CI para este SHA sigue sin estar demostrado; no declarar CI verde.
- Reconsulta de divergencia en GitHub: `codex/security-integrity-audit` está 371 commits por delante y 576 por detrás de `main`, con ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No se modificó `main` ni se inició integración automática.
- Trabajo de conocimiento ya presente en PR #18 (#17 como base) no está incorporado en esta rama: incluye dossiers para las 48 especialidades, desarrollo granular de Foundations y AI Red Team, y auditorías que identifican 0 claims respaldados y duplicación transversal sustancial. PR #18 permanece Draft; su material debe reconciliarse con la rama de seguridad antes de integrarlo, no copiarse a ciegas ni duplicarse.

## Endurecimiento de proveedores IA y reconciliación del estado — 2026-11-28

- **Habilitación explícita:** `resolve_provider()` y `request()` exigen `enabled is True`; valores ausentes, `1`, cadenas truthy y otros tipos no autorizan llamadas. Se validan los tipos de configuración, protocolo y `base_url` antes de importar código de plugin. Los proveedores locales predeterminados de `agent_runner.py` y `model_memory_manager.py` declaran la habilitación explícitamente.
- **URLs base:** se rechazan credenciales, query/fragmento, controles, percent-encoding, barras inversas, puertos vacíos/fuera de rango, segmentos `.`/`..` y barras dobles. HTTP solo se permite en loopback. La validación se aplica también a `base_url` de plugins cuando está configurada; no restringe el tráfico que el propio código del plugin decida abrir.
- **Endpoints y payloads:** `request()` permite `api/chat`, `api/embed` y `api/ps`; `api/tags` queda reservado a Ollama y exige `model_listing`. Protocolos, endpoints y payloads se validan antes de cargar código de plugin o invocar transporte. La respuesta de catálogo debe contener `models` como lista.
- **Pruebas de regresión añadidas:** URLs ambiguas, segmentos de ruta y puertos, enablement no booleano/ausente, configuración malformada, endpoints traversal, payload no objeto, catálogo Ollama inválido, base URL de plugin no segura y rechazo antes de importar plugins. Se actualizaron pruebas de los proveedores locales predeterminados.
- **Límite operativo:** los plugins se importan y ejecutan en el proceso Python del núcleo. No son aislados por Docker ni por `process_isolation.py`; pueden acceder a archivos, secretos y red del proceso. La política de egress y la revisión de plugins requieren aislamiento externo y cadena de suministro controlada.
- **Documentación reconciliada:** `docs/PROVIDER_PLUGIN_CONTRACT.md` describe enablement estricto, validación previa a import, endpoints, límites de URL y ausencia de egress enforcement para plugins. `docs/IMPLEMENTATION_MATRIX.md` separa los controles implementados de las brechas de despliegue. `docs/THREAT_MODEL.md` refleja la firma HMAC de backups, los límites reales de supply-chain y el riesgo de plugins. `README.md` aclara el opt-in explícito para backups sin firma.
- **Commits de código y regresiones:** [00e1886](https://github.com/Xero-29/CYBER_AI/commit/00e1886c2be59ca2c0450b952d21e2668f884dcd), [330a394](https://github.com/Xero-29/CYBER_AI/commit/330a394828317d92b75cc0d229e98393a3951862), [07ab5f4](https://github.com/Xero-29/CYBER_AI/commit/07ab5f43601499f7d22a1c015139e28090c2b5aa), [b945149](https://github.com/Xero-29/CYBER_AI/commit/b94514940ec4f2cf4e17ad89000152f9b7a566aa), [e2682a6](https://github.com/Xero-29/CYBER_AI/commit/e2682a6a70b04ebf0525093773533ee9da6802ad), [dbff76f](https://github.com/Xero-29/CYBER_AI/commit/dbff76ff9affa569b85ac2401629837a75d4eb1b), [703fb82](https://github.com/Xero-29/CYBER_AI/commit/703fb82f61bf13bd968dac0e16e5d30c066fd36e), [d91d686](https://github.com/Xero-29/CYBER_AI/commit/d91d6862df6a50786136ffaaae817dc86b191dde), [c00a4a4](https://github.com/Xero-29/CYBER_AI/commit/c00a4a4a5c4e830479be62b27f24d8aae01165d0), [a40d39b](https://github.com/Xero-29/CYBER_AI/commit/a40d39be0d0f1edfb159ed96ef2bfe35a918d852), [077fbb7](https://github.com/Xero-29/CYBER_AI/commit/077fbb7835118e01459a0dcf9057269aa8b4218d), [c18da86](https://github.com/Xero-29/CYBER_AI/commit/c18da868b63c00d49278ba68b0994630232dfcb4), [8b4b5f4](https://github.com/Xero-29/CYBER_AI/commit/8b4b5f4c1b38f76ec0601b423c101ee1f7a5f7a3), [35f4657](https://github.com/Xero-29/CYBER_AI/commit/35f4657db4772c0bccb189c2a4964b5a32b283b9), [e3af453](https://github.com/Xero-29/CYBER_AI/commit/e3af453cc314d205d4e4d3fdc665abc9799ab961), [d04c966](https://github.com/Xero-29/CYBER_AI/commit/d04c9667a41dfe845b9808afd7847731201eafe7), [8d302dd](https://github.com/Xero-29/CYBER_AI/commit/8d302dd49f43b90baccf796ab647d61c518afd31), [f105401](https://github.com/Xero-29/CYBER_AI/commit/f10540169adb1efb4990e9c8dfdc364fe75677d0), [967e032](https://github.com/Xero-29/CYBER_AI/commit/967e032cd1b21de98fee636cfc9323066a3042ed) y [ebafae5](https://github.com/Xero-29/CYBER_AI/commit/ebafae592147de8c52016634354973d73f63ee5b).
- **Commits documentales:** [253d880](https://github.com/Xero-29/CYBER_AI/commit/253d880201e5dba32a0e839f5599137e37fb1bb0), [de7a345](https://github.com/Xero-29/CYBER_AI/commit/de7a345b1ccabf60b6080d0b472e8d4164aec394), [6e29e40](https://github.com/Xero-29/CYBER_AI/commit/6e29e40ab3cf37eba53c2c84d4bedb3208399252), [e66b0f4](https://github.com/Xero-29/CYBER_AI/commit/e66b0f45720b2fc4e3f976715ae04737b1a9e408), [96d9c64](https://github.com/Xero-29/CYBER_AI/commit/96d9c64a004e2e754a60e2d8a1df68143349beda), [c54f26d](https://github.com/Xero-29/CYBER_AI/commit/c54f26d16c2722475c1d06bbe1dfc09920633eec), [4a59b1d](https://github.com/Xero-29/CYBER_AI/commit/4a59b1d2dd321e7877218713a317f4146a61be26) y [f9cd23c](https://github.com/Xero-29/CYBER_AI/commit/f9cd23c32356876ca1fe1bd5a5d903086db27ded).
- **Pruebas:** no se ejecutaron localmente por falta de un clon/entorno Python de este repositorio en esta sesión. Los workflows de Python y Docker del SHA `f9cd23c32356876ca1fe1bd5a5d903086db27ded` estaban `in_progress`; esta actualización documental dispara nuevas ejecuciones y no debe declararse verde hasta inspeccionar ambos workflows sobre el HEAD resultante.
- **Divergencia con `main`:** antes de este commit de estado, la rama tenía 520 commits exclusivos y estaba 576 commits detrás; ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. Este commit suma otro commit a la rama sin cambiar `main`. No hay un único commit exclusivo de `main`: hay 576. Entre los cambios identificados están el merge de PR #2 (`478c6ddc676221e4c07b8c5780f127bc5a9e749e`), el ciclo metacognitivo (`387104756d0f8307c39a46a1ea2df07671bd81c9`), el perfil E440 (`554ec1cdd45de3bb0e0f24156b0a9a8ac19193da`) y su documentación (`658a565acd0a5568bb56a1a7482f44260cd9efd1`). Se preserva toda esa línea; no se ha hecho merge, rebase ni cherry-pick.
- **PRs y protección:** PR #2 está cerrada y fusionada el 2026-11-17. No existe PR abierta con esta rama como head; las PRs #21–#28 y otras siguen en ramas separadas. La rama está sin protección (`protected=false`) y no hay required checks configurados.


## Límites adicionales de proveedores IA — 2026-11-28

- **Importación de plugins:** `provider_capabilities()` e `installed_models()` ahora validan el protocolo y requieren `enabled is True` antes de importar o consultar código de plugins. La enumeración de modelos de un plugin exige además que declare `model_listing`; tener un método `installed_models()` no concede esa capacidad.
- **Rutas Gemini:** el adaptador valida el identificador de modelo como un único segmento ASCII de hasta 128 caracteres antes de construir las rutas de chat/embeddings. Se rechazan traversal, separadores, porcentajes, dos puntos, URLs y tipos/valores vacíos.
- **Regresiones:** pruebas para impedir importación de plugins deshabilitados, exigir la capacidad `model_listing` y rechazar identificadores Gemini que intenten alterar la ruta antes de invocar transporte.
- **Commits:** código [c8b1775](https://github.com/Xero-29/CYBER_AI/commit/c8b177503a0b335e9f93147f24140bdf67e4636a), pruebas [3bf2e1e](https://github.com/Xero-29/CYBER_AI/commit/3bf2e1e06c24a4f412533f72c1fda4f5e90f05d7), contrato [75c7c8d](https://github.com/Xero-29/CYBER_AI/commit/75c7c8d85f28157098a6fa9efabcb7a2db5b273e).
- **Validación:** no se ejecutó la suite localmente porque esta sesión no dispone de un checkout/entorno de ejecución del repositorio. Los workflows se deben revisar en el HEAD final exacto; las ejecuciones de commits anteriores no validan commits posteriores.
- **Divergencia:** inmediatamente antes de esta actualización documental, la rama estaba 524 commits por delante y 576 por detrás de `main`, con ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. No existe un único commit exclusivo de `main`: GitHub informa 576. No se hizo merge, rebase, cherry-pick ni modificación de `main`.
- **PRs:** PR #2 sigue cerrada y fusionada (merge commit `478c6ddc676221e4c07b8c5780f127bc5a9e749e`). No hay PR abierta cuyo head sea esta rama; las PRs #21–#28 y las demás abiertas pertenecen a ramas distintas. La rama informa `protected=false`; la protección de rama sigue siendo una configuración externa pendiente.


## Frontera de metadatos de plugins y catálogo Gemini — 2026-11-28

- **Plugins deshabilitados:** las funciones públicas de inspección de capacidades y catálogo rechazan plugins sin `enabled is True` antes de importarlos. La configuración `base_url`, si existe, también se valida antes de cargar el módulo.
- **Capacidad de catálogo:** `installed_models()` solo invoca el método del plugin si este declara `model_listing`; valida que el resultado sea lista/tupla/conjunto, hasta 10.000 elementos, nombres no vacíos, normalizados y de máximo 256 caracteres. Los resultados inválidos fallan cerrados.
- **Gemini:** el identificador de modelo se valida como un único segmento ASCII seguro antes de construir rutas de chat o embeddings. Los tests cubren traversal, slash, dos puntos, porcentaje, URL, tipos incorrectos y valores vacíos.
- **Commits:** código [c8b1775](https://github.com/Xero-29/CYBER_AI/commit/c8b177503a0b335e9f93147f24140bdf67e4636a), [d999582](https://github.com/Xero-29/CYBER_AI/commit/d999582117393eab529df22ceafa500e245f3f18), [268f785](https://github.com/Xero-29/CYBER_AI/commit/268f78531bbf534bcacb7d88d82927f7b4ac33f7); regresiones [3bf2e1e](https://github.com/Xero-29/CYBER_AI/commit/3bf2e1e06c24a4f412533f72c1fda4f5e90f05d7), [b632fdb](https://github.com/Xero-29/CYBER_AI/commit/b632fdba6bc32b70e7916de1cd7bf4e599cbc1a0), [1c47947](https://github.com/Xero-29/CYBER_AI/commit/1c47947fa96c3e587afbfbf158a0553a2eb028c9); contrato [5c6ac17](https://github.com/Xero-29/CYBER_AI/commit/5c6ac17c4ec29984f2e90ff91bc9f37dfe7ada00), [03058f1](https://github.com/Xero-29/CYBER_AI/commit/03058f1ac533853931c6a1d7fd08279e5dcca37a), [e6850fb](https://github.com/Xero-29/CYBER_AI/commit/e6850fbd8753016c27d57f8587e5a43ba78e8987).
- **Validación local:** no ejecutada; esta sesión no tiene checkout ni entorno Python del repositorio. No se afirma que estas pruebas hayan pasado.
- **CI:** el SHA que resulte de esta actualización documental debe tener workflows Python y Docker completados con `success`; los runs de HEAD anteriores se consideran históricos y no validan este cambio.
- **Integración:** antes de esta actualización, comparación con `main`: 532 commits exclusivos de esta rama y 576 exclusivos de `main`, ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. La divergencia es amplia; no se integró nada ni se modificó `main`. PR #2 continúa cerrada/fusionada y no hay PR abierta para esta rama. `protected=false`; configurar protección/required checks sigue pendiente.


## Diagnóstico de suite bloqueada y trazas periódicas — 2026-12-11

- **Evidencia CI:** en Python Tests, run `46909544900`, job `148380565791`, el paso `Run complete local verification` alcanzó el timeout de 45 minutos. En Docker Sandbox, run `46909544524`, job `148380575514`, el mismo paso alcanzó el timeout de 15 minutos. Ambos concluyeron `cancelled`; no son éxitos ni fallos de aserciones.
- **Última salida observada:** Python dejó como última prueba iniciada `test_evidence_rejects_symlinked_parent_before_creating_children` de `tests/test_tool_adapters.py`, sin línea de finalización. Esto localiza el último punto visible, pero no demuestra que el cuerpo de esa prueba sea la causa; los logs no contienen stack trace ni excepción.
- **Remediación diagnóstica:** se añadió `run_tests_with_diagnostics.py`, que ejecuta la misma suite descubierta bajo `tests` con `faulthandler.dump_traceback_later(120, repeat=True)`. `verify.sh` usa ahora ese runner para emitir stacks de todos los hilos cada 120 segundos si una prueba se bloquea. No se aumenta el timeout ni se oculta el bloqueo.
- **Commits:** runner [e0e83fa](https://github.com/Xero-29/CYBER_AI/commit/e0e83fa80baa8640c5c5a17e113f56e784eb0fb2); integración en verificación [ccd9ed6](https://github.com/Xero-29/CYBER_AI/commit/ccd9ed68b541e97dffff3bfad3bd44dc608ef0ec).
- **Pruebas:** no hay ejecución local disponible en esta sesión. Los cambios acaban de publicarse; las nuevas ejecuciones de Actions deben inspeccionarse sobre el HEAD que incluya ambos commits. Hasta entonces no se afirma que el runner ni la suite hayan pasado.
- **Reversión:** revertir primero el commit de integración `ccd9ed6` y después el runner `e0e83fa`; no requiere tocar otros archivos ni ramas.
- **Integración:** comparación vigente consultada antes de estos commits: 564 commits exclusivos de esta rama y 576 exclusivos de `main`, ancestro común `cae816d6037b56f017c2fbdbb3e98ef00df58c1d`. La divergencia sigue siendo amplia; no se integra automáticamente ni se modifica `main`. PR #2 permanece cerrada y fusionada en `478c6ddc676221e4c07b8c5780f127bc5a9e749e`.
