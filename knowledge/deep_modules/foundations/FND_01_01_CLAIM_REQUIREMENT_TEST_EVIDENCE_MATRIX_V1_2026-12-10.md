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
| C-03 | Reliability es cumplimiento de una función especificada durante un intervalo y bajo condiciones definidas. | IEC 60300-1:2024; ISO/IEC 25010:2023; NIST SP 800-160 Vol. 1 Rev. 1. | R-03: formular una medida de reliability declarando función, frontera, condiciones, tiempo, criterio de fallo, población y tratamiento de incertidumbre. | T-03: ejercicio de especificación; detectar y corregir un indicador “99.9% confiable” sin ventana, población ni función. | E-03: especificación operacional, fórmula/supuestos, datos de entrada, cálculo reproducible y análisis de sensibilidad. | proposed_not_executed |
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
