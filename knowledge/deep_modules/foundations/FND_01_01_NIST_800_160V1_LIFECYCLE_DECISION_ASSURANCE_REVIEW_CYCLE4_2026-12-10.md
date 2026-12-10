# FND-01.01 — NIST SP 800-160 Vol. 1 Rev. 1: procesos de ciclo de vida, decisión y assurance
**Fecha:** 2026-12-10  
**Fuente primaria:** NIST SP 800-160 Vol. 1 Rev. 1, PDF oficial, noviembre de 2022, 195 páginas.  
**URL:** https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf  
**Método:** lectura dirigida de secciones primarias de procesos técnicos y de gestión; no lectura lineal integral.  
**Madurez:** FND-01.01 permanece T0/O0.

## 1. Alcance y control de fuente

El PDF oficial identifica SP 800-160 Vol. 1 Rev. 1, noviembre de 2022. NIST lo presenta como una base de principios, conceptos, actividades y tareas para ingeniería de sistemas confiables y seguros; sirve también como base para programas de educación, formación y criterios de evaluación. El documento recomienda utilizar ISO/IEC/IEEE 15288 y otros estándares de apoyo para entender el contexto completo de procesos de ciclo de vida; por tanto, el texto NIST no sustituye la norma referenciada ni autoriza afirmar conformidad con ella.

Se inspeccionaron partes de Appendix H (procesos técnicos) e Appendix I (procesos de gestión), con las páginas impresas indicadas.

## 2. Hallazgos primarios

### 2.1 Business or Mission Analysis — Appendix H.1, pp. 115–116

El proceso define el problema u oportunidad estratégica, caracteriza el espacio de solución y determina clases de solución potenciales. Las actividades de seguridad incluyen identificar objetivos, preocupaciones y restricciones; considerar factores de trade-off y tolerancias de pérdida; analizar clases alternativas; y mantener trazabilidad entre el problema estratégico y la clase de solución preferida.

**Consecuencia curricular:** FND-01.01 debe enseñar a comenzar por el problema, misión y stakeholders, no por una tecnología o control. La selección de solución requiere explicar qué necesidad de protección resuelve y qué trade-offs impone.

### 2.2 Stakeholder Needs and Requirements — Appendix H.2, pp. 117–119

El proceso debe obtener necesidades de protección y convertirlas en requisitos de stakeholders con acuerdo explícito. NIST pide registrar datos de protección de activos y mantener trazabilidad entre necesidades y requisitos. Una modificación en requisitos de stakeholders puede exigir reevaluar necesidades de protección y cambios posteriores.

**Consecuencia curricular:** los requisitos no se deben presentar como frases técnicas aisladas. Deben preservar la necesidad que los justifica, el stakeholder que la acepta, los activos/impactos relacionados y la trazabilidad bidireccional.

### 2.3 System Requirements Definition — Appendix H.3, pp. 120–122

El proceso transforma la vista de capacidades deseadas de stakeholders/usuarios en una vista técnica de solución. Los resultados de seguridad incluyen interfaces, funciones y límites del sistema; requisitos de seguridad y restricciones de diseño; medidas de rendimiento de seguridad; análisis de requisitos; y trazabilidad hacia los requisitos de stakeholders.

Las tareas SR-2 requieren definir funciones de seguridad para todos los estados, modos, condiciones y transiciones del sistema, considerar interferencia entre funciones, restricciones de implementación, rationale y metadatos que permitan análisis de impacto ante cambios.

**Consecuencia curricular:** un requisito no está completo si solo describe el modo nominal. Debe declarar estado, condición, transición, interfaz, criterio, rationale, restricción y método de verificación. El conjunto de requisitos también debe analizarse por consistencia e interferencia.

### 2.4 System Analysis — Appendix H.6, pp. 127–129

El propósito del análisis de sistemas es producir una base rigurosa de datos e información para comprensión técnica, decisiones y evaluaciones a lo largo del ciclo de vida. NIST incluye definir alcance, objetivos, fidelidad, rigor y assurance; seleccionar métodos; identificar y validar supuestos; reunir datos; revisar calidad y validez de resultados; consultar expertos de materia; y mantener trazabilidad bidireccional entre resultados, métodos, datos, supuestos y contexto.

**Consecuencia curricular:** el estudiante debe explicar por qué el método es adecuado para la pregunta, qué fidelidad/rigor utiliza y qué incertidumbres permanecen. Una conclusión sin datos, método, supuestos y revisión no es una base rigurosa de decisión.

### 2.5 Verification — Appendix H.9, pp. 133–134

Verificación proporciona evidencia objetiva de que un sistema, elemento o artefacto cumple requisitos y características especificados. También identifica anomalías en artefactos, elementos implementados o procesos de ciclo de vida, y produce información para resolverlas. La evidencia debe quedar vinculada al alcance, requisitos y resultados.

**Consecuencia curricular:** verificación responde si el artefacto cumple lo especificado. El resultado debe registrar qué se verificó, contra qué requisito, bajo qué condición y con qué anomalías. Un test aprobado no prueba requisitos que no cubrió.

### 2.6 Validation — Appendix H.11, pp. 137–139

Validación proporciona evidencia objetiva de que el sistema, en uso, satisface objetivos de misión/negocio y requisitos de stakeholders en el entorno operacional previsto. Los criterios deben enfocarse en necesidades de protección y confianza de stakeholders, no solo en conformidad de componentes. NIST requiere registrar incidentes operacionales y correlacionarlos con actividades/resultados de validación, manteniendo trazabilidad bidireccional.

**Consecuencia curricular:** validación responde si se construyó el sistema correcto para el uso previsto. Verificación de requisitos técnicos no sustituye validación en el contexto de uso. Los incidentes reales son retroalimentación para revisar la validez de los supuestos y del diseño.

### 2.7 Operation — Appendix H.12, pp. 140–142

La operación incluye personal entrenado y cualificado, monitorización del rendimiento y anomalías, capacidad de servicios habilitadores, y modos normales, de contingencia, degradados y alternativos. NIST contempla transiciones entre modos, procedimientos predefinidos, rollback/restore, parada y reinicio seguros, así como situaciones donde ciertas funciones de seguridad se reducen para mantener funciones más críticas, siempre bajo procedimientos establecidos.

**Consecuencia curricular:** los modos degradados y de contingencia deben diseñarse y verificarse antes de la crisis. No improvisar excepciones de seguridad en operación. Deben existir condiciones de entrada/salida, autoridad, límites, monitorización, entrenamiento y evidencia de recuperación.

### 2.8 Maintenance — Appendix H.13, pp. 143–145

Mantenimiento preserva la capacidad del sistema para prestar un producto o servicio. NIST incluye transiciones seguras hacia y desde mantenimiento, materiales y elementos de reemplazo confiables, personal competente, logística, medición de eficacia y fallos relevantes del ciclo de vida.

**Consecuencia curricular:** mantenimiento, logística, actualización y reemplazo forman parte de la superficie de riesgo y del ciclo de vida. No tratar una actualización como un evento fuera del análisis de seguridad; evaluar origen, integridad, competencia, estado de mantenimiento y retorno a operación.

### 2.9 Decision Management — Appendix I.3, pp. 153–154

La gestión de decisiones establece un marco analítico para identificar, caracterizar y evaluar alternativas durante cualquier etapa del ciclo de vida y seleccionar el curso de acción más beneficioso. Los resultados incluyen identificar aspectos de seguridad de las alternativas, evaluar cursos de acción, seleccionar la alternativa preferida y registrar resolución, rationale y supuestos. Las tareas también consideran roles, responsabilidades, autoridad, nivel de rigor, resultados deseados, criterios medibles y umbrales de insatisfacción.

**Consecuencia curricular:** una decisión de ingeniería debe tener autoridad, criterios predefinidos, alternativas, umbrales y rationale. Una preferencia del equipo no equivale a una decisión informada por evidencia.

### 2.10 Risk Management — Appendix I.4, pp. 154–156

La gestión de riesgo identifica, analiza, trata y monitoriza continuamente riesgos. NIST incluye eventos intencionales y no intencionales, funciones del sistema, efectos de realización de riesgo y cadena de suministro. Se definen contexto, categorías, criterios, medidas, parámetros, escalas, umbrales y tratamientos. El perfil de riesgo conserva descripción, parámetros, prioridad, estado, tratamiento y contingencia. La monitorización continua detecta cambios de contexto, eficacia de tratamiento y nuevas fuentes de riesgo.

**Consecuencia curricular:** el riesgo no es una puntuación estática que se calcula una vez. El perfil necesita dueño, parámetros, estado, umbrales, tratamiento, contingencia y frecuencia de revisión. Las medidas de eficacia deben probar que el tratamiento produce el efecto esperado.

## 3. Diferencias que el temario debe enseñar explícitamente

| Concepto | Pregunta de ingeniería | Evidencia típica |
|---|---|---|
| Verificación | ¿El sistema/artefacto cumple los requisitos especificados? | Resultados de inspección, análisis, demostración o prueba vinculados a requisitos. |
| Validación | ¿El sistema satisface necesidades y objetivos en el uso/entorno previsto? | Evidencia en contexto de uso, criterios de stakeholders, resultados de validación e incidentes correlacionados. |
| Análisis | ¿Qué datos/métodos permiten comprender el problema y sustentar decisiones? | Datos, métodos, supuestos validados, revisión de calidad y trazabilidad. |
| Decisión | ¿Qué alternativa se elige y por qué, con qué autoridad y umbrales? | Alternativas, criterios, umbrales, rationale, supuestos y autoridad. |
| Gestión de riesgo | ¿Cómo se identifican, tratan y monitorizan incertidumbres a lo largo del ciclo de vida? | Perfil vivo de riesgos, medidas, tratamientos, estado, contingencias y revisiones. |
| Operación | ¿Cómo se presta y monitoriza el servicio en modos normales y excepcionales? | Procedimientos, personal cualificado, métricas, anomalías y transiciones. |
| Mantenimiento | ¿Cómo se preserva la capacidad de servicio al modificar/reparar/reemplazar? | Evidencia de origen, integridad, cualificación, logística, pruebas y reaceptación. |

## 4. Nuevos requisitos para la matriz C/R/T/E

| ID | Afirmación | Requisito | Prueba | Evidencia |
|---|---|---|---|---|
| C-22 | La ingeniería de seguridad parte del problema de misión, stakeholders, protección y trade-offs, no de seleccionar controles primero. | R-22: derivar objetivos y restricciones desde misión y pérdidas/impactos. | T-22: comparar solución tecnológica propuesta prematuramente con dos alternativas derivadas del problema. | E-22: contexto, necesidades, trade-offs, decisión y trazabilidad. |
| C-23 | Requisitos de seguridad deben cubrir funciones, estados, modos, condiciones, transiciones, restricciones y rationale. | R-23: construir requisitos verificables y consistentes para todos los modos relevantes. | T-23: revisar especificación que cubre solo el modo nominal y encontrar omisiones. | E-23: requisitos versionados, metadatos, matriz de cobertura y análisis de interferencia. |
| C-24 | Análisis técnico requiere método adecuado, datos, supuestos validados, rigor y revisión experta. | R-24: justificar método, fidelidad, rigor, datos, incertidumbre y revisión. | T-24: auditar una conclusión sin datos y reconstruir la base analítica. | E-24: método, entradas, supuestos, revisión, resultados y trazabilidad bidireccional. |
| C-25 | Verificación y validación responden preguntas distintas y necesitan evidencia propia. | R-25: separar requisitos verificados de necesidades/uso validados. | T-25: analizar un sistema que pasa pruebas de requisitos pero falla en contexto de misión. | E-25: plan y resultados V&V, anomalías, criterios, entorno y correlación de incidentes. |
| C-26 | Operación y mantenimiento requieren modos, procedimientos, personal, transición y evidencia durante todo el ciclo de vida. | R-26: definir controles y criterios para modo normal, degradado, contingencia, mantenimiento y reaceptación. | T-26: revisar cambio de software bajo condición operacional y evaluar mantenimiento/rollback/retorno. | E-26: procedimientos, roles, formación, logs, pruebas, autorización y reaceptación. |
| C-27 | Decisiones y riesgo son procesos continuos con autoridad, criterios, umbrales, rationale y monitorización. | R-27: conservar decisión y perfil de riesgo actualizable, con responsables y disparadores. | T-27: evaluar cambio de contexto que invalida el tratamiento anterior y requiere nueva decisión. | E-27: decision record, perfil de riesgo, medidas de eficacia, revisión y contingencia. |

## 5. Límites de esta iteración

- Lectura dirigida de secciones seleccionadas del PDF oficial; no lectura lineal integral de las 195 páginas.
- No se revisaron en profundidad todos los procesos de Appendix H e I.
- El texto remite a ISO/IEC/IEEE 15288; no se declara que la norma haya sido leída integralmente.
- C-22 a C-27 son afirmaciones propuestas; T-22 a T-27 no se han ejecutado.
- No se ha realizado revisión externa ni evaluación de candidatos.
- No se cierra ninguna no conformidad de lectura integral o validación experta.

**Dictamen:** el ciclo 4 profundiza la conexión entre misión, requisitos, análisis, decisión, gestión de riesgo, verificación, validación, operación y mantenimiento. Fortalece el fundamento de ingeniería de FND-01.01, pero no acredita lectura integral ni competencia demostrada. **FND-01.01 permanece T0/O0.**
