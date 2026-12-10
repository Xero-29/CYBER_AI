# FND-01.01 — Matriz de trazabilidad afirmación–fuente–requisito–prueba–evidencia
**Versión:** 1.0  
**Fecha:** 2026-12-10  
**Rama:** `knowledge/develop-foundations`  
**Estado:** matriz de trabajo; requisitos y pruebas propuestos; no ejecutados ni validados externamente.  
**Madurez:** T0/O0.

## 1. Convenciones

- **Afirmación (C):** proposición conceptual que el estudiante debe poder explicar y defender.
- **Fuente (S):** fuente primaria o publicación oficial que sustenta el alcance. Una ficha oficial no sustituye el texto completo.
- **Requisito (R):** resultado observable que debe producir una respuesta competente.
- **Prueba (T):** método reproducible para comprobar el requisito.
- **Evidencia (E):** artefacto original que debe conservarse para auditoría.
- **Estado:** `proposed_not_executed` significa que el procedimiento está diseñado pero no se ha administrado ni ejecutado. No equivale a aprobado.

No usar una referencia como prueba automática de que una afirmación es cierta en cualquier contexto. Registrar versión, jurisdicción, alcance, supuestos y límites.

## 2. Matriz maestra

| ID | Afirmación que debe sostenerse | Fuentes primarias / oficiales | Requisito verificable | Prueba propuesta | Evidencia exigida | Estado |
|---|---|---|---|---|---|---|
| C-01 | Seguridad, safety, privacidad, reliability, availability y resilience son propiedades relacionadas pero no intercambiables. | NIST SP 800-160 Vol. 1 Rev. 1; NIST SP 800-160 Vol. 2 Rev. 1; NISTIR 8062; IEC 60300-1:2024; ISO/IEC 25010:2023. | R-01: clasificar correctamente cada propiedad para un escenario nuevo, indicando objeto, función, sujeto/población, contexto y criterio. | T-01: explicación oral/escrita con seis afirmaciones mezcladas; incluir contraejemplo donde una propiedad mejora y otra empeora. | E-01: respuesta íntegra, rúbrica por dimensión, errores conceptuales y justificación del evaluador. | proposed_not_executed |
| C-02 | Safety requiere analizar peligros y daños, incluidos fallos no adversariales; no se reduce a ciberseguridad. | IEC 61508; ISO 26262; ISO 14971; FAA AC 20-115D; NIST SP 800-160 Vol. 1 Rev. 1. | R-02: separar hazards, threats, faults, errors, failures, incidents y harms; identificar causas accidentales, sistemáticas y maliciosas. | T-02: escenario con sensor divergente, actualización reciente y pérdida de identidad; exigir clasificación de hechos/hipótesis y análisis de peligro. | E-02: tabla causal, supuestos, datos faltantes, fuentes, criterios de escalamiento y cita de fragmentos del candidato. | proposed_not_executed |
| C-03 | La definición operacional de reliability usada en esta unidad exige función, intervalo y condiciones; su formulación normativa exacta requiere contraste del texto completo aplicable. | IEC 60300-1:2024 (solo metadatos/abstract revisados); ISO/IEC 25010:2023 (solo modelo de calidad de producto); definición operacional del módulo, no cita normativa. | R-03: formular una medida de reliability declarando función, frontera, condiciones, tiempo, criterio de fallo, población y tratamiento de incertidumbre. | T-03: ejercicio de especificación; detectar y corregir un indicador “99.9% confiable” sin ventana, población ni función. | E-03: especificación operacional, fórmula/supuestos, datos de entrada, cálculo reproducible y análisis de sensibilidad. | proposed_not_executed |
| C-04 | Availability no demuestra por sí sola reliability, safety, security ni misión aceptable. | ISO/IEC 25010:2023; IEC 60300-1:2024; NIST SP 800-160 Vol. 2 Rev. 1. | R-04: definir servicio, ventana, población, dependencias, degradación, mantenimiento y denominador antes de reportar availability. | T-04: comparar servicio activo pero comprometido con servicio no disponible; evaluar cuál satisface la misión y por qué. | E-04: SLI/SLO definido, ventana/denominador, estados de degradación y decisión argumentada. | proposed_not_executed |
| C-05 | Redundancia nominal no prueba independencia; fallos de causa común pueden invalidar la composición. | NIST SP 800-160 Vol. 1 Rev. 1 (confianza composicional); IEC 60300-1:2024; ISO/IEC/IEEE 15288:2023. | R-05: identificar dependencias compartidas, interfaces, modos, energía, software, identidad, administración, proveedor y mantenimiento; justificar independencia con evidencia. | T-05: análisis de dos regiones redundantes que comparten IdP, DNS, claves, plano de administración y proveedor. | E-05: grafo de dependencias, hipótesis de independencia, pruebas de fallo/correlación y resultados originales. | proposed_not_executed |
| C-06 | Resilience es capacidad de anticipar, resistir, recuperar y adaptar funciones de misión; no equivale a backup, redundancia o uptime. | NIST SP 800-160 Vol. 2 Rev. 1; ISO 22301:2019 + Amd 1:2024. | R-06: derivar objetivos de resiliencia específicos de misión y definir recuperación de estado confiable, no solo retorno del proceso. | T-06: ejercicio de recuperación que incluya identidad, claves, configuración, datos, integridad y dependencias. | E-06: objetivos, tiempos, estados pre/post, hashes/validaciones, decisiones de recuperación y fallos observados. | proposed_not_executed |
| C-07 | Privacidad no se reduce a confidencialidad; acciones de datos pueden perjudicar a individuos sin intrusión. | NISTIR 8062; NIST Privacy Framework (registrar edición/estado); Ley 1581/2012 y normas colombianas aplicables tras revisión jurídica. | R-07: analizar finalidad, contexto, población, recolección, retención, inferencia, divulgación, asociación y disposición; distinguir obligación legal de guía técnica. | T-07: evaluar telemetría/logs de operadores y patrones de presencia con acceso restringido y cifrado, identificando riesgos residuales. | E-07: inventario de acciones de datos, flujo, finalidad, retención, controles, evaluación de impacto y fuente legal aplicable. | proposed_not_executed |
| C-08 | Una afirmación de confianza necesita claim delimitado, argumento, evidencia y supuestos; checklist o declaración no basta. | NIST SP 800-160 Vol. 1 Rev. 1, assurance case y evidencia objetiva. | R-08: construir un assurance case con claim/subclaims, argumento, evidencia, supuestos, derrotadores, responsable y criterio de aceptación. | T-08: entregar un claim “el sistema mantiene una función esencial de forma segura” y pedir al candidato descomponerlo y refutarlo. | E-08: grafo/tabla GSN o equivalente, artefactos vinculados, trazabilidad y revisión independiente. | proposed_not_executed |
| C-09 | Los estándares se seleccionan por contexto, función, sector, jurisdicción y ciclo de vida; no son intercambiables. | IEC 61508; ISO 26262; ISO 14971; IEC 62304; FAA AC 20-115D; ISO/IEC/IEEE 15288:2023. | R-09: justificar por qué una norma aplica/no aplica a un escenario, registrar edición/estado y distinguir estándar, guía, borrador y regulación. | T-09: clasificar cuatro escenarios (E/E genérico, vehículo, dispositivo médico, software aeronáutico) y justificar referencias sin extrapolar. | E-09: matriz de aplicabilidad, URLs oficiales, versión/fecha/estado, supuestos y revisión disciplinar. | proposed_not_executed |
| C-10 | Una norma de proceso o calidad no prueba por sí sola safety funcional ni eficacia de controles. | ISO/IEC/IEEE 15288:2023; ISO/IEC 25010:2023; IEC 61508; ISO 14971. | R-10: distinguir modelo de proceso, modelo de calidad, método de riesgo, norma de producto/sector y evidencia de eficacia. | T-10: auditar afirmaciones de conformidad basadas solo en “usamos ISO 15288/25010”. | E-10: tabla claim–criterio–evidencia, identificación de alcance y hallazgos de no equivalencia. | proposed_not_executed |
| C-11 | Safety y security pueden interferir; un control de seguridad puede afectar una función safety y viceversa. | IEC 61508 (incluida coordinación con security); NIST SP 800-160 Vol. 1 Rev. 1; NIST SP 800-160 Vol. 2 Rev. 1. | R-11: analizar interacciones, estados degradados, autoridad, límites, riesgos residuales y coordinación entre responsables de safety/security. | T-11: evaluar fail-closed/fail-open, MFA/IdP caído y función local crítica sin prescribir consignas físicas no validadas. | E-11: análisis de interacción, hazard/security cases, decisiones de autoridad, pruebas de transición y criterios de parada. | proposed_not_executed |
| C-12 | Las métricas de reliability/availability requieren supuestos explícitos; MTBF/MTTR y fórmulas simplificadas no son universales. | IEC 60300-1:2024; ISO/IEC 25010:2023; NIST SP 800-160 Vol. 1 Rev. 1. | R-12: declarar distribución, estacionariedad, reparabilidad, independencia, censura, fallos comunes y alcance antes de calcular. | T-12: problema cuantitativo con fallos correlacionados y mantenimiento; pedir comparar modelo simple con modelo de dependencias. | E-12: dataset, código/hoja de cálculo, supuestos, resultado, sensibilidad, limitaciones y revisión reproducible. | proposed_not_executed |

## 3. Requisitos transversales de evidencia

Cada evidencia debe contener, como mínimo:

- identificador único y relación con C/R/T;
- versión/hash del artefacto;
- fecha, entorno y responsable;
- fuente primaria, edición, sección/página y estado editorial;
- entradas originales y datos faltantes;
- procedimiento reproducible y criterios de aceptación definidos antes de ejecutar;
- resultado íntegro, incluidos fallos y desviaciones;
- análisis de incertidumbre, límites y riesgo residual;
- revisión independiente y registro de discrepancias.

No sustituir evidencia original por resumen del modelo, captura aislada, checklist marcado o declaración del autor.

## 4. Relación con la evaluación fría V2

| Bloque | Afirmaciones cubiertas principalmente | Qué debe observarse |
|---|---|---|
| A — Enseñar | C-01, C-02, C-03, C-04, C-06, C-07 | Enseñanza clara, ejemplos/contraejemplos y transferencia. |
| B — Explicar | C-01, C-04, C-05, C-07, C-11 | Modelo causal, dependencias, límites y evidencia. |
| C — Analizar | C-02, C-05, C-06, C-07, C-09, C-11 | Separación de hechos/hipótesis, peligros, amenazas, fallos, contexto y alternativas. |
| D — Diseñar | C-03, C-04, C-05, C-06, C-08, C-10, C-11, C-12 | Requisitos medibles, arquitectura, pruebas, assurance y riesgo residual. |
| E — Integrar/refutar | Todas | Contraejemplo, evidencia refutadora y decisión que cambiaría. |

Esta relación es una guía de cobertura, no una modificación del instrumento ni de sus pesos. La evaluación V2 conserva 100 puntos, 150 minutos, variantes A/B/C, umbral de trabajo 80/100, mínimo 3/4 por bloque, cero fallas críticas y doble calificación.

## 5. Criterios de aceptación de la matriz

La matriz solo puede considerarse completa para administración cuando:
1. cada afirmación crítica del temario tiene ID y fuente primaria trazable;
2. cada fuente tiene edición, estado, alcance y limitación documentados;
3. cada requisito es observable y no prescribe una solución sin justificación;
4. cada prueba tiene entradas, procedimiento, resultado esperado y criterio de aceptación;
5. cada evidencia puede reproducirse y verificarse;
6. los casos de safety se revisan por especialista competente;
7. las referencias sectoriales se seleccionan según el contexto, no por lista genérica;
8. no hay resultados marcados como ejecutados sin artefacto original.

## 6. Estado de ejecución

| Actividad | Estado |
|---|---|
| Diseñar IDs C/R/T/E y vínculos | Hecho en esta versión documental |
| Ejecutar T-01 a T-12 | No ejecutado |
| Revisar texto completo de todas las normas | Pendiente / acceso autorizado requerido |
| Revisión por especialista safety | Pendiente |
| Revisión por especialista reliability/dependability | Pendiente |
| Administrar evaluación fría V2 | Pendiente |
| Obtener dos calificaciones independientes | Pendiente |
| Adjudicar discrepancias y pilotar instrumento | Pendiente |

**Dictamen:** esta matriz mejora la trazabilidad documental y permite preparar una ejecución controlada. No constituye evidencia de aprendizaje, validez psicométrica, conformidad normativa ni madurez. FND-01.01 permanece T0/O0.


## 7. Extensión basada en la revisión primaria NIST Vol. 2 Rev. 1 — ciclo 3

La siguiente extensión añade afirmaciones C-13 a C-21. Se conserva la matriz original; no se marcan pruebas como ejecutadas.

| ID | Afirmación que debe sostenerse | Fuente primaria / ubicación | Requisito verificable | Prueba propuesta | Evidencia exigida | Estado |
|---|---|---|---|---|---|---|
| C-13 | Los objetivos y técnicas de resiliencia pueden producir conflictos y sinergias; la selección requiere trade-offs. | NIST SP 800-160 Vol. 2 Rev. 1, §3.1.4, p. 26; §3.1.5, pp. 27–28. | R-13: comparar al menos dos alternativas e identificar efectos favorables/adversos en resiliencia, safety, reliability, availability, rendimiento, operación y riesgo programático. | T-13: caso de MFA/IdP compartido en función crítica; comparar alternativas y modos degradados. | E-13: tabla de trade-offs, actores, dependencias, criterios, sensibilidad y decisión. | proposed_not_executed |
| C-14 | La selección de constructos debe considerar disciplinas e inversiones existentes y ubicación arquitectónica. | NIST SP 800-160 Vol. 2 Rev. 1, §§3.1.5–3.1.6, pp. 27–30. | R-14: mapear constructos a capacidades existentes, componentes, interfaces, capas y sistemas de soporte. | T-14: mapa de capacidades y puntos arquitectónicos de un servicio replicado con dependencias comunes. | E-14: mapa de cobertura, inventario de capacidades y fuentes de confirmación. | proposed_not_executed |
| C-15 | El análisis necesita contexto programático, arquitectónico, operacional, de soporte, dependencia y temporal. | NIST SP 800-160 Vol. 2 Rev. 1, §§3.2.1.1–3.2.1.3, pp. 33–36. | R-15: describir misión, funciones primarias/secundarias, criticidad, reliability requerida, administración, mantenimiento, dependencias y variaciones temporales. | T-15: reconstruir contexto de un sistema de acceso remoto de mantenimiento de infraestructura esencial. | E-15: diagramas de contexto, escenarios operacionales, mapa de dependencias, supuestos y límites. | proposed_not_executed |
| C-16 | El contexto de amenazas debe incluir fuentes adversariales y no adversariales y sus efectos sobre misión. | NIST SP 800-160 Vol. 2 Rev. 1, §3.2.1.4, pp. 36–37. | R-16: describir fuentes, eventos, escenarios, horizonte, duración, alcance y recursos/funciones afectados. | T-16: diferenciar ataque, error de configuración, fallo de proveedor y pérdida de energía con hechos e hipótesis separados. | E-16: registro de escenarios, árbol causal, fuentes y datos faltantes. | proposed_not_executed |
| C-17 | La mejora exige una línea base de capacidades y brechas sustentada por evidencia. | NIST SP 800-160 Vol. 2 Rev. 1, §3.2.2, pp. 38–39. | R-17: documentar capacidades presentes, evidencia de eficacia, cobertura, brechas, problemas y criterios de evaluación. | T-17: contrastar controles declarados con resultados de pruebas, incidentes, ejercicios y evaluaciones. | E-17: matriz de línea base, artefactos originales, brechas y criterios. | proposed_not_executed |
| C-18 | Fragilidad y superficie de ataque dependen de recursos críticos, dependencias, centralidad y contexto ampliado. | NIST SP 800-160 Vol. 2 Rev. 1, §3.2.3.1, pp. 40–41. | R-18: identificar recursos críticos, puntos únicos, dependencias temporales, concentración, propagación y superficies técnicas/operacionales/de soporte. | T-18: grafo de dependencias, análisis de nodos centrales y escenarios de estrés. | E-18: grafo reproducible, supuestos, análisis de fragilidad y resultados. | proposed_not_executed |
| C-19 | Cada oportunidad de mejora debe trazarse desde escenario y recurso hasta objetivo, elemento arquitectónico y efecto esperado. | NIST SP 800-160 Vol. 2 Rev. 1, §§3.2.3.2–3.2.3.3, pp. 41–42. | R-19: relacionar escenario, recurso crítico, objetivo priorizado, técnica/enfoque, componente y métrica de eficacia. | T-19: auditar una propuesta de mejora y detectar saltos de trazabilidad. | E-19: cadena escenario→recurso→objetivo→técnica→componente→métrica→prueba. | proposed_not_executed |
| C-20 | Las soluciones pueden ser técnicas, procedimentales o combinadas y deben evaluarse con criterios explícitos. | NIST SP 800-160 Vol. 2 Rev. 1, §3.2.4, pp. 43–45. | R-20: comparar soluciones y registrar ambiente de evaluación, datos, criterios, incertidumbre y límites de generalización. | T-20: comparar alternativa técnica, procedimental e híbrida para una dependencia crítica. | E-20: análisis de alternativas, resultados, sensibilidad, costo/efectos y limitaciones. | proposed_not_executed |
| C-21 | Una recomendación debe derivarse de alternativas analizadas y conservar la decisión y riesgo residual trazables. | NIST SP 800-160 Vol. 2 Rev. 1, §3.2.5, p. 46 y siguientes. | R-21: formular curso de acción con responsable, prioridad, alternativa descartada, aceptación de riesgo y disparadores de revisión. | T-21: revisión adversarial para identificar evidencia que cambiaría la recomendación. | E-21: decision record, criterios, supuestos, desacuerdos y aceptación de riesgo. | proposed_not_executed |

### 7.1 Reglas de interpretación de las pruebas

- T-13 a T-21 son diseños de evaluación, no resultados.
- Una matriz de cobertura no prueba eficacia; cada capacidad debe enlazarse a evidencia adecuada.
- Una puntuación cualitativa o semicuantitativa no es probabilidad calibrada salvo que exista método y datos que lo justifiquen.
- Una prueba de laboratorio o modelo acredita comportamiento bajo las condiciones modeladas; no prueba automáticamente operación real.
- No se debe declarar independencia de componentes o regiones sin análisis de dependencias y causa común.
- Los escenarios y criterios de aceptación deben fijarse antes de ejecutar la prueba para evitar adaptar el umbral al resultado.

### 7.2 Estado ampliado

| Actividad | Estado |
|---|---|
| Añadir C-13 a C-21 y vínculos R/T/E | Diseñado documentalmente |
| Ejecutar T-13 a T-21 | No ejecutado |
| Revisar Appendix D y Appendix E completos de Vol. 2 | Pendiente |
| Revisión de especialista en resilience/safety/reliability | Pendiente |
| Evaluación fría V2 | No administrada |
| Calificación independiente doble | Pendiente |

**Dictamen:** la extensión amplía cobertura y trazabilidad sobre el proceso analítico de resiliencia; no constituye validación de las afirmaciones ni cierre de no conformidades. FND-01.01 permanece T0/O0.


## 8. Extensión basada en la revisión primaria NIST Vol. 1 Rev. 1 — ciclo 4

| ID | Afirmación que debe sostenerse | Fuente primaria / ubicación | Requisito verificable | Prueba propuesta | Evidencia exigida | Estado |
|---|---|---|---|---|---|---|
| C-22 | La ingeniería de seguridad comienza por el problema de misión, stakeholders, necesidades de protección y trade-offs, no por seleccionar controles primero. | NIST SP 800-160 Vol. 1 Rev. 1, Appendix H.1, pp. 115–116; H.2, pp. 117–119. | R-22: derivar objetivos y restricciones desde misión, problema, stakeholders, activos y pérdidas/impactos. | T-22: comparar solución tecnológica propuesta prematuramente con alternativas derivadas del problema. | E-22: contexto, necesidades, trade-offs, decisión y trazabilidad bidireccional. | proposed_not_executed |
| C-23 | Los requisitos de seguridad deben cubrir funciones, interfaces, estados, modos, condiciones, transiciones, restricciones y rationale. | NIST SP 800-160 Vol. 1 Rev. 1, Appendix H.3, pp. 120–122. | R-23: formular requisitos verificables y analizar consistencia/interferencia para todos los modos relevantes. | T-23: revisar una especificación que cubre solo modo nominal e identificar omisiones y conflictos. | E-23: requisitos versionados, metadatos, matriz de cobertura, análisis de interferencia y métodos de verificación. | proposed_not_executed |
| C-24 | El análisis técnico requiere método adecuado, datos, supuestos validados, rigor proporcional y revisión experta. | NIST SP 800-160 Vol. 1 Rev. 1, Appendix H.6, pp. 127–129. | R-24: justificar método, fidelidad, rigor, datos, incertidumbre, supuestos y revisión de calidad. | T-24: auditar una conclusión sin datos y reconstruir su base analítica. | E-24: método, entradas, supuestos, revisión, resultados y trazabilidad bidireccional. | proposed_not_executed |
| C-25 | Verificación y validación son procesos distintos y necesitan evidencia propia. | NIST SP 800-160 Vol. 1 Rev. 1, Appendix H.9, pp. 133–134; H.11, pp. 137–139. | R-25: separar cumplimiento de requisitos especificados de satisfacción de necesidades/uso en entorno previsto. | T-25: analizar un sistema que pasa pruebas de requisitos pero falla en contexto de misión. | E-25: planes/resultados V&V, criterios, anomalías, entorno, requisitos y correlación de incidentes. | proposed_not_executed |
| C-26 | Operación y mantenimiento requieren modos, procedimientos, personal competente, transiciones y evidencia durante el ciclo de vida. | NIST SP 800-160 Vol. 1 Rev. 1, Appendix H.12, pp. 140–142; H.13, pp. 143–145. | R-26: definir criterios para modo normal, degradado, contingencia, mantenimiento, rollback y reaceptación. | T-26: revisar un cambio de software bajo condición operacional y evaluar mantenimiento, rollback y retorno. | E-26: procedimientos, roles, formación, registros, pruebas, autorización y reaceptación. | proposed_not_executed |
| C-27 | Decisiones y riesgo son procesos continuos con autoridad, criterios, umbrales, rationale y monitorización. | NIST SP 800-160 Vol. 1 Rev. 1, Appendix I.3, pp. 153–154; I.4, pp. 154–156. | R-27: mantener decision record y perfil de riesgo actualizado, con responsables, umbrales, tratamientos y disparadores. | T-27: evaluar un cambio de contexto que invalida un tratamiento anterior y exige reevaluación. | E-27: decisión, perfil de riesgo, medidas de eficacia, revisión y contingencia. | proposed_not_executed |

### 8.1 Estado de ejecución de C-22 a C-27

- Afirmaciones y requisitos añadidos a la matriz: diseñados documentalmente.
- Pruebas T-22 a T-27: no ejecutadas.
- Revisión integral de Appendix H e I: pendiente.
- Revisión experta independiente: pendiente.
- No se ha modificado el estado T0/O0.


## 9. Extensión basada en Appendix D y E de NIST SP 800-160 Vol. 2 Rev. 1 — ciclo 5

Fuente primaria: NIST SP 800-160 Vol. 2 Rev. 1, Appendix D, pp. 85–137; Appendix E, pp. 138–154. Revisión dirigida; no se han ejecutado las pruebas asociadas.

| ID | Afirmación que debe sostenerse | Fuente primaria / ubicación | Requisito verificable | Prueba propuesta | Evidencia exigida | Estado |
|---|---|---|---|---|---|---|
| C-28 | Las metas de resiliencia conectan estrategia de riesgo organizacional con misión/proceso y sistema; anticipar, resistir, recuperar y adaptar abarcan estrategias distintas. | NIST SP 800-160 Vol. 2 Rev. 1, Appendix D.1, pp. 85–86. | R-28: explicar y aplicar las cuatro metas a un escenario, vinculándolas con función de misión, contexto y estrategia de riesgo. | T-28: analizar un servicio crítico con presencia adversaria no detectada y proponer acciones diferenciadas para cada meta. | E-28: mapa meta–escenario–función–estrategia–criterio y justificación. | proposed_not_executed |
| C-29 | Los subobjetivos sirven para derivar capacidades, requisitos y métricas contextualizadas con umbrales/objetivos. | NIST SP 800-160 Vol. 2 Rev. 1, Appendix D.2, pp. 86–88. | R-29: derivar métricas válidas por objetivo prioritario, con unidad, población, escenario, ventana, fuente y umbral justificado. | T-29: corregir un tablero de métricas que confunde actividad de controles con resultados de misión. | E-29: especificación de métricas, datos, fórmulas, umbrales y limitaciones. | proposed_not_executed |
| C-30 | Las técnicas de resiliencia pueden apoyarse, depender, usar o entrar en conflicto entre sí; la interacción depende de la implementación. | NIST SP 800-160 Vol. 2 Rev. 1, Appendix D.3, Tabla D-3, pp. 90–92. | R-30: interpretar S/D/U/C y analizar implicaciones sin presumir simetría ni magnitud. | T-30: analizar combinación de redundancia, diversidad, segmentación y privilegios en arquitectura de servicio. | E-30: grafo/matriz de interacciones, hipótesis, evidencia y riesgos de composición. | proposed_not_executed |
| C-31 | Un enfoque es un subconjunto de tecnologías/procesos de una técnica y los enfoques representativos de D-4 no son exhaustivos. | NIST SP 800-160 Vol. 2 Rev. 1, Appendix D.4, pp. 92–108. | R-31: distinguir técnica, enfoque y ejemplo, justificando una implementación no listada sin atribuir equivalencia automática. | T-31: clasificar soluciones propuestas y detectar confusión entre herramienta, control, enfoque y capacidad. | E-31: taxonomía aplicada, trazabilidad y justificación. | proposed_not_executed |
| C-32 | Un control apoya directamente resiliencia solo cuando satisface criterios de selección y se relaciona con técnicas/enfoques; la familia del control no basta. | NIST SP 800-160 Vol. 2 Rev. 1, Appendix E, pp. 138–139. | R-32: justificar inclusión/exclusión de controles con criterios E y escenario de misión. | T-32: clasificar controles preventivos, de continuidad convencional y de resiliencia ante presencia adversaria. | E-32: decisión de clasificación con fuente, criterio, técnica/enfoque y límites. | proposed_not_executed |
| C-33 | La Tabla E-1 es un mapeo priorizado y potencialmente múltiple; no prueba implementación ni eficacia y las mejoras pueden requerir el control base. | NIST SP 800-160 Vol. 2 Rev. 1, Appendix E, pp. 139–154. | R-33: registrar control, mejora, control padre, edición, técnica/enfoque, tailoring, evidencia de implementación y prueba de eficacia. | T-33: auditar una afirmación basada en una mejora de control sin evidenciar el control padre ni resultados. | E-33: matriz de aplicabilidad y evidencia, configuración, resultados y revisión. | proposed_not_executed |
| C-34 | La resiliencia no depende siempre de detectar al adversario antes de actuar; técnicas distintas tienen distintas dependencias de detección. | NIST SP 800-160 Vol. 2 Rev. 1, prólogo, p. xii; Appendix D.1. | R-34: separar capacidades preventivas/estructurales, capacidades de detección y respuestas activadas por señales, e identificar dependencias. | T-34: diseñar respuesta ante compromiso persistente no detectado y comparar con escenario de detección temprana. | E-34: modelo de estados, dependencias, criterios de activación y resultados de ejercicio. | proposed_not_executed |

### 9.1 Reglas de interpretación y estado

- T-28 a T-34 son diseños de evaluación; no se han administrado.
- No inferir equivalencia normativa uno-a-uno a partir del mapeo E-1.
- Verificar la edición vigente de SP 800-53 y la aplicabilidad del control antes de emplearlo en un sistema real.
- No inferir eficacia por presencia, selección o documentación de un control.
- No tratar los enfoques D-4 como lista exhaustiva.
- Appendix E no convierte automáticamente controles preventivos en capacidades para mantener la misión después de una intrusión.

**Dictamen:** C-28 a C-34 amplían trazabilidad de constructos, métricas, interacciones y mapeo de controles. Pruebas no ejecutadas; revisión experta y evaluación fría pendientes. FND-01.01 permanece T0/O0.


## 10. Extensión de trazabilidad — auditoría y remediación ciclo 6

| ID | Afirmación que debe sostenerse | Fuente / alcance | Requisito verificable | Prueba | Evidencia | Estado |
|---|---|---|---|---|---|---|
| C-35 | Safety y functional safety están relacionados, pero no son equivalentes; el alcance de functional safety depende de la función y del estándar sectorial aplicable. | NIST SP 800-160 Vol. 1 Rev. 1, glosario (definición de safety); IEC 61508-1:2010 (alcance E/E/PE, metadatos/abstract oficiales); IEC 61508-1:2026 PRV solo como estado de borrador/pre-release, no norma final publicada al corte. | R-35: distinguir hazard/safety de amenazas de ciberseguridad y explicar qué parte del argumento requiere functional safety sectorial. | T-35: clasificar un escenario con fallo accidental, ataque y fallo de función de seguridad sin confundir dominios. | E-35: análisis de peligros, mapa de causas y justificación de alcance normativo. | proposed_not_executed |
| C-36 | Los modelos de confiabilidad y disponibilidad dependen de supuestos de distribución, topología, independencia, mantenimiento y conmutación. | NIST SP 800-160 Vol. 1 Rev. 1; IEC 60300-1:2024 (metadata oficial); modelo matemático declarado en FND-01.01. | R-36: seleccionar y justificar modelo, parámetros, unidad, horizonte, dependencias y limitaciones. | T-36: resolver sistema serie/paralelo, identificar cuándo las fórmulas dejan de aplicar y analizar una causa común. | E-36: cálculo reproducible, entradas, pruebas unitarias y análisis de sensibilidad. | proposed_not_executed |
| C-37 | NIST Privacy Framework 1.1 final (2026-12-08) es la versión vigente; NISTIR 8062 es una fuente técnica distinta y no debe confundirse con la estructura de PF 1.1. | NIST CSWP 40 final; portal NIST Privacy Framework; NISTIR 8062. PF 1.1 revisado a nivel de metadata/abstract y páginas iniciales, no integral. | R-37: identificar versión/estado y atribuir correctamente los constructos a la fuente específica. | T-37: corregir una explicación que cita PF 1.0 como vigente y atribuye a PF 1.1 objetivos tomados de NISTIR 8062. | E-37: registro de fuente, versión, fecha, alcance leído y corrección justificada. | proposed_not_executed |
| C-38 | Una pregunta de investigación no constituye evidencia; se requiere protocolo falsable, variables operacionalizadas, comparadores, criterios de refutación y amenazas a validez. | CYBER_AI EXPERT_RESEARCH_STANDARD; COLD_KNOWLEDGE_EXECUTION_PROTOCOL; metodología documentada para el estudio. | R-38: elaborar protocolo reproducible y separar resultados propuestos de observados. | T-38: auditar un diseño incompleto e identificar qué conclusiones no puede sostener. | E-38: protocolo, diccionario de variables, plan de análisis, dataset/procedencia, resultados y limitaciones. | proposed_not_executed |

### 10.1 Remediación técnica LAB-FND-08A

El código de laboratorio añadido expone funciones de referencia para confiabilidad exponencial, disponibilidad en serie y disponibilidad en paralelo independiente. Las pruebas unitarias comprueban valores esperados y rechazan valores negativos, no finitos, booleanos o probabilidades fuera de [0,1]. El artefacto de resultados incluye supuestos y limitaciones. El test no valida datos de campo, causas comunes, switching imperfecto ni seguridad funcional.

**Trazabilidad:** LAB-FND-08A → funciones de modelo → tests unitarios → `results.json` → CI por SHA. La ejecución CI del nuevo HEAD debe verificarse antes de cerrar la NC de reproducibilidad.


## 11. Extensión de trazabilidad — definiciones y dependability ciclo 7

| ID | Afirmación que debe sostenerse | Fuente / alcance | Requisito verificable | Prueba | Evidencia | Estado |
|---|---|---|---|---|---|---|
| C-39 | Security se refiere a pérdidas de activos con consecuencias inaceptables y debe equilibrarse con función, restricciones y objetivos del sistema. | NIST SP 800-160 Vol. 1 Rev. 1, glosario y concepto de adequate security. | R-39: derivar una afirmación de seguridad desde activos, pérdidas, consecuencias, restricciones y tolerancias. | T-39: refutar una afirmación de seguridad basada solo en CIA o presencia de controles. | E-39: mapa activo–pérdida–consecuencia–requisito–evidencia. | proposed_not_executed |
| C-40 | Hazard, threat, failure, hazardous situation y harm son conceptos diferentes y deben mantenerse separados en análisis mixtos. | NIST SP 800-160 Vol. 1 Rev. 1; método sectorial aplicable pendiente de revisión completa. | R-40: clasificar causas, eventos, exposición y daño sin colapsarlos en un único término. | T-40: analizar un caso con fallo accidental, ataque y daño potencial. | E-40: modelo causal, análisis de peligros, hipótesis y evidencia faltante. | proposed_not_executed |
| C-41 | En esta unidad, dependability se usa provisionalmente como concepto amplio de gestión del funcionamiento requerido; la taxonomía exacta de atributos requiere contraste del texto completo de IEC 60300-1:2024. | IEC 60300-1:2024 (solo metadatos/abstract revisados); ISO/IEC 25010:2023 (solo modelo de calidad de producto); revisión integral de IEC 60300-1 pendiente. | R-41: definir cada atributo con unidad de análisis, función, condiciones, horizonte y criterio. | T-41: corregir un SLA que usa uptime como prueba de reliability y dependability. | E-41: glosario comparativo, métricas y límites. | proposed_not_executed |
| C-42 | La evaluación de riesgo debe incluir incertidumbre y contexto; no existe una regla universal de agregación de escalas prescrita por NIST SP 800-30 Rev. 1. | NIST SP 800-30 Rev. 1, §§3.2 y apéndices sobre likelihood/uncertainty. | R-42: declarar supuestos, incertidumbre, reglas de combinación y sensibilidad. | T-42: auditar una matriz de riesgo que multiplica escalas ordinales como si fueran probabilidades cardinales. | E-42: modelo de riesgo, reglas, sensibilidad, rangos y límites. | proposed_not_executed |
| C-43 | El riesgo de privacidad para individuos no se reduce a incidentes de confidencialidad; PF 1.1 y NISTIR 8062 son fuentes distintas con alcances distintos. | NISTIR 8062; NIST Privacy Framework 1.1 final. PF 1.1 revisado parcialmente, no integral. | R-43: identificar acciones de datos y problemas para individuos, atribuyendo constructos a la fuente correcta. | T-43: evaluar un tratamiento autorizado que aun así genera riesgo de privacidad. | E-43: mapa de datos, contexto, individuos, problemas, mitigaciones y fuente/versiones. | proposed_not_executed |



## 12. Trazabilidad del caso integral — ciclo 8

| ID | Afirmación | Fuente/artefacto | Requisito | Prueba | Evidencia | Estado |
|---|---|---|---|---|---|---|
| C-44 | Un diseño defendible debe conservar trazabilidad desde misión/pérdidas hasta hazards, amenazas, fallos, requisitos, arquitectura, métricas, estados, verificación, validación y assurance. | FND-01-01_END_TO_END_REFERENCE_CASE_V1.md; NIST SP 800-160 Vol. 1/2 Rev. 1; NIST SP 800-30 Rev. 1. | R-44: producir un caso integral sin colapsar propiedades ni inventar parámetros de proceso. | T-44: revisión ciega del caso para encontrar rupturas de trazabilidad, supuestos no declarados, criterios no verificables y autoridad incorrecta. | E-44: mapa de trazabilidad, informe de revisión, hallazgos y correcciones. | proposed_not_executed |



## 13. Trazabilidad del anexo de caso integral — ciclo 9

| ID | Afirmación | Fuente/artefacto | Requisito | Prueba | Evidencia | Estado |
|---|---|---|---|---|---|---|
| C-45 | Un análisis integrado debe registrar el ciclo de vida de datos personales, modos de fallo, incertidumbre, dependencias y relación requisito–prueba–evidencia sin inventar valores o umbrales. | FND-01-01_END_TO_END_REFERENCE_CASE_APPENDIX_CYCLE9.md; NISTIR 8062; NIST SP 800-30 Rev. 1; fuentes sectoriales por determinar. | R-45: completar data map, FMEA conceptual, registro de riesgo, modelo de dependencias y matriz de pruebas con owners, límites y evidencia. | T-45: auditoría ciega del anexo para detectar campos personales sin finalidad, RPN inventados, fallos comunes omitidos y pruebas sin criterios. | E-45: informe de auditoría, correcciones, data map y matrices versionadas. | proposed_not_executed |



## 14. Trazabilidad del modelo de estados sintético — ciclo 9

| ID | Afirmación | Fuente/artefacto | Requisito | Prueba | Evidencia | Estado |
|---|---|---|---|---|---|---|
| C-46 | Las transiciones a modo degradado y reentrada deben estar condicionadas por validación de modo, consistencia de estado, comprobaciones de recuperación y autoridad competente; una clasificación lógica no determina un estado físico seguro. | FND-01-01_END_TO_END_REFERENCE_CASE_APPENDIX_CYCLE9.md; LAB-FND-09A; NIST SP 800-160 Vol. 1 Rev. 1. | R-46: especificar guardas, autoridad y evidencia para cada transición, sin prescribir acciones físicas fuera de alcance. | T-46: probar estados normales, degradados, discrepancia de sensores, recuperación incompleta y reentrada sin autorización. | E-46: matriz de transiciones, resultados del runner, logs y revisión de límites. | proposed_not_executed |

**Distinción:** las pruebas automatizadas de LAB-FND-09A verifican la función sintética, pero T-46 de competencia y la validación de un sistema real siguen pendientes.


## 15. Evidencia de ingeniería automatizada — LAB-FND-08A, ciclo 10

La suite de software incorpora comprobaciones sintéticas de:
- disponibilidad paralela con evento de causa común;
- standby bajo demanda con cobertura imperfecta de transferencia;
- límites de probabilidad y rechazo de entradas inválidas;
- monotonía de sensibilidad ante cambios de causa común y cobertura;
- reproducibilidad determinista.

Estas comprobaciones pertenecen al runner y a sus pruebas unitarias. **No equivalen a ejecutar las pruebas de competencia T-01 a T-46 sobre un candidato.** Los estados `proposed_not_executed` de la matriz de evaluación permanecen sin cambios hasta que se conserven respuestas originales, rúbricas y calificaciones. La extensión no demuestra datos de campo ni validación sectorial.

Ver `FND_01_01_EXPERT_REASSESSMENT_CYCLE10_2026-12-10.md` y los resultados de referencia de `labs/results.json`.


## 16. Afirmaciones añadidas tras revisión primaria — ciclo 10

| ID | Afirmación | Fuentes primarias / oficiales | Requisito verificable | Prueba propuesta | Evidencia exigida | Estado |
|---|---|---|---|---|---|---|
| C-47 | Las propiedades de trustworthiness del sistema son emergentes; no se infiere la confianza del agregado sumando garantías de componentes. | NIST SP 800-160 Vol. 1 Rev. 1, Chapter 3 §3.9; Appendix E §E.7; Appendix F §§F.1–F.2. | R-47: justificar una propiedad de sistema a partir de composición, interfaces, dependencias, estados y evidencia a nivel de función. | T-47: presentar componentes individualmente conformes con una dependencia común y pedir un argumento de confianza del sistema, incluyendo un derrotador. | E-47: claim/argument/evidence, mapa de dependencias, supuestos, derrotadores y rúbrica. | proposed_not_executed |
| C-48 | El procesamiento autorizado de datos personales puede generar problemas de privacidad; el análisis debe considerar acción de datos, individuo y contexto, no solo acceso no autorizado. | NISTIR 8062, Executive Summary; §§2.1, 3.1.1.1–3.1.1.3 y 3.2–3.2.2.3. | R-48: identificar acciones de datos, población, contexto, probabilidad e impacto sobre individuos, distinguiendo confidencialidad y privacidad. | T-48: analizar logging/retención/combinar identificadores en un escenario sin brecha de seguridad y proponer medidas justificadas. | E-48: mapa de acciones de datos, finalidad, contexto, impacto individual, mitigaciones y rúbrica. | proposed_not_executed |
| C-49 | Los impactos de riesgo pueden requerir representación vectorial; la agregación debe considerar correlación, concurrencia, repetición e incertidumbre. | NIST SP 800-30 Rev. 1, Chapter 2 §§2.3.1–2.3.2. | R-49: separar tipos de impacto, identificar dependencias/correlaciones y comunicar incertidumbre sin falsa precisión. | T-49: evaluar riesgos concurrentes y correlacionados; justificar vector, rangos/escenarios y límites de cualquier score agregado. | E-49: vector de riesgo, grafo de dependencias, análisis de incertidumbre, supuestos y decisión. | proposed_not_executed |

**Importante:** C-47 a C-49 amplían la cobertura curricular y de evaluación. No se consideran aprobadas por haber sido redactadas; sus pruebas siguen sin administrarse.
