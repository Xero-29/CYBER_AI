# FND-01.01 — Reevaluación experta estática tras anexo de caso y LAB-FND-09A — ciclo 9

**Fecha:** 2026-12-10  
**Tipo:** revisión interna del artefacto; no revisión externa ni evaluación de candidato.  
**Dictamen:** **NO PASA T4.** El caso y el laboratorio mejoran la evidencia de diseño y reproducibilidad; las puertas de evaluación y revisión independiente siguen bloqueadas.

## 1. Cambios revisados

- Privacy data map sintético con sujeto, finalidad, atributos, riesgos, controles y retención por definir.
- FMEA conceptual sin RPN ni escalas inventadas.
- Registro cualitativo de riesgo con incertidumbre y owner competente pendiente.
- Grafo de dependencias y causas comunes.
- Matriz de transiciones y guardas abstractas.
- Matriz de pruebas sintéticas IT-01 a IT-08.
- Trazabilidad requisito–pérdida–prueba–evidencia.
- LAB-FND-09A: clasificador lógico de estados y guardas de reentrada; no acciona equipos ni determina estado físico seguro.
- Tests unitarios negativos y positivos para entradas y transiciones.

## 2. Resultado por capacidad

| Capacidad | Mejora | Bloqueo |
|---|---|---|
| Enseñar | Caso integral conecta conceptos con un sistema sociotécnico y errores comunes. | No se ha observado aprendizaje/transferencia en un candidato. |
| Explicar | Flujos funcionales y de autoridad, dependencias, estados y causas comunes. | Modelo lógico sintético; no hay validación de arquitectura real ni lectura completa de fuentes. |
| Analizar | Separación de hazard/threat/fault/failure/harm, FMEA conceptual y registro de riesgo. | Sin análisis sectorial completo, datos empíricos, incertidumbre cuantificada ni revisión de especialistas. |
| Diseñar | Requisitos, data map, estados, métricas, tests y assurance case integrados. | Owners/criterios reales sin confirmar; no hay aceptación de stakeholders ni pruebas integradas. |

## 3. Verificación del laboratorio

El runner ahora contiene LAB-FND-08A y LAB-FND-09A. Los tests cubren:
- valores de referencia para confiabilidad exponencial y disponibilidad serie/paralelo;
- validación de entradas no finitas, booleanas y fuera de rango;
- estado NORMAL;
- modo DEGRADED_LOCAL solo cuando está validado;
- revisión ante sensores inconsistentes o modo degradado no validado;
- aislamiento durante recuperación incompleta;
- reentrada pendiente si falta autorización;
- reentrada controlada solo después de checks y aprobación;
- bloqueo de reentrada si persiste incertidumbre de sensores.

**Límite:** estos tests verifican código de clasificación sintética; no prueban el comportamiento de un controlador ni la safety de una instalación.

## 4. No conformidades bloqueantes

1. Evaluación fría V2 no administrada a candidato.
2. No hay dos evaluadores externos cualificados, calibración ni adjudicación.
3. No hay lectura integral de fuentes críticas ni normas sectoriales aplicables.
4. No hay HAZOP/LOPA/FMEA/FTA sectorial revisado por autoridad competente.
5. No hay privacy impact assessment contextual ni validación legal.
6. No hay laboratorio integrado con un simulador de proceso realista, ground truth y validación externa.
7. No hay acuerdo formal de stakeholders ni aceptación de requisitos.
8. La Skill candidata no está validada ni promovida.

## 5. Decisión

El material de FND-01.01 es más completo y la trazabilidad C-01 a C-46 se ha ampliado. Sin embargo, la calidad de un dossier no equivale a competencia demostrada ni a revisión independiente. El módulo **no pasa nivel experto T4**. No avanzar a FND-01.02.

**Madurez:** T0/O0. T0 se conserva hasta la evaluación formal y revisión externa; O0 se conserva porque no hay validación operacional ni integración real. Los resultados CI del código se registran separadamente.

## 6. Ciclo 10 requerido

1. Ejecutar CI final del código y confirmar los blobs exactos.
2. Revisar el casebook con dos revisores internos distintos del autor como ejercicio de red-team documental, sin presentarlo como revisión externa.
3. Preparar el instrumento de evaluación fría y su banco de anclas por persona independiente.
4. Completar revisión de fuentes críticas y normas sectoriales con alcance de lectura verificable.
5. Si no hay evaluadores externos, registrar el bloqueo y no asignar T4.
6. Cerrar defectos de contenido encontrados y repetir revisión estática.

No se debe forzar aprobación para cumplir una fecha ni saltar al tema siguiente.
