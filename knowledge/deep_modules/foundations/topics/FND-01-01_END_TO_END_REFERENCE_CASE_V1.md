# FND-01.01 — Caso integral de referencia: control local y supervisión remota de proceso — V1

**Tipo:** caso sintético para enseñanza, análisis y diseño; no representa una planta real ni un análisis HAZOP/LOPA/FMEA completo.  
**Estado:** propuesta de referencia en frío; no ejecutada, no validada por ingeniería de proceso ni por autoridad sectorial.  
**Propósito:** conectar misión, pérdidas, hazards, amenazas, fallos, privacidad, requisitos, arquitectura, métricas, pruebas y assurance en una sola cadena trazable.

**Anexo complementario:** [data map, FMEA conceptual, registro de riesgo y matriz de pruebas — ciclo 9](FND-01-01_END_TO_END_REFERENCE_CASE_APPENDIX_CYCLE9.md).

## 1. Contexto, misión y límites

Una organización opera una instalación hipotética de tratamiento de agua. Un controlador local recibe señales de sensores y gestiona un proceso físico. Una pasarela permite supervisión remota y solicitudes de cambio autorizadas. La identidad central, DNS, administración del proveedor y almacenamiento de telemetría son dependencias externas al controlador local.

**Misión:** mantener las funciones del proceso dentro de los requisitos aprobados por la autoridad de proceso, proteger a trabajadores y población, conservar integridad de medición y órdenes, y recuperar supervisión confiable después de perturbaciones.

**Fuera de alcance:** parámetros químicos, consignas, temperaturas, presiones, dosis, secuencias físicas, diseño de interlocks y cualquier instrucción operacional. Esos valores y decisiones pertenecen a ingeniería de proceso, safety y autoridad competente. No se presume que el agua sea para consumo humano; aplicabilidad regulatoria debe confirmarse.

### 1.1 Sistema de interés

Incluye:
- sensores y acondicionamiento de señal;
- controlador local, lógica de proceso y actuadores;
- HMI/operador local;
- pasarela remota y DMZ;
- identidad, autenticación y autorización;
- DNS y plano de administración;
- proveedor de actualización/firmware;
- configuración, claves y repositorio de recuperación;
- telemetría, registros y almacenamiento;
- personal de operación, mantenimiento, ingeniería, seguridad, privacidad y proveedores.

### 1.2 Stakeholders y autoridad

| Stakeholder | Necesidad / autoridad | Límite |
|---|---|---|
| Responsable de proceso | Define límites de proceso y criterios de operación/degradación | No delegar en equipo ciberseguridad la selección de consignas |
| Responsable de safety | Aprueba análisis de peligros, barreras y estados seguros | No inferir aceptación por una prueba informática |
| Operación | Ejecuta procedimientos autorizados y comunica anomalías | No improvisar bypass |
| Ingeniería de sistemas | Mantiene requisitos, arquitectura, estados y trazabilidad | No aceptar requisitos ambiguos |
| Ciberseguridad | Analiza amenazas, identidad, integridad y recuperación | No redefinir límites físicos |
| Privacidad / legal | Determina finalidad, minimización, retención y obligaciones | No asumir que cifrado resuelve privacidad |
| Proveedor | Entrega soporte y actualizaciones controladas | No mantener autoridad privilegiada ilimitada |
| Autoridad de riesgo | Acepta riesgo residual dentro de competencia y mandato | No aceptar riesgos fuera de su autoridad |

## 2. Pérdidas, objetivos y propiedades

### 2.1 Pérdidas temidas (losses)

- L-01: daño a personas, trabajadores o comunidad.
- L-02: incumplimiento de requisitos de calidad del servicio/proceso.
- L-03: pérdida de control o supervisión que impida tomar decisiones autorizadas.
- L-04: cambio no autorizado o no íntegro de una orden, configuración o firmware.
- L-05: pérdida de capacidad de recuperar un estado confiable.
- L-06: exposición o uso secundario injustificado de datos personales de operadores.
- L-07: pérdida de evidencia necesaria para investigación y rendición de cuentas.

### 2.2 Objetivos de protección

- O-01: evitar estados físicos peligrosos conforme al análisis de peligros aprobado.
- O-02: mantener funciones esenciales dentro de un modo degradado validado cuando se pierda supervisión remota.
- O-03: impedir que una identidad, orden, firmware o configuración no autorizada modifique el proceso.
- O-04: detectar y diagnosticar señales contradictorias sin seleccionar arbitrariamente un sensor.
- O-05: recuperar identidad, claves, configuración, firmware y datos con integridad demostrada.
- O-06: minimizar datos personales y limitar finalidad, acceso y retención.
- O-07: preservar evidencia íntegra y proporcional.

### 2.3 Propiedades: no colapsar en un score único

| Propiedad | Pregunta en este caso | Evidencia pertinente |
|---|---|---|
| Security | ¿Se evitan pérdidas de activos y órdenes no autorizadas? | modelo de amenazas, autorización, integridad, pruebas negativas |
| Safety | ¿Se evita alcanzar estados peligrosos bajo condiciones definidas? | hazard analysis, requisitos de safety, barreras, validación sectorial |
| Privacy | ¿El tratamiento de datos de operadores evita problemas injustificados? | data map, finalidad, minimización, retención, acceso, evaluación |
| Reliability | ¿La función local cumple lo especificado sin fallo durante la misión definida? | criterios de función, perfiles, pruebas y datos de fallo |
| Availability | ¿La función requerida está disponible cuando se necesita, incluso con degradación? | ventana, población, estado, SLO, dependencias |
| Resilience | ¿Se anticipa, resiste, recupera y adapta el sistema ante adversidad? | escenarios, modos, tiempo hasta estado confiable, integridad y ejercicios |

Una propiedad puede mejorar mientras otra empeora. No sumar todos los resultados sin justificar pesos, escalas y derechos involucrados.

## 3. Modelos de arquitectura y flujos

### 3.1 Flujo funcional y de autoridad

`Sensor → acondicionamiento → controlador local → actuador → proceso`

`Operador remoto → identidad/autorización → pasarela → validación local de orden → controlador`

`Firmware/configuración → repositorio de confianza → validación → controlador`

`Eventos de proceso/identidad → filtrado/minimización → registro protegido → análisis autorizado`

El flujo de autoridad es distinto del flujo de datos. El proveedor puede distribuir una actualización, pero no debe adquirir automáticamente autoridad para aprobarla, instalarla o cambiar parámetros. La pasarela transporta solicitudes, pero no sustituye la autoridad local de seguridad de proceso.

### 3.2 Dependencias y posibles causas comunes

| Dependencia | Elementos afectados | Modo de fallo común | Evidencia necesaria |
|---|---|---|---|
| IdP central | pasarela, administración, operadores | pérdida de autenticación/autorización | arquitectura, cachés, TTL, revocación, prueba de partición |
| DNS | servicios remotos y administración | resolución incorrecta/no disponible | topología, zonas, DNS alternativo y prueba |
| Plano de administración | regiones, controladores gestionados | cambio malicioso o error propagado | separación administrativa, cuentas, registros |
| Proveedor de firmware | múltiples dispositivos | artefacto comprometido o error común | firma, procedencia, revisión, rollback |
| KMS/clave de firma | firmware, configuración, logs | indisponibilidad o compromiso de raíz de confianza | inventario, estados, rotación, recuperación |
| Alimentación/entorno | sensores y controladores | fallo simultáneo | análisis físico y diseño de independencia |
| Configuración compartida | regiones y equipos | propagación de error | baseline, versionado, drift y pruebas |

No calcular redundancia como independencia sin modelar estas dependencias.

## 4. Taxonomía causal: hazard, threat, fault, failure, harm

| ID | Tipo | Evento/condición | Posible consecuencia | Qué no se puede inferir |
|---|---|---|---|---|
| HZ-01 | Hazard | estado físico fuera de límites seguros definidos | daño potencial | no identifica por sí mismo la causa |
| TH-01 | Threat event | abuso de credencial privilegiada | orden no autorizada | no prueba que el proceso cambió |
| FL-01 | Fault | sensor deriva o queda congelado | estimación incorrecta | no prueba ataque |
| FL-02 | Fault | pérdida de comunicación con IdP | administración remota no disponible | no implica necesariamente que el control local se detenga |
| FA-01 | Failure | controlador deja de cumplir función requerida | pérdida de función local | requiere criterio de función y evidencia |
| EX-01 | Exposure | operador o comunidad queda expuesto a condición peligrosa | probabilidad/severidad de daño | no equivale a daño materializado |
| HM-01 | Harm | daño a persona, propiedad o ambiente | consecuencia materializada | requiere evidencia y clasificación competente |

El análisis debe construir cadenas causales: fuente/evento → precondiciones → estado del sistema → exposición → consecuencia, incluyendo barreras, incertidumbre y evidencia faltante.

## 5. Escenarios y análisis

| ID | Escenario | Propiedades en tensión | Decisión no autorizada que debe evitarse | Evidencia para decidir |
|---|---|---|---|---|
| SC-01 | IdP inaccesible; controlador local sigue activo | availability, security, safety, resilience | asumir que el control local es seguro sin validar su modo | arquitectura local, estados, análisis de peligros, prueba de partición |
| SC-02 | Sensores divergen después de actualización | integrity, reliability, safety, security | escoger sensor o atribuir causa a actualización sin datos | calibración, versiones, firma, logs, diagnóstico independiente |
| SC-03 | Dos regiones comparten IdP y administración | availability, resilience, security | afirmar independencia por tener dos regiones | grafo de dependencias, prueba de fallo común |
| SC-04 | Logs incluyen identidad y patrones de turno sin retención | privacy, accountability, security | conservar todo indefinidamente por “forense” | data map, finalidad, minimización, acceso, retención |
| SC-05 | Backup restaurado antes de revocar credenciales | resilience, integrity, security | volver a servicio normal solo porque RTO se cumplió | revocación, integridad de configuración, firmware, claves, reaceptación |
| SC-06 | Proveedor comparte cuenta privilegiada | security, privacy, reliability | aceptar atribución por cuenta compartida | identidad individual, autorización, sesión, supervisión y contrato |

### 5.1 Alternativas de contingencia

| Alternativa | Beneficio potencial | Riesgo/condición | Criterio de selección |
|---|---|---|---|
| A — Central-only; bloquear administración ante pérdida IdP | evita acceso remoto no autenticado | puede impedir intervención autorizada | aceptable solo si función esencial local y procedimientos están validados |
| B — Autorización local limitada y temporal | conserva algunas acciones autorizadas durante partición | riesgo de revocación tardía, caché obsoleta y credencial local | requiere scope mínimo, TTL, revocación, registro, límites y pruebas |
| C — Acceso de emergencia con aprobación humana | habilita intervención excepcional controlada | presión operacional puede degradar separación de funciones | identidad individual, doble aprobación según criticidad, expiración y revisión posterior |
| D — Detener actividad remota no esencial | reduce exposición | puede reducir disponibilidad de supervisión | requiere procedimiento y evaluación de efectos sobre misión/safety |
| E — Conmutar a región secundaria | puede recuperar dependencias regionales | no resuelve IdP, KMS o administración compartidos | solo después de demostrar independencia de fallos relevantes |

No existe una alternativa universalmente mejor. La decisión requiere análisis de peligros, misión, restricciones, evidencia y autoridad competente.

## 6. Requisitos verificables derivados

Los criterios físicos/sectoriales deben ser definidos por la autoridad competente. Los siguientes requisitos no inventan valores de proceso.

| ID | Requisito | Condición | Comportamiento requerido | Criterio de aceptación | Verificación |
|---|---|---|---|---|---|
| RQ-01 | Límites de proceso | cualquier origen de orden | controlador aplica límites aprobados independientemente de la pasarela | ninguna orden externa puede anular los límites aprobados | inspección de diseño + pruebas de banco autorizadas |
| RQ-02 | Identidad y autorización | orden remota | cada orden se vincula a identidad individual, acción, recurso, vigencia y autorización | órdenes anónimas, expiradas, revocadas o fuera de scope se rechazan | pruebas positivas/negativas |
| RQ-03 | Frescura y secuencia | repetición/reordenamiento de órdenes | validar nonce/contador/versión y contexto temporal | replay o orden fuera de secuencia no produce cambio | análisis y pruebas negativas |
| RQ-04 | Modo local degradado | pérdida IdP/DNS/remoto | mantener solo funciones locales autorizadas dentro de envolvente validada | transiciones y límites coinciden con el análisis de proceso aprobado | análisis de estados + banco aislado |
| RQ-05 | Diagnóstico de sensor | divergencia/fallo de señal | detectar discrepancia y activar diagnóstico/procedimiento aprobado | no seleccionar arbitrariamente una fuente; registrar causa/estado | pruebas con señales sintéticas |
| RQ-06 | Firmware/configuración | actualización/recuperación | verificar procedencia, firma, versión, compatibilidad y rollback | artefactos no autorizados o no verificables se rechazan | inspección y pruebas de integridad |
| RQ-07 | Privacidad de telemetría | captura/almacenamiento | recolectar solo atributos necesarios por finalidad aprobada | campos, acceso y retención coinciden con política y obligación aplicable | inspección de esquema y prueba de eliminación |
| RQ-08 | Evidencia de auditoría | eventos de alto impacto | registrar actor, acción, recurso, resultado, tiempo confiable y procedencia con minimización | eventos críticos son íntegros, trazables y accesibles solo a roles autorizados | pruebas de integridad, pérdida y acceso |
| RQ-09 | Recuperación confiable | restauración de backup | iniciar en recuperación aislada; reconciliar claves, identidad, firmware, configuración y datos | no retorna a estado normal hasta cumplir criterios y autorización | ensayo de recuperación aislado |
| RQ-10 | Dependencias compartidas | cambio de arquitectura/proveedor | identificar dependencias comunes y escenarios de fallo correlacionado | ninguna afirmación de independencia sin evidencia | revisión de grafo y pruebas de fallo |

Cada requisito debe tener owner, origen, prioridad, riesgo, criterio cuantitativo cuando proceda, método, evidencia, autoridad y trazabilidad. Los valores y tolerancias de proceso no se completan hasta que el dueño del proceso los proporcione.

## 7. Métricas: definición antes de medir

| Métrica | Fórmula/definición | Unidad y denominador | Advertencia |
|---|---|---|---|
| Task completion | tareas esenciales completadas / tareas esenciales intentadas bajo escenario | proporción por escenario y ventana | no mezclar tareas de distinta criticidad |
| Unauthorized acceptance | órdenes no autorizadas aceptadas / órdenes no autorizadas presentadas | proporción; conjunto de casos negativos | cualquier aceptación puede ser una falla crítica |
| Service availability | tiempo en estado de servicio utilizable / tiempo requerido en ventana | proporción por servicio y población | definir degradación aceptable y dependencias |
| Time to trusted state | instante de aceptación del estado confiable − instante de inicio de recuperación | tiempo | distinto del tiempo hasta proceso “arriba” |
| Recovery integrity | comprobaciones de integridad superadas / comprobaciones requeridas | proporción y lista de fallos | un porcentaje no compensa una comprobación crítica fallida |
| Personal data exposure | número/clase de atributos personales innecesarios observados en telemetría | conteo por dataset/ventana | no es por sí sola una medida de daño a individuos |
| Evidence completeness | eventos requeridos con procedencia y campos válidos / eventos requeridos según ground truth | proporción | completitud no prueba atribución ni no repudio |

Antes de ejecutar, establecer población, escenario, ventana, baseline, datos, incertidumbre, umbrales y regla de parada. No inventar un SLO, umbral safety o retención sin autoridad y contexto.

## 8. Máquina de estados conceptual

| Estado | Entrada/guarda | Funciones permitidas | Salida/autoridad |
|---|---|---|---|
| NORMAL | servicios, sensores y validaciones dentro de criterios aprobados | operación autorizada | evento de degradación o mantenimiento |
| DEGRADED_LOCAL | pérdida remota o dependencia, y modo local previamente validado | solo funciones locales dentro de límites aprobados | restauración de dependencias y comprobaciones |
| MAINTENANCE | autorización, ventana y controles de mantenimiento | tareas aprobadas, alcance limitado | cierre de trabajo y verificación |
| RECOVERY_ISOLATED | incidente/restauración/compromiso sospechado | diagnóstico, validación y reconstrucción; sin reanudación normal | checks de integridad y autorización |
| CONTROLLED_REENTRY | criterios de reaceptación satisfechos | funciones progresivas definidas por autoridad | aceptación formal de operación |
| STOP/SAFE_STATE | condición definida por análisis de peligros | comportamiento seguro sectorialmente determinado | autoridad de proceso/safety |

No se especifica el estado físico seguro ni se dan instrucciones para actuar sobre un proceso real. El análisis de peligros determina guardas y acciones.

## 9. Verificación, validación y pruebas futuras

### 9.1 Verificación estática
- trazabilidad de cada requisito a pérdida, hazard/threat/failure y stakeholder;
- consistencia entre arquitectura, flujos, permisos, estados y procedimientos;
- análisis de dependencia común y autoridad;
- revisión de esquema de datos, finalidad y retención;
- revisión de supuestos de métricas y fórmulas;
- análisis de seguridad de firmware/configuración y recuperación.

### 9.2 Pruebas futuras en laboratorio aislado
- IdP ausente, DNS fallido, token expirado, token revocado;
- orden repetida, fuera de secuencia, firma inválida o scope incorrecto;
- divergencia de sensores sintéticos y reloj fuera de tolerancia definida;
- firmware/configuración alterados;
- pérdida de región y dependencia común;
- restauración con credencial antigua o evidencia caducada;
- eliminación/retención de datos personales sintéticos.

Cada prueba debe registrar precondiciones, versión, semilla, resultado esperado, resultado observado, logs, hash, anomalías, criterio de parada y limpieza. No se han ejecutado estas pruebas de sistema.

### 9.3 Validación
La validación requiere demostrar que la solución satisface necesidades de stakeholders en el contexto de uso previsto. Requiere responsables de proceso, safety, operación, privacidad y seguridad; un test unitario o una revisión de diseño no sustituye la validación.

## 10. Argumento de assurance (estructura GSN simplificada)

**Claim G0:** el diseño propuesto protege las funciones esenciales y limita pérdidas inaceptables bajo los escenarios definidos, dentro del alcance sintético.

- **Strategy S0:** descomponer por seguridad de órdenes, límites de proceso, operación degradada, privacidad, recuperación y evidencia.
- **Subclaim G1:** las órdenes remotas no autorizadas/no frescas no se ejecutan.
  - **Evidence E1:** matriz de permisos, requisitos RQ-02/RQ-03, pruebas negativas propuestas.
- **Subclaim G2:** el plano remoto no puede anular límites de proceso aprobados.
  - **Evidence E2:** arquitectura, análisis de peligros y pruebas de banco propuestas.
- **Subclaim G3:** las funciones locales permanecen dentro de un modo degradado validado.
  - **Evidence E3:** análisis de estados, autoridad de proceso y pruebas de partición propuestas.
- **Subclaim G4:** la telemetría limita riesgo de privacidad y conserva evidencia necesaria.
  - **Evidence E4:** data map, finalidad, minimización, retención, controles de acceso y pruebas propuestas.
- **Subclaim G5:** recuperación no reanuda operación normal hasta recuperar confianza.
  - **Evidence E5:** checklist de integridad, revocación, firmware/configuración y autorización de reentrada.
- **Assumptions:** arquitectura y requisitos de proceso reales son proporcionados por responsables; el laboratorio representa el alcance definido; los datos son sintéticos.
- **Defeaters:** dependencia omitida, sensor de causa común, compromiso de clave raíz, error sistemático de requisitos, amenaza no modelada, modo degradado no validado, datos de entrenamiento sesgados.
- **Conclusión permitida:** existe un diseño conceptual con trazabilidad y pruebas propuestas. No hay evidencia para afirmar que una instalación real sea segura, confiable, privada o resiliente.

## 11. Revisión crítica del propio caso

### Qué sí aporta
- una cadena trazable desde misión y pérdidas hasta requisitos, arquitectura, métricas, estados, pruebas y assurance;
- separación de causas accidentales, adversariales, fallos, peligros y daños;
- tratamiento explícito de dependencias comunes;
- criterios de aceptación sin inventar parámetros físicos;
- separación entre verificación, validación y operación.

### Qué no resuelve
- no es HAZOP, LOPA, FMEA sectorial ni análisis de seguridad funcional completo;
- no demuestra independencia de sensores o regiones;
- no fija valores de proceso, SLO, RTO, RPO ni retención;
- no valida la arquitectura con operadores ni stakeholders;
- no ejecuta pruebas ni demuestra eficacia;
- no sustituye normas sectoriales, legislación ni revisión externa.

## 12. Dictamen

Este caso fortalece L3, L5, L6, L7 y L10 de FND-01.01 como material didáctico y de diseño. Todas las pruebas de sistema permanecen propuestas. El caso no constituye evidencia de ejecución ni de competencia del estudiante.

**Estado:** contenido de referencia añadido; pendiente de revisión disciplinar independiente, adaptación sectorial y administración ciega. **FND-01.01 permanece T0/O0; no pasa T4.**
