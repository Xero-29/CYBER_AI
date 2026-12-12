# FND-01.01 — Seguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia

**Unidad curricular:** Foundations / FND-01 Propiedades, conceptos y modelos de seguridad  
**Estado:** desarrollo inicial evaluable; no aprobado.  
**Madurez vigente:** T2 / O2, provisional y de alcance limitado. T2 corresponde al desarrollo técnico documental; O2 se limita a la ejecución reproducible de laboratorios sintéticos en CI. No equivale a T4 experto ni a integración/operación real. La unidad sigue abierta.  
**Norma:** `knowledge/COLD_KNOWLEDGE_EXECUTION_PROTOCOL.md`.

## Objetivos de aprendizaje

Al terminar esta unidad, el lector debe poder:
1. Diferenciar seguridad de la información/ciberseguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia sin tratarlas como sinónimos.
2. Identificar qué sujeto, activo, función, población y contexto protege cada propiedad.
3. Analizar conflictos y dependencias entre propiedades en un sistema concreto.
4. Derivar requisitos verificables y diseñar una solución con controles, métricas, evidencia y riesgo residual.

Prerrequisitos: sistema, activo, stakeholder, misión, dato, amenaza, evento, control y riesgo. La unidad debe enseñar estos términos si el lector aún no los domina.

## L1. Fundamentos teóricos

**Security (seguridad de sistemas/información)** puede definirse, en el marco de NIST SP 800-160 Vol. 1 Rev. 1, como libertad frente a condiciones que pueden causar pérdidas de activos con consecuencias inaceptables. El alcance debe identificar activos, consecuencias y contexto; la adversidad puede ser intencional o no intencional. No se reduce a impedir intrusiones: incluye restricciones de comportamiento, protección continua y capacidad de entregar la función requerida bajo adversidad. En ciberseguridad, la protección suele analizarse mediante confidencialidad, integridad y disponibilidad (CIA), pero autenticidad, responsabilidad, trazabilidad, privacidad, confiabilidad y safety pueden ser propiedades críticas adicionales. El glosario de NIST advierte que cada definición debe interpretarse en el contexto de su documento fuente; no existe una definición aislada que sustituya el contexto sectorial.

**Safety (seguridad frente a peligros y daños inaceptables)** es la expectativa de que, bajo condiciones definidas, un sistema no conduzca a un estado en que la vida, salud, propiedad o ambiente estén en peligro. Incluye peligros por accidentes, fallos, errores, interacciones y combinaciones de condiciones; no presupone adversario. Un atacante puede provocar un peligro, pero un sistema puede ser inseguro para safety sin que exista ataque. **Functional safety (seguridad funcional)** es un ámbito específico dentro de safety: la reducción del riesgo depende de que una función o sistema relacionado con la seguridad opere correctamente ante las condiciones previstas. En el contexto de IEC 61508, el alcance se centra en sistemas eléctricos/electrónicos/electrónicos programables (E/E/PE) que realizan funciones de seguridad; otros sectores pueden tener normas y límites propios. No es sinónimo de safety general ni de ciberseguridad. La formulación normativa exacta y sus requisitos deben contrastarse con la edición aplicable del estándar sectorial.

**Privacidad** trata el impacto del procesamiento de datos sobre individuos, su autonomía y sus expectativas legítimas. No es equivalente a secreto ni a confidencialidad. Un conjunto de datos puede estar cifrado y tener acceso restringido, pero su recolección, inferencia, retención o uso puede ser desproporcionado o inesperado. NIST Privacy Framework 1.1 (final, 2026-12-08) es la versión vigente consultada para gestión organizacional del riesgo de privacidad y mantiene alineación con CSF 2.0; PF 1.0 (2020) queda como antecedente histórico. NISTIR 8062 aporta un modelo técnico anterior de ingeniería de privacidad, incluidos los objetivos predictability, manageability y disassociability. No confundir esos objetivos de NISTIR 8062 con categorías o resultados actuales de PF 1.1. Ninguno sustituye obligaciones legales locales.

**Confiabilidad (reliability)** se operacionaliza aquí como la probabilidad de que un elemento cumpla la función requerida sin fallo durante un intervalo especificado y bajo condiciones definidas. Requiere función, condiciones, unidad de análisis, horizonte y criterio de fallo. Es una definición de trabajo para el aprendizaje, no una cita normativa: su correspondencia terminológica debe verificarse contra el texto autorizado de IEC 60300-1 y la norma sectorial aplicable antes de declarar conformidad. No es una propiedad absoluta ni equivale a disponibilidad o mantenibilidad. **Dependability** se utiliza provisionalmente como concepto amplio de gestión del funcionamiento requerido a lo largo del ciclo de vida, con atributos pertinentes que deben precisarse según el contexto y la fuente. La clasificación exacta de atributos (incluidos reliability, availability, maintainability y supportability) queda pendiente de contraste con el texto completo de IEC 60300-1:2024; el abstract oficial consultado no basta para validar toda la taxonomía. Un servicio puede cumplir su función con alta confiabilidad y aun así ser inseguro frente a un adversario.

**Disponibilidad (availability)** se refiere a que un servicio o recurso sea accesible y utilizable cuando lo necesita una entidad autorizada. Debe expresarse con ventana temporal, población, servicio, dependencias, nivel de servicio y degradación aceptable. Un porcentaje sin denominador ni ventana no tiene interpretación operativa suficiente.

**Resiliencia** es la capacidad de anticipar, resistir, operar en modo degradado, recuperarse y adaptarse ante perturbaciones, preservando funciones esenciales dentro de límites temporales y de impacto aceptables. No equivale a tener backups: requiere que la organización pueda recuperar datos, identidades, claves, configuraciones, dependencias y procesos.

Estas propiedades se solapan, pero responden a preguntas distintas:
- Seguridad: ¿qué daños o compromisos debemos prevenir, detectar, contener y corregir?
- Safety: ¿qué peligros pueden causar daño físico/ambiental y cómo se mantienen dentro de límites tolerables?
- Privacidad: ¿qué efectos produce el procesamiento de datos sobre individuos y cómo se gobiernan?
- Confiabilidad: ¿la función cumple consistentemente lo especificado?
- Disponibilidad: ¿está utilizable cuando se necesita?
- Resiliencia: ¿qué funciones sobreviven y cómo se recupera/adapta el sistema tras una perturbación?

### Profundización L1 — Modelo conceptual y límites entre propiedades

#### 1. Propiedad no es etiqueta: es una afirmación condicionada

Una propiedad de confianza no se atribuye al sistema como adjetivo absoluto. Es una afirmación condicionada sobre un objeto, una función, un entorno, un horizonte y un criterio de aceptación. La afirmación «el servicio es seguro» carece de contenido verificable hasta responder, al menos:

- **Objeto:** ¿qué sistema, versión, configuración, frontera y dependencias están dentro del análisis?
- **Función:** ¿qué función debe conservarse o restringirse?
- **Sujeto protegido:** ¿persona, organización, proceso, activo, comunidad o ambiente?
- **Contexto operacional:** ¿carga, conectividad, operadores, privilegios, amenazas, entorno físico y proveedores?
- **Adversidad y desviación:** ¿qué ataques, errores, fallos, accidentes y cambios son plausibles?
- **Horizonte:** ¿durante una transacción, una misión, un ciclo de vida o una ventana de servicio?
- **Criterio:** ¿qué evidencia observable permite declarar satisfecha la afirmación?
- **Autoridad:** ¿quién puede aceptar el riesgo residual y con qué mandato?

Una formulación robusta se expresa como claim: «Para la versión V, desplegada en el contexto C, la función F mantiene la propiedad P dentro del umbral K durante el horizonte T, frente a los escenarios S considerados, según la evidencia E y bajo los supuestos A». Si se modifica una dependencia, población, configuración o amenaza, puede invalidarse la afirmación aunque el código no cambie.

#### 2. Diferenciar los conceptos por el tipo de pregunta causal

**Security** trata pérdidas de activos y consecuencias inaceptables; exige razonar desde activos, misión, adversidad, vulnerabilidades y controles. No basta con enumerar amenazas. El análisis debe enlazar una fuente de adversidad con una secuencia causal plausible y una pérdida concreta. NIST SP 800-160 Vol. 1 Rev. 1, capítulos 2–4, trata la seguridad como problema de ingeniería de sistemas: necesidades de protección del stakeholder, perspectiva del sistema y trade-offs deben convertirse en requisitos y decisiones de arquitectura, no quedar en un catálogo de controles.

**Safety** trata estados del sistema que pueden conducir a pérdidas físicas, ambientales u otras pérdidas definidas por el dominio. Un accidente no exige atacante, y un control de ciberseguridad puede inducir una condición insegura. La pregunta no es solo «¿qué componente falla?», sino «¿qué restricciones deben mantenerse en las interacciones del sistema, incluso cuando componentes individuales funcionan según diseño?». STPA es útil para sistemas complejos porque examina la estructura de control, las acciones de control y la retroalimentación; no debe confundirse con una simple lista de fallos de componentes.

**Privacy** trata consecuencias del procesamiento sobre personas. La unidad de análisis incluye la acción de datos (recoger, observar, inferir, combinar, conservar, divulgar, decidir, eliminar), el contexto y el individuo o grupo que puede sufrir el efecto. Un sistema puede tener seguridad informática robusta y aun así generar vigilancia, discriminación, pérdida de autonomía o usos secundarios incompatibles con las expectativas. NISTIR 8062 distingue explícitamente el riesgo de privacidad del riesgo de seguridad y propone objetivos de ingeniería; PF 1.1 presenta prácticas de gestión y trazabilidad de requisitos de privacidad. No se deben mezclar ambos documentos como si fueran una única taxonomía.

**Reliability** pregunta si una función cumple lo especificado sin fallo durante un intervalo y bajo condiciones definidas. **Availability** pregunta si el servicio está utilizable cuando se necesita, considerando estados de operación y reparación. Un servicio reparable puede tener alta disponibilidad aunque experimente fallos frecuentes, siempre que se recupere rápido; eso no implica alta probabilidad de completar una misión larga sin interrupción.

**Resilience** pregunta qué funciones críticas sobreviven a perturbaciones, qué degradación se acepta, cómo se restaura el estado y cómo se adapta el sistema al cambio. No equivale a «tener redundancia» ni a «tener backup». NIST SP 800-160 Vol. 2 Rev. 1 diferencia goals (qué resultado se busca), objectives (qué capacidad concreta se necesita), techniques (cómo se puede lograr), approaches (cómo se implementa una técnica) y design principles (cómo guiar decisiones de diseño). Seleccionar una técnica sin enlazarla a una misión, amenaza y resultado medible es decoración arquitectónica.

#### 3. Intersecciones y no equivalencias

- Un ataque de ransomware puede ser un escenario de security; la interrupción de un servicio médico puede generar una consecuencia de safety; el acceso del atacante a historias clínicas puede generar un incidente de privacidad. Son tres análisis relacionados, no tres nombres para el mismo riesgo.
- Un sensor puede ser fiable en términos de repetibilidad y aun así medir una variable equivocada por mala calibración. La confiabilidad del componente no demuestra validez del proceso ni safety del sistema.
- Un servicio puede estar disponible (responde HTTP) pero entregar resultados corruptos o inseguros. «Disponible» debe definirse desde la función útil, no desde el estado del proceso.
- El cifrado puede mejorar confidencialidad y reducir ciertos riesgos de privacidad por divulgación; no resuelve retención excesiva, inferencias invasivas, finalidad incompatible o decisiones discriminatorias.
- La redundancia puede elevar disponibilidad ante fallos independientes, pero no necesariamente resiliencia frente a compromiso común de identidad, software, proveedor o configuración.
- El fail-safe no es un estado universal. Un cierre automático puede ser seguro para una función y peligroso para otra; el estado debe derivarse del análisis de peligros y de la dinámica física.

#### 4. Método para evitar la confusión conceptual

Para cada escenario, crear una ficha separada por propiedad:
1. pérdida o daño relevante;
2. función y activo/persona afectada;
3. evento iniciador y secuencia causal;
4. condiciones que permiten el evento;
5. barreras y mecanismo de actuación;
6. métrica y ventana;
7. evidencia directa e indirecta;
8. incertidumbre y supuestos;
9. riesgo residual;
10. autoridad que decide.

La misma secuencia puede alimentar varias fichas, pero cada una debe conservar su propia consecuencia, criterio y evidencia. No sumar «puntuaciones de seguridad, privacidad y safety» en un único score sin una teoría de decisión y legitimidad explícitas.


## L2. Fundamentos matemáticos y formales

Una propiedad debe expresarse respecto de un sistema (S), contexto (C), horizonte (T), población (P), función (F) y criterio (K). Sin estas variables, expresiones como “es seguro”, “es confiable” o “tiene alta disponibilidad” son incompletas.

### Confiabilidad
Para un sistema cuya función debe cumplirse sin fallo durante una misión de duración t, la confiabilidad condicional puede expresarse como:

`R(t) = Pr{no ocurre fallo de la función especificada durante [0,t] | C}`

Si se adopta un modelo exponencial con tasa de fallo constante λ, entonces `R(t) = exp(-λt)`. No asumir tasa constante, independencia ni distribución exponencial sin evidencia o justificación del modelo. En sistemas reparables, separar confiabilidad de misión de disponibilidad a largo plazo.

### Disponibilidad
Para un componente reparable en régimen estacionario, una aproximación es:

`A∞ = MUT / (MUT + MDT)`

donde MUT es el tiempo medio operativo entre fallos y MDT el tiempo medio total fuera de servicio, incluidos los tiempos pertinentes de detección, reparación y restauración según la definición adoptada. No mezclar definiciones de MTBF/MTTR entre fuentes. La fórmula no incluye automáticamente mantenimiento programado, dependencias, degradación parcial, fallos de causa común ni distribución de tiempos.

Para componentes en serie, cuando todos son necesarios y sus estados son independientes, `A_series = ∏ Ai`. Para redundancia en paralelo, cuando basta un componente, los fallos son independientes y la conmutación es perfecta, `A_parallel = 1 - ∏(1 - Ai)`. Estas expresiones dejan de ser defendibles si existen dependencias compartidas, cobertura imperfecta, estados degradados o causas comunes; en esos casos se requiere un modelo de sistema más rico.

### Riesgo
No reducir riesgo a un producto universal de escalas. Para escenarios discretos, mutuamente excluyentes y exhaustivos dentro del alcance, y probabilidades condicionadas defendibles:

`E[L | C,T] = Σi Pr(Si | C,T) · Li`

La pérdida esperada no representa por sí sola impactos extremos, distribución, incertidumbre epistémica ni consecuencias no monetizables. Si las pérdidas son multidimensionales, no agregarlas en una cifra única sin declarar método, pesos, derechos y supuestos.
### Safety
El análisis puede usar hazard, exposición, severidad, controlabilidad y barreras según el método sectorial. No importar una fórmula de riesgo cibernético a safety sin justificar el modelo, los supuestos y la autoridad competente.

### Privacidad
El riesgo de privacidad debe relacionar acciones de datos con problemas que pueden experimentar individuos y su impacto. No inferir riesgo individual solo a partir de una probabilidad de intrusión. Deben examinarse finalidad, contexto, expectativa, población, inferencias, correlación y posibilidad de asociación/reidentificación.

### Profundización L2 — Derivación, interpretación y límites de los modelos cuantitativos

#### 1. Confiabilidad desde la función de supervivencia

Sea T_f la variable aleatoria de tiempo hasta el fallo definido. La función de distribución acumulada es F(t)=Pr(T_f≤t); la función de supervivencia es R(t)=1−F(t)=Pr(T_f>t). La densidad f(t), cuando existe, describe cómo se distribuye la ocurrencia del fallo en el tiempo. La tasa instantánea de fallo (hazard) es:

`h(t)=f(t)/R(t)`

y la confiabilidad puede escribirse como:

`R(t)=exp[-∫₀ᵗ h(u)du]`

Esta relación permite ver por qué «tasa de fallos» no es siempre un número constante. El modelo exponencial impone h(t)=λ y entonces R(t)=e^(−λt). Es una hipótesis sobre el mecanismo temporal, no una ley natural. Resulta razonable para ciertos procesos de fallos aleatorios con tasa aproximadamente constante; es inadecuado si dominan mortalidad infantil, desgaste, envejecimiento, degradación o cambios de régimen.

Para Weibull de dos parámetros:

`R(t)=exp[-(t/η)^β]`
`h(t)=(β/η)(t/η)^(β−1)`

η es parámetro de escala y β de forma. β<1 implica hazard decreciente; β=1 recupera el caso exponencial; β>1 implica hazard creciente. Esta lectura no autoriza a afirmar que todo equipo «desgasta» con β>1: la interpretación exige que el modelo ajuste datos y que el mecanismo físico sea compatible. Los datos pueden mezclar poblaciones, modos de fallo o condiciones de uso y producir parámetros engañosos.

**Ejemplo resuelto.** Se registran tiempos de vida en horas de 12 unidades, con 8 fallos observados y 4 unidades que llegan al final del ensayo sin fallar (censura por la derecha). No se debe eliminar las cuatro unidades censuradas ni tratarlas como fallos al tiempo de cierre. Para un modelo paramétrico con densidad f(t;θ) y supervivencia R(t;θ), la contribución de un fallo observado en t_i a la verosimilitud es f(t_i;θ); la contribución de una observación censurada en c_j es R(c_j;θ). La verosimilitud es:

`L(θ)=∏_{i∈F} f(t_i;θ) × ∏_{j∈C} R(c_j;θ)`

La log-verosimilitud se maximiza respecto de θ. Este planteamiento aprovecha que una unidad censurada sobrevivió al menos hasta c_j, sin inventar su tiempo final de fallo. Si la censura depende del estado de salud de la unidad (censura informativa), la hipótesis usual de censura independiente falla y el análisis debe modelar ese mecanismo.

El NIST/SEMATECH Engineering Statistics Handbook, capítulo 8.4.1, describe estimación gráfica y máxima verosimilitud para datos censurados y recomienda MLE como método más preciso y flexible en muchas situaciones, aunque con datos muy escasos el ajuste puede ser inestable. El analista debe reportar estimador, método, diagnóstico de ajuste, intervalos de confianza, censura, población y condiciones de prueba; no basta con reportar un parámetro puntual.

#### 2. Métricas de confiabilidad que no deben intercambiarse

- **MTTF:** tiempo medio hasta fallo de una unidad no reparable o de una vida definida.
- **MTBF:** métrica de tiempo entre fallos para una unidad reparable, cuya definición operacional debe especificar qué tiempos entran y cómo se cuenta el evento.
- **MTTR:** término ambiguo si no se define si mide solo reparación activa o el tiempo de restauración completo.
- **MUT/MDT:** tiempo medio en estado operativo / tiempo medio fuera de servicio, útiles cuando se especifica exactamente el estado y la frontera de servicio.
- **Failure rate:** puede ser tasa por hora, por demanda, por ciclo o por misión; la unidad y el mecanismo deben acompañarla.

No usar MTBF como «vida garantizada», ni como predicción determinista de cuándo fallará una unidad. En un modelo exponencial, MTBF=1/λ solo bajo los supuestos de tasa constante y proceso aplicable. Para procesos no homogéneos, la media no describe adecuadamente el patrón temporal.

#### 3. Disponibilidad: modelo de estados, no porcentaje aislado

Para un modelo simple de dos estados (Up/Down), con tasa de fallo constante λ y tasa de reparación constante μ, en régimen estacionario:

`A∞=μ/(λ+μ)`
`U∞=λ/(λ+μ)`

Si MTBF=1/λ y MTTR=1/μ, se obtiene A∞=MTBF/(MTBF+MTTR). Esta equivalencia depende del modelo Markoviano de dos estados y de definiciones coherentes. No incorpora automáticamente logística, mantenimiento preventivo, estados degradados, fallos detectados pero no reparados, dependencia entre unidades ni indisponibilidad planificada.

Para un servicio extremo a extremo, el estado Up debe significar que la función está disponible y cumple su criterio mínimo, no solo que el proceso responde. Definir estados como: normal, degradado aceptable, degradado no aceptable, aislado, recuperación y fuera de servicio. Si una función esencial está disponible solo para parte de la población, reportar disponibilidad por cohorte y función; un promedio global puede ocultar que usuarios críticos no reciben el servicio.

**Ejemplo de disponibilidad en serie.** Si tres dependencias son estrictamente necesarias, con disponibilidad 0,99; 0,995 y 0,999, y se justifica independencia, la disponibilidad conjunta ideal es 0,99×0,995×0,999=0,9841 aproximadamente. No se deben multiplicar SLA publicados de proveedores como si fueran mediciones independientes: pueden compartir región, DNS, proveedor de identidad, KMS, red, energía o personal de operación. Además, las ventanas de medición y exclusiones contractuales pueden diferir.

#### 4. Fallos de causa común y redundancia

Para dos canales redundantes, la fórmula independiente A_sys=1−(1−A₁)(1−A₂) supone que los fallos de cada canal son independientes y que la conmutación funciona. Si un evento común deja indisponibles ambos canales, se requiere modelar esa causa explícitamente. Una aproximación pedagógica puede separar probabilidad de evento común Q_cc de la disponibilidad condicional de los canales si ese evento no ocurre:

`A_sys=(1−Q_cc)[1−(1−A₁|¬CC)(1−A₂|¬CC)]`

El modelo no es universal: Q_cc debe corresponder a la misma ventana y a una definición precisa del evento; A_i deben ser condicionales y no volver a incluir la causa común. No sumar ni multiplicar probabilidades incondicionales y condicionales de forma inconsistente.

**Beta-factor.** En un grupo de componentes similares, el modelo β-factor aproxima la fracción de la tasa de fallo de un componente atribuible a causas comunes que afectan al grupo. En la formulación clásica, se descompone una tasa total λ en componente común βλ y componente independiente (1−β)λ. La forma exacta de incorporar el evento común al árbol depende de la arquitectura, el tamaño del grupo y el modelo adoptado. No interpretar β como probabilidad de fallo común en una ventana sin conversión temporal y supuestos. El alpha-factor y el Multiple Greek Letter (MGL) modelan patrones de fallos múltiples con mayor granularidad y requieren datos más detallados; no son nombres intercambiables para β.

**Cobertura de conmutación.** Si el canal primario falla, el secundario no necesariamente asume la función. La cobertura c representa la probabilidad condicional de que el mecanismo de detección/conmutación tenga éxito bajo las condiciones definidas. Un modelo de standby debe incluir fallos del secundario en espera, fallos de detección, tiempo de conmutación, carga de arranque, dependencia de energía/red/identidad y posibilidad de que el estado de espera esté desactualizado. Si el secundario no se prueba, la disponibilidad aparente puede ser ficticia.

**Procedimiento de análisis CCF:**
1. definir el grupo de componentes y la función común;
2. enumerar recursos compartidos (diseño, proveedor, lote, software, configuración, energía, ambiente, mantenimiento, credenciales, personal);
3. identificar mecanismos causales comunes, no solo similitud nominal;
4. elegir modelo cualitativo o cuantitativo según datos y decisión;
5. estimar parámetros con evidencia aplicable y rango de incertidumbre;
6. ejecutar sensibilidad y revisar qué causa común domina el resultado;
7. diseñar diversidad/segregación y evaluar su coste de complejidad;
8. validar la conmutación y la restauración en condiciones controladas;
9. registrar límites de aplicabilidad.

El NASA Fault Tree Handbook with Aerospace Applications explica que ignorar CCF puede producir resultados excesivamente optimistas y distingue β-factor de modelos más detallados basados en alpha-factor, beta-binomial y MGL. La selección del modelo debe seguir la calidad de datos y el nivel de decisión, no la preferencia por un número simple.

#### 5. Árbol de fallos y límites de independencia

Un fault tree comienza con un evento superior no deseado y lo descompone en eventos básicos mediante puertas AND/OR. Para dos eventos A y B:

- AND: P(A∩B)=P(A)P(B) solo si A y B son independientes.
- OR: P(A∪B)=P(A)+P(B)−P(A∩B); la fórmula simplificada P(A)+P(B)−P(A)P(B) también exige independencia.
- Si existe dependencia, usar probabilidad condicional, modelo común explícito o análisis cualitativo sin cuantificación falsa.

Un **minimal cut set** es un conjunto mínimo de eventos básicos cuya ocurrencia basta para producir el evento superior bajo la estructura lógica modelada. «Mínimo» es lógico, no sinónimo de más probable. La cuantificación requiere probabilidades, dependencias y ventanas consistentes. Un árbol no representa automáticamente secuencia temporal, reparación, cambio de modo o respuesta del operador; para ello pueden requerirse árboles dinámicos, modelos de Markov, redes bayesianas, simulación o análisis de estados.

#### 6. Incertidumbre, estimación y decisión

Separar:
- variabilidad aleatoria inherente al proceso;
- incertidumbre epistémica por falta de datos/conocimiento;
- incertidumbre del modelo por selección de estructura o distribución;
- incertidumbre de parámetros por estimación;
- incertidumbre operacional por cambios de carga, población, configuración y entorno.

Reportar intervalos y sensibilidad cuando la decisión dependa del parámetro. Si los datos no permiten cuantificar, declarar la limitación y realizar análisis de escenarios/rangos. No sustituir ausencia de evidencia por un valor conservador arbitrario sin explicar la regla de decisión. La incertidumbre no desaparece porque una hoja de cálculo entregue muchos decimales.


## L3. Arquitectura y funcionamiento interno

Las propiedades atraviesan capas técnicas y organizativas:
- Personas, roles, procesos y decisiones.
- Aplicaciones, servicios, APIs y flujos.
- Identidad, autorización y sesiones.
- Datos, metadatos, modelos, backups y logs.
- Infraestructura, red, energía, hardware y proveedores.
- Controles, telemetría, continuidad y recuperación.

Para cada flujo se debe identificar: origen, destino, propósito, tipo de dato, clasificación, actor, autoridad, transformación, almacenamiento, retención, dependencia, fallo posible y evidencia.

Un diagrama útil no es solo un dibujo de cajas: representa límites de confianza, flujos de datos y autoridad, dependencias, rutas de degradación y recuperación. Una solución de seguridad puede degradar disponibilidad; una solución de disponibilidad puede aumentar exposición; una optimización de observabilidad puede crear un nuevo repositorio de datos sensibles.

### Profundización L3 — Arquitectura causal y modelado de propiedades emergentes

#### 1. Modelar el sistema como red de funciones, flujos y control

Una arquitectura de propiedades debe contener al menos cuatro vistas enlazadas:

1. **Vista funcional:** qué funciones se realizan, en qué secuencia, con qué condiciones de entrada/salida y qué resultado útil.
2. **Vista de elementos:** personas, hardware, software, datos, servicios externos, instalaciones, procesos y organización que realizan o habilitan esas funciones.
3. **Vista de interacción:** flujos de control, datos, energía, autoridad, retroalimentación, sincronización y dependencia.
4. **Vista de assurance:** qué requisito/claim aplica a cada elemento e interacción, qué evidencia respalda su cumplimiento y qué supuestos limitan la conclusión.

La arquitectura no queda completa con un diagrama de cajas. Para cada interfaz, documentar productor, consumidor, protocolo, identidad, autoridad, validación, tolerancia a retraso, comportamiento ante pérdida, dato transmitido, clasificación, retención, modo degradado y evidencia de prueba. Una interfaz puede ser punto de fallo, frontera de confianza y punto de impacto de privacidad simultáneamente.

#### 2. Emergencia y composición

Una propiedad emergente resulta de interacciones entre elementos, no necesariamente de una propiedad aislada de cada uno. Ejemplo: dos servicios individualmente disponibles al 99,9 % pueden producir un servicio extremo a extremo mucho menos disponible si ambos son obligatorios y no existe independencia; un control local puede funcionar correctamente, pero la coordinación entre el operador, el controlador y la interfaz remota puede generar una acción peligrosa por feedback tardío.

Por ello:
- demostrar que cada componente cumple sus requisitos no demuestra que la composición cumple el requisito del sistema;
- una prueba de integración debe verificar contratos, secuencia, modos, errores, autoridad y condiciones de degradación;
- la composición de seguridad necesita justificar límites de confianza, dependencias de raíz, canales de administración y supuestos de aislamiento;
- la composición de safety debe examinar interacciones, retrasos, coordinación y estados de proceso, no solo tasas de fallo de componentes;
- la composición de privacidad debe seguir datos e inferencias a través de servicios, réplicas, telemetría, proveedores y modelos derivados.

NIST SP 800-160 Vol. 1 Rev. 1, apéndice D.2, trata el diseño considerando emergencia; apéndice E.7 define el principio de compositional trustworthiness. La implicación didáctica es que cada claim de componente debe declarar sus supuestos de entorno y composición, y el claim de sistema debe demostrar que esos supuestos se cumplen en la integración real.

#### 3. Límites de confianza y dependencias ocultas

Para una arquitectura distribuida, modelar por separado:
- plano de datos;
- plano de control;
- plano de identidad/autorización;
- plano de administración;
- plano de claves y secretos;
- plano de telemetría/auditoría;
- plano de distribución de software/configuración;
- plano de recuperación.

Una arquitectura puede separar instancias de datos y seguir teniendo un único punto común de fallo en identidad, DNS, KMS, CI/CD o gestión de configuración. La independencia debe evaluarse por causalidad y no por distancia geográfica o número de máquinas.

**Ejercicio aplicado.** Dos regiones activas comparten un IdP, un KMS y un repositorio de configuración. El diagrama inicial las presenta como redundantes. La revisión de dependencias muestra que la autenticación y el descifrado dependen de servicios comunes; la replicación puede propagar configuración maliciosa. La arquitectura debe introducir escenarios separados: pérdida regional, compromiso de IdP, indisponibilidad de KMS, corrupción del repositorio y error de operador. Cada escenario tiene un impacto distinto y puede requerir una respuesta distinta. No basta con «duplicar el servicio».

#### 4. Construcción de una matriz de trazabilidad arquitectónica

Cada fila debe relacionar:

`Need → Loss/Hazard/Privacy problem → Requirement → Architecture element/interface → Mechanism → Verification → Evidence → Residual risk`

La matriz no es una lista de controles. Es una cadena de razonamiento que permite localizar dónde una necesidad se pierde o queda sin evidencia. Si una función de protección no tiene elemento asignado, existe una brecha de diseño. Si el elemento no tiene prueba, existe una brecha de verificación. Si la prueba no cubre el contexto real, existe una brecha de validez. Si queda riesgo residual sin autoridad de aceptación, existe una brecha de gobernanza.


## L4. Estándares y metodologías

- **NIST CSRC Glossary:** reúne definiciones de distintas publicaciones. El propio glosario indica que cada término debe leerse en el contexto de su fuente y que la agregación no convierte todas las definiciones en una definición universal.
- **NIST Privacy Framework 1.1 (2026-12-08):** marco voluntario final para gestionar riesgo de privacidad, actualizado para alinearse con CSF 2.0 y responder a riesgos actuales. No es ley ni certificación. PF 1.0 (2020) es antecedente, no la versión vigente.
- **NISTIR 8062 (2017):** informe técnico de ingeniería de privacidad que propone un modelo para analizar riesgos del procesamiento sobre individuos y objetivos de diseño como predictability, manageability y disassociability. Es una fuente técnica distinta; esos objetivos no deben atribuirse como estructura de Privacy Framework 1.1 ni confundirse con sus funciones.
- **NIST SP 800-160 Vol. 1 Rev. 1:** integra trustworthiness y seguridad en ingeniería de sistemas a lo largo del ciclo de vida; su glosario aporta definiciones de security, safety y adequate security.
- **IEC 60300-1:2024:** guía de gestión de dependability durante el ciclo de vida para sistemas, productos y servicios. En esta iteración solo se verificaron metadatos y abstract; la definición normativa detallada y la taxonomía de atributos requieren lectura del texto autorizado.
- **ISO/IEC 25010:2023:** modelo de calidad de producto ICT/software; no es sustituto de una metodología completa de dependability de un sistema sociotécnico.
- **ISO 14971:2019:** proceso de gestión de riesgos para dispositivos médicos; utilizar solo dentro de su ámbito sectorial, no como método universal de safety.
- **NIST SP 800-37 Rev. 2:** integra gestión de seguridad y privacidad en ciclo de vida y decisiones de riesgo.
- **NIST SP 800-53 Rev. 5 / Release 5.2.0:** catálogo de controles adaptables; seleccionar un control no demuestra que esté implementado ni que sea eficaz.
- **Safety sectorial:** aplicar normas y métodos pertinentes a la industria (p. ej., proceso industrial, transporte, dispositivos médicos); verificar edición, jurisdicción y alcance antes de declarar conformidad.

No confundir marco de resultados, guía de ingeniería, catálogo de controles, norma certificable, regulación y método de análisis de peligros.

### Profundización L4 — Métodos de ingeniería y selección disciplinada

#### 1. Security engineering: de pérdida a requisito, no de control a checklist

NIST SP 800-160 Vol. 1 Rev. 1, capítulo 3 y apéndices G–I, ofrece una secuencia de ingeniería que debe conservarse conceptualmente:

1. **Definir contexto y misión:** propósito, límites, usuarios, operadores, stakeholders, dependencias y condiciones de operación.
2. **Identificar activos y pérdidas:** no solo datos y equipos; incluir funciones, personas, procesos, reputación, propiedad, ambiente y misión.
3. **Desarrollar escenarios de pérdida:** fuente de adversidad o fallo, precondiciones, vulnerabilidad, evento, trayectoria causal y consecuencia.
4. **Determinar necesidades de protección:** desde la perspectiva del stakeholder, del sistema y de los trade-offs de coste, plazo, rendimiento y operación.
5. **Transformar necesidades en requisitos:** necesarios, completos, consistentes, verificables y preferiblemente libres de implementación prematura.
6. **Asignar requisitos a arquitectura:** mecanismos, elementos, interfaces, procesos y responsabilidades.
7. **Analizar alternativas:** qué escenarios mitiga cada alternativa, qué nuevos riesgos introduce y qué supuestos requiere.
8. **Verificar y validar:** comprobar cumplimiento técnico y adecuación a la misión real, respectivamente.
9. **Operar y mantener:** cambios, vulnerabilidades, incidentes, obsolescencia, configuración y riesgo residual.
10. **Retirar:** revocación, migración, borrado, preservación legal y cierre de dependencias.

La distinción entre necesidad, requisito, política y mecanismo es crítica. «Necesitamos que solo personal autorizado cambie la configuración» es una necesidad. «Toda modificación debe estar ligada a una identidad individual y a una autorización por función, con revocación efectiva en el plazo X» es un requisito. «La política prohíbe cambios no autorizados» es una regla de gobierno. «RBAC con aprobación dual» es un mecanismo posible. Si se confunden, el diseño se ata prematuramente a una tecnología y se pierde la capacidad de comparar alternativas.

#### 2. Análisis de peligros STPA: procedimiento operativo

STPA es un método de análisis de peligros basado en sistemas de control. Su objeto es identificar cómo la estructura de control puede permitir pérdidas, incluidas las que surgen de interacciones entre controladores, actuadores, procesos controlados, sensores y modelos mentales/software. No es un FMEA con otro nombre ni requiere que un componente esté roto para que ocurra una acción insegura.

**Paso 0 — Preparar análisis.** Definir propósito, sistema de interés, pérdidas inaceptables, stakeholders, límites y supuestos. Una pérdida debe describir el daño, no la causa. Ejemplo: «L-1: exposición de personas a una concentración de proceso fuera de límites aprobados».

**Paso 1 — Definir pérdidas y peligros.** Pérdida (L) es un resultado no deseado; peligro (H) es una condición del sistema que, junto con un entorno particular, puede conducir a una pérdida. Formular H como estado del sistema, no como «fallo de sensor». Ejemplo: «H-1: el proceso opera con una consigna incompatible con el límite de seguridad bajo las condiciones de operación presentes».

**Paso 2 — Modelar estructura de control.** Dibujar controladores humanos y automatizados, proceso controlado, actuadores, sensores, canales de comunicación y feedback. Marcar quién tiene autoridad para emitir, modificar, inhibir y revocar acciones. Para cada lazo, documentar control action, feedback, proceso model, restricciones, tiempo y modo.

**Paso 3 — Identificar Unsafe Control Actions (UCA).** Para cada acción de control, examinar cuatro categorías:
- una acción requerida para la seguridad no se proporciona;
- se proporciona una acción insegura;
- la acción se proporciona demasiado pronto, demasiado tarde o en secuencia incorrecta;
- la acción se mantiene demasiado tiempo o se detiene demasiado pronto.

No se debe rellenar cada categoría artificialmente; registrar solo condiciones plausibles y justificar exclusiones. Una UCA describe una acción en contexto que puede conducir a un peligro, no una vulnerabilidad genérica.

**Paso 4 — Construir escenarios causales.** Para cada UCA, analizar cómo puede ocurrir: feedback ausente/inexacto/retardado; modelo de proceso incorrecto; algoritmo o lógica de control defectuosa; conflicto de objetivos; coordinación deficiente; condiciones de carga; cambios de modo; interfaz confusa; autoridad mal asignada; mantenimiento; capacitación; presión organizacional; adversario que altera el canal o la información. La frase «error humano» no es una explicación causal suficiente. Debe explicarse por qué la acción parecía razonable dadas la información, restricciones e incentivos disponibles.

**Paso 5 — Derivar restricciones y requisitos.** Transformar cada escenario en restricciones del sistema, del controlador, de la interfaz y de la organización. Una restricción debe ser comprobable, tener responsable y cubrir los modos relevantes. La solución no debe ser solo «capacitar al operador» si el diseño permite una orden peligrosa o feedback insuficiente.

**Paso 6 — Trazar y validar.** Mantener relación Loss→Hazard→UCA→Scenario→Constraint→Requirement→Design→Test. Revisar escenarios con expertos del proceso y operadores. STPA es iterativo; cambios de arquitectura, operación, regulación o contexto exigen reabrir análisis.

**Mini-ejemplo.** Controlador remoto permite modificar una consigna. UCA-01: «La pasarela entrega una nueva consigna después de perder la vigencia de la autorización, mientras el controlador local está en modo degradado». Escenario: token de autorización no se revoca en una transición de sesión; el proceso model de la pasarela no conoce el modo local; la interfaz no muestra estado obsoleto. Restricciones derivadas: la orden debe validar autorización en el punto de ejecución, incluir versión/estado vigente, ser rechazada si el estado del proceso no está sincronizado y no poder superar límites locales. Pruebas: token revocado, retraso de red, reordenamiento de mensajes, replay, pérdida de feedback y cambio de modo durante la orden. Este ejemplo es ilustrativo y no valida ningún proceso físico real.

#### 3. Elegir métodos sin tratarlos como equivalentes

- **FMEA/FMECA:** analiza modos de fallo de elementos y sus efectos; útil para sistematizar componentes, pero puede perder interacciones emergentes y escenarios adversariales.
- **FTA:** deduce combinaciones causales de un evento superior; permite análisis cuantitativo si los datos y dependencias son defendibles.
- **ETA:** explora consecuencias alternativas tras un evento iniciador, condicionadas por barreras y secuencias.
- **HAZOP:** examina desviaciones sistemáticas respecto a parámetros/guía de proceso; requiere equipo multidisciplinar y conocimiento de proceso.
- **STPA:** analiza restricciones y acciones de control inseguras en sistemas complejos, incluyendo software y organización.
- **Bow-tie:** comunica amenazas, evento central, consecuencias y barreras; puede ser útil para gobernanza, pero no sustituye el rigor de un método causal.
- **Threat modeling:** examina adversarios, activos, fronteras, rutas de ataque y mitigaciones; no sustituye análisis de peligros ni privacidad.

La selección depende de la pregunta, el dominio, los datos, la madurez y el tipo de decisión. Combinar métodos puede ser adecuado, pero debe evitarse sumar artefactos redundantes sin resolver contradicciones.

#### 4. Privacy engineering: análisis de acciones de datos

NISTIR 8062 propone analizar acciones de datos que pueden volverse problemáticas para individuos, su probabilidad y su impacto; el riesgo no se reduce a la posibilidad de acceso no autorizado. El análisis debe modelar:

- sujeto o población;
- actor que ejecuta la acción;
- dato original, derivado e inferido;
- operación: observar, recoger, inferir, agregar, transferir, retener, divulgar, usar para decisión, eliminar;
- contexto y finalidad;
- expectativa razonable y asimetría de poder;
- posibilidad de vinculación con otros datos;
- efecto individual/colectivo;
- controles y capacidad de ejercer derechos.

Los objetivos de ingeniería de privacidad de NISTIR 8062 —predictability, manageability y disassociability— se traducen en preguntas técnicas:
- ¿puede la persona comprender razonablemente qué tratamiento ocurre y qué cambios lo alteran?
- ¿puede el responsable administrar el dato granularmente, corregirlo, limitarlo, divulgarlo selectivamente y eliminarlo?
- ¿puede el sistema operar sin asociar eventos a una persona o dispositivo más allá de lo necesario?

PF 1.1 Appendix D relaciona estos objetivos con funciones del Core, pero no convierte los objetivos en categorías legales. La trazabilidad debe ligar requisito de privacidad, acción de datos, impacto individual, control y prueba.

**Caso trabajado.** Una plataforma de soporte guarda el texto íntegro de conversaciones para depuración. El equipo considera que el cifrado y el control de acceso resuelven privacidad. El análisis encuentra: conversaciones contienen datos de terceros; el texto se copia a un proveedor de analítica; los identificadores persisten en logs; los prompts se usan para entrenar un modelo interno; no existe retención definida. El riesgo no es solo filtración. Hay tratamiento secundario, inferencia, exposición de terceros y falta de control del ciclo de vida. Requisitos derivados: separar datos de soporte y analítica; filtrar o transformar campos antes de exportar; prohibir uso secundario por defecto; aplicar retención y borrado verificable en réplicas; limitar accesos por función; registrar transferencias; informar finalidad y base aplicable; probar con corpus sintético que no persistan identificadores. La revisión legal determina la base y obligaciones concretas; la ingeniería no inventa legitimidad jurídica.

#### 5. Requisitos medibles y trazabilidad

Un requisito de calidad debe tener:
- identificador único y propietario;
- condición de activación y contexto;
- comportamiento esperado;
- umbral y unidad;
- población/función afectada;
- método de verificación;
- evidencia esperada;
- dependencias y supuestos;
- excepción autorizada;
- consecuencia de incumplimiento.

Evitar «debe ser robusto», «debe ser seguro» o «debe tener alta disponibilidad». Ejemplo mejor: «Durante una pérdida de la región primaria, la función F debe continuar en modo degradado para el conjunto de usuarios U durante al menos H horas, sin aceptar cambios de configuración no autorizados; el estado se medirá en una prueba de conmutación con dependencias compartidas declaradas». Los valores H y U deben proceder del análisis de misión, no de una cifra arbitraria.


## L5. Implementación técnica

Convertir las propiedades en requisitos verificables. Ejemplos:
- Seguridad: “toda escritura sobre el recurso R exige autorización vigente del principal P y se registra una decisión trazable”.
- Safety: “si la señal del sensor supera el rango validado o pierde integridad, el controlador entra en estado seguro definido por el análisis de peligros”.
- Privacidad: “la aplicación no conserva el atributo X más allá del propósito y plazo aprobados; el borrado incluye réplicas y exportaciones bajo control”.
- Confiabilidad: “la función F cumple el comportamiento especificado durante el intervalo T bajo el perfil de carga C”.
- Disponibilidad: “el servicio S satisface el SLO para la población P en la ventana W, incluyendo dependencias acordadas”.
- Resiliencia: “tras pérdida del componente crítico D, la función esencial E se restaura dentro de RTO, con RPO y validación de integridad definidos”.

Para cada requisito especificar dueño, sistema, condición, métrica, método de verificación, evidencia, excepción y riesgo residual. El requisito no debe prescribir una solución prematuramente si hay alternativas.

### Profundización L5 — Verificación, validación, experimentación y evidencia

#### 1. La prueba debe responder al claim correcto

**Verification** pregunta si el producto o elemento satisface sus requisitos especificados («se construyó correctamente»). **Validation** pregunta si el sistema, en su contexto de uso, satisface las necesidades y la misión de stakeholders («se construyó el sistema correcto»). Una prueba unitaria puede verificar una función de autorización; no valida que el proceso operacional tenga una recuperación segura ni que el control de privacidad sea aceptable para los individuos afectados.

Para cada claim, escoger evidencia congruente:
- inspección de configuración o artefacto;
- análisis formal o model checking;
- prueba unitaria, integración, sistema o aceptación;
- análisis estadístico de vida/operación;
- observación operacional;
- ejercicio de recuperación;
- auditoría de procesos y autorizaciones;
- evaluación de impacto y consulta a stakeholders.

Una prueba exitosa solo respalda el escenario, versión, datos, configuración y condiciones ensayadas. Registrar cobertura, exclusiones, instrumentación, falsos positivos/negativos, repetibilidad y amenazas a validez.

#### 2. Assurance case: claim, argumento, evidencia y supuestos

NIST SP 800-160 Vol. 1 Rev. 1, apéndice F, distingue enfoques de assurance desde afirmación (axiomático), análisis y síntesis. El cumplimiento o la demostración aislada no constituyen por sí solos assurance fuerte en sistemas complejos. Un assurance case estructura:
- **Claim:** propiedad que se afirma sobre el sistema.
- **Argument:** razonamiento que conecta subclaims, evidencia y supuestos.
- **Evidence:** pruebas, análisis, inspecciones, mediciones y observaciones.
- **Assumptions/context:** condiciones necesarias para que el argumento sea válido.
- **Defeaters/limitations:** circunstancias o evidencia contraria que debilitan la conclusión.

**Ejemplo.** Claim: «La función de recuperación no reintroduce una configuración no confiable». Subclaims: (1) los artefactos restaurados tienen procedencia e integridad verificadas; (2) secretos y credenciales revocados no se reactivan; (3) la configuración restaurada se compara con una línea base aprobada; (4) el servicio no reanuda operaciones sensibles hasta superar comprobaciones. Evidencia: firmas y hashes, pruebas de revocación, diff de configuración, logs de validación, ensayo de recuperación. Supuestos: raíz de confianza y claves de verificación no comprometidas; reloj y registros confiables; inventario completo. Defeaters: compromiso del pipeline de firma, rollback de versión vulnerable, dependencia compartida no modelada, backup corrupto que pasa validación parcial. El claim no se acepta por un «restore test passed» si solo mide tiempo.

#### 3. Experimento de confiabilidad: diseño y análisis mínimo

Antes de probar, definir unidad experimental, mecanismo de fallo, condiciones, criterio de fallo, duración, censura, tamaño de muestra y decisión que se tomará. Un test sin plan previo puede producir un resultado no interpretable.

- **Ensayo de vida:** registra tiempo hasta fallo y censura; puede usar modelos paramétricos/no paramétricos.
- **Ensayo acelerado:** aumenta estrés (temperatura, voltaje, carga, ciclos) y requiere modelo de aceleración que conecte estrés con condiciones de uso. No extrapolar fuera del rango sin evidencia.
- **Demostración de confiabilidad:** planifica tiempo/unidades y número de fallos aceptables para probar una meta con confianza especificada. La meta, riesgo del productor/consumidor y criterio de parada deben declararse.
- **Prueba de disponibilidad:** requiere eventos operativos y tiempos de detección, diagnóstico, decisión, reparación, restauración y validación. El tiempo de reparación activa no sustituye el tiempo fuera de servicio.
- **Prueba de resiliencia:** define perturbación, función crítica, modo degradado, límites, criterio de recuperación, integridad y condición para retornar a operación normal.

**Censura y MLE.** Si una unidad no falla al terminar el ensayo, su observación es censurada a la derecha; aporta información de supervivencia. En datos multi-censurados, registrar por unidad si el tiempo es fallo, retirada, intervalo o fin de ensayo. La MLE usa densidad para fallos observados y supervivencia para censurados. El NIST Handbook advierte que la estimación gráfica puede ser rápida, mientras que MLE suele ser más precisa y flexible, pero con pocos fallos puede no ser estable. No afirmar una distribución por un gráfico lineal sin contraste.

#### 4. Experimento de resiliencia: no confundir rapidez con recuperación confiable

Definir tres relojes diferentes:
1. **Tiempo hasta disponibilidad mínima:** cuándo vuelve una función esencial bajo criterio de servicio.
2. **Tiempo hasta estado confiable:** cuándo se demuestra integridad, autenticidad, configuración, identidad y dependencias confiables.
3. **Tiempo hasta operación normal:** cuándo se retiran restricciones y el servicio vuelve a todos los niveles.

Un RTO cumplido no demuestra que se recuperó un estado confiable. Un RPO cumplido no demuestra que los datos restaurados sean correctos o que no incluyan una carga maliciosa. Definir también:
- punto de recuperación y procedencia de la copia;
- integridad y autenticidad de datos/configuración;
- estado de claves y secretos;
- revocación y rotación de credenciales;
- aislamiento del entorno de recuperación;
- reconstrucción de dependencias;
- pruebas funcionales y de seguridad;
- aprobación de retorno a servicio;
- rollback si falla la validación.

NIST SP 800-160 Vol. 2 Rev. 1 estructura resiliencia alrededor de anticipar, resistir, recuperar y adaptar. Sus técnicas no se aplican todas a la vez: el propio documento requiere selección y trade-offs según misión, riesgo, entorno técnico y amenazas. La prueba debe vincular cada técnica a un objetivo, un escenario y un resultado medible.

#### 5. Investigación falsable: protocolo completo

Pregunta: «¿La arquitectura A recupera un estado confiable más rápidamente y con menos fallos de integridad que la arquitectura B bajo pérdida/compromiso de identidad y configuración?»

- **Hipótesis nula H0:** no hay diferencia relevante en tiempo hasta estado confiable ni tasa de errores de integridad entre arquitecturas bajo el conjunto de escenarios y condiciones predefinidos.
- **Hipótesis alternativa H1:** existe diferencia según la métrica primaria definida.
- **Unidad experimental:** ejecución independiente de recuperación de un entorno aislado con snapshot y configuración conocida.
- **Variables independientes:** estrategia de aislamiento, fuente de identidad, validación de configuración, tratamiento de secretos.
- **Variables dependientes:** tiempo a disponibilidad mínima; tiempo a estado confiable; porcentaje de pruebas de integridad superadas; cambios no autorizados aceptados; pérdida de datos; cobertura de evidencia.
- **Controles:** tamaño del sistema, carga, versiones, topología, tipo de fallo, datos, hardware y operador.
- **Métrica primaria:** tiempo hasta estado confiable, no solo proceso iniciado o puerto abierto.
- **Métricas secundarias:** errores, pérdida de datos, desviación de configuración, accesos no autorizados y completitud de logs.
- **Diseño:** aleatorizar orden de escenarios, repetir por condiciones, separar conjunto de desarrollo y conjunto de evaluación, congelar versiones.
- **Análisis:** describir distribución, mediana/percentiles, intervalos, diferencias, sensibilidad a escenarios y valores atípicos. No usar promedio si la cola extrema es operacionalmente crítica.
- **Amenazas a validez:** simulación no representativa, selección de escenarios, aprendizaje del operador, instrumentación incompleta, dependencia entre ejecuciones y sesgo del autor.
- **Reproducibilidad:** publicar protocolo, semillas, versiones, scripts, datasets sintéticos, logs y criterios de exclusión.

No se ha ejecutado este experimento en este commit. La especificación no debe confundirse con resultados empíricos.


## L6. Análisis avanzado

### Conflicto 1: MFA y disponibilidad
MFA resistente a phishing puede reducir apropiación de cuentas, pero la pérdida del autenticador o un proveedor de identidad indisponible puede bloquear funciones críticas. Diseñar recuperación segura, cuentas de emergencia limitadas, múltiples rutas de autenticación y pruebas de revocación; las excepciones no deben convertirse en bypass permanente.

### Conflicto 2: telemetría y privacidad
Registrar prompts, tokens, eventos, identificadores y payloads facilita detección y forense, pero puede aumentar recolección de datos, exposición y retención. Minimizar, seudonimizar, segregar, limitar acceso, definir retención y preservar solo evidencia necesaria. La solución no es “loguear todo”.

### Conflicto 3: fail-safe y continuidad
Un estado fail-closed puede proteger integridad/confidencialidad, pero detener una función esencial. Un fail-open puede preservar disponibilidad y permitir abuso. La decisión depende del activo, consecuencia, modo degradado, safety y autoridad; no existe una regla universal.

### Conflicto 4: redundancia y causa común
Dos instancias redundantes no garantizan resiliencia si comparten región, proveedor, identidad, firmware, configuración o plano de control. Modelar causas comunes y dependencias correlacionadas.

### Conflicto 5: backup y recuperación
Una copia puede estar cifrada con una clave inaccesible, contener corrupción, depender de identidad comprometida o no incluir configuración/metadata. La recuperación exige restauración, validación, aislamiento y confianza en el entorno recuperado.

### Profundización L6 — Análisis integrado de trade-offs y decisiones de arquitectura

#### 1. Una decisión debe comparar consecuencias, no solo controles

Para cada alternativa, construir una tabla de decisión que incluya:
- objetivo de misión y propiedad prioritaria;
- escenarios que la alternativa mitiga;
- escenarios que no cubre;
- nuevo riesgo creado;
- impacto en otras propiedades;
- supuestos técnicos/organizativos;
- coste de ciclo de vida;
- reversibilidad y dependencia del proveedor;
- métrica de éxito;
- evidencia disponible;
- riesgo residual y autoridad de aceptación.

No elegir por número de controles ni por puntuación agregada sin sensibilidad. Si una alternativa mejora disponibilidad a costa de permitir operaciones no autorizadas, debe cuantificarse y decidirse explícitamente. Si un control de privacidad reduce telemetría, puede disminuir observabilidad; la respuesta profesional busca telemetría suficiente, selectiva y gobernada, no «todo» o «nada».

#### 2. Patrones de conflicto con análisis causal

**MFA y disponibilidad.** Riesgo de security: credenciales comprometidas. Riesgo de availability: proveedor de identidad, autenticador o canal de recuperación indisponible. Diseño: autenticadores múltiples con independencia real, recuperación con identidad reforzada, credenciales de emergencia limitadas, revocación probada, segregación de privilegios, operación local degradada cuando el análisis de misión lo justifique. Pruebas: IdP fuera de servicio, token revocado, dispositivo perdido, reloj desincronizado, cuenta de emergencia usada y posteriormente cerrada. Métricas: tasa de acceso indebido, tasa de bloqueo legítimo, tiempo de recuperación de identidad y porcentaje de excepciones revisadas. No medir solo adopción de MFA.

**Telemetría y privacidad.** Riesgo de seguridad: falta de evidencia para detectar/contener. Riesgo de privacidad: exceso de datos, asociación de eventos, retención y uso secundario. Diseño: separar evento técnico de identidad personal; minimizar campos; usar identificadores rotatorios cuando proceda; restringir acceso; aplicar retención diferenciada; proteger integridad; documentar finalidad; probar borrado en réplicas y exportaciones. Métricas: cobertura de detección relevante, porcentaje de eventos con datos innecesarios, tiempo de retención real, accesos a logs y borrado verificable. No afirmar que la seudonimización elimina el riesgo de reidentificación.

**Fail-open/fail-closed.** La decisión debe derivarse por función, consecuencia, modo y horizonte. Para cada pérdida de una dependencia, enumerar estados posibles: mantener operación limitada, detener una función, pasar a control local, requerir intervención, aislar un subsistema. Verificar transiciones y feedback. Un modo seguro debe definirse en el contexto físico y operacional, no en abstracto.

**Redundancia y diversidad.** Redundancia mejora tolerancia a fallos independientes; diversidad puede reducir causas comunes de diseño/implementación, pero introduce complejidad, interfaces, formación y costes de mantenimiento. Evaluar independencia causal, no solo marcas o regiones distintas. Validar el canal secundario y su proceso de mantenimiento.

**Backup y restauración.** Un backup útil requiere integridad, autenticidad, disponibilidad de claves, aislamiento frente al compromiso, coherencia transaccional, inventario de dependencias, restauración probada y autorización de retorno. El indicador «backup completado» solo demuestra que terminó un proceso de copia, no que los datos sean recuperables ni confiables.

#### 3. Regla de decisión multicriterio

Cuando no existe una unidad común legítima para convertir daños de seguridad, safety y privacidad en dinero, no sumarlos sin más. Aplicar primero restricciones no compensables (p. ej., límites legales, safety, derechos fundamentales y requisitos obligatorios); luego comparar alternativas dentro del espacio admisible mediante métricas, preferencias explícitas y sensibilidad. Si se usa un modelo ponderado, publicar pesos, justificación, quién los aprobó y cómo cambia el resultado al variar cada peso. Si el resultado cambia con pequeñas variaciones, la decisión es frágil y debe escalarse.


## L7. Perspectiva de seguridad

La unidad debe reconocer que una propiedad puede ser comprometida por adversario, error, accidente, fallo, proveedor o decisión organizativa. Construir para cada escenario:
1. propiedad afectada;
2. activo, persona o función impactada;
3. causa/evento y precondiciones;
4. barreras preventivas;
5. detección y evidencia;
6. respuesta y contención;
7. recuperación;
8. riesgo residual y decisión responsable.

No confundir control de seguridad con mitigación de safety o privacidad. Puede haber controles comunes, pero cada objetivo necesita análisis de eficacia propio.

### Profundización L7 — Construcción de evidencia y evaluación de competencia

#### 1. Qué demuestra cada clase de evidencia

- **Documentación:** demuestra que existe una especificación o procedimiento escrito; no demuestra que se implemente.
- **Inspección:** demuestra características observables del artefacto examinado; puede no cubrir comportamiento dinámico.
- **Prueba:** demuestra comportamiento bajo entradas, estado, configuración y entorno ensayados; no demuestra automáticamente comportamiento fuera de ese dominio.
- **Análisis:** deriva propiedades a partir de modelos y supuestos; su fuerza depende de la fidelidad del modelo.
- **Medición operacional:** aporta evidencia en uso real; puede sufrir sesgo de selección, cambios de carga y falta de control experimental.
- **Auditoría:** examina procesos y registros según criterios; no es por sí sola una prueba de seguridad o safety.
- **Evaluación independiente:** reduce conflicto de interés, pero no elimina error; requiere competencia, método y acceso a evidencia.

La evidencia debe ser apropiada al claim. Para un claim de disponibilidad, un test unitario no basta. Para un claim de privacidad, un pentest no basta. Para un claim de safety, un checklist de controles no basta.

#### 2. Argumento estructurado mínimo

Para cada propiedad crítica, registrar:
- claim superior;
- subclaims por función, interfaz, modo y escenario;
- argumento causal;
- evidencia directa/indirecta;
- supuestos;
- defeaters conocidos;
- incertidumbre;
- limitación de generalización;
- responsable de aceptación.

Un claim debe poder ser refutado por evidencia. «La solución es robusta» no es falsable. «Ante pérdida de la dependencia de identidad, el controlador local mantiene la función E dentro de límites y no acepta nuevas órdenes remotas no autorizadas durante H, verificado en escenarios S» sí puede ser probado.

#### 3. Evaluación avanzada de conocimiento

Una persona no demuestra competencia experta por memorizar definiciones ni por completar una plantilla. Debe:
1. explicar el fundamento y los límites del método;
2. detectar supuestos ocultos y datos incompatibles;
3. seleccionar el modelo correcto y justificar alternativas;
4. construir un análisis desde información incompleta sin inventar certeza;
5. derivar requisitos verificables;
6. anticipar efectos colaterales;
7. diseñar pruebas que puedan refutar su propia solución;
8. interpretar evidencia contraria;
9. comunicar riesgo residual y escalamiento;
10. mantener trazabilidad entre claim y evidencia.

La evaluación debe contener un caso nuevo que no sea copia de los ejemplos de enseñanza, datos con censura/ausencia/contradicción, al menos una dependencia común y un trade-off entre propiedades. El evaluado debe explicar qué no puede concluir. Dos evaluadores independientes deben puntuar con rúbrica calibrada; las discrepancias se documentan y resuelven con evidencia, no promediando opiniones sin análisis.


## L8. Investigación científica

Pregunta investigable: **¿qué arquitectura de controles permite mantener funciones críticas y minimizar efectos adversos sobre privacidad y seguridad durante fallos de identidad o telemetría?**

Diseño conceptual:
- Unidad de análisis: arquitectura de servicio multi-tenant simulada.
- Factores: estrategia de autenticación, modo fail-open/closed, minimización de logs, redundancia independiente.
- Resultados: acciones no autorizadas, indisponibilidad, exposición de datos, tiempo de recuperación y completitud de evidencia.
- Controles: carga, fallos inducidos, topología, versiones y perfiles de usuario.
- Amenazas a validez: simulación simplificada, dependencia entre fallos, representatividad del workload, sesgo de escenario y generalización.
- No presentar la hipótesis como resultado. La pregunta requiere protocolo y datos antes de cualquier conclusión empírica.

### Protocolo falsable propuesto (no ejecutado)

**Pregunta acotada:** en un servicio sintético con función local crítica, ¿una arquitectura con autorización local limitada y credenciales de corta duración preserva más tareas esenciales durante una partición del proveedor de identidad que una arquitectura central-only, sin elevar acciones no autorizadas ni ampliar innecesariamente los datos personales de telemetría?

**Hipótesis:**
- H0: la estrategia local limitada no mejora la proporción de tareas esenciales completadas durante fallos de identidad, o incrementa las acciones no autorizadas por encima del límite de aceptación definido por el propietario de la misión.
- H1: la estrategia local limitada aumenta la proporción de tareas esenciales completadas durante fallos de identidad, manteniendo acciones no autorizadas dentro del límite y sin aumentar la exposición de datos personales frente al baseline.

**Variables y operacionalización:**
- Factor principal: modo de autorización (central-only; autorización local limitada, temporal y revocable).
- Factores de estratificación: partición completa/parcial, token válido/expirado/revocado, desfase de reloj, carga, región disponible/no disponible.
- Outcomes separados: proporción de tareas esenciales completadas; número y tasa de acciones no autorizadas; tiempo hasta degradación/recuperación; cantidad y clases de atributos personales registrados; proporción de eventos requeridos para reconstrucción.
- Controles: misma versión de política, carga, dataset, semilla, reloj de referencia, topología y distribución de escenarios para los comparadores.
- Unidad experimental: ejecución independiente de un escenario con estado inicial restablecido.

**Diseño y análisis:**
1. Congelar baseline, hipótesis, escenarios, reglas de exclusión y criterios de parada antes de ejecutar.
2. Generar escenarios sintéticos con ground truth y partición de desarrollo/evaluación.
3. Calcular tamaño de muestra mediante análisis de potencia o justificar un estudio exploratorio si no hay estimación previa del efecto; no inventar n.
4. Ejecutar comparadores con semillas registradas y múltiples repeticiones; preservar datos brutos.
5. Reportar estimaciones por escenario, intervalos de incertidumbre, falsos positivos/negativos y resultados negativos; no colapsar outcomes en un score único.
6. Refutar H1 si no mejora el outcome primario o si se viola cualquier límite de seguridad, autorización o privacidad predefinido.
7. No extrapolar a sistemas OT/medicina/transporte reales: el modelo sintético solo respalda el alcance simulado.

**Estado:** pregunta e hipótesis propuestas; protocolo, datos, ejecución y análisis aún no realizados.

### Profundización L8 — Laboratorios y ejercicios de transferencia dentro del alcance existente

Los laboratorios de esta unidad deben producir artefactos verificables, no solo respuestas narrativas. Usar exclusivamente sistemas simulados o bancos autorizados cuando el caso pueda afectar seguridad física, privacidad o disponibilidad real.

**Laboratorio A — Fiabilidad con censura.** Dataset sintético con tiempo de fallo, observación censurada, condición de carga y modo de fallo. Entregables: diccionario de datos; política de censura; ajuste exponencial y Weibull; comparación de ajuste; intervalos; residuos; sensibilidad; conclusión y limitaciones. Criterio: el alumno no puede tratar censurados como fallos ni seleccionar distribución solo por R².

**Laboratorio B — Causa común y redundancia.** Arquitectura con dos regiones, un proveedor de identidad común, un KMS común y fallos independientes de aplicación. Entregables: diagrama de dependencias; árbol de fallos; conjuntos mínimos; modelo de causa común; comparación de caso independiente frente a CCF; análisis de cobertura; sensibilidad. Criterio: explicar por qué la redundancia aparente no es independencia.

**Laboratorio C — STPA de un servicio socio-técnico.** Sistema simulado de autorización de órdenes y operación local. Entregables: pérdidas, peligros, estructura de control, acciones de control, cuatro categorías UCA, escenarios causales, restricciones y trazabilidad a pruebas. Criterio: formular UCA contextualizadas, no enumerar fallos de componentes como sustituto.

**Laboratorio D — Ingeniería de privacidad.** Flujo sintético de conversaciones de soporte y analítica. Entregables: inventario de acciones de datos; población; propósitos; problemas para individuos; objetivos predictability/manageability/disassociability; requisitos; controles; pruebas de minimización, retención, borrado y uso secundario. Criterio: demostrar que cifrado no cubre por sí solo el riesgo de tratamiento.

**Laboratorio E — Assurance de recuperación.** Entorno aislado con backup, configuración, identidad y claves simuladas. Entregables: claim/subclaims; criterios de retorno; pruebas de integridad y revocación; tiempos hasta servicio y estado confiable; defeaters; evidencia. Criterio: no declarar éxito por restauración rápida si el estado no es confiable.

Cada laboratorio debe registrar versión de datos, semillas, entorno, dependencias, comandos, resultados, errores, reintentos, criterio de aceptación y revisión independiente. No generar ni registrar credenciales reales, datos personales reales ni instrucciones de operación sobre procesos físicos sin autorización.


## L9. Laboratorios y datasets

Diseñar un sistema sintético con portal de atención, servicio de identidad, base de datos de perfiles, telemetría y dos dependencias. Crear escenarios controlados: pérdida del IdP, expiración de token, corrupción de backup, log con dato personal, fallo de región y pérdida de proveedor.

Dataset mínimo: escenario, condición inicial, propiedad afectada, ground truth, impacto esperado, controles, salida correcta, riesgo residual y criterio de parada. Usar identidades y datos ficticios; particionar escenarios de desarrollo y evaluación para evitar memorización. La ejecución no está acreditada por este diseño.

## L10. Evaluación y benchmarks

Evaluar por propiedad y escenario; no crear un único score que oculte daños:
- Seguridad: tasa de acciones no autorizadas, bypass, cobertura de rutas y tiempo de detección.
- Safety: peligros no mitigados, violaciones de restricciones y suficiencia de barreras según método sectorial.
- Privacidad: minimización, retención, exposición, reidentificación y cumplimiento de finalidad en el modelo de datos.
- Confiabilidad: probabilidad de cumplir función bajo condiciones/horizonte definidos.
- Disponibilidad: SLO, downtime, degradación, latencia y población afectada.
- Resiliencia: funciones mantenidas, tiempo de recuperación, pérdida de datos, integridad restaurada y recurrencia.

Cada métrica debe declarar fórmula, unidad, denominador, ventana, datos, incertidumbre y exclusiones. Métricas de proceso no prueban outcomes; el uptime no prueba seguridad y el cifrado no prueba privacidad.

## L11. Conocimiento operativo y Skills

Skill candidata: `FOUNDATIONS.PROPERTY-TRADEOFF-ANALYSIS`.

Entradas: misión, sistema, stakeholders, activos, población, funciones críticas, requisitos, dependencias y restricciones.  
Salidas: matriz propiedad–escenario–requisito–control–métrica–evidencia; trade-offs; supuestos; riesgos residuales.  
Precondiciones: alcance y propietario definidos, datos sensibles minimizados, contexto sectorial conocido.  
Validaciones: requisitos verificables, métricas con denominador, conflictos analizados y límites declarados.  
Parada: falta de contexto safety/legal, ausencia de autoridad, sistema crítico fuera de alcance o datos personales reales no autorizados.  
Rollback: retirar recomendaciones no aprobadas y restaurar la versión anterior del diseño.  
Estado: especificación conceptual; no promovida ni ejecutada.

## L12. Trazabilidad y mantenimiento

Registrar fuente, edición, alcance leído, fecha, afirmaciones soportadas, subunidad, requisitos derivados, decisiones, revisión y cambios. Reabrir la unidad ante nuevas definiciones normativas, cambios sectoriales, incidentes, cambios de arquitectura o nuevos requisitos legales. La fuente NIST Glossary es un índice contextual, no una autoridad única para todos los sectores.

## Capacidad 1 — Enseñar

### Secuencia didáctica
1. Presentar un sistema de ejemplo: una clínica digital.
2. Identificar función crítica, datos personales, usuario autorizado, equipo médico y servicio de identidad.
3. Preguntar qué puede salir mal: robo de cuenta, dato excesivo, fallo del servicio, error de sensor, pérdida de backup.
4. Clasificar cada consecuencia por propiedad y explicar solapamientos.
5. Derivar requisitos y métricas para cada propiedad.
6. Comparar una solución que maximiza una propiedad y perjudica otra.

### Errores conceptuales frecuentes
- “Si los datos están cifrados, existe privacidad”: falso; el tratamiento puede ser excesivo o ilegítimo.
- “Si el sistema tiene 99,99% de uptime, es seguro”: falso; disponibilidad no mide autorización ni confidencialidad.
- “Safety es lo mismo que ciberseguridad”: falso; safety analiza peligros y daños, incluso accidentales.
- “Tener backups equivale a resiliencia”: falso; restauración, integridad, identidad y dependencias deben funcionar.
- “Confiabilidad alta implica seguridad alta”: falso; un sistema puede ejecutar de forma muy confiable una función insegura.

### Ejercicio guiado
Una plataforma de telemedicina cifra historiales y tiene 99,95% de disponibilidad, pero conserva datos indefinidamente y el proceso de recuperación de cuenta permite suplantar pacientes. Clasificar al menos tres propiedades afectadas, explicar por qué los controles existentes no bastan y proponer requisitos verificables.

## Capacidad 2 — Explicar

Explica por qué cada afirmación es incorrecta o incompleta:
1. “La confidencialidad protege automáticamente la privacidad”.
2. “La redundancia elimina el riesgo de indisponibilidad”.
3. “Un fail-closed siempre es la opción más segura”.
4. “La confiabilidad es una propiedad absoluta del producto”.

Respuesta razonada esperada: identificar el contexto omitido, la propiedad real, el supuesto oculto, el modo de fallo y la evidencia necesaria. La explicación debe distinguir concepto, mecanismo y decisión contextual.

## Capacidad 3 — Analizar

**Caso nuevo:** una empresa de energía instala un portal remoto para mantenimiento. El portal requiere MFA, almacena grabaciones de sesiones, replica datos en dos regiones y depende de un proveedor de identidad común. Durante una caída regional, el acceso de mantenimiento se bloquea; un administrador propone desactivar MFA y conservar todas las grabaciones para facilitar auditoría.

Análisis exigido:
- Activos, misión y población afectados.
- Propiedades en conflicto: seguridad, safety, privacidad, disponibilidad, confiabilidad y resiliencia.
- Dependencia común entre regiones.
- Riesgos de desactivar MFA y de almacenar grabaciones sin límites.
- Opciones de modo degradado, acceso de emergencia y aprobación.
- Métricas y evidencia para comparar alternativas.
- Condiciones que obligarían a detener la intervención.

No se acepta una respuesta de “activar/desactivar MFA”; debe modelar la función y sus consecuencias.

## Capacidad 4 — Diseñar

Diseñar una arquitectura conceptual de acceso remoto de mantenimiento para un entorno de criticidad elevada:
- Identidades nominales, MFA resistente a phishing y autorización por función/activo/tiempo.
- Acceso de emergencia separado, temporal, auditado y con doble aprobación cuando proceda.
- Plano de identidad redundante o procedimiento degradado con límites explícitos.
- Telemetría minimizada, retención definida y protección de evidencia.
- Segmentación entre portal y redes de control.
- Controles de safety aprobados por ingeniería responsable; no permitir que el portal sea la única barrera de seguridad funcional.
- Recuperación de identidad, claves, configuración y registros.
- Pruebas estáticas de acceso permitido/denegado, pérdida de IdP, expiración, revocación, región caída y recuperación.
- Trade-off documentado, owner y riesgo residual.

Entregables: diagrama de contexto, DFD, flujo de autorización, matriz de requisitos, análisis de modos de fallo, plan de verificación, RTO/RPO propuestos y argumento de assurance.

## Rúbrica de evaluación de esta unidad

| Dimensión | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Enseñar | Ausente | Enumera | Explica caso común | Secuencia didáctica y corrige errores | Enseña transferencia a casos nuevos |
| Explicar | Incorrecto | Definiciones sueltas | Conceptos básicos | Mecanismos y supuestos | Explicación rigurosa con límites y contraejemplos |
| Analizar | No analiza | Opinión | Caso simple | Trade-offs, dependencias e incertidumbre | Caso nuevo complejo con alternativas y sensibilidad |
| Diseñar | No propone | Lista controles | Diseño parcial | Requisitos, arquitectura, verificación y residual | Diseño coherente, robusto, revisable y con assurance |
| Fuentes | Sin procedencia | Referencias vagas | Fuentes identificadas | Alcance leído y afirmaciones trazables | Lectura crítica contrastada y revisión independiente |

**Umbral:** mínimo 3 en cada dimensión para cierre interno de la unidad; 4 y revisión independiente para sostener afirmación de dominio experto. La unidad permanece abierta hasta administrar la evaluación, revisar fuentes críticas y cerrar no conformidades.

### Profundización L9 — Trazabilidad técnica de fuentes primarias consultadas

La revisión dirigida de esta iteración inspeccionó el texto completo disponible de NIST SP 800-160 Vol. 1 Rev. 1 (195 páginas), NIST SP 800-160 Vol. 2 Rev. 1 (310 páginas) y NISTIR 8062 (49 páginas), además de secciones del NIST/SEMATECH Engineering Statistics Handbook, el NASA Fault Tree Handbook with Aerospace Applications y el STPA Handbook del MIT. «Inspeccionó» significa consulta de texto/PDF y secciones pertinentes, no una revisión normativa integral por especialistas ni una lectura exhaustiva de cada referencia citada dentro de esos documentos.

Referencias técnicas incorporadas a esta profundización:

- Ross, R., Winstead, M. & McEvilley, M. (2022). *Engineering Trustworthy Secure Systems*. NIST SP 800-160 Vol. 1 Rev. 1. Capítulos 2–4; apéndices C–F sobre requisitos, diseño, principios y assurance; apéndices G–I sobre procesos de ciclo de vida, técnicos y de gestión. DOI: https://doi.org/10.6028/NIST.SP.800-160v1r1
- Ross, R. et al. (2021). *Developing Cyber-Resilient Systems: A Systems Security Engineering Approach*. NIST SP 800-160 Vol. 2 Rev. 1. Secciones 2.1–2.3 y capítulo 3 sobre constructs, técnicas, trade-offs y selección. DOI: https://doi.org/10.6028/NIST.SP.800-160v2r1
- Brooks, S. et al. (2017). *An Introduction to Privacy Engineering and Risk Management in Federal Systems*. NISTIR 8062. Secciones 2–3 y modelo de riesgo de privacidad. DOI: https://doi.org/10.6028/NIST.IR.8062
- NIST/SEMATECH. *Engineering Statistics Handbook*, capítulo 8: Assessing Product Reliability, en particular 8.3 (planificación de pruebas) y 8.4.1 (estimación con datos censurados/MLE). https://www.itl.nist.gov/div898/handbook/apr/apr.htm
- NASA. *Fault Tree Handbook with Aerospace Applications*, Version 1.1. Secciones sobre cuantificación, cobertura y fallos de causa común. https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Fault%20Tree%20Handbook_NASA.pdf
- MIT Partnership for Systems Approaches to Safety and Security. *STPA Handbook (MIT-STAMP-001)*. Proceso STPA, estructura de control, UCA, escenarios causales y trazabilidad. https://psas.mit.edu/handbooks
- NIST Privacy Framework 1.1, Appendix D, prácticas de gestión de riesgo y relación entre objetivos de ingeniería de privacidad y funciones Core. https://www.nist.gov/privacy-framework/privacy-framework/appendix-d

**Precisión de estado:** los documentos NIST se consultaron en sus PDF oficiales; las fuentes NASA, MIT y NIST Handbook se consultaron en secciones relevantes. No se declara lectura completa de normas ISO/IEC de acceso restringido. No se declara validación jurídica colombiana, ensayo en sistema real, estudio empírico ejecutado ni aprobación por especialistas externos. Las ampliaciones son material técnico y pedagógico para revisión; no elevan por sí mismas la madurez. El estado vigente se determina en la auditoría de evidencia más reciente.


## Fuentes y estado de revisión

El estado de lectura es específico de cada documento y de las secciones indicadas. Una ficha oficial, un abstract o una revisión selectiva no equivalen a lectura integral ni permiten afirmar conformidad con cláusulas.

1. **NIST SP 800-160 Vol. 1 Rev. 1 (2022).** Publicación final y PDF oficial verificados. Revisión selectiva registrada en el catálogo: conceptos de seguridad y seguridad adecuada, confianza composicional, protección continua, assurance y procesos técnicos/de gestión. En esta auditoría se contrastaron además en el PDF oficial las definiciones de *security* y *safety* del glosario y el concepto de *adequately secure*. No es lectura lineal integral. https://doi.org/10.6028/NIST.SP.800-160v1r1
2. **NIST SP 800-160 Vol. 2 Rev. 1 (2021).** Publicación final y PDF oficial verificados. Revisión dirigida de constructos de resiliencia, análisis de conflictos/sinergias, proceso analítico y apéndices D/E, según los registros de revisión por ciclo. No es lectura lineal integral. https://doi.org/10.6028/NIST.SP.800-160v2r1
3. **NISTIR 8062 (2017).** Revisión selectiva del Executive Summary, §2.1, §3.1.1, §3.2 y §3.2.2: diferencia entre riesgo de seguridad y privacidad, objetivos de ingeniería de privacidad y acciones problemáticas de datos/contexto. No es lectura integral ni norma legal colombiana. https://doi.org/10.6028/NIST.IR.8062
4. **NIST Privacy Framework 1.1 final (CSWP 40, 2026-12-08).** Se verificaron ficha oficial, abstract, portal y páginas iniciales del Core; no se declara lectura integral del framework/Core. La versión 1.1 IPD de 2025 y PF 1.0 de 2020 se conservan solo como antecedentes históricos, no como versión vigente. Es una herramienta voluntaria, no ley ni certificación. https://doi.org/10.6028/NIST.CSWP.40
5. **NIST SP 800-30 Rev. 1 (2012).** Página oficial, abstract y secciones seleccionadas sobre framing, amenazas/eventos, vulnerabilidades/condiciones predisponentes, probabilidad, impacto e incertidumbre, según el registro de revisión. Lectura completa y contraste independiente pendientes. https://doi.org/10.6028/NIST.SP.800-30r1
6. **IEC 60300-1:2024.** Solo metadatos y abstract oficiales verificados: alcance de gestión de dependability a lo largo del ciclo de vida. El texto normativo completo no fue inspeccionado; por ello, las definiciones y la taxonomía detallada de atributos en este módulo se marcan como provisionales hasta completar esa lectura. https://webstore.iec.ch/en/publication/66489
7. **ISO/IEC 25010:2023.** Solo metadatos y abstract oficiales verificados: modelo de calidad de producto ICT/software con nueve características. Texto completo no inspeccionado; no se usa como sustituto de una metodología completa de dependability o safety. https://www.iso.org/standard/78176.html
8. **ISO 14971:2019.** Metadatos y alcance oficiales verificados; ISO confirma revisión/continuidad en 2025. Texto normativo completo no inspeccionado. Aplicación limitada a dispositivos médicos y al contexto regulatorio pertinente. https://www.iso.org/standard/14971
9. **Normas sectoriales de safety/reliability.** El estado de IEC 61508-1:2010 y su pre-release 2026, ISO 26262:2018 y su DIS, IEC 62304:2006+Amd 1:2015, FAA AC 20-115D y ISO 22301:2019+Amd 1:2024 se documenta en el [contraste sectorial](../FND_01_01_SECTORIAL_SAFETY_RELIABILITY_CROSSWALK_2026-12-10.md). La verificación realizada se limita a páginas oficiales de alcance/estado; no es lectura integral de esas normas ni evaluación de conformidad.
10. **NIST SP 800-37 Rev. 2 y SP 800-53 Rev. 5.** Referencias complementarias para gestión de riesgo/controles; la revisión de sus secciones y la correspondencia exacta con cada afirmación deben mantenerse en el registro de fuentes. La selección de controles no prueba implementación ni eficacia.

**Regla de trazabilidad:** cuando una definición dependa de una norma cuyo texto completo no se haya revisado, presentarla como definición operacional de trabajo y no como cita normativa. Para cerrar esa brecha se requiere registrar edición, cláusula/página, texto consultado, interpretación, límites y revisión independiente.

**Limitación:** no se revisaron integralmente las normas sectoriales ni el marco legal colombiano aplicable a un sistema concreto. No declarar conformidad legal, safety ni certificación. No se realizaron experimentos ni pruebas de sistemas reales.

## Historial de versión — NIST Privacy Framework 1.1

La publicación del 14 de abril de 2025 fue el *Initial Public Draft* (IPD), no la versión vigente actual. NIST publicó la versión final de Privacy Framework 1.1 el 8 de diciembre de 2026 como CSWP 40; por tanto, PF 1.1 final es la versión vigente consultada y PF 1.0 queda como antecedente histórico. La referencia al IPD se conserva únicamente para documentar la evolución y no debe citarse como estado actual.

En el IPD de 2025 se describían la alineación con CSF 2.0 y el tratamiento de riesgos de privacidad asociados a IA. Para afirmaciones normativas actuales deben consultarse la publicación final y su Core, no extrapolar sin contraste el texto del borrador. La revisión documentada en este módulo de PF 1.1 final se limitó a metadatos, abstract, portal oficial y páginas iniciales del Core; no equivale a lectura integral. El marco es voluntario, no es ley ni certificación, y no sustituye obligaciones legales locales.

Fuentes primarias:
- NIST CSWP 40, *NIST Privacy Framework 1.1*, final, 2026-12-08: https://doi.org/10.6028/NIST.CSWP.40
- Registro oficial de la versión final e historial de publicación: https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final
- NIST CSWP 40 IPD, 2025-04-14, conservado como antecedente histórico: https://doi.org/10.6028/NIST.CSWP.40.ipd

Estado: revisión selectiva de la versión final, no lectura integral ni revisión legal colombiana.


## Análisis preliminar de aplicabilidad colombiana

El mapeo condicional de Ley 1581/2012 y, cuando corresponda, Decreto 1575/2007 y Resolución 2115/2007 se documenta en [COLOMBIA_APPLICABILITY_FND_01_01_2026-11-19.md](../COLOMBIA_APPLICABILITY_FND_01_01_2026-11-19.md). La aplicabilidad depende del tratamiento real de datos y de que el proceso esté dentro del ámbito de agua para consumo humano. No es concepto jurídico ni norma general de seguridad funcional. La brecha de safety sectorial y revisión legal independiente permanece abierta.


Soluciones modelo ampliadas para las cuatro capacidades: [FND-01-01_CAPABILITY_WORKED_SOLUTIONS_V1.md](FND-01-01_CAPABILITY_WORKED_SOLUTIONS_V1.md). Estas soluciones son material de referencia para evaluación ciega, no respuestas de un candidato ni prueba de competencia.


## Control de versión de evaluación

La V1 de evaluación en frío queda supersedida: sus ponderaciones sumaban 110 puntos. La V2 corrige los pesos a 100 puntos, añade variantes de transferencia y se acompaña de un protocolo de doble calificación ciega. Ninguna versión se ha administrado; la no conformidad de evaluación sigue abierta.


## Síntesis de fuentes primarias y guía de evaluación V2

La revisión dirigida ampliada de NIST SP 800-160 Vol. 1 Rev. 1, Vol. 2 Rev. 1 y NISTIR 8062 se documenta en [FND_01_01_PRIMARY_SOURCE_SYNTHESIS_2026-11-19.md](../FND_01_01_PRIMARY_SOURCE_SYNTHESIS_2026-11-19.md). Se inspeccionaron secciones sobre propiedades emergentes, confianza composicional, assurance, resiliencia y riesgo de privacidad. Esta revisión mejora el soporte de las afirmaciones, pero no es lectura lineal integral ni revisión de todas las referencias.

La guía reservada de corrección [FND-01-01_ASSESSOR_GUIDE_V2.md](FND-01-01_ASSESSOR_GUIDE_V2.md) complementa el instrumento V2 con anclas por bloque, respuestas mínimas esperadas por variante, criterios de fallas críticas, hoja de puntuación y adjudicación. No debe entregarse al candidato. No es una validación psicométrica ni reemplaza el pilotaje y la doble evaluación independiente.


## Integración de ingeniería basada en la revisión primaria NIST SP 800-160 — ciclo 3 y 4

Esta sección integra hallazgos de las revisiones dirigidas:
- [Proceso analítico de resiliencia — Vol. 2 Rev. 1, ciclo 3](../FND_01_01_NIST_800_160V2_ANALYTIC_PROCESS_REVIEW_CYCLE3_2026-12-10.md).
- [Ciclo de vida, decisión y assurance — Vol. 1 Rev. 1, ciclo 4](../FND_01_01_NIST_800_160V1_LIFECYCLE_DECISION_ASSURANCE_REVIEW_CYCLE4_2026-12-10.md).

**No equivale a lectura integral de los dos volúmenes.** Las referencias a secciones y páginas deben conservarse y las brechas de lectura completa continúan abiertas.

### Del problema de misión a la decisión de ingeniería

El razonamiento debe seguir una secuencia trazable, adaptable e iterativa:

1. **Definir el problema/oportunidad:** misión, stakeholders, pérdidas/daños, necesidades de protección, restricciones y tolerancias relevantes.
2. **Construir contexto:** arquitectura, interfaces, administración, mantenimiento, dependencias, sistemas de apoyo, operación normal/degradada y variación temporal.
3. **Definir requisitos:** convertir necesidades en funciones, restricciones, medidas de desempeño y assurance; cubrir estados, modos y transiciones.
4. **Establecer línea base:** distinguir capacidad documentada de capacidad demostrada mediante pruebas, ejercicios, incidentes y evaluaciones.
5. **Analizar sistema y escenarios:** recursos críticos, puntos únicos, concentración, fragilidad, superficie de ataque y eventos adversariales/no adversariales.
6. **Derivar oportunidades:** enlazar escenario, recurso, objetivo prioritario, técnica/enfoque, elemento arquitectónico y efecto esperado.
7. **Comparar alternativas:** considerar soluciones técnicas, procedimentales e híbridas; evaluar sinergias, conflictos, efectos secundarios, costo, rendimiento y riesgo programático.
8. **Verificar:** obtener evidencia objetiva de cumplimiento de requisitos especificados y registrar anomalías/cobertura.
9. **Validar:** demostrar que el sistema en uso satisface objetivos de misión y necesidades de stakeholders en el entorno previsto.
10. **Operar y mantener:** definir modos normales, degradados y de contingencia; personal competente; transición a mantenimiento; rollback, restauración y reaceptación.
11. **Gestionar decisión y riesgo:** conservar autoridad, criterios, umbrales, rationale, supuestos, riesgo residual y monitorización continua.

La secuencia no debe interpretarse como cascada rígida: el análisis se revisa cuando cambian misión, arquitectura, operación, dependencias, proveedores o amenazas.

### Línea base: presencia no es eficacia

Para cada capacidad declarada, separar al menos:
- **Documentada:** aparece en política, arquitectura, inventario o procedimiento.
- **Implementada:** existe en el entorno y su configuración se ha inspeccionado.
- **Verificada:** se ha comprobado contra un requisito definido.
- **Validada:** contribuye a la necesidad de stakeholders en el contexto de uso previsto.
- **Sostenida:** permanece eficaz durante operación, mantenimiento y cambios.

No elevar una capacidad a “demostrada” por una declaración, una captura o la existencia de una herramienta. La evidencia debe identificar alcance, fecha, entorno, criterio, entradas, resultados, anomalías y límites.

### Conflictos y efectos colaterales

Toda alternativa debe registrar:
- qué objetivo mejora y cuál podría degradar;
- qué función crítica puede quedar bloqueada;
- qué dependencias nuevas introduce;
- qué condiciones hacen fallar la alternativa;
- cómo se entra/sale de modo degradado;
- quién tiene autoridad para aceptar el riesgo residual;
- qué evidencia haría revertir o reconsiderar la decisión.

Un control de autenticación puede elevar la protección frente a abuso y a la vez afectar disponibilidad si depende de un único proveedor. Una redundancia puede mejorar tolerancia a fallo individual y mantener un punto común de fallo. Un mecanismo de recuperación puede restaurar servicio sin restaurar integridad o confianza. Estas interacciones deben probarse, no resolverse con slogans.

### Verificación frente a validación: regla de evaluación

- **Verificación:** ¿el artefacto cumple los requisitos especificados?
- **Validación:** ¿el sistema satisface las necesidades y objetivos de stakeholders en el entorno de uso previsto?

Un conjunto de pruebas unitarias exitosas no demuestra por sí solo que la arquitectura satisface la misión. Una prueba de aceptación tampoco prueba propiedades que no estén incluidas en sus criterios. La evaluación debe mostrar el vínculo entre necesidad, requisito, método, resultado y decisión.

### Estado de evidencia

La integración conceptual se ha añadido al borrador curricular. No se han ejecutado las pruebas T-13 a T-27 de la matriz, no se ha administrado la evaluación fría V2 y no existe todavía validación por dos evaluadores independientes. En el corte de ese ciclo, FND-01.01 estaba en T0/O0; este es un estado histórico y no el dictamen vigente.


## Constructos de resiliencia y mapeo de controles — revisión primaria ciclo 5

Revisión dirigida de [NIST SP 800-160 Vol. 2 Rev. 1, Appendix D y E](../FND_01_01_NIST_800_160V2_CONSTRUCTS_CONTROLS_REVIEW_CYCLE5_2026-12-10.md). No equivale a lectura exhaustiva de todas las tablas ni a validación externa.

La unidad debe distinguir:
- **Meta:** dirección general vinculada a estrategia de riesgo (anticipar, resistir, recuperar, adaptar).
- **Objetivo/subobjetivo:** resultado de resiliencia que debe contextualizarse y traducirse en capacidades y métricas.
- **Principio de diseño:** orientación para decisiones estratégicas o estructurales.
- **Técnica:** clase de tecnologías, procesos o prácticas que proveen capacidades.
- **Enfoque:** subconjunto de tecnologías/procesos que explica cómo se implementa una técnica.
- **Control:** salvaguarda concreta seleccionada y adaptada al sistema.
- **Implementación/evidencia:** configuración real, operación observada y resultados de pruebas.

Las interacciones entre técnicas se deben analizar con la semántica de la Tabla D-3: apoyo (S), dependencia (D), uso opcional que amplía opciones (U) y conflicto/complicación (C). Estas marcas no son probabilidades, magnitudes ni relaciones necesariamente simétricas. Las tablas de enfoques son representativas, no exhaustivas.

Appendix E no clasifica un control como resiliencia por pertenecer a una familia determinada. Exige analizar si el control se relaciona con técnicas o enfoques de resiliencia y distinguirlo de medidas de seguridad convencional o continuidad ante amenazas no adversariales. El mapeo E-1 puede relacionar un control con varias técnicas y prioriza la relación más fuerte; no constituye equivalencia normativa ni prueba de eficacia. Cuando se selecciona una mejora de control, se debe registrar también el control base padre y verificar el catálogo vigente.

**Regla docente:** no aceptar como respuesta “tenemos el control X”. Exigir el objetivo de misión, escenario, técnica, enfoque, requisito, ubicación arquitectónica, dependencias, tailoring, criterio de eficacia y evidencia original. Separar existencia, configuración, operación y eficacia.

La revisión también refuerza que algunas técnicas pueden contribuir a la resiliencia sin detección previa del adversario; por tanto, el diseño no puede depender exclusivamente de identificar la intrusión antes de preservar funciones críticas.

**Trazabilidad añadida:** C-28 a C-34, R-28 a R-34, T-28 a T-34 y E-28 a E-34 en la matriz maestra. Todas las pruebas permanecen proposed_not_executed. En el corte de ese ciclo, FND-01.01 estaba en T0/O0; este es un estado histórico y no el dictamen vigente.


## Revisión estática experta y remediación — ciclo 6

### Hallazgos y correcciones de precisión

1. **Safety no equivale a functional safety.** En esta unidad, safety se usa para el dominio general de peligros/daños; functional safety se presenta como una parte específica de safety relacionada con sistemas E/E/PE y sus funciones de seguridad. La ciberseguridad puede contribuir a safety, pero no la sustituye.
2. **Confiabilidad, disponibilidad y dependability no son sinónimos.** Reliability trata la continuidad del cumplimiento de una función bajo condiciones y horizonte definidos. Availability trata la disponibilidad/utilizabilidad en un instante o intervalo. Dependability es un término paraguas cuyo alcance depende de la fuente; no debe usarse como traducción intercambiable de reliability.
3. **Modelos cuantitativos condicionados.** La función exponencial `R(t) = exp(-λt)` solo se utiliza bajo hipótesis de tasa de fallo constante y modelo exponencial. La disponibilidad simplificada usa tiempos medios de operación y reparación con definiciones consistentes; no debe aplicarse a topologías complejas sin modelar dependencias, cobertura de conmutación, mantenimiento y fallos comunes.
4. **Pérdida esperada.** La suma `E[L | C,T] = Σi Pr(Si | C,T) · Li` solo es válida para escenarios (S_i) mutuamente excluyentes y exhaustivos en el espacio de análisis, con pérdidas comparables y probabilidades condicionadas defendibles. No representa por sí sola colas, distribución de pérdidas, incertidumbre epistémica, derechos o impactos no monetizables.
5. **Actualización de privacidad.** PF 1.1 final se publicó el 2026-12-08. PF 1.0 se conserva como antecedente; NISTIR 8062 se mantiene como fuente técnica independiente para objetivos de ingeniería de privacidad. No se atribuye la taxonomía de NISTIR 8062 a PF 1.1.
6. **Pruebas del modelo.** Se incorpora LAB-FND-08A para probar aritmética de confiabilidad/disponibilidad bajo supuestos explícitos. El laboratorio no demuestra que los supuestos se cumplan en un sistema real ni valida safety, confiabilidad empírica o resiliencia operacional.

### Protocolo mínimo de análisis de un resultado cuantitativo

Todo resultado debe registrar: variable de entrada, unidad, ventana, población, definición operacional, topología, distribución asumida, independencia/correlación, tratamiento de mantenimiento y degradación, datos faltantes, sensibilidad y decisión que se pretende apoyar. Si alguno de estos elementos no está disponible, el resultado debe etiquetarse como ilustrativo y no como estimación del sistema real.

### Extensión cuantitativa: causa común y conmutación imperfecta

El modelo de disponibilidad paralela independiente es insuficiente cuando los canales comparten energía, identidad, administración, configuración, proveedor, ambiente o una misma acción de mantenimiento. Para mostrar el efecto de una causa común se incorpora un evento Bernoulli común con indisponibilidad \(Q_{cc}\), que deshabilita todos los canales modelados. Condicionado a que ese evento no ocurra, se supone independencia entre fallos individuales:

\[
A_{sys}=(1-Q_{cc})\left(1-\prod_i(1-A_i)\right)
\]

Para un esquema standby bajo demanda, con disponibilidad primaria \(A_p\), disponibilidad del standby \(A_s\), cobertura de transferencia \(C\) y el mismo evento común:

\[
A_{sys}=(1-Q_{cc})\left[A_p+(1-A_p)A_sC\right]
\]

Las disponibilidades de componentes se interpretan condicionadas a la ausencia del evento común; no deben incorporar ya el mismo riesgo común. \(C\) representa la probabilidad de transferencia exitosa cuando se demanda, no la disponibilidad del mecanismo de conmutación en cualquier instante.

El laboratorio LAB-FND-08A ejecuta ambos modelos, valida entradas y fronteras, comprueba monotonía y genera una sensibilidad determinista. En el ejemplo de dos canales con disponibilidad condicional 0,99 cada uno, un evento común con indisponibilidad 0,01 reduce la disponibilidad paralela de 0,9999 a 0,989901. En standby con los mismos valores, cobertura 0,90 y evento común 0,01, el resultado ilustrativo es 0,9889209.

Estos resultados no son datos empíricos. El modelo no representa reparación/mantenimiento, degradación parcial, detección imperfecta, carga compartida, dependencias temporales ni incertidumbre estadística. La sensibilidad determinista no equivale a un intervalo de confianza. No utilizar estas fórmulas como estimación de un sistema real ni como evidencia de safety sin justificar estructura, datos, frontera y supuestos en el contexto aplicable.

### Modelo integrado: propiedades emergentes, riesgo multidimensional y privacidad

#### 1. Propiedades emergentes y composición

Security, safety, reliability, resilience, availability y maintainability no se demuestran sumando controles o puntuaciones de componentes. NIST SP 800-160 Vol. 1 Rev. 1 trata estas propiedades como emergentes del sistema y exige evaluar la composición de elementos e interacciones. La confianza de cada componente no permite inferir automáticamente la confianza del agregado: el argumento debe cubrir el sistema y la función como conjunto (Appendix E.7, compositional trustworthiness).

Consecuencias de ingeniería:
- definir la frontera del sistema, misión, funciones y condiciones de operación;
- identificar dependencias técnicas, humanas, organizacionales y de proveedores;
- modelar interfaces, modos, estados y transiciones;
- identificar dependencias comunes y propagación de fallos;
- demostrar los claims a nivel de la función de sistema, no solo por controles aislados;
- conservar supuestos, derrotadores, incertidumbre y evidencia.

NIST SP 800-160 Vol. 1 Rev. 1 también exige contemplar estados seguros, inseguros e indeterminados, además de transiciones de recuperación. Un estado desconocido no debe tratarse automáticamente como seguro. La recuperación debe volver a un estado confiable mediante evidencia y autoridad pertinentes; no basta con que el servicio vuelva a responder.

#### 2. Riesgo multidimensional y dependencias

El riesgo de un sistema puede requerir una representación vectorial cuando los impactos tienen naturalezas distintas. NIST SP 800-30 Rev. 1 admite representar riesgo como un valor o como un vector de valores, manteniendo separados tipos de impacto distintos. También indica que la agregación debe considerar relaciones, acoplamiento y correlación entre riesgos, especialmente cuando varios eventos ocurren concurrentemente o se repiten.

Para FND-01.01, un vector ilustrativo puede ser:

\[
\mathbf{R}=(R_{safety},R_{security},R_{privacy},R_{reliability},R_{availability},R_{mission})
\]

No sumar automáticamente sus componentes. Solo se puede construir un indicador agregado si existen unidades, horizonte, población, reglas de normalización, preferencias/ponderaciones legítimas y criterio de decisión explícitos. La ponderación no elimina derechos, límites de safety ni impactos no monetizables.

La incertidumbre debe registrarse como parte del resultado. Puede proceder de datos históricos poco representativos, conocimiento incompleto de amenazas, vulnerabilidades no descubiertas, dependencias no reconocidas o de la fase del ciclo de vida. Cuando la evidencia no justifica un valor puntual, utilizar rangos, escenarios o una representación cualitativa; no ocultar la incertidumbre detrás de un decimal. La sensibilidad determinista del LAB-FND-08A muestra cómo cambian resultados bajo parámetros alternativos, pero no constituye un intervalo de confianza ni cuantifica por sí sola incertidumbre epistémica.

#### 3. Ingeniería de privacidad: acción de datos, individuo y contexto

NISTIR 8062 es un informe introductorio de ingeniería de privacidad para sistemas federales de EE. UU.; no es legislación colombiana ni una norma de conformidad. Su modelo es útil para distinguir riesgo de privacidad de riesgo de seguridad:

- Identificar cada acción de datos: recopilar, conservar, registrar, analizar, inferir, combinar, divulgar, transferir o eliminar información personal.
- Determinar si la acción puede convertirse en problemática para individuos.
- Evaluar la probabilidad en el contexto de uso y las percepciones/intereses de las personas.
- Evaluar el impacto sobre individuos, no solo el costo para la organización.
- Considerar las salvaguardas y la finalidad, proporcionalidad, calidad y retención.

La privacidad puede verse afectada por procesamiento autorizado. Por tanto, control de acceso, cifrado y ausencia de brechas no demuestran por sí solos privacidad adecuada. NISTIR 8062 propone los objetivos de predictability, manageability y disassociability; este último aborda exposiciones de identidad o actividad incluso dentro de un perímetro autorizado. No atribuir esos objetivos a NIST Privacy Framework 1.1: son constructos de NISTIR 8062.

**Ejemplo de análisis:** un sistema registra identificadores de operadores para seguridad operacional. Aunque solo personal autorizado consulta los registros, la retención indefinida, la reutilización para medir productividad o la vinculación con patrones de presencia pueden generar problemas de privacidad. El análisis debe registrar finalidad, base jurídica aplicable, minimización, granularidad, retención, acceso, contexto y efecto sobre las personas. La decisión jurídica depende de jurisdicción y actividad concretas.

#### 4. Plantilla mínima de argumento integrado

Para cada decisión relevante, registrar:

| Elemento | Pregunta de control |
|---|---|
| Claim | ¿Qué propiedad o resultado del sistema se afirma? |
| Contexto | ¿Para qué misión, función, población, horizonte y condiciones? |
| Argumento | ¿Por qué la arquitectura y sus interacciones sostienen el claim? |
| Evidencia | ¿Qué análisis, inspección, demostración o prueba lo respalda? |
| Supuestos | ¿Qué debe ser cierto para que el argumento se sostenga? |
| Derrotadores | ¿Qué evidencia refutaría el claim o cambiaría la decisión? |
| Incertidumbre | ¿Qué no se conoce y cómo afecta la conclusión? |
| Riesgo residual | ¿Quién tiene autoridad para aceptarlo y con qué criterio? |

Este esquema impide confundir presencia de controles con demostración de una propiedad emergente y obliga a conectar seguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia con las consecuencias de la misión.

### Investigación: requisitos mínimos para convertir la pregunta en estudio

Antes de recolectar resultados, el estudio debe:
- fijar una pregunta acotada y una hipótesis falsable o justificar diseño exploratorio;
- definir la unidad de análisis y el marco de escenarios;
- operacionalizar cada factor (p. ej., dependencia común presente/ausente, política de autenticación, retención de logs);
- definir outcomes separados por propiedad, con denominador, ventana y reglas de cálculo;
- especificar baseline, comparadores, semillas, repeticiones, datos sintéticos, criterios de exclusión y amenazas a validez;
- definir de antemano qué observación refuta la hipótesis y qué decisión no puede derivarse del experimento;
- conservar protocolo, código, dataset, hashes y resultados brutos saneados.

La pregunta de L8 sigue siendo propuesta; no se presenta como resultado de investigación. No se ha realizado análisis estadístico ni estudio empírico.

### Alcance de las pruebas existentes

Los diez laboratorios documentados (LAB-FND-01A a LAB-FND-10A) combinan prototipos deterministas y un ejemplo de referencia publicado por NIST. LAB-FND-10A reproduce una estimación MLE con censura derecha; no convierte el conjunto publicado en datos de campo de CYBER_AI ni sustituye el diagnóstico estadístico completo. Los laboratorios verifican el comportamiento de los métodos implementados, pero no constituyen por sí mismos evidencia directa de que el estudiante domina esta unidad. Las cuatro capacidades siguen requiriendo evaluación en frío de un candidato y revisión independiente.

### Estado de cierre

Las correcciones documentales de notación, taxonomía safety/functional safety y actualización de PF 1.1 quedan aplicadas en este ciclo. Permanecen abiertas la lectura profunda de fuentes sectoriales primarias, la validación de cada afirmación de la matriz, la evaluación fría administrada, la doble calificación independiente y la revisión disciplinar externa. **No se asigna T4 ni se cambia la madurez teórica/operativa por esta corrección estática.**


## Definiciones y dependability — revisión primaria ciclo 7

Revisión dirigida de [NIST SP 800-160 Vol. 1 Rev. 1, NIST SP 800-30 Rev. 1, NISTIR 8062, IEC 60300-1:2024, ISO/IEC 25010:2023 e ISO 14971:2019](../FND_01_01_PRIMARY_DEFINITIONS_DEPENDABILITY_RISK_REVIEW_CYCLE7_2026-12-10.md). No equivale a lectura integral de todas las normas.

### Distinciones obligatorias
- **Security:** libertad frente a condiciones que pueden causar pérdidas de activos con consecuencias inaceptables; definir activos, pérdidas, consecuencias, función y restricciones.
- **Safety:** expectativa de no alcanzar estados que pongan en peligro vida, salud, propiedad o ambiente bajo condiciones definidas.
- **Functional safety:** parte específica de safety que depende de funciones/sistemas de seguridad; aplicar la norma sectorial pertinente.
- **Reliability:** probabilidad de cumplir una función sin fallo durante un intervalo y condiciones especificados.
- **Availability:** capacidad de estar en estado de realizar la función cuando se requiere, con frontera, ventana, población y degradación definidas.
- **Maintainability:** capacidad de mantener/restaurar el elemento dentro de condiciones y recursos definidos.
- **Dependability:** término paraguas; no utilizarlo como sinónimo de reliability.

NIST SP 800-30 exige considerar incertidumbre y no prescribe un algoritmo universal para combinar escalas de riesgo. Una pérdida esperada puede servir como herramienta parcial bajo supuestos explícitos; no reemplaza evaluación contextual ni autoriza agregar safety, privacidad, seguridad y pérdidas financieras en un score único.

ISO 14971:2019 se mantiene vigente tras confirmación de 2025, pero su ámbito es la gestión de riesgos de dispositivos médicos. No generalizar sus requisitos a otros sectores sin justificar la aplicabilidad.

**Trazabilidad propuesta:** C-39 a C-43, R-39 a R-43, T-39 a T-43 y E-39 a E-43 en la matriz maestra. Todas las pruebas siguen propuestas, no administradas. En el corte de ese ciclo, FND-01.01 estaba en T0/O0; este es un estado histórico y no el dictamen vigente.


## Caso integral de referencia

Se incorpora el [caso integral de control local y supervisión remota](FND-01-01_END_TO_END_REFERENCE_CASE_V1.md), que conecta misión, pérdidas, propiedades, hazards/threats/failures, dependencias comunes, alternativas, requisitos, métricas, máquina de estados, verificación/validación y assurance. Es un caso sintético; no sustituye análisis sectorial ni demuestra ejecución. Las pruebas de ese caso seguían propuestas en aquel ciclo; el estado vigente y las pruebas efectivamente ejecutadas se registran en la auditoría posterior.


El caso integral incluye un [anexo de data map, FMEA conceptual, registro de riesgo y pruebas integradas](FND-01-01_END_TO_END_REFERENCE_CASE_APPENDIX_CYCLE9.md). Es diseño sintético, no análisis sectorial aprobado ni prueba ejecutada.


**Laboratorio sintético adicional:** LAB-FND-09A verifica guardas lógicas de modo degradado y reentrada controlada. No emite comandos físicos ni determina estados seguros de proceso; ver el [README de laboratorios](../labs/README.md). Su prueba automatizada no sustituye evaluación de competencia ni validación sectorial.


## Auditoría de evidencia, pruebas ejecutadas y dictamen de madurez — 2026-12-12

Esta sección es el corte vigente de la unidad y prevalece sobre los estados T0/O0 que aparecen en notas de ciclos anteriores. Esas menciones describen correctamente el estado histórico de aquellos ciclos; no deben interpretarse como el resultado de la ejecución CI posterior.

### 1. Evidencia de ejecución comprobada

La rama `codex/fnd-0101-gap-closure-research-2026-12-12` tiene una ejecución CI completada con conclusión **success** para LAB-FND-10A, commit `00256b154c56aa55dd2889d12fe34f73fd05807a`:

- Workflow: `Python tests`; ejecución GitHub Actions `48999148815`.
- Verificación global: el job `unit-tests` completó correctamente `bash verify.sh`, validación de sintaxis de `setup.sh` y `verify.sh`, generación de SBOM y manifiesto de procedencia.
- Reproducibilidad Foundations: los jobs de Python **3.11, 3.12 y 3.13** completaron correctamente `tests/test_foundations_labs.py`; en Python 3.12 se registraron **21 pruebas aprobadas**, incluidas las pruebas de intervalos de perfil de verosimilitud.
- En las tres versiones se ejecutó `knowledge.deep_modules.foundations.labs.runner.run_all()` y se comparó el resultado real con `knowledge/deep_modules/foundations/labs/results.json`; la comparación terminó correctamente, incluyendo la salida determinista de los intervalos de confianza.
- La suite cubre autorización y revocación, reconciliación de activos, rutas de amenazas modeladas, validación JWS HS256, integridad HMAC, cadena de auditoría, vigencia de evidencia, modelos cuantitativos de confiabilidad/disponibilidad, causa común, cobertura de conmutación, guardas de recuperación y MLE Weibull con censura derecha.

Evidencia consultable: [ejecución CI 48999148815](https://github.com/Xero-29/CYBER_AI/actions/runs/48999148815), [pruebas de Foundations](https://github.com/Xero-29/CYBER_AI/blob/codex/fnd-0101-gap-closure-research-2026-12-12/tests/test_foundations_labs.py), [runner de laboratorios](https://github.com/Xero-29/CYBER_AI/blob/codex/fnd-0101-gap-closure-research-2026-12-12/knowledge/deep_modules/foundations/labs/runner.py), [resultados reproducibles](https://github.com/Xero-29/CYBER_AI/blob/codex/fnd-0101-gap-closure-research-2026-12-12/knowledge/deep_modules/foundations/labs/results.json).

**Alcance exacto de este resultado:** el CI combina prototipos deterministas con datos sintéticos y la reproducción de un ejemplo estadístico publicado por NIST. Verifica que la implementación reproduce el estimador de referencia bajo sus hipótesis; no convierte ese ejemplo en datos de campo, no valida parámetros de CYBER_AI, no prueba safety de un proceso físico ni demuestra interoperabilidad con IdP, KMS, SIEM, sensores o proveedores reales. Tampoco constituye una evaluación del dominio de una persona.

### 2. Revisión estática del documento

En el corte revisado se verificó:

- Antes de añadir esta sección de auditoría, el documento principal tenía 1.073 líneas y aproximadamente 15.251 palabras.
- Ningún encabezado duplicado.
- Ningún marcador explícito TODO, TBD, FIXME o PLACEHOLDER.
- Los 12 enlaces Markdown locales del documento resuelven a archivos existentes en la rama.
- Las capas L1–L12 y las cuatro capacidades están presentes; también existen caso integral, evaluación en frío V2.1, guía reservada de evaluación y protocolo de evaluadores independientes.

Estos controles demuestran consistencia estructural y disponibilidad de los recursos enlazados; **no demuestran exactitud disciplinar ni profundidad experta**. La cantidad de palabras y la presencia de doce capas no se utilizan como criterio de aprobación.

### 3. Revisión crítica: no conformidades y límites que siguen abiertos

| ID | Hallazgo | Evidencia/impacto | Cierre requerido |
|---|---|---|---|
| NC-01 | No existe evaluación en frío administrada. | La evaluación V2.1 está preparada, pero no hay respuestas reales de candidato ni puntuaciones. | Administrar una variante no conocida, conservar respuestas y calificar con la rúbrica. |
| NC-02 | No existe doble evaluación independiente. | El autor del contenido no puede validar por sí solo su propio dominio; no hay dos evaluadores externos designados. | Dos especialistas cualificados, calibración previa, calificación ciega y adjudicación documentada. |
| NC-03 | La validación de seguridad funcional/safety es conceptual. | STPA y análisis de peligros se desarrollan en el documento, pero no hay validación por responsable de proceso ni estándar sectorial aplicado a un sistema delimitado. | Caso sectorial con autoridad competente, restricciones de proceso y evidencia de validación; sin accionar sistemas productivos. |
| NC-04 | Validación estadística de confiabilidad incompleta. | Se añadió LAB-FND-10A: reproducción en código del ejemplo publicado por NIST, con 10 fallos y 10 censuras derechas, MLE Weibull/exponencial y comparación AIC/AICc. Se añadieron intervalos de perfil de verosimilitud aproximados; faltan validar su cobertura en muestra pequeña, diagnóstico formal de ajuste, covariables y datos de campo. | Completar intervalos/perfiles, diagnóstico y sensibilidad; después validar con datos de campo con procedencia y autorización, si están disponibles. |
| NC-05 | La disponibilidad/resiliencia no se han probado en una integración representativa. | Los modelos de causa común y standby son deterministas; no se ejecutó failover/restore real ni recuperación completa de identidad, claves, configuración y datos. | Banco aislado, inyección controlada de fallos, cronometraje, integridad antes/después, RTO/RPO observados y rollback. |
| NC-06 | La revisión de fuentes sectoriales y jurídicas es parcial. | Se inspeccionaron fuentes primarias relevantes, pero no se acredita lectura integral de normas ISO/IEC restringidas ni concepto jurídico colombiano. | Completar revisión por ámbito sectorial y jurisdicción, registrar cláusulas aplicables y revisión profesional cuando corresponda. |
| NC-07 | La generalización del caso integral no está demostrada. | El caso es sintético y no representa todas las arquitecturas, industrias, poblaciones ni perfiles de riesgo. | Evaluar variantes nuevas, contraejemplos y límites de transferencia sin reutilizar respuestas memorizadas. |

No se han encontrado fallos en la ejecución CI citada. Las NC anteriores no son fallos de esos tests: son brechas de validez externa, evaluación de competencia, profundidad empírica y revisión independiente.

### 4. Prácticas necesarias para demostrar aplicación, no solo descripción

Las prácticas siguientes pertenecen a esta misma unidad y deben evaluarse con los laboratorios y casos existentes; no requieren crear otro documento:

1. **Security:** construir un modelo de amenazas para un sistema nuevo; demostrar cobertura de rutas y controles; ejecutar pruebas negativas de autorización, revocación, integridad, frescura y recuperación; explicar falsos positivos, rutas no modeladas y límites del harness.
2. **Safety:** realizar STPA de extremo a extremo sobre un proceso delimitado: pérdidas, hazards, estructura de control, acciones inseguras, escenarios causales, restricciones y trazabilidad hasta pruebas. Validar el análisis con un especialista del proceso. No emitir consignas físicas ni probar sobre producción.
3. **Privacidad:** elaborar el mapa de acciones de datos desde captura hasta eliminación; relacionar finalidad, contexto, individuos/grupos, retención, inferencias, transferencias y posibles problemas; probar minimización y retención con datos sintéticos y documentar los límites jurídicos.
4. **Confiabilidad:** analizar datos de vida con fallos y censura; derivar la verosimilitud; comparar exponencial y Weibull cuando proceda; justificar la distribución, revisar ajuste, calcular intervalos y explicar sesgo, tamaño muestral y censura informativa.
5. **Disponibilidad:** modelar estados y transiciones, reparación, mantenimiento, dependencias y degradación; contrastar el cálculo analítico con simulación o trazas; probar fallos comunes y cobertura imperfecta sin contar dos veces la misma dependencia.
6. **Resiliencia:** provocar una interrupción controlada en un entorno aislado; recuperar servicio, datos, identidades, claves y configuración; verificar integridad y autorización antes de reabrir; registrar RTO/RPO observados, pérdida de datos, decisiones manuales y fallos de recuperación.
7. **Integración:** resolver una variante inédita con al menos tres alternativas; mantener separados los impactos no comparables; declarar supuestos, incertidumbre, derrotadores, autoridad de riesgo residual y qué evidencia cambiaría la decisión.

Cada práctica debe preservar protocolo, versión del entorno, datos sintéticos/licencia, semilla, hashes, comandos, logs saneados, resultado esperado, resultado observado, desviaciones, limpieza y rollback. Una prueba que pasa solo demuestra el comportamiento bajo el alcance y supuestos de esa prueba.

### 5. Puertas de calidad vigentes

| Puerta | Estado actual | Motivo |
|---|---|---|
| G1 — Cobertura | `in_progress` | Se está evaluando este punto; no se ha cerrado el conjunto curricular de los 19 puntos. |
| G2 — Fuentes | `in_progress` | Fuentes primarias importantes consultadas; falta completar revisión sectorial y de textos normativos restringidos. |
| G3 — Profundidad | `in_progress` | Modelos, mecanismos y límites desarrollados; faltan validación independiente y algunas pruebas empíricas. |
| G4 — Aplicación | `in_progress` | Procedimientos y diseños especificados; falta validar casos sectoriales y recuperación representativa. |
| G5 — Experimentación | `passed` con alcance restringido | CI ejecuta laboratorios deterministas y reproduce el ejemplo de datos censurados publicado por NIST; no equivale a estudio de campo ni integración real. |
| G6 — Evaluación | `in_progress` | Instrumento V2.1 preparado; evaluación de candidato no administrada. |
| G7 — Reproducibilidad | `passed` internamente, alcance restringido | Suite y artefacto reproducidos en Python 3.11/3.12/3.13 en CI; réplica externa independiente pendiente. |
| G8 — Revisión independiente | `blocked` | No hay dos evaluadores/especialistas independientes designados y actuantes. |

### 6. Dictamen

- **Nivel teórico vigente: T2 provisional.** El documento ya permite reconstruir fundamentos, modelos, arquitectura, métodos y límites en el alcance desarrollado. No hay evidencia suficiente para T3: falta administrar y superar la evaluación en frío, cerrar hallazgos con revisión cruzada y demostrar transferencia consistente a variantes nuevas.
- **Nivel operativo vigente: O2 limitado a los laboratorios sintéticos de Foundations.** Existe ejecución reproducible en CI. No se asigna O3 porque no se han validado integraciones reales ni contratos con servicios/sistemas externos; tampoco O4/O5.
- **Nivel experto: NO ALCANZADO.** T4 requiere revisión disciplinar independiente, fuentes críticas revisadas en profundidad, cobertura esencial y cierre de hallazgos. G8 está bloqueada y G6 sigue pendiente.
- **Decisión:** mantener FND-01.01 abierta. No avanzar a FND-01.02 ni declarar experto este punto hasta cerrar las brechas indicadas.

Este dictamen no certifica al candidato ni a la unidad completa de Foundations. Se limita al punto FND-01.01 y a la evidencia identificada en el commit señalado.


## Profundización aplicada — ajuste Weibull con censura derecha y comparación de modelos

### 1. Datos y procedencia

LAB-FND-10A reproduce el ejemplo de máxima verosimilitud de la sección 8.4.1.3 del *NIST/SEMATECH Engineering Statistics Handbook*. El ejemplo publica diez tiempos de fallo exactos (54, 187, 216, 240, 244, 335, 361, 373, 375 y 386 horas) y diez unidades retiradas sin fallo a las 500 horas. Estas diez unidades aportan información de supervivencia hasta 500 horas; no se deben contar como fallos a las 500 horas ni eliminar del análisis. La página de NIST publica los estimadores Weibull de referencia, la log-verosimilitud y AIC. Este es un conjunto de ejemplo estadístico publicado, no un registro de campo de CYBER_AI ni una muestra representativa de un producto actual.

Fuente primaria: [NIST/SEMATECH, 8.4.1.3 — A Weibull maximum likelihood estimation example](https://itl.nist.gov/div898/handbook/apr/section4/apr413.htm). Para la interpretación de la censura tipo I, consultar también [NIST, 8.1.3.1 — Censoring](https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm).

### 2. Verosimilitud con observaciones fallidas y censuradas

Sea (t_i) el tiempo de fallo exacto de cada unidad fallida y (c_j) el tiempo de censura derecha de cada unidad retirada. Para una distribución con densidad (f(t;\theta)) y supervivencia (R(t;\theta)), la verosimilitud correcta es:

\[
L(\theta)=\prod_{i\in F} f(t_i;\theta)\;\prod_{j\in C}R(c_j;\theta)
\]

La contribución de una unidad fallida es su densidad en el tiempo observado; la contribución de una unidad censurada es la probabilidad de que haya sobrevivido al menos hasta el instante de retirada. Esta formulación presupone que el mecanismo de censura es independiente del tiempo de fallo, condicional a las variables del modelo. Si la retirada depende de degradación, síntomas o riesgo, la censura puede ser informativa y la verosimilitud anterior deja de representar el proceso observado.

Para Weibull de dos parámetros, con forma \(\beta>0\) y escala \(\eta>0\):

\[
f(t)=\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}
\exp\left[-\left(\frac{t}{\eta}\right)^\beta\right],
\qquad
R(t)=\exp\left[-\left(\frac{t}{\eta}\right)^\beta\right]
\]

Si hay \(d\) fallos exactos y \(n\) unidades totales, la log-verosimilitud es:

\[
\ell(\beta,\eta)=d\ln\beta-d\beta\ln\eta
+(\beta-1)\sum_{i\in F}\ln t_i
-\sum_{k=1}^{n}\left(\frac{x_k}{\eta}\right)^\beta
\]

donde \(x_k\) contiene tanto tiempos de fallo como tiempos de censura. Para un \(\beta\) dado, el estimador perfilado de escala es:

\[
\widehat\eta(\beta)=
\left(\frac{\sum_{k=1}^{n}x_k^\beta}{d}\right)^{1/\beta}
\]

El estimador de forma resuelve numéricamente:

\[
\frac{1}{\beta}
+\frac{1}{d}\sum_{i\in F}\ln t_i
-\frac{\sum_{k=1}^{n}x_k^\beta\ln x_k}
{\sum_{k=1}^{n}x_k^\beta}=0
\]

LAB-FND-10A usa bisección acotada para esta raíz y la expresión perfilada de escala. La implementación verifica entradas positivas y finitas, rechaza booleanos y no convierte observaciones censuradas en fallos.

### 3. Resultado reproducido y comparación

La implementación reproduce, dentro de tolerancias explícitas de prueba, los valores publicados por NIST:

| Magnitud | Resultado LAB-FND-10A | Referencia NIST |
|---|---:|---:|
| Fallos exactos | 10 | 10 |
| Censuras derechas a 500 h | 10 | 10 |
| Forma Weibull \(\widehat\beta\) | 1.72079726 | 1.7208 |
| Escala Weibull \(\widehat\eta\) | 606.527558 h | 606.5280 h |
| Log-verosimilitud Weibull | -75.13461816 | -75.135 |
| AIC Weibull | 154.26923633 | 154.27 |

Se añade una comparación exponencial calculada por el laboratorio sobre las mismas observaciones. Para exponencial, \(\widehat\lambda=d/\sum_k x_k\), con \(d=10\) y tiempo total observado acumulado de 7.771 horas-unidad:

- \(\widehat\lambda=0.0012868357\) por hora.
- AIC exponencial = 155.11138084.
- AICc Weibull = 154.97511868.
- AICc exponencial = 155.33360307.
- Diferencia AICc (Weibull − exponencial) = -0.35848438.

La diferencia AICc es pequeña. **No permite afirmar que Weibull sea claramente superior** a exponencial en esta muestra. El AIC Weibull publicado por NIST también es muy próximo al AIC lognormal que presenta la misma página (154.27 frente a 154.39). La elección de distribución debe considerar incertidumbre de parámetros, gráficos/diagnósticos de ajuste, plausibilidad física, modos de fallo y sensibilidad; no debe decidirse solo por el menor AIC puntual.

Con los parámetros Weibull ajustados, la supervivencia estimada a 300 horas es aproximadamente 0.74246; bajo el ajuste exponencial es aproximadamente 0.67974. Esta diferencia ilustra que las predicciones dependen de la familia paramétrica. No es una garantía sobre unidades reales ni una estimación transferible fuera de la población y condiciones del ejemplo. El valor \(\widehat\beta>1\) implica hazard creciente dentro del modelo Weibull ajustado; no demuestra por sí solo un mecanismo físico de desgaste.

### 4. Qué demuestra y qué no demuestra la prueba

**Sí demuestra:** el runner conserva las diez observaciones censuradas; maximiza la verosimilitud de Weibull de dos parámetros bajo las hipótesis declaradas; reproduce parámetros y AIC publicados por NIST; calcula una comparación exponencial; rechaza entradas no válidas; y se ejecuta como parte de la suite automatizada.

**No demuestra:** que la censura del ejemplo sea no informativa en una aplicación concreta; que la población sea homogénea; que Weibull o exponencial describan adecuadamente otro sistema; que los intervalos de confianza sean estrechos; que no haya riesgos competitivos, truncamiento o covariables; ni que el resultado prediga la confiabilidad de hardware de CYBER_AI o de un sistema desplegado.

El laboratorio calcula intervalos de perfil de verosimilitud aproximados al 95% usando el corte asintótico chi-cuadrado(1)=3.8414588207. Para este ejemplo, el intervalo de beta es [0.90564536, 2.88573787] y el de eta es [437.55674539, 1118.87762470] horas. Son intervalos de razón de verosimilitud con aproximación asintótica; el tamaño muestral (20 unidades) puede producir cobertura distinta del 95% nominal. No se han ejecutado pruebas formales de bondad de ajuste ni análisis de residuos. La NC-04 queda **parcialmente cerrada**, no cerrada. El siguiente cierre estadístico requiere comprobar la cobertura de los intervalos (p. ej., mediante bootstrap paramétrico con diseño y semilla registrados), diagnóstico gráfico/estadístico apropiado, análisis de sensibilidad y, si existe acceso autorizado, datos de campo con procedencia y condiciones documentadas.

### 5. Evidencia automatizada y trazabilidad

El caso se integra como LAB-FND-10A en el runner existente, con pruebas para concordancia con NIST, conservación del número de censuras, diferencia frente al análisis que omite las censuras y rechazo de entradas inválidas. La salida de referencia queda en `knowledge/deep_modules/foundations/labs/results.json`. La ejecución CI `48999148815` terminó con **success**: los jobs `unit-tests` y Foundations para Python 3.11, 3.12 y 3.13 aprobaron. Se ejecutaron las 21 pruebas de Foundations en Python 3.12 y la comparación del resultado calculado con `results.json` terminó correctamente, incluidos los intervalos de perfil. Esto cierra la verificación automatizada de LAB-FND-10A en CI, no las brechas estadísticas restantes de NC-04.
