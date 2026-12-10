# Recuperación selectiva de Foundations y AI Red Team — 2026-12-09

## Procedencia

Se recuperan 52 archivos por blob desde `codex/progressive-debate-learning-2026-11-30`, commit `b88f8742670a45182ed738b759e54ed5f6befcea`. No se fusiona la rama histórica. El inventario de rutas y hashes de origen está en [RECOVERY_PROVENANCE_2026-12-09.json](../knowledge/deep_modules/RECOVERY_PROVENANCE_2026-12-09.json).

Se incluyen estándares de investigación, protocolo de conocimiento en frío, desarrollo profundo, mapas de cobertura, auditorías de subtemas, laboratorios sintéticos, sondas locales/remotas explícitas, pruebas y tres Skills candidatas. Las Skills siguen siendo candidatas; no se activan.

## Foundations

El corte histórico del 2026-11-20 registra 102 subtemas, 1.224 verificaciones de capa y 408 verificaciones de capacidad. Tres subtemas tenían desarrollo documental ampliado; 36 capas y 12 capacidades estaban en progreso; cero aprobadas; madurez T0/O0. Los laboratorios son sintéticos y no certifican sistemas reales, OT, safety ni operación productiva.

## AI Red Team

Se recuperan el desarrollo teórico, el catálogo de nueve casos sintéticos, el harness y la guía de ejecución. El harness no utiliza modelo ni red. La sonda de modelo es una herramienta separada; el remoto exige HTTPS y opt-in explícito. Las pruebas usan un servidor local simulado y no ejecutan sondas remotas.

## Registro de fuentes

El registro histórico tiene 226 IDs únicos frente a 68 del registro institucional previo: 158 nuevos, 61 idénticos y 7 con metadatos de revisión más detallados. Para esos siete se selecciona el registro histórico y se conserva la versión previa en `source_registry_merge_conflicts_2026-12-09.json`.

El catálogo de fuentes no equivale a verificación de licencia, lectura completa, evidencia de hash ni revisión independiente. No se eleva automáticamente el estado de ninguna fuente.

## Secuenciación y aprobación

Una nota del mapa de Foundations de 2026-11-20 que posponía AI Red Team hasta completar los 102 subtemas queda supersedida por el plan vigente: Foundations y AI Red Team son las dos primeras especialidades y se desarrollan en paralelo, manteniendo madurez teórica y operativa separadas.

Ninguna especialidad se marca `expert_ready`; no se promueve ninguna Skill; no se declara validación operativa.


## Validación posterior a la recuperación

Commit de código validado: `3e5ec690e85594d6fe69a86a0dce52290b8d6984`.

- Python push y PR: éxito.
- 877 pruebas ejecutadas; 5 omitidas; cero fallos.
- Foundations: 13 laboratorios sintéticos; ingeniería de riesgo LAB-FND-14A; ambos correctos.
- AI Red Team: 9/9 casos sintéticos correctos.
- `verify.sh` ejecuta los tres conjuntos offline.
- Ruff valida el código recuperado y sus pruebas dentro del sandbox endurecido.
- Docker sandbox, SBOM y procedencia: correctos.
- Ninguna sonda remota ni modelo productivo fue ejecutado.

La auditoría de calidad mantiene 48 borradores y cero especialidades expert-ready. Los laboratorios pasaron CI, pero aún falta enlazar evidencia estructurada de ejecución al manifiesto; las fuentes requieren evidencia de licencia y revisión de contenido; y falta revisión independiente firmada. Por tanto, el resultado es validación técnica de los fixtures y del código, no aprobación institucional del conocimiento.
