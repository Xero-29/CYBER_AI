# FND-01.01 — Seguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia

**Unidad curricular:** Foundations / FND-01 Propiedades, conceptos y modelos de seguridad  
**Estado:** desarrollo inicial evaluable; no aprobado.  
**Madurez:** T0 / O0. Borrador documental no evaluado; no se asigna T1 hasta cumplir los criterios de evidencia y evaluación en frío.  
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

## L5. Implementación técnica

Convertir las propiedades en requisitos verificables. Ejemplos:
- Seguridad: “toda escritura sobre el recurso R exige autorización vigente del principal P y se registra una decisión trazable”.
- Safety: “si la señal del sensor supera el rango validado o pierde integridad, el controlador entra en estado seguro definido por el análisis de peligros”.
- Privacidad: “la aplicación no conserva el atributo X más allá del propósito y plazo aprobados; el borrado incluye réplicas y exportaciones bajo control”.
- Confiabilidad: “la función F cumple el comportamiento especificado durante el intervalo T bajo el perfil de carga C”.
- Disponibilidad: “el servicio S satisface el SLO para la población P en la ventana W, incluyendo dependencias acordadas”.
- Resiliencia: “tras pérdida del componente crítico D, la función esencial E se restaura dentro de RTO, con RPO y validación de integridad definidos”.

Para cada requisito especificar dueño, sistema, condición, métrica, método de verificación, evidencia, excepción y riesgo residual. El requisito no debe prescribir una solución prematuramente si hay alternativas.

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

La integración conceptual se ha añadido al borrador curricular. No se han ejecutado las pruebas T-13 a T-27 de la matriz, no se ha administrado la evaluación fría V2 y no existe todavía validación por dos evaluadores independientes. Esta actualización no cambia la madurez: **FND-01.01 permanece T0/O0.**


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

**Trazabilidad añadida:** C-28 a C-34, R-28 a R-34, T-28 a T-34 y E-28 a E-34 en la matriz maestra. Todas las pruebas permanecen proposed_not_executed. No cambia la madurez: **FND-01.01 permanece T0/O0.**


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

Los nueve laboratorios documentados (LAB-FND-01A a LAB-FND-09A) son prototipos deterministas de Foundations. Algunos aportan mecanismos útiles (autorización, JWS, integridad de logs, assurance), pero no constituyen por sí mismos evidencia directa de que el estudiante domina esta unidad. LAB-FND-08A añade una prueba matemática específica; las cuatro capacidades siguen requiriendo evaluación en frío de un candidato y revisión independiente.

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

**Trazabilidad propuesta:** C-39 a C-43, R-39 a R-43, T-39 a T-43 y E-39 a E-43 en la matriz maestra. Todas las pruebas siguen propuestas, no administradas. No cambia la madurez: **FND-01.01 permanece T0/O0.**


## Caso integral de referencia

Se incorpora el [caso integral de control local y supervisión remota](FND-01-01_END_TO_END_REFERENCE_CASE_V1.md), que conecta misión, pérdidas, propiedades, hazards/threats/failures, dependencias comunes, alternativas, requisitos, métricas, máquina de estados, verificación/validación y assurance. Es un caso sintético; no sustituye análisis sectorial ni demuestra ejecución. Todas sus pruebas permanecen propuestas y FND-01.01 continúa T0/O0.


El caso integral incluye un [anexo de data map, FMEA conceptual, registro de riesgo y pruebas integradas](FND-01-01_END_TO_END_REFERENCE_CASE_APPENDIX_CYCLE9.md). Es diseño sintético, no análisis sectorial aprobado ni prueba ejecutada.


**Laboratorio sintético adicional:** LAB-FND-09A verifica guardas lógicas de modo degradado y reentrada controlada. No emite comandos físicos ni determina estados seguros de proceso; ver el [README de laboratorios](../labs/README.md). Su prueba automatizada no sustituye evaluación de competencia ni validación sectorial.
