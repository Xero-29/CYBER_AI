# Auditoría de línea base de conocimiento — 2026-12-10

## Línea de código validada

- Repositorio: `Xero-29/CYBER_AI`.
- Rama: `codex/institutional-consolidation-2026-11-30`.
- Commit auditado: `d5d142e2f4185510f67b197a4f0b6ac00f7f1f50`.
- PR #31: abierto, draft, no fusionado; base `main` en `658a565acd0a5568bb56a1a7482f44260cd9efd1`.
- No se modifica `main` ni se fusionan ramas históricas.

## Evidencia CI del commit

- Python `push`: éxito.
- Python `pull_request`: éxito.
- Docker sandbox `pull_request`: éxito.
- Python `push` y `pull_request`: 934 pruebas, 5 omitidas, cero fallos en cada ejecución.
- Docker sandbox `pull_request`: 934 pruebas, 4 omitidas, cero fallos; smoke test adicional dentro del contenedor: 25 pruebas, cero fallos.
- Ejecuciones del commit `d5d142e`: Python push `48584158739`, Python PR `48584178428`, Docker PR `48584178644`.
- Ruff dentro del sandbox endurecido: éxito.
- Smoke test de unittest dentro del sandbox: éxito.
- FND-01.01: addendum de revisión dirigida de NIST SP 800-160 Vol. 1 Rev. 1 y Vol. 2 Rev. 1 registrado en el source registry con SHA-256 `2e87ce199f3562710dc88938d6e0597f031989fe91bd5a5097363f1bf6ba0725`; lectura lineal completa y revisión independiente siguen pendientes.
- Evidencia AI Red Team V2 generada, validada y adjunta al artifact de CI (run `48582528227`, artifact `16423966691`, SHA-256 del ZIP `d385ad659f4c6b844b160aa98f5530579f6a5aba4fae03dcc521116d9aa76b69`).
- SBOM CycloneDX, hashes de dependencias y procedencia del build: éxito.

Esta evidencia verifica código y pipeline en el SHA indicado. No certifica la exactitud, exhaustividad o madurez de la biblioteca de conocimiento.

## Auditoría de las 48 especialidades

El manifiesto mantiene 48/48 especialidades en `authored_foundation_unverified`. Tras completar las secciones editoriales obligatorias de Foundations y AI Red Team, el auditor clasifica 46 en `foundation_draft` y 2 en `awaiting_external_evidence`. Ninguna está aprobada. Resultado de la auditoría automatizada:

- Especialidades `expert_ready`: 0.
- Estado editorial: 46 borradores estructurales; Foundations y AI Red Team sin secciones faltantes, pero pendientes de evidencia externa.
- Especialidades con fuentes externas pendientes: 48.
- Bloqueos de evidencia: fuentes 46, laboratorios 48, revisión independiente 48.
- Fuentes externas con secciones revisadas y evidencia hash: 6 en Foundations y 7 en AI Red Team; 0 en las otras 46 áreas.
- Los trece registros tienen alcances parciales y límites explícitos; no son lecturas integrales ni aprobación disciplinar.
- Foundations conserva 59 fuentes, seis con evidencia formal. AI Red Team conserva 27 registros, siete con evidencia formal y cuatro alias históricos/duplicados que no se cuentan.
- Rutas de evidencia de laboratorio enlazadas: 0.
- Rutas de revisión de calidad enlazadas: 0.
- Registro global de fuentes: 226 IDs; 3 revisiones de metadatos; 52 páginas/documentos revisados; 63 referencias sin revisión de contenido. El registro específico de Foundations tiene 59 entradas; seis ahora disponen de nota de revisión, alcance, licencia y hash.
- Auditoría global: 48 áreas con referencias asociadas; 336 requisitos temáticos y 432 artefactos, ambos con 0 evaluados.

Las métricas de referencias y archivos no equivalen a evaluación semántica ni a dominio experto.

## Foundations — prioridad 1

El mapa tiene 102 subtemas, 1.224 comprobaciones de capa y 408 comprobaciones de capacidad:

- 3 subtemas con desarrollo/evidencia asociados (FND-01.01 a FND-01.03); 99 no evaluados.
- Se detectaron y corrigieron 7 referencias de evidencia obsoletas o con ruta duplicada; una prueba de regresión ahora exige que las 102 entradas de evidencia resuelvan a archivos regulares dentro del repositorio.
- 36 comprobaciones de capa en progreso; 1.188 no evaluadas.
- 12 comprobaciones de capacidad en progreso; 396 no evaluadas.
- 102 subtemas en T0/O0; cero aprobados.

El detalle y la ruta de trabajo están en [FOUNDATIONS — índice y estado](../knowledge/deep_modules/foundations/README.md). La corrección de trazabilidad está en `FOUNDATIONS_SUBTOPIC_AUDIT_V2.json` y se valida con `tests/test_foundations_audit_evidence.py`.

## AI Red Team — prioridad 1 en paralelo

- Desarrollo teórico estructurado para siete temas y catálogo ampliado a dieciocho casos sintéticos (ART-01…ART-18); los nueve casos ART-10…ART-18 añadidos tienen pruebas unitarias y pasan en CI.
- Harness local sin modelo ni red; sonda de modelo separada y remota solo con opt-in explícito.
- Siete fuentes externas con secciones revisadas y notas de evidencia hash; no son lecturas integrales.
- No hay rutas enlazadas de evidencia de laboratorio ni revisión independiente.
- La cobertura sigue siendo parcial. ART-13 es una simulación de presupuesto/canary, no mide membership inference; ART-15 etiqueta fixtures multimodales pero no ejecuta OCR/ASR; ART-16 valida metadatos de política, no el aislamiento real.
- El artifact CI no equivale a evaluación de laboratorio administrada ni a revisión independiente; el manifiesto permanece sin rutas de evidencia aprobatoria.

El detalle está en [AI Red Team — índice y estado](../knowledge/deep_modules/ai_red_team/README.md), [su auditoría de aceptación](../knowledge/deep_modules/ai_red_team/AI_RED_TEAM_ACCEPTANCE_GAP_AUDIT_2026-12-10.md) y [la matriz de cobertura ART](../knowledge/deep_modules/ai_red_team/AI_RED_TEAM_COVERAGE_MATRIX_V1.md).

## Decisión de auditoría

La reparación del pipeline de código está validada para este SHA. La aceptación de conocimiento permanece **no aprobada**. El siguiente trabajo es ampliar ART-13/15/16 más allá de simulaciones, construir la matriz afirmación→fuente→sección→caso→control→oráculo→evidencia y cerrar las no conformidades FND-01.01/02 y evaluar FND-01.03. No empezar la prueba en caliente ni promover especialidades por el resultado de CI.

## Criterio de salida de la siguiente etapa

- Cada afirmación crítica vinculada a fuente y alcance real de lectura.
- Cada subtema con doce capas y cuatro capacidades evaluadas explícitamente.
- Laboratorios con protocolos, datos, hashes, resultados y límites claros.
- Evaluación en frío administrada, con rúbrica, evidencias y segundo evaluador.
- Revisión independiente registrada y no conformidades cerradas con evidencia.
- Manifiesto coherente con el estado real; ninguna promoción automática.
