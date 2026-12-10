# FND-01.01 — NIST SP 800-160 Vol. 2 Rev. 1: constructos de resiliencia y controles — ciclo 5

**Fecha:** 2026-12-10  
**Fuente primaria:** NIST SP 800-160 Vol. 2 Rev. 1, diciembre de 2021, PDF oficial, 310 páginas.  
**URL:** https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf  
**Alcance:** revisión dirigida de Appendix D (pp. 85–137 impresas) y Appendix E (pp. 138–154), con contraste de definiciones, relaciones, criterios de selección y ejemplos de mapeo. No equivale a transcripción ni a lectura lineal completa de cada tabla y enfoque.  
**Madurez:** FND-01.01 permanece T0/O0.

## 1. Control de fuente y propósito

El índice oficial identifica Appendix D como Cyber Resiliency Constructs y Appendix E como Controls Supporting Cyber Resiliency. El Appendix D describe metas, objetivos, técnicas, enfoques de implementación, principios estratégicos/estructurales y relaciones entre constructos. El Appendix E identifica controles y mejoras de control de NIST SP 800-53 que, según criterios explícitos, apoyan directamente resiliencia cibernética.

La distinción es esencial: Appendix D es un marco conceptual y de ingeniería; Appendix E es un mapeo selectivo a controles. No se debe convertir el primero en una lista de productos ni el segundo en una lista universal obligatoria.

## 2. Appendix D — jerarquía y función de los constructos

### 2.1 Metas: vincular el riesgo organizacional con misión y sistema — D.1

**Localización:** pp. 85–86 impresas.

NIST identifica cuatro metas generales: anticipar, resistir, recuperar y adaptar. Las metas conectan decisiones de gestión de riesgo en niveles organizacional, misión/proceso de negocio y sistema. Las estrategias son más amplias que mecanismos técnicos:
- Anticipar puede involucrar disuasión, evitación, prevención, planificación, preparación y cambios continuos que alteran la superficie de ataque.
- Resistir incluye absorber impactos, desviar efectos y descartar elementos dañados o sospechosos, incluso cuando no se detectó previamente la amenaza.
- Recuperar incluye volver a un estado conocido aceptable, reconstituir funciones o reemplazar elementos.
- Adaptar incluye corregir debilidades, endurecer, reorientar capacidades y, si es necesario, redefinir requisitos, arquitectura, diseño, adquisición u operación.

**Implicación:** no reducir anticipar a inteligencia de amenazas, resistir a bloquear, recuperar a restaurar backups ni adaptar a parchear. Las estrategias se deben relacionar con funciones de misión, autoridad y estrategia de riesgo.

### 2.2 Objetivos, subobjetivos y métricas — D.2

**Localización:** pp. 86–88 impresas.

NIST explica que los subobjetivos representativos sirven como punto de partida para elicitar requisitos y adaptar objetivos al sistema de interés. Pueden descomponerse en capacidades o actividades concretas, y se pueden definir valores umbral y objetivo. Las métricas son ejemplos representativos, no métricas universales ni criterios de aceptación automáticos.

**Implicación:** una métrica debe vincularse a objetivo, capacidad, sistema, población, escenario, umbral, horizonte y método de obtención. No basta con reportar cantidad de controles, número de alertas o porcentaje de cobertura sin explicar qué objetivo mide y qué decisión habilita.

### 2.3 Técnicas: clases de capacidades, no productos — D.3

**Localización:** pp. 89–91 impresas.

El volumen describe 14 técnicas de resiliencia cibernética. Una técnica es una clase o conjunto de tecnologías, procesos o prácticas que proveen capacidades para lograr uno o más objetivos. El texto caracteriza las técnicas por capacidades y consecuencias previstas.

**Implicación:** no identificar una técnica con un producto comercial ni asumir que una herramienta implementa íntegramente la técnica. Una misma técnica puede realizarse con diferentes mecanismos y un mecanismo puede contribuir a más de un objetivo. La selección depende del contexto y de los efectos esperados.

### 2.4 Interacciones: soporte, dependencia, uso y conflicto — D.3 / Tabla D-3

**Localización:** pp. 90–92 impresas.

La Tabla D-3 caracteriza interacciones entre técnicas. La leyenda diferencia:
- S (supports): una técnica apoya a otra y puede hacerla más efectiva.
- D (depends): una técnica depende de otra técnica o habilitador; sin ella puede ser ineficaz.
- U (uses): una técnica puede funcionar sin la otra, pero disponer de ella amplía opciones.
- C (conflicts/complicates): una técnica puede entrar en conflicto con otra o complicarla; algunas implementaciones pueden reducir su eficacia.

La relación puede ser bidireccional o variar por implementación; no se debe inferir simetría, causalidad universal o magnitud cuantitativa a partir de una marca en la tabla.

**Implicación:** el diseño debe identificar habilitadores y conflictos antes de seleccionar controles. Por ejemplo, la redundancia puede apoyar continuidad, pero diversidad, segmentación, privilegios y consistencia de configuración pueden cambiar la efectividad y el coste operacional. Se requiere análisis del sistema concreto.

### 2.5 Enfoques de implementación: subconjuntos no exhaustivos — D.4

**Localización:** pp. 92–108 impresas.

NIST define un enfoque como un subconjunto de tecnologías y procesos incluidos en una técnica, caracterizado por cómo se implementan capacidades o se consiguen consecuencias previstas. La Tabla D-4 ofrece enfoques y ejemplos representativos. El propio documento advierte que los enfoques listados no son exhaustivos; representan tecnologías y prácticas relativamente maduras; algunos ejemplos se inspiran en controles de SP 800-53 aunque esos controles no estén clasificados como apoyo directo a resiliencia en Appendix E; y otros ejemplos proceden de prácticas de reliability/resilience o tecnologías emergentes.

**Implicación:** no confundir un ejemplo de D-4 con un control formalmente mapeado en E-1. Tampoco concluir que una técnica no es aplicable porque no se encuentre un enfoque específico en la tabla. Se puede describir una innovación por la técnica/capacidad que persigue, pero debe justificarse y probarse.

### 2.6 Principios de diseño estratégicos y estructurales — D.5

**Localización:** pp. 109–131 impresas.

El Appendix D diferencia principios estratégicos, que orientan prioridades y objetivos, de principios estructurales, que orientan cómo organizar/aplicar técnicas en arquitectura y diseño. Las tablas D-14 y D-15 relacionan principios con objetivos y técnicas.

**Implicación:** un principio no es una medida de implementación ni una prueba. Debe traducirse a decisiones arquitectónicas, requisitos, criterios y evidencia. No marcar un principio como satisfecho solo porque se mencione en un documento de diseño.

### 2.7 Relaciones y aplicación de constructos — D.6–D.7

**Localización:** pp. 132–137 impresas.

NIST presenta relaciones entre metas, objetivos, principios, técnicas y enfoques mediante tablas de mapeo. También indica que resiliencia puede incorporarse a actividades y tareas de ingeniería de seguridad ya existentes de SP 800-160 Vol. 1, sin exigir inventar un proceso de ciclo de vida separado. El documento advierte que puede haber efectos secundarios de segundo orden, pero que su análisis queda fuera del alcance de esa publicación.

**Implicación:** conservar trazabilidad entre estrategia de riesgo → meta → objetivo → principio → técnica → enfoque → elemento arquitectónico → requisito/métrica → prueba. Registrar efectos secundarios observados o plausibles, sin atribuir a NIST una metodología completa para modelarlos cuando el texto declara ese límite.

## 3. Appendix E — selección de controles que apoyan resiliencia

### 3.1 Criterio de inclusión, no presunción por familia — E

**Localización:** pp. 138–139 impresas.

NIST explica que muchos controles apoyan seguridad convencional, resiliencia organizacional u operacional, o constituyen una base necesaria, pero no por ello son controles de resiliencia cibernética en sentido directo. La selección pregunta, entre otras cosas: si el control se centra principalmente en confidencialidad, integridad o disponibilidad frente a amenazas distintas de APT; si se centra en continuidad frente a desastres naturales, fallos de infraestructura o fallos en cascada convencionales; si se mapea a una o más de las 14 técnicas de resiliencia; y si se mapea a un enfoque de implementación que apoye esas técnicas.

El Appendix E señala que controles de política/documentación, ambientales, de seguridad del personal, cumplimiento y evaluación de vulnerabilidades generalmente no se incluyen salvo que estén enfocados de forma específica en una capacidad de resiliencia (por ejemplo, respuesta a presencia APT). Las familias CP, IR, SC y SI tienen una proporción alta de controles orientados a resiliencia, pero no todos los controles de esas familias califican automáticamente.

**Implicación:** nunca etiquetar un control como resiliencia por su familia, nombre, criticidad o presencia en un baseline. Hay que justificar el vínculo con una técnica/enfoque y con el escenario de misión. Un control de prevención de entrada no sustituye capacidades para continuar la misión después de que el adversario haya logrado presencia.

### 3.2 Diferenciar auditoría de monitorización analítica

**Localización:** p. 139 impresa.

NIST distingue controles de almacenamiento, contenido y retención de registros de auditoría frente a controles que correlacionan y analizan información recogida. Estos últimos se relacionan más directamente con Analytic Monitoring. La existencia de logs no prueba que exista análisis coordinado, contexto, detección o capacidad de respuesta.

**Implicación:** evaluar por separado generación, integridad, protección, retención, correlación, análisis, detección, decisión y respuesta. Medir cada etapa y sus dependencias.

### 3.3 Mejoras de control y controles base

**Localización:** pp. 139–140 impresas.

NIST indica que capacidades de resiliencia pueden aparecer en mejoras de controles, no solo en controles base. Cuando se selecciona una mejora, el control padre asociado también debe seleccionarse e incluirse en el plan de seguridad, según las reglas de SP 800-53.

**Implicación:** registrar identificador exacto del control y mejora, versión de catálogo, dependencia del control padre, tailoring y aplicabilidad. No citar una mejora aislada como si fuese un control independiente ni inferir que está implementada.

### 3.4 Tabla E-1: mapeo priorizado y no exclusivo

**Localización:** pp. 140–154 impresas.

La Tabla E-1 mapea controles y mejoras seleccionados a técnicas y enfoques. Puede asignar más de una técnica/enfoque a un control; cuando hay varias técnicas, NIST las ordena según fuerza de vinculación. Es un mapeo analítico del documento, no una equivalencia normativa uno-a-uno, ni evidencia de implementación o eficacia.

Ejemplos revisados:
- AC-2(6) vincula gestión dinámica de privilegios con Privilege Restriction y Adaptive Response.
- AC-2(12) vincula monitorización de uso atípico con Analytic Monitoring y Substantiated Integrity.
- AC-4(21) asocia separación física/lógica de flujos con Diversity y Redundancy.
- AC-6 se relaciona con Privilege Restriction; ciertas mejoras agregan enfoques concretos.
- AU-6 y sus mejoras incluyen mapeos a Adaptive Response, Analytic Monitoring y Substantiated Integrity.
- SC-3 y mejoras se relacionan con aislamiento de funciones de seguridad y Segmentation.
- SI-7 y mejoras se relacionan con Substantiated Integrity.

Estos ejemplos no sustituyen la consulta del texto vigente del control en SP 800-53 ni la evaluación de su aplicabilidad en el sistema.

## 4. Reglas técnicas y docentes derivadas

1. Separar meta, objetivo, subobjetivo, principio, técnica, enfoque, control, implementación y evidencia.
2. Traducir objetivos a capacidades y métricas contextualizadas; definir umbral/objetivo antes de ejecutar.
3. Analizar interacciones S/D/U/C de D-3; no convertirlas en relaciones cuantitativas sin datos.
4. No asumir que la tabla D-4 es exhaustiva ni que sus ejemplos equivalen a mapeos de Appendix E.
5. No seleccionar controles por familia o por nombre; documentar el criterio y la relación técnica/enfoque.
6. Distinguir control de entrada/preventivo de capacidad para mantener misión ante presencia adversaria.
7. Separar telemetría/auditoría de correlación y análisis.
8. Si se selecciona una mejora de control, registrar el control base padre y las reglas de aplicabilidad.
9. La presencia del control no acredita configuración correcta, cobertura, operación ni eficacia.
10. Verificar edición vigente de SP 800-53 antes de usar una asignación en un diseño real; el mapeo histórico del volumen no se actualiza automáticamente con futuras revisiones.
11. No inferir que una técnica requiere detección: el prólogo del volumen identifica técnicas/enfoques que pueden operar sin detección previa; otras técnicas sí se centran directamente en detección.
12. Documentar efectos secundarios y riesgos de segundo orden aunque el análisis de estos quede fuera del alcance del volumen.

## 5. Extensión de trazabilidad C/R/T/E propuesta

| ID | Afirmación | Requisito | Prueba propuesta | Evidencia |
|---|---|---|---|---|
| C-28 | Las metas de resiliencia conectan estrategia de riesgo organizacional con misión/proceso y sistema; anticipar, resistir, recuperar y adaptar abarcan estrategias distintas. | R-28: explicar y aplicar las cuatro metas a un escenario, vinculándolas con función de misión, contexto y estrategia de riesgo. | T-28: analizar un servicio crítico con presencia adversaria no detectada y proponer acciones diferenciadas para cada meta. | E-28: mapa meta–escenario–función–estrategia–criterio y justificación. |
| C-29 | Los subobjetivos sirven para derivar capacidades, requisitos y métricas contextualizadas con umbrales/objetivos. | R-29: derivar al menos dos métricas válidas por objetivo prioritario, con unidad, población, escenario, ventana, fuente y umbral justificado. | T-29: corregir un tablero de métricas que confunde actividad de controles con resultados de misión. | E-29: especificación de métricas, datos, fórmulas, umbrales y limitaciones. |
| C-30 | Las técnicas de resiliencia pueden apoyarse, depender, usar o entrar en conflicto entre sí; la interacción depende de la implementación. | R-30: interpretar S/D/U/C y analizar implicaciones sin presumir simetría ni magnitud. | T-30: analizar combinación de redundancia, diversidad, segmentación y privilegios en arquitectura de servicio. | E-30: grafo/matriz de interacciones, hipótesis, evidencia y riesgos de composición. |
| C-31 | Un enfoque es un subconjunto de tecnologías/procesos de una técnica y los enfoques representativos de D-4 no son exhaustivos. | R-31: distinguir técnica, enfoque y ejemplo, justificando una implementación no listada sin atribuir equivalencia automática. | T-31: clasificar soluciones propuestas y detectar confusión entre herramienta, control, enfoque y capacidad. | E-31: taxonomía aplicada, trazabilidad y justificación. |
| C-32 | Un control apoya directamente resiliencia solo cuando satisface criterios de selección y se relaciona con técnicas/enfoques; la familia del control no basta. | R-32: justificar inclusión/exclusión de controles con criterios E y escenario de misión. | T-32: clasificar controles preventivos, de continuidad convencional y de resiliencia ante presencia adversaria. | E-32: decisión de clasificación con fuente, criterio, técnica/enfoque y límites. |
| C-33 | La Tabla E-1 es un mapeo priorizado y potencialmente múltiple; no prueba implementación ni eficacia y las mejoras pueden requerir el control base. | R-33: registrar control, mejora, control padre, edición, técnica/enfoque, tailoring, evidencia de implementación y prueba de eficacia. | T-33: auditar una afirmación de conformidad basada en una mejora de control seleccionada sin evidenciar el control padre ni resultados. | E-33: matriz de aplicabilidad y evidencia, configuración, resultados y revisión. |
| C-34 | La resiliencia no depende siempre de detectar al adversario antes de actuar; técnicas distintas tienen distintas dependencias de detección. | R-34: separar capacidades preventivas/estructurales, capacidades de detección y respuestas activadas por señales, e identificar dependencias. | T-34: diseñar respuesta ante compromiso persistente no detectado y comparar con escenario de detección temprana. | E-34: modelo de estados, dependencias, criterios de activación y resultados de ejercicio. |

**Estado de todas las filas:** proposed_not_executed. No se administraron T-28 a T-34.

## 6. Límites, incertidumbres y no conformidades abiertas

- Revisión dirigida de Appendix D y E; no se transcribieron ni verificaron exhaustivamente todas las filas de las tablas D-1, D-2, D-4 a D-15 y E-1.
- El mapeo de Appendix E corresponde a la edición y contexto del volumen de diciembre de 2021; verificar catálogo SP 800-53 vigente antes de uso.
- No se verificó aquí el texto íntegro y estado de cada control de SP 800-53 Rev. 5/actualizaciones posteriores.
- No se evaluó la aplicabilidad normativa en Colombia ni en un sector concreto.
- No se diseñó ni ejecutó una arquitectura real de CYBER_AI a partir de estos mapeos.
- No se ejecutaron T-28 a T-34 ni se produjo evidencia experimental.
- No hubo revisión independiente de especialista en resiliencia, seguridad de sistemas o assurance.
- La revisión documental no prueba competencia del autor ni eficacia de controles.

## 7. Dictamen del ciclo 5

El ciclo 5 amplía el fundamento conceptual con distinciones de taxonomía, relaciones entre técnicas, selección de enfoques y criterios de mapeo de controles. El hallazgo crítico es que tener controles y ser resiliente no son equivalentes: el argumento debe explicar cómo una capacidad contribuye a objetivos de misión, en qué contexto, con qué dependencias y con qué evidencia.

**FND-01.01 permanece T0/O0.** Las pruebas T-28 a T-34 no se han ejecutado; la evaluación fría V2 y la doble revisión independiente siguen pendientes. No se autoriza aprobación ni prueba caliente.
