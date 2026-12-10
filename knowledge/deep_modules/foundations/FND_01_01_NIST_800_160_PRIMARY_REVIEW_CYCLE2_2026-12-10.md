# FND-01.01 — Revisión primaria NIST SP 800-160, ciclo 2
**Fecha de inspección:** 2026-12-10  
**Fuentes:** PDF oficiales NIST, Vol. 1 Rev. 1 y Vol. 2 Rev. 1  
**Método:** lectura dirigida de texto primario, con localización por líneas del PDF oficial y páginas impresas.  
**Estado:** revisión ampliada por secciones; NO lectura lineal integral. El registro de fuentes no debe cambiar a `full_text_reviewed`.  
**Madurez:** T0/O0.

## 1. Artefactos oficiales y control de versión

- Vol. 1 Rev. 1: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf
- Vol. 2 Rev. 1: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf
- Fichas oficiales: https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final y https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final

Ambos documentos consultados corresponden a las revisiones finales oficiales: Vol. 1 Rev. 1 (noviembre de 2022) y Vol. 2 Rev. 1 (diciembre de 2021). La inspección de 2026-12-10 se realizó sobre los PDF publicados por NIST. No se afirma que se hayan leído todas las páginas ni toda la bibliografía.

## 2. Vol. 1 Rev. 1 — extracción primaria ampliada

### 2.1 Propiedades emergentes y sistema completo

- **Ubicación:** capítulo 3, sección “Demonstrating System Security”, página impresa 28, PDF p. 43.
- **Texto primario:** NIST define una propiedad emergente como una propiedad cuyo significado se atribuye al todo y no a un elemento constituyente aislado. Enumera capability, safety, security, reliability, resilience, survivability, agility, maintainability y availability como propiedades emergentes.
- **Consecuencia:** no basta con demostrar que cada componente cumple su especificación; las propiedades se deben evaluar en la composición que entrega la función.
- **Corrección curricular:** reforzar que safety, security, reliability, resilience y availability no se deducen de los atributos de los componentes por separado. Debe identificarse el sistema de interés y la función emergente.

### 2.2 Requisitos, política, mecanismo y evidencia

- **Ubicación:** Appendix C, §C.3, páginas impresas 68–69, PDF pp. 83–84.
- **Texto primario:** los requisitos, la política y los mecanismos son conceptos distintos. La política expresa el comportamiento necesario en contexto operacional; el mecanismo es el medio para realizarlo; los requisitos describen capacidades, comportamientos, atributos de calidad y restricciones de los mecanismos.
- **Texto primario adicional:** los requisitos incluyen procesos/medios de assurance y evidencia necesaria para determinar su satisfacción. Cada requisito debe formularse de forma verificable mediante inspección, análisis, demostración, prueba u otro medio definido y alcanzable.
- **Consecuencia:** un control configurado no demuestra por sí solo que el requisito se satisface. La prueba debe cubrir estados seguros, inseguros e indeterminados, así como transiciones y recuperación.
- **Corrección curricular:** vincular cada requisito a método de verificación, evidencia, estado de operación, transición y criterio de aceptación.

### 2.3 Confianza composicional

- **Ubicación:** Appendix E, §E.7, página impresa 87, PDF p. 102.
- **Texto primario:** la confianza del agregado no puede asumirse a partir de las declaraciones de confianza de cada elemento ni igualarse automáticamente a la del elemento menos confiable. La composición debe tratarse como una unidad para la función específica.
- **Consecuencia:** redundancia, segmentación o proveedores alternos no prueban independencia ni confianza del sistema. Deben analizarse las interacciones, dependencias y comportamiento agregado.
- **Corrección curricular:** exigir grafo de dependencias y evidencia de pruebas de fallo/correlación antes de aceptar afirmaciones de independencia.

### 2.4 Protección continua y estados

- **Ubicación:** Appendix E, §E.8, páginas impresas 87–88, PDF pp. 102–103.
- **Texto primario:** la protección debe ser efectiva e ininterrumpida durante el período requerido, incluidos estados, modos y transiciones. El documento relaciona protección continua con control confiable, fallo protector y recuperación protectora.
- **Consecuencia:** el análisis no puede limitarse al modo nominal. Debe cubrir fallo, ataque, recuperación, modo degradado y vuelta a operación normal.
- **Corrección curricular:** toda prueba de seguridad debe declarar estados/transiciones cubiertos y los no cubiertos.

### 2.5 Assurance y calidad de la evidencia

- **Ubicación:** Appendix F, §F.2, páginas impresas 107–108, PDF pp. 122–123.
- **Texto primario:** evidencia puede obtenerse por medición, prueba, observación, inspección o análisis de esas actividades. Debe tener calidad suficiente en exactitud, credibilidad, relevancia, rigor y cantidad. El assurance case es un artefacto razonado y auditable con claims, argumentos, evidencia y supuestos explícitos.
- **Consecuencia:** contar pruebas o acumular documentos no acredita la afirmación. Se necesita evaluar pertinencia, calidad y relación lógica entre evidencia y claim.
- **Corrección curricular:** la matriz debe conservar evidencia original, supuestos, derrotadores y argumento; no aceptar resúmenes o resultados no reproducibles como prueba suficiente.

### 2.6 Intensidad de rigor

- **Ubicación:** Appendix E, §E.5, páginas impresas 86–87, PDF p. 102.
- **Texto primario:** el rigor de una actividad de ingeniería debe ser proporcional al efecto adverso más significativo asociado a esa actividad.
- **Consecuencia:** la profundidad de prueba y assurance debe depender de la consecuencia, complejidad e incertidumbre; una plantilla uniforme no sustituye el análisis de criticidad.
- **Corrección curricular:** documentar por qué el rigor seleccionado es suficiente para el riesgo y la decisión.

## 3. Vol. 2 Rev. 1 — extracción primaria ampliada

### 3.1 Relación explícita entre safety, security y trustworthiness

- **Ubicación:** Executive Summary, página impresa v, PDF p. 6.
- **Texto primario:** NIST presenta la ingeniería de sistemas seguros desde requisitos y necesidades de stakeholders a través del ciclo de vida para tratar seguridad, safety y resiliencia. Define trustworthiness en términos de requisitos críticos que pueden incluir safety, security, reliability, dependability, performance, resilience y survivability frente a disrupciones, hazards y threats.
- **Consecuencia:** la unidad debe enseñar las propiedades como dimensiones relacionadas pero distintas, sin colapsarlas en un solo indicador de “seguridad”.
- **Corrección curricular:** ampliar los ejemplos de conflicto y trazabilidad entre disciplinas.

### 3.2 Análisis de resiliencia y tailoring

- **Ubicación:** capítulo 2, §§2.1–2.1.1, páginas impresas 7–10, PDF pp. 22–25; capítulo 3, §3.2, páginas impresas 31–34, PDF pp. 46–49.
- **Texto primario:** el marco contiene goals, objectives, techniques, implementation approaches y design principles. El análisis debe apoyar decisiones de ingeniería y gestión de riesgos; puede ajustarse al contexto, alcance y escenario concreto.
- **Consecuencia:** los cuatro objetivos de resiliencia no son controles que se instalan literalmente. Deben derivarse a objetivos y medidas específicas de misión, sistema y entorno.
- **Corrección curricular:** separar “qué propiedad/resultado se busca” de “qué técnica o tecnología se utiliza”.

### 3.3 Integración con disciplinas de ingeniería

- **Ubicación:** capítulo 3, §3.2, página impresa 32, PDF p. 47.
- **Texto primario:** NIST indica que el análisis de resiliencia cibernética debe integrarse con otras disciplinas especializadas, incluyendo security, systems engineering, resilience engineering, safety, cybersecurity y mission assurance. También debe repetirse a lo largo del ciclo de vida cuando cambian los entornos operacional, técnico o de amenazas.
- **Consecuencia:** safety no es un apéndice posterior ni una traducción de controles de ciberseguridad. Las disciplinas deben coordinarse desde el análisis del contexto y revisarse ante cambios.
- **Corrección curricular:** añadir responsables, entradas y salidas de la coordinación interdisciplinar y criterios de reanálisis por cambio.

### 3.4 Amenazas adversariales y no adversariales

- **Ubicación:** capítulo 3, §3.2.1.4, página impresa 37, PDF p. 52.
- **Texto primario:** el modelo de amenazas puede incluir escenarios de fuentes no adversariales; se deben describir alcance/escala de efectos, duración y activos afectados.
- **Consecuencia:** un modelo que solo enumera atacantes y TTPs es incompleto para el razonamiento de resiliencia y sistemas ciberfísicos.
- **Corrección curricular:** separar amenaza adversarial, evento no adversarial, fallo, peligro y daño; no asignar causa sin evidencia.

### 3.5 Contexto operacional, misión y dependencias

- **Ubicación:** capítulo 3, §3.2.1.3, páginas impresas 35–37, PDF pp. 50–52.
- **Texto primario:** el contexto operacional identifica uso, administración, mantenimiento, dependencias y cambios temporales. La criticidad y reliability con que se cumplen misiones/funciones deben formar parte del contexto. Se identifican sistemas adyacentes, información intercambiada e infraestructuras de las que depende el sistema.
- **Consecuencia:** reliability no se puede definir sin misión/función, uso, condiciones y criticidad; las dependencias externas forman parte del alcance de análisis o deben declararse como supuestos.
- **Corrección curricular:** exigir contexto programático, arquitectónico, operacional, de dependencias y temporal antes de seleccionar técnicas.

### 3.6 Cambios, fallos comunes y riesgos de integración

- **Ubicación:** capítulo 3, §§3.1.7–3.2, páginas impresas 31–32, PDF pp. 46–47.
- **Texto primario:** NIST identifica vulnerabilidades de diseño comunes y dependencias problemáticas (p. ej., supply chain) como motivos para revisar el análisis. También advierte que integrar tecnologías nuevas para reducir riesgo puede introducir riesgos al perturbar sistemas.
- **Consecuencia:** un cambio de seguridad o resiliencia puede afectar safety, performance, dependability o continuidad; no debe desplegarse sin analizar efectos colaterales.
- **Corrección curricular:** incluir evaluación de cambios, regresión, interacción y rollback dentro del assurance.

## 4. Ajustes que se derivan de esta lectura

1. La propiedad emergente se debe probar en el agregado y en la función real; no basta la evidencia de los componentes.
2. Las afirmaciones deben vincularse a requisitos verificables, y estos a métodos y evidencias identificables.
3. Los ensayos deben cubrir estados y transiciones, incluidos modos degradados y recuperación.
4. El modelo de eventos debe incluir fuentes adversariales y no adversariales.
5. El análisis debe incorporar contexto programático, arquitectónico, operacional, dependencias y temporal.
6. Safety, security, reliability, dependability, performance y resilience deben coordinarse, sin confundirse.
7. La selección de rigor y profundidad de pruebas debe justificarse por consecuencias y complejidad.
8. Las soluciones nuevas pueden introducir perturbaciones; se exige análisis de regresión y efectos colaterales.

## 5. Relación con la matriz de trazabilidad

| Afirmación / requisito | Fuente y ubicación | Matriz relacionada |
|---|---|---|
| Propiedades emergentes del sistema | Vol. 1, cap. 3, p. impresa 28 | C-01 / R-01 |
| Requisito, política, mecanismo y evidencia verificable | Vol. 1, App. C §C.3, pp. 68–69 | C-08 / R-08 y C-10 / R-10 |
| Confianza composicional y agregados | Vol. 1, App. E §E.7, p. 87 | C-05 / R-05 |
| Protección en estados y transiciones | Vol. 1, App. E §E.8, pp. 87–88 | C-11 / R-11 |
| Calidad y estructura del assurance case | Vol. 1, App. F §F.2, pp. 107–108 | C-08 / R-08 |
| Rigor proporcional a consecuencia | Vol. 1, App. E §E.5, pp. 86–87 | C-02 / R-02 y C-11 / R-11 |
| Atributos de trustworthiness y hazards/threats | Vol. 2, Executive Summary, p. impresa v | C-01 / R-01 y C-02 / R-02 |
| Tailoring del análisis de resiliencia | Vol. 2, cap. 3 §3.2, pp. 31–34 | C-06 / R-06 |
| Integración de safety/security/resilience | Vol. 2, cap. 3 §3.2, p. 32 | C-11 / R-11 |
| Fuentes no adversariales | Vol. 2, cap. 3 §3.2.1.4, p. 37 | C-02 / R-02 |
| Contexto operacional y dependencias | Vol. 2, cap. 3 §3.2.1.3, pp. 35–37 | C-03 / R-03 y C-05 / R-05 |

## 6. Límites y tareas pendientes

- Este ciclo añade una inspección primaria dirigida y trazable; no es lectura integral de 195 y 310 páginas.
- No se revisaron todas las referencias bibliográficas citadas por NIST.
- No se realizó validación externa ni revisión por especialista safety/reliability.
- No se ha ejecutado ninguna prueba T-01 a T-12 de la matriz asociada.
- No se ha administrado la evaluación fría V2.
- No se eleva el estado del registro a `full_text_reviewed`.
- Los documentos sectoriales siguen requiriendo lectura autorizada completa y selección por aplicabilidad.

**Dictamen:** la revisión primaria del 2026-12-10 confirma y amplía el sustento de propiedades emergentes, confianza composicional, protección continua, assurance, tailoring, integración interdisciplinar y análisis de fuentes no adversariales. No cierra las no conformidades de lectura integral ni de revisión experta. **FND-01.01 permanece T0/O0.**
