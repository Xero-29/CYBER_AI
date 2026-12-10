# FND-01.01 — Auditoría estática de nivel experto y remediación — ciclo 6

**Fecha:** 2026-12-10  
**Rama:** `knowledge/develop-foundations`  
**Línea base auditada:** commit `b7168e3e018e7160983882ec0759eedb683a84fd`  
**Alcance:** auditoría documental y estática del tema FND-01.01, matriz C/R/T/E, instrumentos V2, soluciones modelo, protocolo de evaluación independiente, fuentes registradas y laboratorios.  
**Naturaleza:** revisión interna de contenido y artefactos; no es revisión independiente ni certificación disciplinar.  
**Dictamen:** **NO APROBADO COMO NIVEL EXPERTO (T4).** La remediación documental del ciclo 6 cierra defectos puntuales; quedan puertas de calidad bloqueantes.

## 1. Criterio aplicado

Se utilizó el estándar `knowledge/EXPERT_RESEARCH_STANDARD.md` y el protocolo `knowledge/COLD_KNOWLEDGE_EXECUTION_PROTOCOL.md`. No se acepta como evidencia de dominio:
- volumen de texto, archivos, referencias o encabezados;
- una solución modelo escrita por el autor;
- una prueba diseñada pero no administrada;
- un laboratorio con resultados esperados no ejecutados;
- CI exitoso que solo comprueba código y artefactos;
- una autoevaluación sin revisión disciplinar independiente.

Se revisaron las doce capas del tema, las cuatro capacidades y la trazabilidad. La puntuación de abajo es un juicio de auditoría estática del artefacto, no una calificación de un estudiante.

## 2. Dictamen por dimensión

| Dimensión | Estado en la línea base | Hallazgo principal | Resultado del ciclo |
|---|---|---|---|
| Fundamentos teóricos | Parcial | Safety se acercaba a functional safety; algunas definiciones requieren delimitar objeto, contexto y fuente. | Corregida la distinción safety / functional safety; ampliar contraste sectorial sigue pendiente. |
| Modelos matemáticos/formales | Insuficiente | Notación de condicionamiento y sumatoria incompleta; supuestos de confiabilidad, disponibilidad y pérdida esperada no estaban suficientemente operacionalizados. | Notación y límites corregidos; LAB-FND-08A añade pruebas aritméticas deterministas. |
| Arquitectura y funcionamiento | Parcial | Buenas dependencias y flujos, pero falta modelado formal completo de estados, autoridad, causa común y degradación en un caso trazable de extremo a extremo. | Parcialmente remediado; requiere diagrama formal y caso completo evaluado. |
| Estándares y metodologías | Insuficiente | PF 1.0 figuraba como referencia principal aunque PF 1.1 final ya se publicó el 2026-12-08; faltaba separar NISTIR 8062 de PF 1.1. | Referencia actualizada y registro de fuente final añadido; lectura integral pendiente. |
| Implementación técnica | Parcial | Hay requisitos ilustrativos, pero no todos incluyen owner, precondiciones, condición, comportamiento, criterio, método y evidencia completa. | No cerrado; ampliar especificación y trazabilidad de requisitos. |
| Análisis avanzado | Parcial | Se reconocen conflictos y causas comunes, pero el análisis cuantitativo y la sensibilidad aún son ejemplos simplificados. | Notas de supuestos ampliadas; análisis de sensibilidad y casos límite pendiente. |
| Perspectiva de seguridad | Parcial | Buen enfoque sociotécnico, pero falta una matriz de escenarios que conecte amenazas, fallos, hazards, privacidad y controles con eficacia demostrada. | No cerrado; requiere caso de referencia completo. |
| Investigación científica | Insuficiente | Pregunta y factores preliminares, sin hipótesis falsable, operacionalización completa, protocolo, plan de análisis ni criterios de refutación suficientemente desarrollados. | Se agregaron requisitos mínimos; protocolo de investigación aún pendiente. |
| Laboratorios y datasets | Insuficiente para esta unidad | Los labs existentes son principalmente transversales; no medían directamente confiabilidad/disponibilidad ni los trade-offs de FND-01.01. | LAB-FND-08A y pruebas añadidos; no valida sistema real ni competencias completas. |
| Evaluación y benchmarks | Parcial | Evaluación V2 bien estructurada, pero no administrada, no calibrada con anclas independientes y sin datos de candidatos. | Instrumento sigue pendiente de administración y validación. |
| Conocimiento operativo | Insuficiente | Skill conceptual sin esquema formal completo, permisos verificables, pruebas, historial ni promoción validada. | Sigue como especificación no promovida; no bloquear T4 teórico por O0, pero no declarar Skill operativa. |
| Trazabilidad y mantenimiento | Parcial | Matriz C-01–C-34 y registro presentes, pero pruebas propuestas y parte de las fuentes solo revisadas selectivamente. | Actualización PF 1.1 y trazabilidad ciclo 6 añadidas; resto pendiente. |

## 3. No conformidades

### NC-FND0101-06-01 — Taxonomía de safety
**Severidad:** mayor.  
**Evidencia:** la línea base agrupaba «Safety (seguridad funcional / ausencia de daño inaceptable)», lo que podía inducir equivalencia entre safety y functional safety.  
**Corrección:** definir safety como disciplina general de peligros/daños y functional safety como parte específica dependiente de sistemas E/E/PE relacionados con seguridad.  
**Prueba de cierre:** revisión de L1 y contraste en el anexo sectorial.  
**Estado:** corregida documentalmente; requiere revisión de especialista safety para cierre externo.

### NC-FND0101-06-02 — Notación y supuestos cuantitativos
**Severidad:** mayor.  
**Evidencia:** expresiones de confiabilidad y pérdida esperada carecían de operadores de condicionamiento/sumatoria visibles y la interpretación de disponibilidad no exponía suficientemente las hipótesis.  
**Corrección:** reparar notación; explicitar tasa de fallo constante, distribución exponencial, escenarios mutuamente excluyentes/exhaustivos, independencia y limitaciones. Añadir LAB-FND-08A.  
**Prueba de cierre:** pruebas unitarias de valores de referencia, rango y entradas inválidas; ejecución CI vinculada al nuevo commit pendiente.  
**Estado:** remediación implementada; cierre condicionado a CI verde.

### NC-FND0101-06-03 — Actualización de fuente de privacidad
**Severidad:** mayor.  
**Evidencia:** PF 1.0 se mostraba como referencia principal; PF 1.1 final fue publicada por NIST el 2026-12-08.  
**Corrección:** actualizar L1/L4, conservar PF 1.0 como antecedente, separar NISTIR 8062 y registrar PF 1.1 final con alcance real de revisión.  
**Prueba de cierre:** verificar ficha oficial, abstract, fecha, portal y estado del registro.  
**Estado:** corregida a nivel de metadata/abstract y páginas iniciales; lectura integral pendiente.

### NC-FND0101-06-04 — Investigación no falsable
**Severidad:** mayor.  
**Evidencia:** L8 formulaba pregunta y factores, pero no un protocolo suficiente para producir evidencia reproducible.  
**Corrección:** añadir lista de requisitos para hipótesis, unidad de análisis, factores, outcomes, baseline, comparadores, repeticiones, criterios de refutación, amenazas a validez y artefactos.  
**Estado:** mejora documental parcial; protocolo completo y ejecución pendientes.

### NC-FND0101-06-05 — Laboratorio no específico
**Severidad:** mayor.  
**Evidencia:** los siete labs anteriores validaban principalmente autorización, identidad, criptografía, logs y assurance, no modelos cuantitativos básicos de FND-01.01.  
**Corrección:** añadir LAB-FND-08A con confiabilidad exponencial y disponibilidad en serie/paralelo, validación de entradas y limitaciones explícitas.  
**Estado:** código, tests y resultados esperados añadidos; ejecución CI debe confirmarse en el HEAD posterior a la remediación.

### NC-FND0101-06-06 — Evaluación y revisión independiente ausentes
**Severidad:** bloqueante para T4.  
**Evidencia:** COLD_ASSESSMENT_V2 y protocolo están preparados, pero no administrados; no hay dos evaluadores cualificados, anclas calibradas, respuesta anonimizada ni adjudicación.  
**Corrección necesaria:** ejecutar evaluación supervisada con variante nueva, dos evaluadores independientes cualificados, calibración, respuestas originales, rúbricas y adjudicación según protocolo.  
**Estado:** abierta. No puede cerrarse por el autor del dossier ni por esta auditoría estática.

### NC-FND0101-06-07 — Profundidad y lectura de fuentes
**Severidad:** bloqueante para T4.  
**Evidencia:** las revisiones NIST de Vol. 1/2 son selectivas; Appendix D/E no se inspeccionaron fila por fila; estándares sectoriales y privacidad no tienen lectura integral acreditada.  
**Corrección necesaria:** matriz de fuentes críticas, lectura completa o alcance justificado, extracción de requisitos y contradicciones, y revisión disciplinar.  
**Estado:** abierta.

## 4. Remediación implementada en ciclo 6

1. L1 separa safety de functional safety.
2. L1/L4 actualizan NIST Privacy Framework a versión final 1.1 (2026-12-08), distinguiéndola de NISTIR 8062.
3. L2 corrige operadores de condicionamiento y sumatoria; aclara hipótesis de los modelos.
4. L8 exige un protocolo falsable y operacionalizado antes de afirmar investigación.
5. LAB-FND-08A añade funciones de confiabilidad exponencial y disponibilidad en serie/paralelo.
6. Se amplía la suite unitaria para valores esperados, validación de rango y entradas inválidas.
7. `results.json`, README de labs y registro de fuentes se actualizan con límites explícitos.

## 5. Verificación técnica que debe obtenerse

### Evidencia CI verificada

Run: https://github.com/Xero-29/CYBER_AI/actions/runs/48594885637 (run #3558, commit `316d47f0ef7cf16636343542a498b2cd5d6b688c`).

- El paso `Run complete local verification` (`bash verify.sh`) terminó con éxito.
- Los pasos `Run isolated Foundations tests` y `Verify deterministic result artifact` terminaron con éxito en Python 3.11, 3.12 y 3.13.
- El job general también completó la generación del SBOM; la carga final del artefacto fue cancelada por concurrencia de ejecuciones posteriores, por lo que el run completo figura `cancelled`, no `success`.
- Se compararon los SHA de los tres artefactos relevantes entre el commit ejecutado y el HEAD actual: `runner.py` `7989904096166f5cb1fb33326bcd7b175a974b7c`, `test_foundations_labs.py` `92043097c36bd7829e0795ad2a927c09c68279a1` y `results.json` `f73fe4608cc77853796dc655ac6e041efe450d73`; los tres blobs son idénticos en ambos commits.

Esto acredita ejecución exitosa de los tests de laboratorio y de `verify.sh` para exactamente los mismos blobs de código/datos presentes en el HEAD actual, aunque el commit de documentación posterior no tenga un run CI propio. No acredita revisión del contenido curricular, evaluación de candidato ni validez empírica de los modelos.

Un CI exitoso prueba solo esos checks. No acredita T4 ni valida los modelos con datos reales.

## 6. Puertas y dictamen

| Puerta | Estado |
|---|---|
| G1 Cobertura del subtema | in_progress |
| G2 Fuentes primarias | in_progress |
| G3 Profundidad | in_progress |
| G4 Aplicación técnica | in_progress |
| G5 Experimentación específica | in_progress; LAB-FND-08A ejecutado en CI, sin evidencia operacional ni de campo |
| G6 Evaluación fría | blocked |
| G7 Reproducibilidad | passed para los blobs de código/datos de LAB-FND-08A y suite global; no equivale a reproducción externa |
| G8 Revisión independiente | blocked |

**Dictamen final del ciclo 6:** el contenido mejoró y tres defectos de precisión/actualidad, además de la ausencia de laboratorio cuantitativo específico, recibieron remediación documental o técnica. Sin embargo, el material no demuestra todavía cobertura disciplinar exhaustiva, evaluación de transferencia administrada, ni revisión externa. Por el estándar vigente, **FND-01.01 no pasa a nivel experto T4**. Se mantiene **T0/O0** hasta evaluación formal; O0 es correcto porque no se ha acreditado ejecución de laboratorio en el entorno operativo del usuario. La unidad no debe abandonarse ni sustituirse por otro tema.
