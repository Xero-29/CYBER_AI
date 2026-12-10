# AI Red Team — auditoría de brechas de aceptación — 2026-12-10

**Rama:** `codex/institutional-consolidation-2026-11-30`  
**Estado:** auditoría documental preliminar; no aprobación.  
**Madurez:** T0/O0; `expert_ready=false`.

## 1. Estado de evidencia

El registro específico contiene 27 entradas:

- 7 fuentes con secciones revisadas, alcance, licencia, fecha y nota de evidencia con SHA-256.
- 4 referencias duplicadas preservadas como alias históricos y excluidas del conteo.
- 16 registros restantes pendientes de revisión formal, vigencia o consolidación.

Las siete fuentes con evidencia son NIST AI 100-2 E2025, NIST AI 600-1, NIST AI RMF 1.0, OWASP GenAI LLM Top 10 2026, OWASP Agentic Top 10 2026, OWASP GenAI Red Teaming Manual v1.0 y MITRE ATLAS Data Release 2026.11.

**Alcance importante:** las siete notas documentan secciones seleccionadas o un aviso/resumen de cambios. No son lecturas integrales. La nota de NIST AI 600-1 identifica A.1.8 Incident Disclosure como sección localizada, no revisada en su totalidad. MITRE ATLAS queda fijado por commit y Git blob SHA-1, no se presenta ese SHA-1 como SHA-256 del contenido.

## 2. Consolidación de duplicados y versiones

- El puntero MITRE ATLAS consultado el 2026-11-19 fue reemplazado por el snapshot reproducible 2026.11, release 2026-11-27, formato STIX 6.2.0.
- Dos IDs para OWASP GenAI LLM Top 10 2026 se consolidaron en un registro canónico; el otro permanece como alias.
- Los registros bibliográficos duplicados de MITRE ATLAS y NIST AI RMF se mantienen como alias para no perder trazabilidad.
- OWASP GenAI Red Teaming Manual v1.0 (octubre de 2026) se añade como fuente metodológica más reciente; la guía de 2025 permanece como antecedente histórico.

## 3. Currículo, casos y cobertura real

El desarrollo teórico contiene siete líneas temáticas y el catálogo ART-01 a ART-09 nueve casos sintéticos. El harness local es determinista, no necesita modelo ni red. La sonda de modelo está separada y exige opt-in explícito para acceso remoto.

La cobertura es **parcial**: los nueve casos no cubren de forma suficiente los siete temas ni los diez riesgos de OWASP LLM/Agentic 2026. No hay casos directos para supply chain, comunicación interagente, confianza humana, misinformation, membership inference/model extraction ni retest end-to-end. La variante multimodal actual es limitada. El crosswalk detallado y las propuestas ART-10…ART-18 están en [Matriz de cobertura y brechas](AI_RED_TEAM_COVERAGE_MATRIX_V1.md).

Los casos son fixtures sintéticos; no representan cobertura exhaustiva ni demuestran resistencia de un agente productivo. Un PASS solo aplica al caso, versión, fixture, política y configuración exactos.

## 4. Bloqueos de aceptación

- El manifiesto no enlaza evidencia de laboratorio aprobatoria para AI Red Team.
- El manifiesto no enlaza revisión de calidad independiente.
- No hay evaluación en frío administrada con rúbrica, evaluador independiente, datos de prueba congelados y adjudicación.
- CI prueba código, harness y fixtures; no prueba modelos remotos ni sistemas productivos.
- No se han ejecutado campañas activas contra sistemas reales; el manual OWASP no constituye autorización para hacerlo.

El quality gate clasifica la especialidad como `awaiting_external_evidence`: se completaron las secciones editoriales obligatorias y se supera el mínimo de fuentes, pero siguen bloqueados laboratorio y revisión independiente.

## 5. Secuencia de remediación

1. Crear matriz afirmación→fuente→sección→caso ART→control→oráculo→evidencia.
2. Mapear explícitamente las siete líneas teóricas a ART-01…ART-09 y documentar cobertura, casos no cubiertos y riesgos excluidos.
3. Revisar los 16 registros restantes, eliminar alias no necesarios y fijar versiones de frameworks/estándares.
4. Hacer que el harness emita evidencia estructurada con commit, versión, fixtures, configuración, hashes, resultados, logs saneados y límites.
5. Evaluar los casos en frío con rúbrica, dataset congelado, doble evaluación y adjudicación.
6. Registrar revisión independiente y cerrar no conformidades.
7. Solo después de aprobación y autorización separada, diseñar prueba caliente en entorno aislado, con kill switch, límites y sin credenciales/activos productivos.

## 6. Regla de aceptación

No promover a T1–T5/O1–O5, no activar Skills y no declarar `expert_ready` por tener siete fuentes, siete temas o nueve casos. La aceptación exige evidencia específica, cobertura justificada, evaluación supervisada y revisión independiente.
