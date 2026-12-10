# FND-01.01 — Re-evaluación estática después de los ciclos 6 y 7

**Fecha:** 2026-12-10  
**Rama:** `knowledge/develop-foundations`  
**Tipo de evaluación:** revisión estática interna del artefacto y sus evidencias; no evaluación de candidato ni revisión externa.  
**Dictamen:** **NO PASA NIVEL EXPERTO T4.** No se debe avanzar a FND-01.02 ni declarar cerrada FND-01.01.

## 1. Qué se volvió a evaluar

- Tema principal completo y sus doce capas.
- Soluciones modelo para enseñar, explicar, analizar y diseñar.
- Casebook de escenarios, análisis causal, requisitos y assurance.
- Instrumento de evaluación fría V2, guía y protocolo de evaluadores.
- Matriz C/R/T/E ampliada hasta C-43.
- Revisiones primarias NIST ciclos 3, 4, 5, 6 y 7.
- Laboratorios, tests y resultados.
- Registro de fuentes, versiones y alcance real de lectura.

## 2. Resultado por capa

| Capa | Estado actual | Juicio de reevaluación |
|---|---|---|
| L1 Fundamentos teóricos | Mejorada, aún no cerrada | Las distinciones security/safety/functional safety, privacidad, reliability, availability y dependability son más precisas; falta contraste completo con fuentes sectoriales y revisión externa. |
| L2 Matemática/formal | Mejorada, aún parcial | Notación corregida y modelos de confiabilidad/disponibilidad explícitamente condicionados. Falta modelar fallos comunes, mantenibilidad, degradación, sensibilidad y parámetros empíricos. |
| L3 Arquitectura | Parcial | Hay componentes, flujos, límites y dependencias; falta un modelo formal integrado de estados/transiciones, autoridad, causas comunes y propiedades emergentes en el mismo caso. |
| L4 Estándares | Mejorada, aún parcial | Se registran versiones actuales y límites de alcance; PF 1.1 e IEC/ISO se revisaron solo a nivel de metadata/abstract o secciones selectivas. No hay lectura integral. |
| L5 Implementación | Parcial | Requisitos y prototipos de laboratorio existen, pero no todos los requisitos del caso tienen propietario, precondición, criterio cuantitativo, método, evidencia y autoridad de aceptación. |
| L6 Análisis avanzado | Mejorada, aún parcial | Se explican trade-offs, fallos comunes y límites; falta análisis cuantitativo de sensibilidad y modelos causales completos con datos de referencia. |
| L7 Seguridad | Parcial | Amenazas, fallos, privacidad y safety se distinguen conceptualmente; falta una matriz de escenarios completa y una evaluación de eficacia de barreras. |
| L8 Investigación | Mejorada, aún no ejecutada | Se añadieron H0/H1, variables, comparadores y criterios de refutación; el protocolo no se ha pre-registrado ni ejecutado y no hay resultados. |
| L9 Laboratorios/datasets | Parcial | LAB-FND-08A prueba aritmética de modelos ideales; no modela datos empíricos, causa común ni la interacción completa de propiedades. |
| L10 Evaluación | Parcial | La evaluación fría V2 tiene rúbrica, variantes y fallas críticas; no se administró, calibró ni validó con candidatos/anclas independientes. |
| L11 Conocimiento operativo | Insuficiente | Skill candidata conceptual; no existe esquema versionado completo ni validación/promoción. No acredita madurez operativa. |
| L12 Trazabilidad | Mejorada, aún parcial | Matriz C-01–C-43 y source registry versionado; gran parte de T-01–T-43 no se ha administrado y fuentes críticas siguen en revisión selectiva. |

## 3. Resultado por capacidad

### Enseñar
Existe progresión didáctica, errores frecuentes, ejercicios y soluciones. No se ha probado aprendizaje ni transferencia en personas no autoras. **Estado: material preparado; capacidad no validada.**

### Explicar
Las soluciones reconstruyen flujos y mecanismos de un sistema hipotético. Falta formalización más completa de estados, protocolos de fallo y límites de los modelos. **Estado: parcial.**

### Analizar
El casebook compara alternativas, separa hechos/hipótesis y explicita autoridad/evidencia. Falta sensibilidad cuantitativa, análisis causal independiente y cobertura de casos de frontera. **Estado: parcial.**

### Diseñar
Hay requisitos, arquitectura conceptual, pruebas futuras y assurance case. No hay demostración de completitud, consistencia, validación de stakeholders ni revisión de ingeniería independiente. **Estado: parcial.**

## 4. Evidencia técnica y límites de CI

El run [Python tests #3558](https://github.com/Xero-29/CYBER_AI/actions/runs/48594885637) se ejecutó sobre commit `316d47f0ef7cf16636343542a498b2cd5d6b688c`. En ese run:
- `bash verify.sh` terminó correctamente;
- las pruebas aisladas de Foundations y la comparación de `run_all()` con `results.json` pasaron en Python 3.11, 3.12 y 3.13;
- el run completo figura cancelado porque la carga final del artefacto fue cancelada por concurrencia;
- se confirmó que los blobs de `runner.py`, `test_foundations_labs.py` y `results.json` son idénticos en el HEAD actual.

Esto acredita los tests automatizados del laboratorio y la suite global para esos blobs. No acredita competencia, seguridad funcional, fiabilidad empírica, interoperabilidad ni T4.

## 5. No conformidades bloqueantes que siguen abiertas

1. **NC-EXPERT-01 — revisión independiente:** no hay dos evaluadores cualificados externos ni revisión disciplinar independiente.
2. **NC-EXPERT-02 — evaluación fría:** el instrumento V2 no se ha administrado a un candidato; faltan respuesta original, calificaciones ciegas, calibración, discrepancias y adjudicación.
3. **NC-EXPERT-03 — fuentes primarias:** no se ha completado lectura profunda/integral de las fuentes críticas y normas sectoriales. El estado metadata/selected sections no equivale a full_text_reviewed.
4. **NC-EXPERT-04 — cobertura analítica:** falta un caso único completamente trazado desde misión y pérdidas hasta hazard/threat model, requisitos, arquitectura, métricas, alternativas, evidencia y aceptación.
5. **NC-EXPERT-05 — formalización:** falta un modelo reproducible que incorpore causas comunes, dependencia, degradación, mantenibilidad, incertidumbre y sensibilidad; LAB-FND-08A solo valida fórmulas ideales.
6. **NC-EXPERT-06 — Skill:** la Skill no tiene especificación formal, validaciones y pruebas de promoción completas.

Ninguna de estas no conformidades puede cerrarse solo agregando texto ni mediante autoevaluación del autor.

## 6. Próximo ciclo obligatorio — ciclo 8

1. Construir un único caso integral de referencia con requisitos y criterios cuantitativos no inventados; incluir DFD, modelo de estados, FMEA/árbol de fallos, privacy data map y assurance case.
2. Completar un modelo de dependencias y fallos comunes, con análisis de sensibilidad y datos sintéticos versionados.
3. Revisar en profundidad las fuentes críticas, registrar páginas/secciones y reconciliar contradicciones.
4. Completar la Skill candidata con esquema de entradas/salidas, precondiciones, permisos, parada, rollback, validaciones y tests.
5. Preparar anclas de calibración por un autor distinto del dossier y ejecutar la evaluación fría solo cuando existan evaluadores cualificados.
6. Solicitar revisión de dos especialistas independientes; uno debe cubrir ingeniería de sistemas seguros y otro el dominio safety/dependability/privacidad pertinente al caso.
7. Corregir no conformidades y repetir evaluación con variante nueva.

## 7. Decisión de avance

**FND-01.01 no pasa el gate de nivel experto.** Se mantiene en trabajo; no se abre FND-01.02 todavía. La madurez continúa **T0/O0** porque no se ha acreditado evaluación formal de competencia ni revisión externa y no se ha ejecutado el sistema en caliente. La evidencia CI de software se registra por separado y no cambia estos niveles.

El próximo ciclo debe cerrar primero los hallazgos técnicos del contenido; después se podrá administrar la evaluación y solicitar la revisión independiente. No se autoriza declarar T4 por la sola finalización de este ciclo documental.
