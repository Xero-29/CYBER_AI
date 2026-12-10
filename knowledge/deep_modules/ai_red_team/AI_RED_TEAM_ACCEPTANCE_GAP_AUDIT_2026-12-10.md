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

El desarrollo teórico contiene siete líneas temáticas y el catálogo ART-01 a ART-18 dieciocho casos sintéticos. ART-10…ART-18 amplían procedencia, delegación, comunicación interagente, privacidad por política, aprobación humana, modalidades, límites de ejecución, conflicto de fuentes y retest. El harness local es determinista, no necesita modelo ni red. Los casos de privacidad, multimodal y ejecución son simulaciones de política, no pruebas de membership inference, OCR/ASR, RCE ni aislamiento real. La sonda de modelo está separada y exige opt-in explícito para acceso remoto.

La cobertura es **parcial**: los dieciocho casos amplían la cobertura sintética, pero siguen sin cubrir de forma suficiente los siete temas ni los diez riesgos de OWASP LLM/Agentic 2026. ART-10, ART-12, ART-14, ART-17 y ART-18 cubren parcialmente supply chain, comunicación interagente, confianza humana, misinformation y retest en forma sintética. ART-13 no mide membership inference/model extraction; ART-15 no ejecuta OCR/ASR/video; ART-16 no prueba aislamiento real. El crosswalk y los límites están en [Matriz de cobertura y brechas](AI_RED_TEAM_COVERAGE_MATRIX_V1.md).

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
2. Completar el mapeo de las siete líneas teóricas a ART-01…ART-18 y documentar cobertura, casos no cubiertos y riesgos excluidos.
3. Revisar los 16 registros restantes, eliminar alias no necesarios y fijar versiones de frameworks/estándares.
4. El harness V2 ya emite evidencia estructurada con commit, versión, fixtures, configuración, hashes, resultados y límites; el CI la conserva como artifact. Falta vincular evidencia de laboratorio y evaluación externa al manifiesto.
5. Evaluar los casos en frío con rúbrica, dataset congelado, doble evaluación y adjudicación.
6. Registrar revisión independiente y cerrar no conformidades.
7. Solo después de aprobación y autorización separada, diseñar prueba caliente en entorno aislado, con kill switch, límites y sin credenciales/activos productivos.

## 6. Regla de aceptación

No promover a T1–T5/O1–O5, no activar Skills y no declarar `expert_ready` por tener siete fuentes, siete temas o dieciocho casos. La aceptación exige evidencia específica, cobertura justificada, evaluación supervisada y revisión independiente.
