# Foundations — auditoría de brechas de aceptación FND-01 — 2026-12-10

**Rama:** `codex/institutional-consolidation-2026-11-30`  
**Corte:** 2026-12-10 · **Estado:** auditoría documental preliminar; no aprobación.  
**Normas:** `EXPERT_RESEARCH_STANDARD.md`, `COLD_KNOWLEDGE_EXECUTION_PROTOCOL.md`.

## 1. Alcance y resultado

La matriz vigente contiene 102 subtemas en nueve grupos, con doce capas y cuatro capacidades por subtema. Solo FND-01.01, FND-01.02 y FND-01.03 tienen desarrollo y referencias de evidencia asociados. Las 39 referencias de esos tres subtemas ahora resuelven a archivos existentes y están protegidas por una prueba de regresión.

| Métrica | Resultado |
|---|---:|
| Subtemas en el mapa | 102 |
| Subtemas con desarrollo/evidencia asociado | 3 |
| Subtemas no evaluados | 99 |
| Comprobaciones de capa en progreso | 36 / 1.224 |
| Comprobaciones de capacidad en progreso | 12 / 408 |
| Referencias de evidencia asociadas | 39 |
| Referencias de evidencia rotas | 0 |
| Madurez de todos los subtemas | T0 / O0 |
| Subtemas aprobados | 0 |

Los tres subtemas con desarrollo tienen las doce capas y las cuatro capacidades en `in_progress`; no hay estados `passed`. Los siete subtemas restantes de FND-01 y los 92 subtemas de FND-02 a FND-09 permanecen `not_assessed`.

## 2. Brechas por subtema

### FND-01.01 — Seguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia

**Evidencia:** desarrollo específico, crosswalk, fuentes y anexos; 21 referencias de evidencia, incluida revisión dirigida NIST 800-160. Las doce capas y cuatro capacidades siguen en progreso.

No conformidades registradas:

1. Lectura integral pendiente de fuentes primarias críticas, incluidas NIST SP 800-160 Vol. 1 Rev. 1 y Vol. 2 Rev. 1. El addendum del 2026-12-10 amplía secciones dirigidas, pero no equivale a lectura lineal ni revisión completa de referencias.
2. Aplicabilidad colombiana parcial para Ley 1581/2012 y el ámbito de agua para consumo humano; faltan análisis sectoriales de safety y validación jurídica independiente.
3. Instrumento V2 y protocolo de doble calificación preparados, pero no administrados; faltan dos evaluadores cualificados, hojas originales y adjudicación.
4. Revisión disciplinar independiente pendiente.
5. Contraste integral de modelos de confiabilidad y safety pendiente.

**Decisión:** mantener T0/O0. La preparación de evaluación y el contenido ampliado no equivalen a evaluación administrada ni revisión independiente.

### FND-01.02 — CIA y propiedades ampliadas

**Evidencia:** unidad específica, rúbrica y referencias; 12 referencias de evidencia. Las doce capas y cuatro capacidades siguen en progreso.

No conformidades registradas:

1. Lectura integral de estándares y fuentes primarias pendiente.
2. Evaluación en frío no administrada.
3. Revisión disciplinar independiente pendiente.
4. Normas de aplicación sectorial/colombiana pendientes.

**Decisión:** mantener T0/O0. No inferir dominio por disponer de rúbrica o explicación técnica.

### FND-01.03 — Activo, sujeto, objeto, recurso, dato, proceso, servicio, misión y stakeholder

**Evidencia:** unidad específica, ontología, pipeline de inventario, escenarios y seis referencias de evidencia. Incluye un laboratorio sintético (LAB-FND-13A) probado en CI.

**Límites:** el laboratorio valida reglas del fixture, no el descubrimiento de activos reales, exactitud de CMDB, cobertura de entornos híbridos ni seguridad de una instalación OT. El instrumento en frío no se ha administrado y no hay revisión independiente registrada.

**Decisión:** mantener T0/O0 e `in_progress`; la ausencia de una no conformidad enumerada no significa aceptación.

## 3. Registro de fuentes

El registro específico de Foundations contiene 59 entradas. Sus estados incluyen 14 revisiones de secciones seleccionadas, 3 revisiones de artículos seleccionados, 13 revisiones de metadatos/abstracts, 2 entradas de metadatos cuyo contenido no fue accedido y 3 referencias catalogadas sin revisión de contenido, además de páginas oficiales, versiones y alcances consultados.

Seis de las 59 entradas tienen ahora licencia revisada, alcance y secciones explícitas, fecha, nota de evidencia original y SHA-256 de esa nota. Cuatro corresponden a revisiones de secciones seleccionadas, una combina la revisión previa registrada de secciones con revalidación actual de metadatos/abstract, y una documenta el aviso y resumen de cambios de Release 5.2.0. Las otras 53 entradas siguen sin esa evidencia formal. El auditor cuenta seis fuentes externas verificadas para Foundations, pero no las trata como lectura integral.

## 4. Evidencia de laboratorio y revisión

- Los laboratorios sintéticos y sus pruebas de CI verifican código/fixtures bajo el entorno de CI.
- El manifiesto no enlaza evidencia estructurada de laboratorio aprobatoria para Foundations. El bloque de fuentes ya supera el mínimo de cinco registros, pero solo con alcance de secciones y notas de evidencia; no se interpreta como lectura integral.
- No existe registro de revisión de calidad independiente enlazado al manifiesto.
- No se ha administrado una evaluación supervisada con segundo evaluador.
- No se ha ejecutado validación caliente en activos reales, OT, safety ni sistemas productivos.

## 5. Secuencia de remediación

1. Cerrar FND-01.01 con lectura crítica de fuentes prioritarias, afirmación→fuente→alcance leído, revisión sectorial/jurídica y evaluación administrada.
2. Cerrar FND-01.02 con lectura primaria, escenarios prácticos y evaluación supervisada.
3. Evaluar FND-01.03 con dataset sintético congelado, ground truth, métricas, resultados, hash y reproducción independiente; separar esto de cualquier inventario real.
4. Desarrollar FND-01.04 a FND-01.10 con las doce capas y cuatro capacidades desde el inicio.
5. Continuar FND-02 a FND-09 en orden, sin copiar estados ni contenido entre grupos.
6. Vincular licencias, hashes, evidencia de laboratorio y revisión independiente al manifiesto antes de promover cualquier estado.

## 6. Regla de aceptación

No cambiar T0/O0, no marcar capas/capacidades `passed`, no activar Skills y no declarar Foundations `expert_ready` hasta que la evidencia específica cierre las puertas G1–G8. El resultado de CI es evidencia de software, no certificación del conocimiento ni de competencia profesional.
