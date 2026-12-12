# FND-01.01 — Cierre documental de brechas y revisión técnica ampliada (ciclo 10)

**Fecha de corte:** 2026-12-12  
**Unidad:** Foundations / FND-01.01  
**Estado:** ampliación de investigación para revisión humana. No constituye aprobación, certificación ni cierre de la no conformidad global NC-01.  
**Base:** dossier V1 y registro de fuentes V1, rama `codex/fnd-0101-deep-research-library-2026-12-10`.

## 1. Resultado ejecutivo

El ciclo 10 profundiza brechas técnicas que no quedaban suficientemente resueltas en el dossier inicial. Se han contrastado fuentes primarias oficiales y literatura técnica abierta sobre ingeniería de sistemas seguros, resiliencia cibernética, privacidad, confiabilidad, análisis de causa común, análisis de peligros y legislación colombiana.

### Hallazgos corregidos o reforzados

1. **Confiabilidad no es disponibilidad.** La primera se refiere al cumplimiento sin fallo durante una misión/intervalo y condiciones especificadas; la segunda a la capacidad de prestar el servicio cuando se requiere, incluyendo estados reparables y tiempos de restauración. No intercambiar métricas de misión con métricas de servicio.
2. **MTBF/MTTR no son fórmulas universales.** El cociente MTBF/(MTBF+MTTR) solo es una aproximación bajo definiciones consistentes y supuestos de régimen reparable. Para disponibilidad operacional deben separarse detección, diagnóstico, espera logística, reparación, restauración, validación y mantenimiento programado.
3. **La redundancia independiente es una hipótesis, no un hecho.** Los modelos en serie/paralelo son válidos solo si se justifican estructura lógica, independencia, cobertura, capacidad y definición de fallo. Fallos de causa común requieren modelado explícito.
4. **El modelo simplificado de causa común del dossier V1 debe tratarse como ilustrativo.** Su forma `A_sys=(1-Q_cc)[1-∏(1-A_i)]` solo es interpretable si `Q_cc` representa la probabilidad/indisponibilidad del evento común en la ventana definida y `A_i` son disponibilidades condicionales en ausencia de ese evento. No es el modelo beta-factor ni reemplaza FTA/Markov/CCF analysis. La expresión standby añade hipótesis adicionales y no debe emplearse como estimación de ingeniería sin validar estados, secuencias, cobertura y reparación.
5. **El análisis de safety no se reduce a FMEA o fault tree.** STPA aporta una perspectiva sistémica sobre restricciones de control, acciones de control inseguras y escenarios; se complementa con análisis basados en fallos cuando el sistema y el sector lo requieren.
6. **La privacidad requiere analizar efectos sobre personas.** La confidencialidad es necesaria en muchos escenarios, pero no suficiente: el tratamiento autorizado puede generar inferencias, discriminación, pérdida de autonomía, exposición, exclusión o sorpresa contextual. El marco PF 1.1 y NISTIR 8062 son recursos diferentes y sus taxonomías no deben mezclarse.
7. **La resiliencia es una propiedad de misión y sistema.** No equivale a uptime, backups, respuesta a incidentes ni continuidad documental. Exige anticipar, resistir, recuperar y adaptar, con objetivos medibles y pruebas de escenarios adversos.
8. **La assurance exige argumento, no solo controles.** Un requisito debe conectarse con arquitectura, implementación, verificación, validación, operación, límites y riesgo residual.

## 2. Modelo de análisis obligatorio para cualquier propiedad

Una afirmación de propiedad debe incluir, como mínimo:

`P = (S, B, M, C, H, U, K, E, A)`

- `S`: sistema de interés y versión/configuración.
- `B`: frontera, interfaces y dependencias.
- `M`: misión/función y resultados que deben preservarse.
- `C`: contexto técnico, humano, físico, organizacional, adversarial y legal.
- `H`: horizonte temporal o ventana de servicio.
- `U`: usuarios, población y terceros que pueden recibir consecuencias.
- `K`: criterio de aceptación, umbral y autoridad que lo aprueba.
- `E`: evidencia disponible, calidad, procedencia y límites.
- `A`: supuestos, incertidumbres y condiciones que invalidan la conclusión.

Esta plantilla es una herramienta didáctica propuesta, no una notación de ISO/NIST. Su función es impedir afirmaciones absolutas como “el sistema es seguro” sin declarar contra qué escenario, para quién, durante cuánto tiempo y con qué evidencia.

### 2.1 Separación de propiedades y criterios de aceptación

| Propiedad | Objeto primario | Criterio que debe quedar explícito | Evidencia que no basta por sí sola |
|---|---|---|---|
| Security | pérdidas de activos/funciones frente a condiciones adversas | pérdidas inaceptables, actores, escenarios, límites de autorización | checklist, escaneo, ausencia de incidentes |
| Safety | peligros y daños a personas/ambiente/bienes | severidad, exposición, límites operacionales, riesgo tolerable y autoridad | ausencia histórica de accidentes, FMEA aislada |
| Privacy | efectos del procesamiento sobre personas | finalidad, expectativas, población, derechos, impacto y autoridad | cifrado, consentimiento genérico, política publicada |
| Reliability | función sin fallo durante misión definida | función, criterio de fallo, duración, condiciones y población | uptime, media sin distribución |
| Availability | servicio utilizable cuando se necesita | servicio, población, ventana, degradación y dependencias | salud de proceso o ping |
| Maintainability | capacidad/tiempo para restaurar | alcance de reparación, recursos, logística y validación | MTTR que omite esperas y revalidación |
| Resilience | preservación/recuperación/adaptación de misión | funciones esenciales, escenarios, tiempos, límites y aprendizaje | backups, plan no ensayado, uptime histórico |

## 3. Dependability: fallos, errores y fallas de servicio

La taxonomía fundacional de Avižienis, Laprie, Randell y Landwehr distingue:
- **Fault (falta/defecto):** causa hipotética o real de un error.
- **Error:** parte del estado del sistema que puede conducir a una falla.
- **Failure (falla de servicio):** desviación del servicio entregado respecto del servicio correcto.
- **Threats:** faltas, errores y fallas que amenazan atributos de dependability/security.
- **Means:** prevención de faltas, tolerancia a faltas, eliminación de faltas y pronóstico de faltas.

La secuencia no siempre es una cadena simple: una falta puede permanecer latente; un error puede ser contenido; varias faltas pueden combinarse; y una falla puede crear condiciones para otra. El análisis debe declarar frontera y perspectiva.

### 3.1 Cuatro medios que no se deben confundir

1. **Fault prevention:** evitar la introducción o activación de faltas (procesos de desarrollo, diseño, capacitación, controles de configuración).
2. **Fault tolerance:** mantener el servicio correcto pese a faltas (detección de error, contención, redundancia, recuperación).
3. **Fault removal:** descubrir y eliminar faltas (verificación, pruebas, diagnóstico, corrección, regresión).
4. **Fault forecasting:** estimar presencia, creación y consecuencias de faltas (modelos, análisis probabilístico, FMEA, datos de campo).

No toda falla es un ataque; no toda vulnerabilidad es una falta física; no todo error llega a ser falla observable. Para ciberseguridad conviene añadir intención, adversario y explotación como dimensiones del escenario, sin destruir la distinción causal.

## 4. Confiabilidad: modelos y límites estadísticos

### 4.1 Definición operacional

Para una unidad no reparable durante una misión:

`R(t|x)=Pr(T_f>t | x)`

donde `T_f` es el tiempo al fallo definido y `x` resume condiciones de uso, configuración y perfil de misión. La probabilidad carece de sentido si el criterio de fallo no se define.

### 4.2 Modelo exponencial

Si se justifica tasa de fallo constante `λ`:

`R(t)=e^{-λt}`, `h(t)=λ`, `MTTF=1/λ`.

La distribución exponencial es el único modelo de vida continuo con tasa de fallo constante. No es adecuada automáticamente para desgaste, envejecimiento, burn-in, degradación, cambios de carga o software sujeto a cambios. No usarla porque simplifica el cálculo.

### 4.3 Modelo Weibull

Para datos de vida con parámetro de forma `β` y escala `η`:

`R(t)=exp[-(t/η)^β]`

- `β<1`: tasa de fallo decreciente en el modelo.
- `β=1`: caso exponencial.
- `β>1`: tasa de fallo creciente en el modelo.

La interpretación física depende del mecanismo de fallo; el ajuste estadístico por sí solo no identifica causalidad. Distribuciones Weibull, lognormal u otras deben elegirse con fundamento físico, ajuste y diagnóstico, no por conveniencia.

### 4.4 Datos censurados y sesgo

En ensayos de vida, una unidad que no falla antes de finalizar el ensayo aporta información censurada; no debe contarse como si hubiera fallado ni descartarse sin tratamiento. Se deben registrar:
- tiempo de exposición por unidad;
- fallos exactos y modo de fallo;
- censura derecha/intervalar;
- condiciones de ensayo y cambios de configuración;
- unidades retiradas por causas ajenas;
- población y selección de muestra.

La estimación por máxima verosimilitud puede manejar censura si la función de verosimilitud está bien especificada. Reportar intervalos de confianza/credibilidad y sensibilidad a modelo, no solo una cifra puntual.

## 5. Disponibilidad: descomposición operacional

Una expresión estacionaria habitual:

`A = MTBF/(MTBF+MTTR)`

solo debe usarse con definiciones compatibles de tiempo medio entre fallos y tiempo medio fuera de servicio, para un proceso reparable que alcance un régimen apropiado. En el uso operativo, distinguir:

- tiempo de detección;
- tiempo de diagnóstico;
- tiempo de decisión/autorización;
- tiempo de espera por personal, repuesto o proveedor;
- tiempo de reparación;
- tiempo de restauración de datos/configuración;
- tiempo de pruebas y validación antes de devolver a servicio;
- mantenimiento preventivo y ventanas planificadas.

El denominador y el numerador deben corresponder a la misma frontera y calendario. Una métrica que excluye mantenimiento, fallos parciales o indisponibilidad de dependencias puede mejorar artificialmente el porcentaje.

### 5.1 Disponibilidad percibida por el usuario

Definir SLI medible desde el punto de vista de la tarea:
- proporción de transacciones correctas y completas;
- latencia dentro de un umbral;
- frescura y consistencia de datos;
- tasa de errores por operación;
- disponibilidad por región, tenant, rol o función esencial;
- éxito en modo degradado.

Un endpoint HTTP 200 que entrega datos corruptos no satisface necesariamente el servicio. Un sistema que permanece “encendido” pero no puede autorizar operaciones tampoco está disponible para esa misión.

## 6. Redundancia y fallos de causa común

### 6.1 Modelos independientes de referencia

Para componentes en serie, todos requeridos, independientes y con criterio binario:

`A_series=∏_{i=1}^{n} A_i`.

Para redundancia paralela, basta un componente, independencia y conmutación ideal:

`A_parallel=1-∏_{i=1}^{n}(1-A_i)`.

Estas ecuaciones describen estructura lógica estática. No modelan automáticamente reparación, capacidad, colas, degradación, dependencia temporal, transición, cobertura ni causa común.

### 6.2 Modelos de causa común

La literatura de análisis de confiabilidad reconoce varios enfoques, entre ellos:
- **Basic Parameter Model:** introduce directamente probabilidad de evento común.
- **Beta-factor:** aproxima la fracción de la tasa total de fallo atribuible a causa común, principalmente para redundancia de dos canales bajo sus supuestos.
- **Multiple Greek Letter (MGL):** modela grupos de fallos comunes en sistemas con más canales.
- **Alpha-factor:** representa combinaciones de fallos comunes para configuraciones k-de-n.

No son intercambiables. La elección depende de arquitectura, datos, redundancia y nivel de detalle. El beta-factor no debe sustituirse por un porcentaje arbitrario ni inferirse de la mera existencia de dos réplicas.

### 6.3 Fuentes típicas de dependencia común

- misma región o proveedor cloud;
- misma red, DNS, energía, reloj o plano de control;
- mismo proveedor de identidad, KMS, CA o repositorio de artefactos;
- misma imagen, firmware, versión, pipeline o configuración;
- misma cuenta administrativa, secretos o credenciales;
- misma vulnerabilidad de software;
- error humano replicado por automatización;
- evento físico o ambiental compartido;
- saturación por carga común o cascada de reintentos.

La diversidad solo reduce dependencia si es real, relevante y se prueba. Dos marcas diferentes pueden compartir una dependencia subyacente.

### 6.4 Regla para el modelo simplificado V1

La expresión V1:

`A_sys=(1-Q_cc)[1-∏(1-A_i)]`

puede usarse únicamente como modelo pedagógico de dos capas: (a) evento común que deshabilita el conjunto, y (b) disponibilidad condicional de componentes independientes si no ocurre ese evento. Deben definirse horizonte, condición, interpretación de `Q_cc`, independencia condicional y si se trata de disponibilidad puntual o probabilidad de éxito de misión. No denominarlo beta-factor.

La expresión standby:

`A_standby=(1-Q_cc)[A_p+(1-A_p)A_s C]`

requiere además que `C` sea cobertura de conmutación en la demanda, que el standby esté disponible cuando se necesita, que el evento común se modele correctamente y que la fórmula sea coherente con la métrica temporal elegida. Sin un modelo de estados y tasas, es solo un cálculo didáctico estático.

**Recomendación de corrección curricular:** conservar estas expresiones en un recuadro de “modelo simplificado con supuestos fuertes”, y enseñar al lado cuándo usar FTA, RBD, Markov, simulación o análisis de CCF. No presentarlas como una ecuación general de disponibilidad.

## 7. Safety: análisis causal sistémico y barreras

### 7.1 Complementariedad de métodos

| Método | Pregunta típica | Fortalezas | Limitación si se usa solo |
|---|---|---|---|
| HAZID | ¿Qué peligros existen? | identificación temprana, amplia | depende de experiencia y alcance |
| HAZOP | ¿Qué desviaciones de parámetros producen peligros? | examen sistemático de desviaciones | puede centrarse en proceso/guía de palabras |
| FMEA/FMECA | ¿Cómo puede fallar cada elemento y qué efecto tiene? | modos de fallo y criticidad | enfoque local puede perder interacciones sistémicas |
| FTA | ¿Qué combinaciones pueden producir el evento superior? | estructura causal deductiva y cuantificación cuando hay datos | depende de completitud del árbol y supuestos probabilísticos |
| ETA | ¿Qué resultados siguen a un evento iniciador? | secuencias de barreras y consecuencias | depende de escenarios y probabilidades de ramas |
| STPA | ¿Qué restricciones de control faltan o qué acciones de control inseguras pueden causar pérdidas? | software, humanos, organización, interacciones y dinámica | requiere modelado sistémico y analistas entrenados |

STPA parte de pérdidas, peligros, restricciones de seguridad y estructura de control. Identifica acciones de control inseguras y escenarios que las producen. Es útil cuando el comportamiento peligroso surge de interacciones, incluso sin componente defectuoso. No sustituye análisis normativo, evaluación cuantitativa requerida ni autoridad sectorial.

### 7.2 Restricciones y estados seguros

Para cada función crítica definir:
- condición segura y condiciones bajo las que deja de serlo;
- límites físicos/operacionales;
- autoridad que ordena y ejecuta la transición;
- feedback y observabilidad;
- acciones prohibidas y acciones requeridas;
- comportamiento ante pérdida, retraso o corrupción de señales;
- modo degradado permitido y duración máxima;
- restauración y comprobación antes de reanudar.

“Fail-safe” no significa siempre apagar; “fail-secure” no significa siempre bloquear. La elección debe derivarse de consecuencias y restricciones de safety, security y misión.

## 8. Privacidad: conectar procesamiento con daño individual

### 8.1 Separación de marcos

- **NISTIR 8062 (2017):** informe técnico de ingeniería de privacidad; propone un modelo de riesgo basado en acciones de datos, problemas que pueden experimentar individuos e impactos, y objetivos de ingeniería predictability, manageability y disassociability.
- **NIST Privacy Framework 1.1 (2026):** marco voluntario de resultados para gestión organizacional del riesgo de privacidad. Su Core usa funciones Identify-P, Govern-P, Control-P, Communicate-P y Protect-P. La alineación con CSF 2.0 no convierte privacidad en una subcategoría de ciberseguridad ni elimina necesidades específicas de individuos.
- **Ley colombiana 1581/2012 y reglamentación aplicable:** obligaciones jurídicas cuyo análisis depende de rol, tipo de dato, finalidad, tratamiento, excepciones y sector. El marco NIST no sustituye la ley.

### 8.2 Matriz de acciones y efectos

| Acción de datos | Pregunta de ingeniería | Daño/efecto individual a explorar | Prueba posible |
|---|---|---|---|
| Recolectar/observar | ¿Era necesario y esperado? | intrusión, vigilancia, pérdida de autonomía | comparar campos con propósito aprobado |
| Inferir/clasificar | ¿Qué atributo se infiere y con qué error? | discriminación, estigma, exclusión | pruebas de error por población y revisión de inferencias |
| Vincular/correlacionar | ¿Qué nuevos datos revela la unión? | reidentificación, perfilado | prueba de linkage con datos auxiliares |
| Usar para nueva finalidad | ¿Existe autoridad y compatibilidad contextual? | sorpresa, manipulación, decisión inesperada | análisis de finalidad y evaluación de impacto |
| Divulgar/transferir | ¿Quién recibe y para qué? | pérdida de control, exposición, uso secundario | trazabilidad de destinatarios y contrato |
| Retener | ¿Qué necesidad justifica el plazo? | exposición prolongada, reutilización | verificación de TTL y borrado |
| Automatizar decisión | ¿Puede impugnarse y corregirse? | denegación, sesgo, falta de debido proceso | prueba de explicabilidad operativa, revisión y recurso |

La matriz no afirma que todo efecto sea ilegal; ayuda a descubrir escenarios que requieren evaluación contextual y jurídica. El daño de privacidad no se reduce a filtración de datos.

## 9. Riesgo, incertidumbre y decisiones

Separar al menos:
- **variabilidad aleatoria:** diferencias inherentes entre ejecuciones o entornos;
- **incertidumbre epistémica:** falta de conocimiento, medición o datos;
- **incertidumbre de modelo:** simplificación o estructura causal no validada;
- **incertidumbre de escenario:** eventos omitidos o combinación no contemplada;
- **incertidumbre normativa/organizativa:** criterios, roles o autoridad no definidos.

La pérdida puede ser vectorial:

`L=(L_{safety},L_{privacy},L_{mission},L_{financial},L_{legal},L_{reputation})`.

No sumar automáticamente componentes heterogéneos. Si se utiliza utilidad esperada o un score ponderado, declarar unidades, pesos, preferencias, autoridad y análisis de sensibilidad. Para daños graves de baja probabilidad, reportar escenarios, rangos, colas y límites, no solo media esperada.

Un registro de riesgo mínimo contiene: escenario, causa, evento, consecuencias por stakeholder, controles, evidencia, probabilidad/rango y fuente, incertidumbre, riesgo residual, propietario, fecha, disparadores de revisión y autoridad de aceptación.

## 10. Assurance: de requisito a argumento verificable

Para cada propiedad construir una cadena:

`Stakeholder need → Loss/Hazard/Privacy concern → Requirement → Architecture → Implementation → Verification → Validation → Operational evidence → Residual risk decision`

Distinguir:
- **Verificación:** ¿el elemento/sistema satisface requisitos especificados?
- **Validación:** ¿el sistema satisface necesidades y uso previsto en el contexto real?
- **Assurance:** ¿hay argumento y evidencia suficientes para justificar confianza en una afirmación delimitada?
- **Certificación/conformidad:** decisión formal bajo un esquema, norma y autoridad definidos; no se deduce de una prueba interna.

Un assurance case debería incluir claim, argument, evidence, assumptions, context, defeaters/alternativas y límites. Si la evidencia solo demuestra un componente, no elevar el claim al sistema completo. Registrar evidencia negativa y condiciones que refutan el argumento.

## 11. Aplicación integrada: plataforma de despacho con modo local

**Escenario:** una plataforma coordina servicios de campo; depende de proveedor de identidad, red, base de datos, KMS, telemetría y una aplicación local de contingencia. Una interrupción de identidad coincide con telemetría incompleta; existe riesgo de acceso indebido, pérdida de despacho, exposición de datos personales y decisiones operativas inseguras.

### 11.1 Pérdidas y propiedades

| Pérdida | Propiedad dominante | Interacción |
|---|---|---|
| orden crítica no llega | availability/reliability/resilience | seguridad de autorización, red y proveedor |
| operador no autorizado actúa | security | modo local y revocación |
| decisión de despacho causa daño | safety | datos obsoletos, feedback y supervisión humana |
| datos de ubicación se usan fuera de propósito | privacy | logging, replicación y acceso |
| recuperación reintroduce datos corruptos | integrity/reliability | backup, KMS, identidad y validación |

### 11.2 Requisitos ejemplo (no son valores universales)

- El modo local solo permite operaciones preaprobadas y de alcance limitado; la política especifica principal, recurso, función, duración, contexto, expiración y revocación.
- La operación degradada muestra frescura y procedencia de datos; no presenta información obsoleta como actual.
- La función crítica tiene un criterio de seguridad y una acción humana definida cuando no se puede verificar la información.
- El servicio mide tareas completadas correctamente por población/ventana, no solo proceso encendido.
- Los logs minimizan datos personales y separan identificadores operacionales de datos de ubicación; retención y acceso están definidos.
- La recuperación exige verificación de identidad, claves, configuración, integridad, sincronización y conciliación antes de restablecer autoridad plena.

### 11.3 Pruebas de escenario

1. IdP inaccesible, token válido y expirado.
2. Token revocado durante partición de red.
3. Desfase de reloj y duplicación/replay de órdenes.
4. KMS inaccesible durante recuperación.
5. Telemetría caída, incompleta o manipulada.
6. Proveedor regional caído y failover parcial.
7. Backup consistente en bytes pero lógicamente corrupto.
8. Operador cambia de rol durante modo local.
9. Datos personales copiados a logs y exportaciones.
10. Reconciliación genera órdenes duplicadas o contradictorias.

Para cada prueba registrar estado inicial, semilla/configuración, oráculo de resultado, telemetría, fallos, criterios de parada, evidencias, limitaciones y repetibilidad. No ejecutar pruebas destructivas sobre producción sin autorización y plan de seguridad.

## 12. Brechas que este ciclo reduce y las que permanecen

| Brecha previa | Tratamiento ciclo 10 | Estado honesto |
|---|---|---|
| R/A/M confundidos o con métricas incompletas | separación de misión, servicio y restauración | reforzada documentalmente; norma IEC íntegra pendiente |
| fórmulas de redundancia sin modelo CCF suficiente | límites y familias de modelos CCF | reforzada; estimación real requiere datos y especialista |
| STPA poco desarrollado | flujo conceptual, artefactos y complementariedad | reforzada con handbook MIT; aplicación real no ejecutada |
| privacidad descrita en abstracto | acciones, daños, pruebas y PF 1.1 | reforzada con Core 1.1; evaluación jurídica sectorial pendiente |
| incertidumbre resumida en score | tipos de incertidumbre y pérdida vectorial | reforzada; necesita datos y criterios del propietario |
| assurance sin límites explícitos | cadena de trazabilidad y defeaters | reforzada; caso no evaluado por tercero |
| trazabilidad de claims incompleta | claims C-16 a C-30 propuestos en registro V2 | requiere revisión de cobertura total del módulo |

### Pendientes que no pueden cerrarse con navegación pública solamente

1. Acceso legítimo al texto íntegro de ISO/IEC/IEEE 15288:2023, IEC 60300-1:2024 e IEC 61508, partes aplicables.
2. Lectura y trazabilidad exhaustiva, página por página, de todas las fuentes normativas que se citen como requisito.
3. Validación legal de Colombia considerando decretos, doctrina SIC, jurisprudencia, transferencias, excepciones y sector.
4. Revisión por especialistas independientes en safety, dependability, privacy engineering y systems security.
5. Laboratorios reproducibles con dataset, scripts, versiones, resultados brutos y repetición independiente.
6. Examen de transferencia a escenarios nuevos, corregido a ciegas por dos evaluadores competentes.
7. Evidencia operacional/sectorial que permita extrapolar fuera de modelos sintéticos.

## 13. Dictamen del ciclo 10

El ciclo 10 **reduce brechas documentales y técnicas importantes**, pero no demuestra por sí solo competencia experta ni cierra la NC-01 global. Se debe mantener FND-01.01 en estado de investigación ampliada / revisión manual. No modificar T0/O0, no aprobar el tema y no avanzar a FND-01.02.

La siguiente puerta correcta es una auditoría de cobertura afirmación→fuente→requisito→prueba→evidencia sobre el módulo curricular completo, seguida de evaluación práctica y revisión independiente. La ausencia de acceso al texto autorizado de una norma debe permanecer visible como limitación, nunca rellenarse con inferencias del abstract.

## 14. Fuentes primarias y técnicas consultadas en este ciclo

- NIST SP 800-160 Vol. 1 Rev. 1: https://doi.org/10.6028/NIST.SP.800-160v1r1
- NIST SP 800-160 Vol. 2 Rev. 1: https://doi.org/10.6028/NIST.SP.800-160v2r1
- NIST Privacy Framework 1.1: https://doi.org/10.6028/NIST.CSWP.40
- NIST Privacy Framework 1.1 Core y recursos: https://www.nist.gov/privacy-framework
- NISTIR 8062: https://doi.org/10.6028/NIST.IR.8062
- Avižienis et al. (2004), repositorio University of Maryland: https://drum.lib.umd.edu/items/6b297ffc-373b-404f-be3a-70cc849e21fd
- NIST/SEMATECH e-Handbook, exponential model: https://www.itl.nist.gov/div898/handbook/apr/section1/apr161.htm
- NIST/SEMATECH e-Handbook, Weibull model: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm
- NIST/SEMATECH e-Handbook, model selection: https://www.itl.nist.gov/div898/handbook/apr/section2/apr21.htm
- NIST/SEMATECH e-Handbook, reliability data analysis: https://www.itl.nist.gov/div898/handbook/apr/section4/apr4.htm
- NASA Probabilistic Risk Assessment Procedures Guide, CCF: https://ntrs.nasa.gov/api/citations/20120001369/downloads/20120001369.pdf
- NASA Fault Tree Handbook with Aerospace Applications: https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Fault%20Tree%20Handbook_NASA.pdf
- MIT PSAS STPA/CAST handbooks: https://psas.mit.edu/handbooks
- Ley 1581 de 2012, Función Pública: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981
- Ley 1581 de 2012, compilación Cancillería: https://www.cancilleria.gov.co/normograma/compilacion/docs/ley_1581_2012.htm

**Límite de revisión:** las páginas oficiales y los documentos abiertos citados fueron inspeccionados para las afirmaciones señaladas. No se afirma lectura integral de estándares ISO/IEC de pago ni auditoría jurídica. Los enlaces permiten al revisor repetir y ampliar la consulta.
