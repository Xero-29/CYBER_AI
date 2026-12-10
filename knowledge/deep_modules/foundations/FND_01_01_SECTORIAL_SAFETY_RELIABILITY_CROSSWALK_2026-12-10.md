# FND-01.01 — Contraste sectorial de safety y reliability
**Corte de revisión:** 2026-12-10  
**Rama objetivo:** `knowledge/develop-foundations`  
**Naturaleza:** revisión de fuentes oficiales de publicación, alcance y estado; no equivale a lectura integral de textos normativos de pago ni a evaluación de conformidad.  
**Estado de madurez:** T0/O0; no aprobado.

## 1. Propósito y reglas de interpretación

Este documento amplía el contraste pendiente entre ingeniería de seguridad, safety, confiabilidad/dependability, disponibilidad y resiliencia.

Reglas obligatorias:

1. No tratar safety como sinónimo de ciberseguridad. Safety aborda peligros y daños; estos pueden originarse en fallos accidentales, errores sistemáticos, interacción humana, condiciones ambientales o acciones maliciosas.
2. No inferir safety a partir de controles de ciberseguridad, ni ciberseguridad a partir de un análisis de peligros.
3. No tratar reliability, availability, maintainability, supportability y resilience como sinónimos.
4. No afirmar aplicabilidad normativa sin determinar industria, producto/sistema, función, jurisdicción, rol organizacional y ciclo de vida.
5. Distinguir norma publicada, borrador DIS/FDIS, guía, perfil, regulación y método.
6. Los metadatos y resúmenes oficiales permiten confirmar alcance y estado editorial; no permiten afirmar que se han satisfecho cláusulas ni reemplazan la lectura del texto normativo completo.
7. No reproducir requisitos protegidos de normas de pago ni inventar números de cláusula. La extracción detallada requiere acceso autorizado al texto completo.

## 2. Contraste de referencias oficiales

| Referencia | Objeto/alcance confirmado en fuente oficial | Contribución a FND-01.01 | Límite de aplicabilidad / estado |
|---|---|---|---|
| NIST SP 800-160 Vol. 1 Rev. 1 (2022) | Ingeniería de sistemas confiables y seguros durante el ciclo de vida, con independencia del propósito/tipo/alcance del sistema. | Estructura de ingeniería, requisitos, trade-offs, assurance, evidencia y propiedades emergentes. | Guía técnica NIST; no es norma sectorial de safety ni certificación de producto. Se mantiene revisión dirigida, no integral. https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final |
| NIST SP 800-160 Vol. 2 Rev. 1 (2021) | Ingeniería de resiliencia cibernética; anticipar, resistir, recuperar y adaptar frente a condiciones adversas, estrés, ataques y compromisos. | Conecta resiliencia con misión y ciclo de vida; complementa SSE y resilience engineering. | Guía adaptable; no sustituye análisis de peligros ni norma sectorial. Revisión dirigida, no integral. https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final |
| IEC 61508, edición 2 (2010) | Safety funcional de sistemas eléctricos/electrónicos/electrónicos programables relacionados con safety (E/E/PE). | Referencia base de ciclo de vida y assurance de safety funcional; punto de partida para sectores sin estándar específico. | Aplicación condicionada a función safety E/E/PE. La tercera edición IEC 61508-1:2026 consultada era pre-release/CFDIS con publicación oficial prevista para 2027-01-22; no tratarla como edición final publicada al corte. https://webstore.iec.ch/en/publication/117296 |
| ISO 26262:2018 (serie) | Safety funcional de sistemas E/E instalados en vehículos de carretera de producción en serie; cubre fallos de comportamiento de sistemas E/E relacionados con safety. | Ejemplo sectorial de análisis de peligros/riesgos, desarrollo de sistema y software, gestión, supporting processes y ASIL. | Solo automoción dentro del alcance definido; no extrapolar a cualquier software/robot. ISO/DIS 26262 edición 3 estaba en consulta en 2026; sigue siendo borrador, no norma publicada. https://www.iso.org/standard/68383.html ; https://www.iso.org/standard/90020.html |
| ISO 14971:2019 | Gestión de riesgos de dispositivos médicos, incluidos software como dispositivo médico e IVD, durante el ciclo de vida. | Ejemplo de proceso de peligros, estimación/evaluación, control y seguimiento de eficacia de controles. | Solo dispositivo médico y contexto regulatorio aplicable; confirmada por ISO en 2025. No establece por sí sola niveles universales aceptables de riesgo. https://www.iso.org/standard/14971 |
| IEC 62304:2006+A1:2015 | Procesos del ciclo de vida de software cuando el software es dispositivo médico o parte integral/embebida de uno. | Complementa el ciclo de vida de software en entorno médico. | No cubre validación ni liberación final del dispositivo médico; debe leerse junto con gestión de riesgos y otras obligaciones. Edición 2.0 estaba en desarrollo con previsión 2028. https://webstore.iec.ch/en/publication/6792 |
| IEC 60300-1:2024 | Gestión de dependability para sistemas nuevos/existentes, productos, servicios y sus elementos (hardware, software, datos, procesos, procedimientos, instalaciones y personal). | Fuente transversal más directa para gestionar dependability durante el ciclo de vida y conectarla con seguridad, coste, ambiente y objetivos de servicio. | Guía de gestión de dependability; no es una certificación automática ni una métrica única de reliability. https://webstore.iec.ch/en/publication/66489 |
| ISO/IEC 25010:2023 | Modelo de calidad de producto aplicable a productos TIC y software, con características/subcaracterísticas para especificar, medir y evaluar calidad. | Ayuda a estructurar atributos de calidad y requisitos medibles, evitando reducir calidad a disponibilidad. | Modelo de calidad de producto; no reemplaza safety case, hazard analysis, fiabilidad estadística ni norma sectorial. https://www.iso.org/standard/78176.html |
| ISO/IEC/IEEE 15288:2023 | Procesos del ciclo de vida de sistemas, desde concepción hasta retiro; aplicación iterativa/concurrente y a sistemas de sistemas. | Marco de procesos de ingeniería para integrar requisitos, diseño, transición, operación, mantenimiento y retiro. | Norma general de procesos; no proporciona por sí sola requisitos técnicos de safety o seguridad. Es la edición 2023; no copiar referencias antiguas a 2015 sin registrar la diferencia. https://www.iso.org/standard/81702.html |
| FAA AC 20-115D / RTCA DO-178C | AC 20-115D reconoce DO-178C/ED-12C como medio aceptable para demostrar cumplimiento de aspectos software de reglamentos de aeronavegabilidad aplicables. | Ejemplo de assurance de software crítico y evidencia de desarrollo/verificación en aviación. | La AC declara un medio aceptable, no el único, y no es por sí misma regulación. Aplicabilidad limitada al contexto de aeronavegabilidad. https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1032046 |
| ISO 22301:2019 + Amd 1:2024 | Sistema de gestión de continuidad del negocio; preparación, respuesta y recuperación ante disrupciones. | Conecta resiliencia técnica con continuidad organizacional, capacidades y servicios prioritarios. | Gestión organizacional de continuidad; no equivale a reliability de componente ni a safety funcional. ISO/CD 22301 edición 3 estaba en desarrollo al corte. https://www.iso.org/standard/75106.html |

## 3. Diferencias disciplinares que deben enseñarse

### 3.1 Safety funcional

Unidad de análisis: función relacionada con safety, peligros, estados del sistema, condiciones de operación, personas expuestas y barreras.

Preguntas mínimas:
- ¿Qué situación peligrosa puede producirse y qué daño puede causar?
- ¿Qué eventos iniciadores, fallos aleatorios, errores sistemáticos e interacciones contribuyen?
- ¿Qué función de safety se necesita y qué comportamiento debe garantizarse bajo condiciones definidas?
- ¿Cómo se demuestra que la función se implementó y que las medidas son eficaces?
- ¿Qué independencia, competencia y separación requieren las actividades de assurance?

IEC 61508 es referencia base para E/E/PE; ISO 26262, ISO 14971/IEC 62304 y DO-178C/AC 20-115D son referencias sectoriales con alcances distintos. No se deben intercambiar sin análisis de aplicabilidad.

### 3.2 Reliability y dependability

Reliability responde si un elemento cumple una función especificada durante un intervalo y bajo condiciones declaradas. Debe especificarse:
- función y frontera del elemento;
- condiciones de operación y perfil de carga;
- tiempo de misión/intervalo;
- definición de fallo y degradación;
- población y fuente de datos;
- tratamiento de censura, mantenimiento y fallos comunes;
- incertidumbre y límites de generalización.

Dependability es un concepto de gestión más amplio que integra propiedades y actividades necesarias para que el sistema, producto o servicio entregue resultados confiables a lo largo del ciclo de vida. IEC 60300-1:2024 aporta una guía transversal para su gestión.

### 3.3 Availability

Availability pregunta si el servicio está utilizable cuando se necesita, en una ventana y para una población definidas. Deben registrarse:
- ventana de medición y denominador;
- tiempo de servicio y mantenimiento excluido/incluido;
- degradación parcial y niveles de servicio;
- dependencias y topología;
- causas comunes y correlación;
- datos de observación y tratamiento de incidentes.

La aproximación A = MTBF / (MTBF + MTTR) solo puede utilizarse bajo definiciones y supuestos compatibles; no es un modelo universal de servicio compuesto.

### 3.4 Resilience

Resilience pregunta qué funciones esenciales se mantienen o recuperan frente a perturbaciones y cómo se adapta el sistema. RTO/RPO, backups y redundancia son objetivos/medios parciales; no prueban por sí solos recuperación de estado confiable, integridad, identidad, configuración ni continuidad de misión.

### 3.5 Seguridad y coordinación safety-security

Un ataque puede ser una causa de peligro, pero el análisis safety no debe limitarse a ataques. A su vez, una arquitectura que satisface una función safety puede tener vulnerabilidades de ciberseguridad. La ingeniería debe analizar interacciones, objetivos potencialmente conflictivos, dependencias, modos degradados y autoridad de aceptación. La coordinación debe ser explícita; no declarar que un dominio cubre automáticamente al otro.

## 4. Reglas de selección de estándar por contexto

| Contexto confirmado | Referencias a evaluar primero | No asumir |
|---|---|---|
| Producto/sistema E/E con función safety, sin estándar sectorial específico | IEC 61508 (verificar edición publicada al momento del proyecto) | Que todo sistema informático está dentro del alcance de IEC 61508 |
| Vehículo de carretera de producción en serie | ISO 26262; revisar la edición publicada y el estado de ISO/DIS 26262 | Que la edición DIS ya es requisito vigente |
| Dispositivo médico o SaMD | ISO 14971 + IEC 62304 y requisitos regulatorios del mercado | Que IEC 62304 cubre validación/liberación final o sustituye ISO 14971 |
| Software/servicio general | ISO/IEC/IEEE 15288 + ISO/IEC 25010 + IEC 60300-1, según alcance | Que estos modelos constituyen certificación de safety |
| Software aeronáutico sujeto a aeronavegabilidad | Regulación aplicable y AC 20-115D/DO-178C según autoridad y proyecto | Que la AC es obligatoria en todos los casos o la única vía |
| Continuidad de servicios organizacionales | ISO 22301 y análisis de impacto/continuidad | Que continuidad organizacional demuestra reliability de un componente |

Para Colombia, la selección exige identificar sector, autoridad, tipo de servicio/producto, actores, tratamiento de datos, contratos y jurisdicción. El presente documento no emite concepto jurídico ni afirma conformidad regulatoria.

## 5. Consecuencias para el contenido FND-01.01

Incorporar en el material docente:
1. Diferencia explícita entre hazard, threat, failure, fault, error, incident y harm.
2. Distinción entre safety funcional y seguridad de la información/ciberseguridad.
3. Definición operacional de reliability con función, intervalo, condiciones y criterio de fallo.
4. Distinción entre reliability, availability, maintainability, dependability y resilience.
5. Ejemplo de redundancia con causa común: dos canales nominalmente redundantes comparten alimentación, software, proveedor, identidad, administración, configuración o mantenimiento.
6. Ejemplo de conflicto: fail-safe puede detener una función esencial; fail-operational puede aumentar exposición si no se delimita el peligro.
7. Ejemplo de degradación: servicio disponible pero con estado no confiable; disponibilidad no equivale a misión aceptable.
8. Assurance case con claims, argumentos, evidencia, supuestos, derrotadores, responsable y decisión de aceptación.
9. Tailoring sectorial explícito: no seleccionar norma sin alcance y autoridad.

## 6. No conformidades y trabajo todavía pendiente

| ID de brecha | Estado al 2026-12-10 | Evidencia necesaria para cierre |
|---|---|---|
| NC-FND-01.01-S01 — lectura integral NIST SP 800-160 Vol. 1 Rev. 1 | Abierta. Revisión dirigida y metadatos oficiales; no lectura lineal completa. | Registro por sección/página, notas críticas, citas verificables, contradicciones, referencias seleccionadas y hash del artefacto consultado. |
| NC-FND-01.01-S02 — lectura integral NIST SP 800-160 Vol. 2 Rev. 1 | Abierta. Revisión dirigida y metadatos oficiales; no lectura lineal completa. | Mismo protocolo; verificar goals/objectives/techniques/approaches, tailoring, medidas y límites. |
| NC-FND-01.01-S03 — safety sectorial | Abierta. Se contrastaron alcances oficiales de IEC 61508, ISO 26262, ISO 14971, IEC 62304 y FAA/DO-178C. | Texto completo autorizado de las referencias pertinentes, selección por escenario, requisitos derivados, análisis de peligros y revisión de especialista. |
| NC-FND-01.01-S04 — reliability/dependability | Abierta. Se contrastaron metadatos oficiales de IEC 60300-1:2024 e ISO/IEC 25010:2023. | Lectura autorizada, modelo de fiabilidad, hipótesis, datos, intervalos, métricas, análisis de causa común y validación. |
| NC-FND-01.01-S05 — coordinación safety-security-resilience | Abierta. Diferencias conceptuales documentadas; análisis completo y evidencia de validación pendientes. | Escenarios cruzados, análisis de interacciones, criterios de aceptación y revisión independiente. |
| NC-FND-01.01-S06 — aplicabilidad colombiana | Abierta y condicionada al sector. | Identificación de sector/autoridad/servicio y revisión jurídica competente de textos vigentes. |

## 7. Límites de la revisión realizada

- Se verificaron páginas oficiales de NIST, ISO, IEC y FAA para título, alcance, edición y estado editorial.
- No se afirma lectura integral de IEC 61508, ISO 26262, ISO 14971, IEC 62304, IEC 60300-1, ISO/IEC 25010, ISO/IEC/IEEE 15288 o DO-178C.
- Las normas completas pueden estar sujetas a licencia. La revisión de abstract/metadatos no acredita conformidad con cláusulas.
- La nueva edición de IEC 61508-1 consultada es pre-release/CFDIS, no se debe citar como edición final publicada al corte.
- ISO/DIS 26262 edición 3 es borrador en consulta, no norma final publicada al corte.
- No se asigna puntuación de madurez ni se cierra ninguna no conformidad por el solo hecho de crear este documento.

## 8. Dictamen

Este contraste amplía el mapa de aplicabilidad y corrige riesgos de confusión entre safety, security, reliability, availability y resilience. Es evidencia de revisión documental de alcance/estado de fuentes, no de lectura integral, revisión externa, ensayo de sistema ni conformidad normativa.

**FND-01.01 permanece T0/O0.** No se autoriza promoción, descarga para prueba caliente ni declaración de Foundations validado. La siguiente etapa es completar la lectura primaria priorizada y vincular cada afirmación a requisito, método de prueba y evidencia observable.
