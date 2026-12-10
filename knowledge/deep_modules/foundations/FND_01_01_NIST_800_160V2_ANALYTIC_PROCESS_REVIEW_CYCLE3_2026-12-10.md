# FND-01.01 — NIST SP 800-160 Vol. 2 Rev. 1: revisión primaria del proceso analítico
**Fecha:** 2026-12-10  
**Fuente primaria:** NIST SP 800-160 Vol. 2 Rev. 1, PDF oficial, diciembre de 2021, 310 páginas.  
**URL:** https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf  
**Método:** inspección dirigida de texto primario en capítulo 3, §§3.1.4–3.2.4, con localización por página impresa y extracción verificable.  
**Alcance:** ciclo 3; NO equivale a lectura lineal integral del volumen.  
**Madurez:** FND-01.01 permanece T0/O0.

## 1. Control de fuente y alcance

La portada y el resumen del PDF identifican NIST SP 800-160 Vol. 2 Rev. 1, diciembre de 2021. El resumen indica que la ingeniería de resiliencia cibernética se aplica junto con ingeniería de sistemas seguros y resilience engineering; su intención es desarrollar sistemas con capacidad de anticipar, resistir, recuperarse y adaptarse frente a condiciones adversas, estrés, ataques o compromisos que usan o habilitan recursos cibernéticos.

NIST presenta el volumen como complemento de procesos de ciclo de vida y gestión de riesgo, no como catálogo obligatorio de controles. La organización puede seleccionar, adaptar y aplicar algunos o todos los constructos según entorno técnico, operacional y de amenazas. Esto impide enseñar la publicación como receta universal ni afirmar que aplicar todos los constructos sea siempre necesario.

**Localización:** portada/resumen, páginas impresas ii–vi; capítulo 1, §§1.1–1.3.

## 2. Hallazgos primarios nuevos del capítulo 3

### 2.1 Conflictos y sinergias de resiliencia — §3.1.4

**Localización:** capítulo 3, página impresa 26 (PDF, alrededor de p. 41).

El índice confirma una sección específica para analizar conflictos y sinergias entre constructos de resiliencia. Su ubicación dentro de la selección y priorización implica que la elección de técnicas no puede realizarse por una puntuación aislada o por maximizar todos los objetivos a la vez.

**Implicación docente:** los estudiantes deben identificar efectos favorables y adversos entre objetivos, técnicas y enfoques. Deben considerar impactos en safety, reliability, availability, performance, mantenibilidad, operación, costos y riesgo programático. Una medida que fortalece un objetivo puede debilitar otro o introducir un nuevo modo de fallo.

**Requisito derivado:** R-13 — comparar al menos dos alternativas, identificar sinergias/conflictos, actores afectados, efectos secundarios y criterios de decisión.  
**Prueba propuesta:** T-13 — caso de MFA/IdP compartido en una función de mantenimiento crítica: evaluar control de acceso, disponibilidad, safety, recuperación y privacidad.  
**Evidencia requerida:** E-13 — tabla de trade-offs, dependencias, hipótesis, criterios ponderados, sensibilidad y decisión argumentada.

### 2.2 Selección por disciplina existente y ubicación arquitectónica — §§3.1.5–3.1.6

**Localización:** capítulo 3, páginas impresas 27–30.

La selección de constructos considera otras disciplinas especializadas e inversiones existentes, así como las ubicaciones arquitectónicas donde pueden aplicarse. No se parte de cero ni se asume que toda solución exige reemplazar el sistema. El análisis debe relacionar capacidades existentes, sistemas de apoyo y arquitectura real.

**Implicación docente:** distinguir entre capacidad instalada, capacidad efectiva, capacidad disponible bajo estrés y capacidad que solo existe en documentos. La ubicación de una técnica importa: un control de plano de administración no necesariamente protege el plano de datos; una capacidad en sistema de producción puede depender de servicios de desarrollo, prueba, mantenimiento o proveedores.

**Requisito derivado:** R-14 — mapear constructos seleccionados a capacidades existentes, componentes, interfaces y ubicaciones arquitectónicas; registrar dependencias fuera del sistema principal.  
**Prueba propuesta:** T-14 — dado un servicio replicado, identificar qué capacidades y puntos arquitectónicos respaldan cada objetivo y cuáles son dependencias compartidas.  
**Evidencia requerida:** E-14 — mapa de cobertura arquitectónica, inventario de capacidades, fuentes de confirmación y vacíos.

### 2.3 Contexto arquitectónico y operacional — §§3.2.1.2–3.2.1.3

**Localización:** capítulo 3, páginas impresas 34–36.

El contexto arquitectónico identifica tipo de sistema, arquitectura/patrones e interfaces/dependencias con otros sistemas. El contexto operacional identifica:
- cómo se utiliza el sistema;
- cómo se administra y mantiene;
- de qué sistemas depende y con cuáles interactúa;
- cómo cambian uso y dependencias según tiempo o circunstancias.

El contexto de uso identifica misiones/funciones primarias y secundarias, criticidad y reliability requerida. El contexto de dependencia identifica sistemas adyacentes, información intercambiada, criticidad de conexiones e infraestructuras como red, energía y controles ambientales. El contexto temporal considera operación normal, estrés, mantenimiento y cambios durante la misión.

**Implicación docente:** una arquitectura de resiliencia no se puede evaluar sin un contexto de uso y soporte. Una función secundaria puede convertirse en primaria durante una emergencia. Una dependencia no controlada por el equipo puede limitar el alcance de las soluciones y debe quedar como supuesto explícito, no desaparecer del análisis.

**Requisito derivado:** R-15 — describir contextos programático, arquitectónico, operacional, de soporte, dependencia y temporal; identificar misiones, criticidad, reliability requerida y fronteras de análisis.  
**Prueba propuesta:** T-15 — reconstruir el contexto de un sistema de acceso remoto para mantenimiento de infraestructura esencial, incluyendo mantenimiento, proveedores, energía, identidad y operación degradada.  
**Evidencia requerida:** E-15 — diagrama de contexto, escenarios operacionales, mapa de dependencias, supuestos y justificación de límites.

### 2.4 Contexto de amenazas: adversarial y no adversarial — §3.2.1.4

**Localización:** capítulo 3, páginas impresas 36–37.

El contexto de amenazas identifica fuentes, eventos y escenarios. Incluye características y comportamientos de adversarios, pero también amenazas no adversariales relevantes. Los adversarios pueden ser internos o externos al perímetro físico/lógico. Los objetivos adversarios se traducen a efectos cibernéticos y de misión; los comportamientos se describen mediante eventos, escenarios o TTP.

**Implicación docente:** el análisis de resiliencia no debe confundirse con un threat model limitado a actores maliciosos. Debe separar:
- amenaza/fuente;
- evento;
- escenario;
- fallo;
- peligro;
- condición de exposición;
- efecto sobre misión;
- daño/impacto.

No asignar causa adversarial sin evidencia. Un mismo efecto de misión puede tener causas distintas y requerir mitigaciones diferentes.

**Requisito derivado:** R-16 — construir un contexto de amenazas que incluya escenarios adversariales y no adversariales, horizonte, duración, alcance y activos/funciones afectados.  
**Prueba propuesta:** T-16 — analizar una interrupción de servicio donde las hipótesis incluyen ataque, error de configuración, fallo de proveedor y pérdida de energía; separar hechos, inferencias e hipótesis.  
**Evidencia requerida:** E-16 — registro de escenarios, árbol causal, fuente de cada hipótesis, efectos de misión y datos faltantes.

### 2.5 Línea base de resiliencia — §3.2.2

**Localización:** capítulo 3, páginas impresas 38–39.

NIST establece que para decidir si hace falta mejorar resiliencia debe construirse una línea base del sistema en la etapa del ciclo de vida en que se realiza el análisis. La línea base incluye capacidades ya presentes derivadas de otras disciplinas, por ejemplo continuidad/contingencia, seguridad y ciberdefensa, gestión de rendimiento, reliability/maintainability/availability (RMA), safety y survivability.

La identificación de brechas considera reportes de ejercicios, pruebas de penetración, incidentes, evaluaciones y acciones de respuesta al riesgo. Los criterios de evaluación pueden considerar logro de objetivos, subobjetivos, cobertura de constructos y efectos sobre amenazas. Las valoraciones cualitativas iniciales pueden refinarse con análisis posterior. NIST advierte que las soluciones deben analizarse también por beneficios y efectos programáticos, como estabilidad, rendimiento, costo, cronograma y restricciones futuras.

**Implicación docente:** no recomendar una nueva técnica antes de entender qué existe y cómo funciona. La línea base no es un inventario de productos: requiere evidencia de capacidad y eficacia. Un control “presente” pero no configurado, no probado o no utilizable bajo estrés no debe contarse como capacidad efectiva.

**Requisito derivado:** R-17 — documentar línea base, capacidades existentes, fuente de evidencia, cobertura, brechas, problemas conocidos, criterios de evaluación y limitaciones.  
**Prueba propuesta:** T-17 — revisar una arquitectura con controles declarados y contrastarlos con evidencia de pruebas, incidentes y ejercicios; clasificar capacidad documentada frente a capacidad demostrada.  
**Evidencia requerida:** E-17 — matriz de línea base, referencias a pruebas/informes, resultados originales, brechas y criterios de evaluación.

### 2.6 Análisis del sistema: recursos críticos, fragilidad y superficie de ataque — §3.2.3

**Localización:** capítulo 3, páginas impresas 40–42.

NIST analiza el sistema desde la perspectiva de misión/función y desde la perspectiva adversaria. La identificación de recursos críticos considera el daño o pérdida de disponibilidad que puede afectar la misión. El análisis puede revelar puntos únicos de fallo, dependencias temporales, concentración, conexiones estrechas y fragilidad. El análisis de grafos/red puede ayudar a detectar centralidad y propagación de estrés o compromiso.

La superficie de ataque no se limita a interfaces técnicas visibles: depende del contexto programático, arquitectónico y operacional. Puede incluir sistemas de soporte, procesos de actualización, servicios dependientes, aplicaciones consumidoras y comunidades de usuarios.

**Implicación docente:** el análisis de superficie de ataque debe integrar administración, desarrollo, pruebas, mantenimiento, proveedores, identidades y dependencias. La fragilidad puede existir aun sin vulnerabilidad conocida, por ejemplo por alta centralidad, concentración o propagación rápida de fallos.

**Requisito derivado:** R-18 — identificar recursos críticos, dependencias temporales, puntos únicos, concentración, fragilidad y superficies de ataque ampliadas al contexto real.  
**Prueba propuesta:** T-18 — construir un grafo de dependencias e identificar nodos centrales, fallos comunes, propagación y efectos en misión.  
**Evidencia requerida:** E-18 — grafo, supuestos, análisis de centralidad/fragilidad, escenarios de estrés y resultados reproducibles.

### 2.7 Representar perspectiva adversaria y oportunidades de mejora — §§3.2.3.2–3.2.3.3

**Localización:** capítulo 3, páginas impresas 41–42.

La perspectiva adversaria parte de contextos arquitectónico, operacional y de amenazas ya establecidos. Los escenarios se analizan por sus efectos sobre misión, organización, personas cuyos datos maneja el sistema o cuya safety depende de él, y el entorno operacional. La identificación y priorización de oportunidades de mejora se apoya en los constructos seleccionados previamente; las técnicas y enfoques se expresan en términos específicos del sistema y se asignan a elementos o capas.

**Implicación docente:** una técnica solo tiene sentido si se relaciona con una oportunidad de mejora y con un efecto esperado en misión. No se debe elegir un control por popularidad o por cobertura de checklist.

**Requisito derivado:** R-19 — enlazar cada oportunidad de mejora con el escenario, recurso crítico, objetivo prioritario, elemento arquitectónico y efecto esperado.  
**Prueba propuesta:** T-19 — auditar una propuesta de mejora y comprobar si tiene trazabilidad desde escenario y recurso hasta criterio de eficacia.  
**Evidencia requerida:** E-19 — cadena escenario→recurso→objetivo→técnica/enfoque→componente→métrica→prueba.

### 2.8 Alternativas técnicas y procedimentales — §3.2.4

**Localización:** capítulo 3, páginas impresas 43–45.

NIST contempla soluciones puramente técnicas, puramente procedimentales o combinaciones. También incluye sistemas y procesos de apoyo, como contratación, gestión de cadena de suministro y entornos de desarrollo/prueba/mantenimiento. Las alternativas se evalúan con criterios cualitativos, semicuantitativos o cuantitativos. Las métricas cuantitativas pueden evaluarse en modelos, laboratorios, cyber ranges o entornos de prueba; NIST señala que esas métricas no suelen evaluarse en entorno operacional.

Los criterios pueden incluir mejora de objetivos de resiliencia, cobertura de escenarios adversarios, reducción de componentes de riesgo, cumplimiento de requisitos, efectos sobre misión y otros impactos. Las soluciones deben examinarse por su capacidad frente a amenazas adversariales y no adversariales.

**Implicación docente:** no presentar “más tecnología” como respuesta predeterminada. Los procedimientos, contratos, mantenimiento, formación y controles de soporte pueden ser parte de la solución. Las pruebas de laboratorio y modelos son evidencia de comportamiento bajo condiciones del modelo, no evidencia automática de operación real.

**Requisito derivado:** R-20 — comparar soluciones técnicas/procedimentales y combinadas con criterios explícitos, indicando ambiente de evaluación y límites de generalización.  
**Prueba propuesta:** T-20 — comparar tres alternativas para una dependencia crítica: cambio arquitectónico, procedimiento operacional y solución híbrida; evaluar eficacia, coste, efectos secundarios y cobertura no adversarial.  
**Evidencia requerida:** E-20 — análisis de alternativas, datos/modelos, criterios predefinidos, resultados, sensibilidad y limitaciones.

### 2.9 Recomendaciones y decisión — §3.2.5

**Localización:** capítulo 3, página impresa 46 y siguientes.

El proceso concluye con recomendaciones/cursos de acción basados en las alternativas analizadas, no con una lista de controles no comparados. La decisión debe reflejar la estrategia de riesgo y el contexto del sistema.

**Implicación docente:** una recomendación técnicamente plausible no es completa si no identifica responsable, prioridad, costo/impacto, dependencias, riesgo residual, condiciones de implementación y evidencia que confirmará su eficacia.

**Requisito derivado:** R-21 — formular recomendación trazable con alternativas descartadas, justificación, responsable, prioridad, riesgo residual, criterios de aceptación y plan de reevaluación.  
**Prueba propuesta:** T-21 — revisión adversarial de una recomendación para determinar qué nueva evidencia la invalidaría o cambiaría su prioridad.  
**Evidencia requerida:** E-21 — decision record, criterios, supuestos, desacuerdos, aceptación de riesgo y disparadores de revisión.

## 3. Reglas metodológicas reforzadas

1. No empezar por la tecnología: comenzar por misión, stakeholders, contexto y riesgos.
2. No confundir inventario de capacidades con capacidades demostradas.
3. No reducir la superficie de ataque a interfaces de red; incluir procesos y sistemas de soporte dentro del alcance.
4. No reducir resiliencia a continuidad/backup; analizar objetivos, recursos críticos, dependencias, fragilidad y recuperación.
5. No tratar un score como evidencia suficiente; declarar método, datos, criterio y limitaciones.
6. Separar pruebas de laboratorio/modelo de observaciones operacionales.
7. Comparar soluciones técnicas y procedimentales; examinar sus efectos sobre otras disciplinas.
8. Documentar qué evidencia podría refutar una recomendación.
9. Revisar el análisis cuando cambien arquitectura, operación, proveedores, misión o entorno de amenazas.

## 4. Actualización de matriz C/R/T/E

Añadir filas C-13 a C-21 a la matriz maestra:

| ID | Afirmación | Requisito | Prueba | Evidencia |
|---|---|---|---|---|
| C-13 | Los objetivos de resiliencia pueden entrar en conflicto y requieren trade-offs explícitos. | R-13 | T-13 | E-13 |
| C-14 | La selección de constructos debe considerar disciplinas, inversiones y ubicación arquitectónica existentes. | R-14 | T-14 | E-14 |
| C-15 | El análisis exige contexto programático, arquitectónico, operacional, de soporte, dependencia y temporal. | R-15 | T-15 | E-15 |
| C-16 | El contexto de amenazas debe considerar fuentes adversariales y no adversariales. | R-16 | T-16 | E-16 |
| C-17 | La mejora requiere línea base de capacidades y brechas con evidencia. | R-17 | T-17 | E-17 |
| C-18 | La fragilidad y superficie de ataque dependen de dependencias, centralidad y contexto ampliado. | R-18 | T-18 | E-18 |
| C-19 | Las oportunidades de mejora deben trazarse desde escenario hasta elemento y efecto esperado. | R-19 | T-19 | E-19 |
| C-20 | Las soluciones pueden ser técnicas, procedimentales o combinadas y deben evaluarse con criterios explícitos. | R-20 | T-20 | E-20 |
| C-21 | Las recomendaciones deben derivarse de alternativas analizadas y mantener decisión/riesgo residual trazables. | R-21 | T-21 | E-21 |

Las pruebas T-13 a T-21 están diseñadas, no ejecutadas. Las filas no se consideran aprobadas.

## 5. Límites de esta iteración

- La inspección cubrió secciones seleccionadas del capítulo 3, no lectura lineal integral de Vol. 2 Rev. 1.
- No se revisaron en detalle todas las técnicas del Appendix D ni el mapeo completo de Appendix E.
- No se realizó análisis de un sistema real de CYBER_AI ni de un sistema industrial concreto.
- No se ejecutaron T-13 a T-21.
- No se ha obtenido revisión por especialista externo.
- Las métricas de laboratorio/modelo no se extrapolan a operación real sin validación.
- El estado del registro de fuente permanece en revisión selectiva/dirigida.

## 6. Dictamen

El ciclo 3 aporta evidencia primaria más profunda sobre el proceso analítico de resiliencia: selección con trade-offs, contexto, línea base, análisis de fragilidad/superficie, oportunidades, alternativas y recomendaciones. Es una ampliación sustantiva del soporte conceptual y de la trazabilidad, pero no acredita lectura integral ni competencia demostrada.

**FND-01.01 permanece T0/O0.** No se autoriza declarar madurez, cerrar las no conformidades de revisión experta ni iniciar prueba caliente.
