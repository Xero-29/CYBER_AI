# FND-01.01 — Reevaluación experta estática del caso integral — ciclo 8

**Fecha:** 2026-12-10  
**Tipo:** auditoría interna estática del nuevo caso integral; no evaluación de candidato ni revisión externa.  
**Artefacto principal:** `topics/FND-01-01_END_TO_END_REFERENCE_CASE_V1.md`  
**Dictamen:** **NO PASA T4.** El caso fortalece la unidad, pero aún no demuestra cobertura y competencia experta.

## 1. Resultado de revisión del caso

El caso ahora mantiene una cadena razonablemente completa:
- misión y stakeholders;
- pérdidas y objetivos;
- propiedades y evidencia;
- límites de sistema y flujos funcionales/de autoridad;
- dependencias comunes;
- distinción hazard/threat/fault/failure/exposure/harm;
- escenarios y alternativas;
- requisitos;
- métricas y denominadores;
- máquina de estados;
- verificación, validación y pruebas futuras;
- assurance claim/subclaims/evidence/assumptions/defeaters.

Esto mejora L3, L5, L6, L7 y L10 respecto de la línea base.

## 2. Hallazgos que siguen abiertos en el caso

1. **Análisis de peligros no completo:** el caso identifica hazards y escenarios, pero no contiene un HAZOP/FTA/FMEA/LOPA sectorial completo, ni severidades/probabilidades; no deben inventarse sin datos y autoridad.
2. **Requisitos no cerrados:** faltan propietarios asignados, trazabilidad de aceptación formal, umbrales sectoriales y evidencia de acuerdo de stakeholders.
3. **Privacy data map incompleto:** se identifican datos y controles generales, pero falta un inventario de campos, finalidad, base jurídica, sujeto, receptor, transformación, retención, eliminación y flujo transfronterizo según contexto real.
4. **Riesgo cuantitativo incompleto:** no hay registro de riesgo con incertidumbre, rangos, sensibilidad ni evidencia suficiente para probabilidades. No es correcto asignar scores numéricos con el contexto actual.
5. **Modelo de estados conceptual:** las guardas y transiciones todavía necesitan derivarse de requisitos y análisis de peligros del sistema específico.
6. **Sin laboratorio integrado:** LAB-FND-08A prueba fórmulas ideales; no existe una simulación integral de identidad, control local, datos, causa común, modo degradado y recuperación confiable.
7. **Sin validación de stakeholders:** no hay entrevistas, revisión de operadores ni aceptación formal.
8. **Fuentes:** la lectura completa de normas sectoriales y estándares críticos sigue pendiente.
9. **Evaluación:** las capacidades están ilustradas por soluciones modelo, pero no se ha administrado la prueba fría a un candidato.
10. **Revisión independiente:** no hay evaluadores externos cualificados ni adjudicación.

## 3. Evaluación por capacidad

| Capacidad | Estado del artefacto | Evidencia faltante |
|---|---|---|
| Enseñar | Progresión y errores conceptuales explicados | resultado de aprendizaje observado y transferencia |
| Explicar | Flujos funcionales, autoridad y dependencias | modelo formal validado y análisis de interfaces completo |
| Analizar | escenarios, pérdidas, alternativas y causas | análisis sectorial completo, incertidumbre y sensibilidad |
| Diseñar | requisitos, arquitectura, estados, métricas y assurance | aceptación de stakeholders, criterios sectoriales, pruebas integradas |

## 4. NC que bloquean T4

- NC-01: revisión independiente por especialistas.
- NC-02: evaluación fría supervisada, ciega y doblemente calificada.
- NC-03: revisión profunda de fuentes primarias críticas y normas sectoriales.
- NC-04: análisis de peligros y fallos completo para el dominio escogido.
- NC-05: privacy data map contextualizado y revisión de aplicabilidad jurídica.
- NC-06: formalización de dependencias, causas comunes, incertidumbre y sensibilidad.
- NC-07: laboratorio integrado específico de la unidad, con pruebas negativas y evidencia.
- NC-08: cierre de requisitos y criterios de aceptación con autoridades/stakeholders.

## 5. Decisión y siguiente ciclo

FND-01.01 permanece en Foundations. No se abre FND-01.02. El ciclo 9 debe:
1. completar una matriz de trazabilidad de requisitos y aceptación para el caso;
2. elaborar data map de privacidad completo con datos sintéticos;
3. desarrollar FMEA/FTA conceptual con hipótesis explícitas y sin parámetros físicos inventados;
4. modelar las dependencias y estados como grafo/tabla verificable;
5. diseñar un laboratorio sintético integrado con ground truth y pruebas negativas;
6. añadir pruebas automatizadas reproducibles y CI;
7. repetir la revisión estática.

La evaluación de candidato y revisión externa siguen siendo gates separados que el autor del contenido no puede autoaprobar.

**Madurez:** T0/O0. La unidad no pasa T4; continúa en remediación.
