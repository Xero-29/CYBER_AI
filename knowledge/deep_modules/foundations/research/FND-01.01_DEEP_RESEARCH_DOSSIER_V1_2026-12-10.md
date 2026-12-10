# FND-01.01 — Dossier de investigación profunda: propiedades de seguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia

**Versión:** 1.0  
**Fecha de corte documental:** 10 de diciembre de 2026  
**Unidad:** Foundations / FND-01 — Propiedades, conceptos y modelos de seguridad  
**Estado:** material de investigación para revisión manual; no es aprobación curricular ni certificación.  
**Base:** módulo FND-01.01 existente, ciclos de revisión previos y fuentes primarias/autoridades identificadas en el registro de fuentes asociado.

---

## 0. Propósito, alcance y reglas de lectura

Este dossier amplía FND-01.01 como una unidad de ingeniería de sistemas sociotécnicos. Su objeto no es enseñar una lista de controles, sino enseñar a especificar, analizar, diseñar, verificar y gobernar propiedades de sistema que son distintas, interdependientes y, a veces, conflictivas.

El objeto de análisis incluye personas, procesos, software, datos, modelos, hardware, infraestructura, proveedores, instalaciones, interfaces, autoridades y servicios. Las propiedades deben estudiarse durante el ciclo de vida completo: concepción, adquisición, desarrollo, integración, operación, mantenimiento, evolución y retiro.

**Reglas epistemológicas:**
1. Una definición normativa solo se atribuye a una fuente después de verificar su texto y edición. Cuando solo se consultó un resumen oficial, se declara ese límite.
2. Una guía, un marco, una norma técnica, un control, una regulación y un método de análisis no son intercambiables.
3. Una fórmula es válida únicamente bajo sus supuestos explícitos. No convertir un ejemplo matemático en ley universal.
4. Un control implementado no demuestra eficacia; una prueba satisfactoria no demuestra seguridad total.
5. Evidencia sintética demuestra comportamiento dentro del modelo ensayado, no eficacia empírica en producción.
6. Los riesgos de seguridad, safety y privacidad pueden compartir causas, pero requieren criterios de daño, autoridad y aceptación diferentes.
7. No se declara nivel experto por volumen documental. La competencia debe demostrarse mediante análisis, diseño, decisión, ejecución y defensa técnica independientes.

## 1. Modelo conceptual integrador

### 1.1 Sistema, misión y contexto

Antes de afirmar que un sistema es seguro, confiable o resiliente, debe definirse:

- **Sistema de interés:** límites, componentes, interfaces, operadores, servicios y dependencias.
- **Misión o propósito:** resultados que el sistema debe producir y funciones esenciales que no puede perder.
- **Stakeholders:** quienes reciben beneficios, soportan consecuencias, operan, mantienen, autorizan o regulan el sistema.
- **Activos y sujetos:** información, capacidades, infraestructura, personas, derechos, procesos y recursos.
- **Contexto operacional:** ambiente físico, organizacional, técnico, legal, adversarial y temporal.
- **Escenarios:** condiciones normales, errores, fallos, ataques, accidentes, cambios ambientales y combinaciones.
- **Criterios de aceptación:** límites explícitos para daño, desempeño, pérdida, recuperación y exposición.
- **Evidencia:** observaciones, pruebas, análisis, inspecciones, argumentos y registros que justifican la decisión.

Una propiedad es una afirmación contextualizada, no un adjetivo absoluto. Forma útil:

`P = (S, C, F, H, U, K, E)`

donde S = sistema; C = contexto; F = función; H = horizonte temporal; U = usuarios/población/entidades afectadas; K = criterio de aceptación; E = evidencia disponible. La notación es una plantilla analítica propuesta para evitar afirmaciones ambiguas, no una fórmula normativa.

### 1.2 Distinción de propiedades

| Propiedad | Pregunta principal | Unidad de análisis | Evidencia típica |
|---|---|---|---|
| Security | ¿Qué pérdidas inaceptables pueden producir amenazas o condiciones adversas y cómo se limitan? | activos, funciones, sistema, misión | análisis de amenazas, arquitectura, pruebas de controles, assurance |
| Safety | ¿Qué peligros pueden causar daño a personas, ambiente o bienes y cómo se reduce el riesgo? | peligro, función de seguridad, exposición | hazard analysis, safety case, pruebas de función segura |
| Privacy | ¿Qué efectos produce el tratamiento de datos sobre personas, derechos, autonomía y expectativas? | persona/grupo, flujo y acción de datos | inventario de tratamiento, evaluación de impacto, pruebas de minimización y derechos |
| Reliability | ¿Cumple la función requerida sin fallo durante el intervalo y condiciones especificados? | función/elemento y misión | datos de fallos, ensayos, modelos de confiabilidad |
| Availability | ¿Está el servicio utilizable cuando la entidad autorizada lo necesita? | servicio, población, ventana | medición de servicio, tiempos de indisponibilidad, SLO |
| Maintainability | ¿Puede restaurarse o modificarse dentro de condiciones y tiempos especificados? | elemento y proceso de mantenimiento | tiempos de reparación, procedimientos, pruebas |
| Dependability | ¿Puede confiarse justificadamente en el servicio requerido a lo largo del tiempo? | sistema/servicio y contexto | combinación contextualizada de confiabilidad, disponibilidad, mantenibilidad y soporte |
| Resilience | ¿Puede anticipar, resistir, recuperar y adaptar funciones ante perturbaciones? | misión, funciones esenciales, sistema y organización | ejercicios, pruebas de degradación/recuperación, evidencia de adaptación |

**No equivalencias:**
- Confiabilidad no es seguridad: un sistema puede ejecutar fielmente una función peligrosa o permitir acciones no autorizadas.
- Disponibilidad no es resiliencia: un servicio puede tener buen uptime histórico y colapsar ante una perturbación correlacionada.
- Safety no es security: un sistema puede ser seguro frente a ataques y peligroso por diseño, o viceversa.
- Privacidad no es confidencialidad: el procesamiento autorizado puede causar daño o sorpresa a individuos.
- Redundancia no equivale a resiliencia: los componentes pueden compartir fallos de causa común.
- Backup no equivale a recuperación: restaurar requiere integridad, claves, identidades, dependencias, procedimientos y entorno confiable.
- Cumplimiento no equivale a eficacia: conformidad documental no prueba resultados operativos.

### 1.3 Propiedades emergentes y confianza composicional

La seguridad, safety, disponibilidad y resiliencia son propiedades que emergen de interacciones entre componentes, personas, procesos y contexto. La evaluación de piezas individuales no demuestra automáticamente la propiedad del conjunto. La composición puede introducir:
- dependencias no identificadas;
- estados y transiciones peligrosos;
- fallos comunes por proveedor, energía, identidad, configuración o región;
- interfaces que violan supuestos locales;
- privilegios que atraviesan límites de confianza;
- efectos de segundo orden y bucles de retroalimentación;
- degradación parcial que no aparece en pruebas binarias.

Por tanto, la assurance de sistema exige evidencia de requisitos, arquitectura, integración, operación, interfaces, estados, modos, recuperación y supuestos. Los argumentos deben declarar qué no se ha demostrado.

## 2. Ingeniería de seguridad y trustworthiness

### 2.1 De activos y pérdidas a requisitos

El punto de partida no debe ser “instalar controles”, sino identificar pérdidas inaceptables y sus escenarios. Para cada escenario:

1. misión/función afectada;
2. activo, persona o stakeholder expuesto;
3. adversario, error, accidente, fallo o condición ambiental;
4. precondiciones y superficie de ataque;
5. consecuencias directas e indirectas;
6. barreras preventivas;
7. detección, observabilidad y límites de detección;
8. contención y respuesta;
9. recuperación y validación;
10. riesgo residual, propietario y autoridad de aceptación.

La amenaza es una fuente o condición capaz de causar daño; la vulnerabilidad es una debilidad explotable o condición que permite el evento; el evento es la ocurrencia; el impacto describe consecuencias; el riesgo expresa incertidumbre respecto de resultados y pérdidas. No confundir estos términos ni comprimirlos en una puntuación sin semántica.

### 2.2 Principios de diseño

La ingeniería debe evaluar, según contexto:
- menor privilegio y separación de deberes;
- mediación completa y autorización en cada frontera relevante;
- aislamiento y segmentación;
- reducción de superficie y minimización de funciones;
- diversidad y separación de dominios de fallo;
- defensa en profundidad sin dependencia de capas idénticas;
- configuración verificable y gestión de cambios;
- mecanismos de recuperación y reconstitución;
- transparencia de supuestos y límites;
- fail-safe/fail-secure como decisiones específicas, no slogans universales;
- simplicidad verificable y eliminación de modos no necesarios;
- seguridad por diseño y durante todo el ciclo de vida.

Cada principio debe convertirse en una decisión arquitectónica, requisito, prueba y evidencia. Mencionar “zero trust”, “defense in depth” o “secure by design” no demuestra aplicación.

### 2.3 Seguridad como propiedad de sistema

Un control puede ser correcto localmente y fallar sistémicamente. Ejemplos:
- MFA mejora resistencia a robo de credenciales, pero un único proveedor de identidad puede convertirse en punto de indisponibilidad.
- Cifrado protege datos almacenados, pero pérdida de claves puede impedir recuperación.
- Logging facilita investigación, pero crea un repositorio sensible con riesgo de privacidad y compromiso.
- Segmentación reduce movimiento lateral, pero una mala política puede bloquear funciones críticas.
- Automatización de respuesta acelera contención, pero falsos positivos pueden causar apagado peligroso.

La evaluación debe examinar eficacia, cobertura, bypass, degradación, dependencia, recuperación, coste, operación humana y efectos colaterales.

## 3. Safety y análisis de peligros

### 3.1 Diferenciar amenaza y peligro

Un peligro (hazard) es una condición del sistema que puede contribuir a un accidente o daño. No requiere intención maliciosa. Un ataque puede desencadenar un peligro, pero también pueden hacerlo fallos aleatorios, errores humanos, errores de requisitos, mantenimiento incorrecto, condiciones ambientales o interacciones imprevistas.

El análisis de safety debe comenzar por funciones, estados, modos, límites operacionales, personas expuestas y consecuencias. Los métodos varían por sector: HAZID, HAZOP, FMEA/FMECA, fault tree analysis, event tree analysis, STPA y otros no son intercambiables ni universalmente adecuados. Elegir según sistema, fase, regulación y competencia disponible.

### 3.2 Función de seguridad y ciclo de vida

En sistemas E/E/PE, IEC 61508 ofrece un marco de seguridad funcional basado en ciclo de vida y funciones de seguridad. El concepto de SIL no debe asignarse como etiqueta genérica a un producto o a una aplicación sin análisis, asignación de requisitos, arquitectura, verificación, validación y evidencia correspondiente. Los sectores pueden tener normas derivadas y requisitos regulatorios propios.

En dispositivos médicos, ISO 14971:2019 establece un proceso de gestión de riesgos de dispositivos médicos, incluyendo software como dispositivo médico; su ámbito no debe extrapolarse a sistemas industriales o servicios generales. La norma exige criterios objetivos de aceptabilidad dentro del contexto del fabricante, no una cifra universal de riesgo aceptable.

### 3.3 Safety y ciberseguridad en sistemas ciberfísicos

El análisis conjunto debe modelar:
- sensores y calidad/integridad de señales;
- lógica de control y estados;
- actuadores y elementos finales;
- operador, alarmas, procedimientos y carga cognitiva;
- red y sincronización;
- modos manuales, automáticos y degradados;
- límites de operación y transición a estado seguro;
- amenazas que alteran mediciones, lógica, tiempos o disponibilidad;
- efectos físicos de la contención o apagado.

Una respuesta “fail closed” puede detener una función cuya interrupción cause daño. “Fail open” puede permitir acciones inseguras. La elección depende de hazard analysis, función, autoridad y contexto, nunca de una regla general de ciberseguridad.

## 4. Privacidad como ingeniería de impactos sobre personas

### 4.1 Objeto y modelo

La privacidad no se limita a impedir divulgación. Examina qué hace una organización con datos, qué puede inferir, cómo combina conjuntos, quién queda sujeto a decisiones, qué expectativas existen, cuánto tiempo se conserva y qué opciones reales tienen los individuos.

Analizar al menos:
- recolección, observación y generación;
- inferencia y clasificación;
- vinculación, correlación y enriquecimiento;
- uso primario y secundario;
- divulgación y transferencia;
- retención, archivo y borrado;
- decisiones automatizadas y efectos sobre personas;
- exposición accidental o acceso no autorizado;
- población vulnerable, asimetrías y contexto.

NISTIR 8062 propone pensar el riesgo de privacidad a partir de acciones de datos, problemas que pueden experimentar individuos e impactos. Sus objetivos de diseño predictability, manageability y disassociability son constructos de ese informe; no deben atribuirse sin matices a otras versiones o marcos.

NIST Privacy Framework 1.1 fue publicado el 8 de diciembre de 2026 y es una herramienta voluntaria para identificar y gestionar riesgo de privacidad. La revisión 1.1 aumenta alineación con CSF 2.0 e incorpora orientación sobre innovación. No es ley ni sustituye análisis de jurisdicción, derechos y obligaciones sectoriales.

### 4.2 Controles y pruebas de privacidad

Una arquitectura de privacidad debería incluir:
- inventario de datos y propósitos;
- base y autoridad de tratamiento;
- minimización y limitación de finalidad;
- límites de acceso y segregación;
- retención, borrado y propagación a copias;
- gestión de consentimiento cuando aplique;
- transparencia y mecanismos de ejercicio de derechos;
- evaluación de inferencias y reidentificación;
- controles de proveedores y transferencias;
- auditoría proporcional, con minimización de logs;
- revisión de modelos y decisiones automatizadas;
- respuesta a incidentes que considere a las personas afectadas.

Pruebas sugeridas: descubrir campos innecesarios; verificar retención y borrado en réplicas; probar acceso por rol; medir posibilidad de reidentificación en contexto; rastrear un dato desde origen a destinos; evaluar si una finalidad secundaria produce efectos incompatibles con expectativas o autoridad.

## 5. Confiabilidad, disponibilidad y mantenibilidad

### 5.1 Confiabilidad de misión

Definir con precisión:
- función requerida y criterio de éxito;
- unidad y frontera del elemento;
- condiciones de operación y perfil de carga;
- horizonte de misión;
- definición de fallo;
- censura y datos incompletos;
- población de componentes y representatividad;
- dependencias e independencia asumida.

`R(t) = Pr(T_f > t | condiciones especificadas)`

Para un modelo exponencial con tasa de fallo constante λ:

`R(t) = e^{-λt}`

No usar esta distribución si la tasa varía por desgaste, infancia, mantenimiento, carga, temperatura, cambios de software o dependencia temporal. Para poblaciones heterogéneas, la tasa agregada puede ocultar subgrupos y modos de fallo.

### 5.2 Disponibilidad

Disponibilidad puntual, promedio y estacionaria son conceptos diferentes. Una aproximación estacionaria para un componente reparable, bajo condiciones de régimen y definiciones coherentes, es:

`A = MTBF / (MTBF + MTTR)`

Pero la interpretación depende de cómo se definen MTBF y MTTR; para decisiones de servicio suele ser más útil separar tiempo medio entre fallos, tiempo de reparación, detección, diagnóstico, espera, logística, restauración y validación.

Para componentes en serie independientes, todos necesarios:

`A_s = ∏ A_i`

Para redundancia paralela independiente, basta uno:

`A_p = 1 - ∏(1-A_i)`

Estas expresiones no cubren automáticamente fallos comunes, conmutación imperfecta, capacidad insuficiente, dependencias de red/energía/identidad, mantenimiento, degradación o carga compartida.

### 5.3 Causa común y cobertura de conmutación

Un modelo sintético simplificado para redundancia paralela con evento común que deshabilita todas las unidades:

`A_sys = (1-Q_cc) [1 - ∏(1-A_i)]`

donde Q_cc es la indisponibilidad asociada a la causa común y A_i representa disponibilidad condicional independiente cuando no ocurre esa causa. Este modelo no es un análisis completo de causa común. No incorpora causas parciales, beta-factor, diversidad efectiva, fallos dependientes de secuencia, cobertura variable ni reparación.

Para un primario y standby bajo demanda, con conmutación de cobertura C:

`A_standby = (1-Q_cc)[A_p + (1-A_p)A_s C]`

Supuestos: standby demandado, probabilidades condicionales independientes, sin reparación ni dinámica temporal, causa común simplificada. Utilizarlo como ejercicio didáctico, no como certificación de disponibilidad.

### 5.4 Medición operacional

Definir SLI, SLO y SLA sin confundirlos:
- SLI: medida observable y reproducible del servicio.
- SLO: objetivo interno o acordado para una ventana y población.
- SLA: compromiso contractual con alcance, exclusiones y consecuencias.

Medir disponibilidad desde la experiencia de la entidad usuaria, no solo desde la salud de un proceso. Incluir errores, latencia, degradación, integridad de resultados y dependencias. Una API que responde 200 pero devuelve datos incorrectos no necesariamente está disponible para la misión.

## 6. Resiliencia y continuidad de misión

### 6.1 Modelo de capacidades

NIST SP 800-160 Vol. 2 Rev. 1 describe ingeniería de resiliencia cibernética orientada a anticipar, resistir, recuperar y adaptar ante condiciones adversas, estrés, ataques o compromisos. Estas metas deben vincularse a misión y riesgo:
- **Anticipar:** comprender contexto, cambios, amenazas, dependencias y preparar alternativas.
- **Resistir:** limitar propagación, preservar funciones esenciales, absorber o desviar efectos.
- **Recuperar:** restaurar funciones y estados confiables, validar integridad y autoridad.
- **Adaptar:** aprender, corregir, reconfigurar y cambiar arquitectura/requisitos cuando la experiencia lo exige.

No reducir anticipar a threat intelligence, resistir a prevención, recuperar a restaurar backup ni adaptar a parchear.

### 6.2 Degradación controlada

Definir:
- funciones esenciales y no esenciales;
- prioridades y degradación permitida;
- límites de seguridad y safety durante modo degradado;
- autoridad para activar/declarar el modo;
- datos y operaciones que pueden perderse;
- sincronización y reconciliación posterior;
- controles que siguen vigentes;
- tiempo máximo de operación degradada;
- criterios de salida y validación.

La degradación debe ser diseñada y probada. Un modo degradado no puede convertirse en una ruta de bypass permanente.

### 6.3 Recuperación confiable

La recuperación debe considerar:
1. aislamiento de sistemas comprometidos;
2. fuente de verdad y procedencia de respaldos;
3. disponibilidad de claves, secretos y material criptográfico;
4. restauración de identidades, políticas y configuración;
5. validación de integridad y limpieza;
6. reconstrucción de dependencias;
7. reconciliación de datos y transacciones;
8. prueba funcional y de seguridad;
9. autorización de retorno a operación;
10. monitoreo reforzado y aprendizaje.

RTO y RPO son objetivos, no evidencia. Validar tiempos reales y pérdida real mediante ejercicios. Definir quién acepta el riesgo de reanudar operación.

## 7. Riesgo: análisis, agregación e incertidumbre

### 7.1 Riesgo no es una cifra universal

Una evaluación robusta define contexto, escenarios, fuentes, vulnerabilidades, probabilidad, impacto, controles, incertidumbre y decisión. NIST SP 800-30 Rev. 1 explica la evaluación en niveles organizacional, misión/proceso y sistema; contempla correlación/acoplamiento e incertidumbre.

La expresión esperada:

`E[L | C,T] = Σ_i P(S_i | C,T) · L_i`

solo es apropiada si los escenarios son mutuamente excluyentes y exhaustivos para el espacio definido, las probabilidades están justificadas y las pérdidas pueden expresarse en una escala compatible. No representa por sí sola colas extremas, incertidumbre epistémica, derechos, impactos irreversibles ni distribución entre grupos.

### 7.2 Correlación y dependencia

No multiplicar probabilidades como si eventos fueran independientes cuando comparten:
- proveedor, región o infraestructura;
- identidad, DNS, energía o red;
- equipo de administración;
- software, biblioteca, firmware o pipeline;
- personal y procedimientos;
- credenciales, secretos o plano de control;
- causas ambientales y amenazas comunes.

Modelos posibles, según datos y competencia: árboles de fallos/eventos, redes bayesianas, modelos de Markov, simulación Monte Carlo, análisis de escenarios, análisis de sensibilidad y modelos de confiabilidad. Cada uno requiere supuestos, datos y validación; la sofisticación matemática no compensa entradas no defendibles.

### 7.3 Incertidumbre

Distinguir:
- aleatoria/variabilidad inherente;
- epistémica/falta de conocimiento;
- incertidumbre de modelo;
- incertidumbre de parámetros;
- incertidumbre de escenarios y alcance;
- incertidumbre de medición;
- incertidumbre de dependencia y correlación.

Comunicar rangos, intervalos, escenarios, supuestos y calidad de datos. No esconder incertidumbre detrás de una puntuación decimal.

### 7.4 Vector de consecuencias

Cuando impactos son heterogéneos, reportar vector y distribución por stakeholder, por ejemplo:

`L = (L_safety, L_privacy, L_security, L_mission, L_financial, L_environment, L_legal)`

La agregación requiere una regla de decisión explícita, autoridad, pesos justificables y tratamiento de derechos no compensables. Un beneficio financiero no compensa automáticamente una violación de derechos o un límite de safety.

## 8. Integración y trade-offs

Una decisión arquitectónica debe comparar alternativas con los mismos escenarios y criterios. Para cada alternativa registrar:
- requisitos satisfechos/no satisfechos;
- beneficio por propiedad;
- daño colateral;
- dependencia;
- complejidad y operabilidad;
- coste y ciclo de vida;
- efectos sobre grupos distintos;
- incertidumbre y reversibilidad;
- evidencia disponible;
- riesgo residual y autoridad de aceptación.

Ejemplos:
1. **MFA fuerte vs continuidad:** factor robusto pero recuperación segura, rutas alternas y pruebas de revocación.
2. **Telemetría vs privacidad:** observabilidad suficiente con minimización, segregación, retención y acceso restringido.
3. **Fail-closed vs safety:** denegar puede preservar seguridad de datos y a la vez detener una función física; el análisis de peligros gobierna.
4. **Redundancia vs causa común:** dos nodos no aportan independencia si comparten control plane, proveedor y credenciales.
5. **Actualización rápida vs confiabilidad:** corregir vulnerabilidad puede introducir regresión; usar despliegue progresivo, rollback probado y validación.
6. **Automatización vs control humano:** automatizar reduce latencia pero introduce errores sistemáticos y dependencia de datos/modelos; establecer límites, supervisión y override seguro.
7. **Cifrado vs recuperabilidad:** la confidencialidad no debe depender de una única clave sin custodia y recuperación comprobadas.

## 9. Ingeniería del ciclo de vida y assurance

### 9.1 Ciclo de vida

ISO/IEC/IEEE 15288:2023 ofrece un marco de procesos de ciclo de vida para sistemas, aplicable a sistemas de interés, elementos y sistemas de sistemas, de forma iterativa, concurrente y recursiva. No prescribe un único modelo de ciclo de vida ni metodología. NIST SP 800-160 Vol. 1 Rev. 1 integra ingeniería de seguridad en el proceso de sistemas.

En cada fase:
- elicitar necesidades y pérdidas;
- analizar contexto y riesgos;
- asignar requisitos;
- diseñar arquitectura y límites;
- implementar y verificar;
- integrar y validar;
- operar y monitorizar;
- mantener y gestionar cambios;
- retirar, migrar y eliminar datos/activos de forma segura.

### 9.2 Verificación, validación y eficacia

- **Verificación:** ¿el producto/elemento cumple requisitos especificados?
- **Validación:** ¿el sistema satisface necesidades y uso previsto en contexto?
- **Eficacia de control:** ¿la medida produce el efecto requerido frente al escenario relevante?
- **Assurance:** ¿hay argumento y evidencia suficientes para confiar, dentro del alcance declarado?

No sustituir una por otra. Tests unitarios pueden demostrar lógica local; integración prueba interacciones; pruebas de sistema prueban requisitos; ejercicios operacionales prueban procesos; evidencia de producción permite estimar resultados bajo condiciones reales. Cada tipo tiene límites.

### 9.3 Argumentación estructurada

Para una afirmación importante:
- Claim: propiedad que se afirma.
- Context: sistema, misión, entorno, amenaza, límites.
- Strategy: cómo se descompone el argumento.
- Subclaims: arquitectura, procesos, operación, recuperación, personas.
- Evidence: prueba, análisis, inspección, registro y resultado.
- Assumptions: dependencias y supuestos.
- Defeaters: condiciones que invalidan el argumento.
- Residual risk: lo que permanece no resuelto.
- Authority: quién puede aceptar ese riesgo.

La evidencia debe ser pertinente, suficiente, reproducible, actual, trazable y proporcional a la consecuencia. Un dashboard verde no constituye por sí solo un safety/security case.

## 10. Caso integrador de ingeniería: servicio de despacho con dependencia de identidad

**Escenario didáctico sintético:** un servicio coordina solicitudes y despacho de equipos de campo. Usa identidad central, API, base de datos, telemetría, proveedor cloud y dispositivos móviles. Una interrupción del proveedor de identidad coincide con actividad anómala y una degradación de conectividad. El servicio conserva una función local de despacho esencial.

### 10.1 Análisis por propiedad

- Security: impedir que credenciales revocadas o identidades no autorizadas ejecuten operaciones sensibles; contener compromiso.
- Safety: determinar si una orden incorrecta o retrasada puede provocar daño físico; identificar estados seguros y límites de operación manual.
- Privacy: evitar que telemetría, ubicación y registros expongan más datos personales que los necesarios.
- Reliability: evaluar que las órdenes válidas se procesen correctamente bajo carga y condiciones definidas.
- Availability: medir capacidad real de despacho para población y ventana, incluyendo dependencias.
- Resilience: mantener una función esencial limitada durante partición, recuperar estado consistente y adaptarse tras incidente.

### 10.2 Alternativas

A. Central-only: todas las autorizaciones requieren proveedor central. Seguridad y revocación centralizadas, pero dependencia fuerte de conectividad/IdP.

B. Modo local limitado: política firmada y cacheada con expiración breve, alcance mínimo, límites de operación, revocación diferida y registro local protegido. Puede preservar función, pero exige analizar revocación, reloj, replay, pérdida de dispositivo y reconciliación.

C. Modo manual: operación excepcional con doble autorización y trazabilidad. Reduce dependencia digital, pero aumenta carga humana, error y riesgo de abuso.

No hay alternativa universalmente superior. Comparar mediante análisis de amenazas, hazards, privacidad, dependencias, carga, escenarios y criterios predefinidos.

### 10.3 Pruebas necesarias

1. partición del IdP y expiración de credenciales;
2. revocación durante desconexión;
3. desfase de reloj;
4. duplicación/replay de orden;
5. pérdida y robo de dispositivo;
6. corrupción del registro local;
7. restauración y reconciliación;
8. indisponibilidad parcial de base de datos;
9. carga extrema;
10. uso indebido del modo manual;
11. acceso a datos por roles y propósito;
12. validación del estado seguro si se interrumpe la función.

Registrar ground truth, semilla, versiones, configuración, resultados, fallos, intervalos y limitaciones. Un laboratorio sintético no valida el sistema real ni sustituye pruebas de campo autorizadas.

## 11. Investigación y experimentación reproducible

### 11.1 Diseño experimental

Toda investigación debe predefinir:
- pregunta y alcance;
- hipótesis falsables;
- unidad experimental;
- variables independientes/dependientes;
- covariables y factores de confusión;
- baseline y comparadores;
- dataset y procedencia;
- escenarios y ground truth;
- tamaño de muestra o justificación exploratoria;
- método estadístico;
- criterios de exclusión;
- criterios de parada;
- métricas y umbrales;
- amenazas a validez;
- protocolo de repetición.

Separar outcomes: disponibilidad, tareas esenciales completadas, acciones no autorizadas, impacto de privacidad, safety, tiempo de recuperación y completitud de evidencia. No colapsarlos en un score compuesto salvo que se justifique una función de utilidad y se discutan sus límites éticos y técnicos.

### 11.2 Amenazas a validez

- Interna: confusores, errores de implementación, contaminación entre grupos, orden de ejecución.
- Constructo: la métrica no representa la propiedad que se dice medir.
- Externa: escenarios sintéticos no generalizan a sistemas reales.
- Conclusión estadística: potencia baja, múltiples comparaciones, intervalos ignorados.
- Datos: sesgo de selección, falta de representatividad, etiquetas erróneas.
- Modelo: independencia asumida, distribuciones inadecuadas, variables omitidas.
- Operacional: comportamiento humano y carga real no representados.
- Reproducibilidad: versiones, seeds, datos o configuraciones no preservados.

## 12. Aplicabilidad colombiana: marco de revisión, no dictamen jurídico

La Ley 1581 de 2012 constituye una referencia central del régimen general de protección de datos personales en Colombia; el análisis concreto debe revisar ámbito, excepciones, principios, derechos, deberes de responsables/encargados y reglamentación vigente. La Ley 1273 de 2009 incorporó delitos relacionados con protección de información y datos, incluyendo atentados contra confidencialidad, integridad y disponibilidad de datos y sistemas. Estas leyes no sustituyen normas sectoriales, análisis contractual, regulación de infraestructura crítica ni interpretación jurídica actualizada.

Para aplicar FND-01.01 en Colombia:
1. identificar responsable, encargado, titular y flujos de datos;
2. determinar ámbito y base jurídica del tratamiento;
3. revisar transferencias/transmisiones y proveedores;
4. evaluar datos sensibles, menores y poblaciones vulnerables;
5. mapear incidentes y deberes de reporte aplicables;
6. revisar obligaciones sectoriales (financiero, salud, energía, telecomunicaciones, transporte, sector público);
7. verificar regulación y jurisprudencia vigente con fuentes oficiales;
8. documentar criterio jurídico competente.

Este apartado es orientación académica y no asesoría legal ni conclusión de cumplimiento.

## 13. Errores de razonamiento que un especialista debe detectar

1. “Tenemos cifrado, luego hay privacidad”: falso; el uso y la inferencia también importan.
2. “Tenemos 99,99 % de uptime, luego somos resilientes”: no demuestra resistencia a fallos correlacionados ni recuperación.
3. “Dos réplicas significan alta disponibilidad”: depende de causas comunes, quórum, conmutación, capacidad y dependencias.
4. “El control está en el catálogo, luego cumplimos”: no prueba aplicabilidad, implementación ni eficacia.
5. “El modelo predice 0,1 % de riesgo”: precisión aparente sin calidad de datos y validación.
6. “Fail-safe siempre significa apagar”: el estado seguro depende de función y hazard analysis.
7. “El backup está correcto porque terminó”: se requiere restauración, integridad, claves y validación.
8. “No hubo incidentes, por tanto el control funciona”: ausencia de evidencia de fallo no es evidencia suficiente de eficacia.
9. “La puntuación de riesgo es baja”: preguntar por incertidumbre, distribución, correlación y consecuencias irreversibles.
10. “La arquitectura es segura porque cada componente pasó pruebas”: falta composición, interfaces y estados.
11. “Más logging es mejor”: la observabilidad tiene costes de privacidad, seguridad, retención y exposición.
12. “La evaluación de un laboratorio equivale a producción”: los dominios de validez son diferentes.

## 14. Competencia avanzada y evidencia que debe exigirse

Un estudiante avanzado debe poder:
- construir un modelo de sistema, misión y contexto;
- distinguir todas las propiedades y explicar solapamientos/conflictos;
- identificar pérdidas, hazards, amenazas y escenarios;
- derivar requisitos verificables;
- seleccionar métodos y estándares según alcance;
- modelar dependencias y causa común;
- realizar análisis cuantitativo con supuestos y sensibilidad;
- diseñar arquitectura y modos degradados;
- demostrar eficacia con pruebas apropiadas;
- construir un argumento de assurance y declarar límites;
- defender trade-offs frente a contraejemplos;
- reconocer cuándo necesita especialista sectorial o autoridad regulatoria.

### Evaluación práctica propuesta (no administrada)

**Parte A — análisis (30 %):** sistema nuevo, límites, misión, stakeholders, escenarios, propiedades y dependencias.  
**Parte B — diseño (25 %):** requisitos, arquitectura, modos degradados, controles, privacidad y safety.  
**Parte C — cuantitativo (20 %):** confiabilidad/disponibilidad, causa común, incertidumbre y sensibilidad con datos provistos.  
**Parte D — assurance (15 %):** plan de verificación/validación, evidencia, claims, supuestos y riesgo residual.  
**Parte E — defensa oral/adversarial (10 %):** responder contraejemplos, fallos de supuestos y cambios de contexto.

**Criterio de aprobación propuesto:** no compensar un fallo crítico de safety, privacidad o autorización con puntos de otras áreas. Exigir defensa independiente, reproducibilidad, calidad de fuentes y justificación. Los pesos y umbrales deben pilotarse y validarse; no son una rúbrica aprobada.

## 15. Límites explícitos de este dossier

- No se reproduce el texto de estándares de pago ni se afirma haber leído el texto íntegro de normas ISO/IEC de acceso restringido.
- Los abstracts y páginas oficiales verifican alcance y estado, no todos los requisitos de cada norma.
- La revisión de NIST SP 800-160 Vol. 1/2, NISTIR 8062, SP 800-30 y marcos relacionados debe completarse con registro de capítulos, secciones y claims concretos antes de cerrar NC-01.
- No se ha realizado evaluación de un sistema industrial, médico o de transporte real.
- Los modelos cuantitativos son didácticos y simplificados.
- El marco colombiano necesita validación jurídica y sectorial.
- No se administró la evaluación de competencia descrita.
- No hay revisión disciplinar externa documentada.
- Este dossier es una ampliación de conocimiento para revisión manual, no certificación de nivel experto.

## 16. Fuentes primarias, normativas y académicas

La bibliografía detallada, estado, alcance, uso permitido y límites de cada fuente se conserva en el archivo hermano **FND-01.01_SOURCE_REGISTER_AND_CLAIM_MAP_V1_2026-12-10.md**. Las fuentes normativas y oficiales deben leerse en la edición y alcance aplicables. Se incorporan además dos referencias académicas fundacionales para evitar una visión reducida a marcos de ciberseguridad:

- Avižienis, A., Laprie, J.-C., Randell, B. y Landwehr, C. (2004). *Basic Concepts and Taxonomy of Dependable and Secure Computing*. IEEE Transactions on Dependable and Secure Computing, 1(1), 11–33. DOI: https://doi.org/10.1109/TDSC.2004.2. Texto PDF localizado: https://www.landwehr.org/2004-aviz-laprie-randell.pdf. Aporta la taxonomía de faults, errors, failures, dependability, reliability, availability, safety, maintainability y medios de tratamiento. Debe contrastarse con terminología sectorial actual.
- Leveson, N. (2012). *Engineering a Safer World: Systems Thinking Applied to Safety*. MIT Press. https://mitpress.mit.edu/9780262019868/engineering-a-safer-world/. Recurso y handbooks relacionados: https://psas.mit.edu/handbooks. Fuente para STAMP, STPA y análisis causal sistémico; no sustituye normas sectoriales.

Fuentes centrales oficiales:

- NIST SP 800-160 Vol. 1 Rev. 1 — Engineering Trustworthy Secure Systems. https://doi.org/10.6028/NIST.SP.800-160v1r1
- NIST SP 800-160 Vol. 2 Rev. 1 — Developing Cyber-Resilient Systems. https://doi.org/10.6028/NIST.SP.800-160v2r1
- NISTIR 8062 — An Introduction to Privacy Engineering and Risk Management in Federal Systems. https://doi.org/10.6028/NIST.IR.8062
- NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments. https://doi.org/10.6028/NIST.SP.800-30r1
- NIST CSF 2.0. https://doi.org/10.6028/NIST.CSWP.29
- NIST Privacy Framework 1.1 (2026). https://doi.org/10.6028/NIST.CSWP.40
- ISO/IEC/IEEE 15288:2023. https://www.iso.org/standard/81702.html
- ISO 31000:2018. https://www.iso.org/standard/65694.html
- IEC 60300-1:2024. https://webstore.iec.ch/en/publication/66489
- ISO 14971:2019. https://www.iso.org/standard/72704.html
- Ley 1581 de 2012, Colombia. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981
- Ley 1273 de 2009, Colombia. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=34492

---

**Dictamen editorial:** integrar este dossier a la biblioteca de FND-01.01 como material de estudio y contraste. Mantener el estado de madurez del subtema sin cambios hasta que el usuario realice su revisión manual y se ejecuten las evaluaciones y validaciones pendientes.
