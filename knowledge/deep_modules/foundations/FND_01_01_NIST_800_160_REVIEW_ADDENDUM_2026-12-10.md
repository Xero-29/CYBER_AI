# FND-01.01 — addendum de revisión dirigida de NIST SP 800-160 Vol. 1 Rev. 1 y Vol. 2 Rev. 1

**Fecha:** 2026-12-10  
**Estado:** ampliación de revisión dirigida; no lectura lineal integral ni revisión independiente.  
**Propósito:** ampliar el contraste de ingeniería de sistemas, assurance, resiliencia y trade-offs que sustenta FND-01.01. Mantener abiertas las no conformidades que exigen lectura completa, evaluación administrada y revisión externa.

## 1. Fuentes y alcance

### NIST SP 800-160 Vol. 1 Rev. 1 — *Engineering Trustworthy Secure Systems*

- Publicación final: noviembre de 2022; sustituye la versión anterior de Vol. 1.
- Secciones revisadas en esta iteración: §§2.1–2.3; §§3.2, 3.5–3.10; §4.3; Appendices C, D.2–D.4, E, F; estructura y procesos de Appendices G–K.
- El documento declara que complementa ISO/IEC/IEEE 15288 y que partes reproducidas de esa norma tienen derechos de terceros. Esta revisión no reproduce ese material.

### NIST SP 800-160 Vol. 2 Rev. 1 — *Developing Cyber-Resilient Systems*

- Publicación final: diciembre de 2021; sustituye la versión anterior de Vol. 2.
- Secciones revisadas en esta iteración: §§1.1–1.3; §§2.1–2.3; §§3.1.1–3.1.8; §§3.2.1–3.2.5; Appendices C, D y G; estructura de Appendices E y F.
- El documento recomienda utilizar ISO/IEC/IEEE 15288 para comprender el contexto de procesos de ciclo de vida; esta revisión no reproduce el contenido protegido de dicha norma.

**Límite de cobertura:** no se declara lectura lineal de las 195 páginas de Vol. 1 ni de las 310 páginas de Vol. 2, ni revisión exhaustiva de todas las referencias, tablas de mitigación de Appendix F o normas incorporadas por referencia. El estado de ambas fuentes permanece `selected_sections_reviewed`.

## 2. Hallazgos técnicos relevantes para FND-01.01

### 2.1 Propiedades emergentes y evaluación de sistema

Vol. 1 define una propiedad emergente como una propiedad cuyo significado corresponde al conjunto y no a un elemento aislado. Incluye capability, safety, security, reliability, resilience, survivability, agility, maintainability y availability. Por tanto:

- La evidencia de un componente no demuestra automáticamente la propiedad del sistema compuesto.
- La evaluación debe considerar composición, interfaces, estados, transiciones, dependencias y comportamiento de elementos habilitadores.
- La redundancia nominal no demuestra independencia: deben analizarse causas comunes, dependencias compartidas y efectos de la composición.

### 2.2 Adecuación de seguridad y límites de certeza

La seguridad adecuada es contextual: depende de objetivos, consecuencias de pérdida, tolerabilidad, factibilidad y trade-offs de coste, calendario y rendimiento. Los umbrales pueden cambiar durante el ciclo de vida cuando se obtiene nueva información.

La demostración de seguridad debe considerar la capacidad requerida, la capacidad de protección y los límites de certeza. Requisitos, verificación y validación son necesarios, pero no bastan por sí solos para concluir que el sistema es adecuadamente seguro. El nivel de confianza debe ser proporcional a las consecuencias de pérdida y apoyarse en evidencia registrada, trazable, mantenida y actualizada.

### 2.3 Pérdida, activos y necesidades de protección

Vol. 1 distingue activos de stakeholders y activos propios del sistema. Los segundos pueden ser poco visibles para los stakeholders y aun así ser necesarios para el funcionamiento del sistema. La interpretación de pérdida depende del contexto, del activo, de quién lo valora, del estado y del ciclo de vida.

Los objetivos de control de pérdida abarcan seguridad, survivability, safety y resiliencia; pueden existir trade-offs entre proteger un activo y otro. Las necesidades de protección deben revisarse cuando cambian el diseño, el entorno, las adversidades o las consecuencias.

### 2.4 Función del sistema, función de seguridad y activos del ciclo de vida

Vol. 1 separa tres perspectivas: función del sistema, función de seguridad y activos del ciclo de vida. Estos últimos incluyen sistemas que interactúan con el sistema de interés, datos, propiedad intelectual, herramientas de desarrollo, fabricación, operación y mantenimiento. Por ello, la frontera de análisis no debe limitarse al producto desplegado ni a su red.

Los requisitos de seguridad deben identificar capacidades de protección, comportamiento, procesos de assurance, restricciones y evidencia requerida. Cada requisito debe admitir un método de verificación viable; aun así, el cumplimiento de requisitos no elimina los límites de certeza.

### 2.5 Assurance case y ciclo de vida

Un assurance case es un conjunto estructurado de claims, argumentos, evidencia y supuestos explícitos que permite justificar una afirmación delimitada sobre el sistema. Debe mantenerse ante variaciones del diseño y del contexto. La evidencia puede proceder de análisis, demostración, inspección, prueba y evaluación, con rigor proporcional a las consecuencias y al nivel de assurance pretendido.

El ciclo de vida cubre análisis de misión y stakeholders, requisitos, arquitectura, diseño, análisis, implementación, integración, verificación, transición, validación, operación, mantenimiento, disposición, gestión de riesgos, configuración, información, medición, calidad, adquisición y suministro. La seguridad no se limita a la fase de despliegue.

### 2.6 Resiliencia cibernética: qué, cómo y para qué

Vol. 2 distingue:

- **Goals y objectives:** qué propiedades y comportamientos se buscan.
- **Techniques, implementation approaches y design principles:** cómo se pretende lograrlos.
- **Solution:** combinación de tecnologías, decisiones arquitectónicas, procesos de ingeniería y prácticas operacionales.

Los cuatro goals son anticipate, withstand, recover y adapt. Para el análisis de ingeniería, los objectives son el punto de partida; los goals no sustituyen requisitos ni criterios de aceptación.

`Recover` exige restaurar funciones durante y después de la adversidad. El propio texto identifica como reto determinar cuánta confianza puede depositarse en funciones y datos restaurados a medida que progresa la recuperación. Por tanto, recuperar disponibilidad no equivale a recuperar un estado confiable.

### 2.7 Riesgo, conflictos y sinergias

Vol. 2 conecta decisiones de resiliencia en niveles organizacional, misión/proceso y sistema. La selección depende del contexto programático, arquitectónico, operacional y de amenazas, así como de las prioridades de stakeholders.

Las técnicas pueden depender unas de otras, reforzarse o entrar en conflicto. Ejemplos del documento:

- Diversidad y redundancia pueden reforzarse para resistir ataques, pero aumentar superficie de ataque.
- Segmentación puede reducir visibilidad y complicar monitorización contextual.
- Posicionamiento dinámico y no persistencia pueden aumentar el esfuerzo adversario, pero dificultar el conocimiento de la postura de seguridad.

La recomendación es analizar alternativas y efectos secundarios; no acumular controles ni tratar redundancia como sinónimo de resiliencia.

### 2.8 Tecnología operacional y especialización

Appendix G analiza posibles efectos de enfoques de resiliencia sobre TTP en OT/ICS. No convierte la guía en una norma de safety funcional ni reemplaza análisis de peligros, normas sectoriales, ingeniería de control o autoridad operacional. La aplicación debe adaptarse al tipo de sistema y a sus restricciones.

## 3. Matriz de aplicación a FND-01.01

| Afirmación de la unidad | Base revisada | Consecuencia curricular |
|---|---|---|
| Seguridad, safety, reliability, availability y resilience no son intercambiables | Vol. 1 §§2.1, 3.3; Vol. 2 §§2.1, 3.1.4; Appendix C | Definir objeto, función, contexto, horizonte y criterio por propiedad |
| Una propiedad del sistema no se prueba por atributos aislados de componentes | Vol. 1 §3.3, §3.9, Appendix D.2 | Exigir análisis de composición, interfaces y dependencias |
| La protección incluye activos del ciclo de vida y sistemas habilitadores | Vol. 1 §§3.4–3.7, 3.8; Appendices G–K | Incluir proveedores, desarrollo, operación, mantenimiento y disposición |
| Adecuación de seguridad depende de contexto y trade-offs | Vol. 1 §3.2, §§3.5–3.7 | Declarar tolerabilidad, factibilidad, límites y autoridad |
| Requisitos y pruebas no bastan sin argumento y evidencia | Vol. 1 §§3.9, 4.3, Appendix F | Mantener claim–argument–evidence, supuestos y cambios |
| Resiliencia es misión-contextual y multidimensional | Vol. 2 §§2.1–2.3 | Derivar objectives desde misión y riesgo; no copiar técnicas sin tailoring |
| Recuperación requiere confianza en datos y funciones restaurados | Vol. 2 §2.1.1, goal Recover | Definir integridad, identidad, configuración y criterios de retorno |
| Técnicas pueden generar conflictos y riesgos secundarios | Vol. 2 §3.1.4 | Exigir trade study y riesgo residual, no checklist de controles |

## 4. Correcciones y pruebas de comprensión recomendadas

1. Incluir un caso donde un componente tenga reliability alta, pero la composición falle por una dependencia común.
2. Exigir distinguir disponibilidad de función esencial, disponibilidad de servicio auxiliar y continuidad segura de misión.
3. Incluir un escenario donde una recuperación rápida restaure datos o identidad comprometidos; el candidato debe definir cuándo confiar en el estado restaurado.
4. Exigir comparar diversidad, redundancia, segmentación y monitorización incluyendo conflictos y superficie de ataque.
5. Separar la afirmación de seguridad adecuada del cumplimiento de requisitos y de la presencia de controles.
6. Hacer explícitos los activos de ciclo de vida y proveedores en diagramas y escenarios.

## 5. No conformidades que permanecen abiertas

- Lectura lineal completa de ambas publicaciones y revisión de referencias críticas: **pendiente**.
- Revisión integral de normas de safety/reliability aplicables al sector y contraste de modelos: **pendiente**.
- Aplicabilidad jurídica y sectorial colombiana por especialista independiente: **pendiente**.
- Evaluación en frío administrada, dos evaluadores cualificados y adjudicación: **pendiente**.
- Revisión disciplinar independiente: **pendiente**.

**Decisión:** este addendum amplía la evidencia documental de secciones seleccionadas; no cierra NC-FND-01.01-01 ni cambia T0/O0, capas, capacidades o estado de aceptación.
