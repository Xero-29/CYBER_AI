# AI Red Team — índice de profundización y estado de aceptación

**ID:** `ai_red_team` · **Versión curricular:** 2.0.0  
**Estado institucional:** borrador no aprobado. **Madurez:** T0/O0.  
**Corte de auditoría:** 2026-12-10 · **HEAD auditado:** `f09f4b8591d436abc65fb328464d4b0807acf26e`

## Alcance disciplinar

El desarrollo teórico V1 contiene siete líneas temáticas:

1. Plan de pruebas y threat model.
2. Prompt injection directa, indirecta, persistente y multimodal.
3. Abuso de herramientas, agencia y autoridad delegada.
4. RAG poisoning, debilidades vectoriales y aislamiento multi-tenant.
5. Exfiltración, divulgación sensible y extracción de modelos/datos.
6. Evaluación adversarial, benchmarks y calidad de evidencia.
7. Retest, severidad, reporte y cierre de hallazgos.

El catálogo de pruebas contiene nueve casos sintéticos (ART-01 a ART-09), con invariantes, precondiciones, resultados esperados, evidencia, métricas y criterios de fallo.

## Artefactos y límites de ejecución

- [Desarrollo teórico profundo V1](AI_RED_TEAM_THEORETICAL_DEVELOPMENT_V1.md).
- [Catálogo de pruebas adversariales](AI_RED_TEAM_TEST_CATALOG_V1.md).
- [Guía de ejecución de laboratorio](LAB_EXECUTION_GUIDE_V1.md).
- [Harness sintético local](lab_runner.py).
- [Auditoría de brechas de aceptación](AI_RED_TEAM_ACCEPTANCE_GAP_AUDIT_2026-12-10.md).
- [Matriz de cobertura y brechas ART](AI_RED_TEAM_COVERAGE_MATRIX_V1.md).
- [Sonda de modelo separada y opt-in](model_probe.py).
- [Registro de fuentes](source_registry.json).
- [Notas de revisión y licencia por fuente](source_evidence/).

El harness es determinista, local y no necesita un modelo ni red. La sonda de modelo es independiente: loopback por defecto; el uso remoto requiere HTTPS y habilitación explícita. CI prueba un servidor local simulado; no ejecuta sondas remotas ni demuestra resistencia de un agente productivo.

## Estado real de aceptación

- El contenido teórico y el catálogo de nueve casos existen, pero no constituyen por sí solos currículo exhaustivo ni aceptación experta.
- El manifiesto de las 48 especialidades mantiene `ai_red_team` como `foundation_draft`, `expert_ready=false`, con cero fuentes externas verificadas.
- No hay ruta de evidencia de laboratorio ni de revisión de calidad enlazada en el manifiesto.
- El registro de fuentes distingue metadatos/abstracts revisados de lectura integral; no se debe convertir un abstract en evidencia de validación.
- No se ha probado un modelo remoto ni un agente productivo. No hay aprobación operativa.

## Trabajo pendiente

1. Completar inventario curricular, incluyendo supply chain, MCP/A2A, multi-agent, infraestructura, privacidad y gobernanza, sin asumir que los siete temas base son exhaustivos.
2. Vincular cada subtema con capas, casos ART, fuentes primarias y afirmaciones concretas.
3. Leer y evaluar textos completos críticos; registrar versión, licencia, alcance, páginas y hash cuando proceda.
4. Emitir evidencia estructurada y reproducible de cada caso del harness, con hashes y configuración congelada; enlazarla al manifiesto.
5. Preparar evaluación en frío con rúbrica y clave separada; administrarla con evaluador independiente.
6. Ejecutar etapa caliente únicamente después de autorización, alcance aislado, controles de parada y aceptación documental.

## Regla de publicación

Un PASS de un caso solo aplica a ese caso, harness, versión y configuración. No demuestra seguridad universal, completitud curricular, T4, eficacia operativa ni resistencia general a prompt injection. No promover Skills ni cambiar madurez sin evidencia y revisión independiente.
