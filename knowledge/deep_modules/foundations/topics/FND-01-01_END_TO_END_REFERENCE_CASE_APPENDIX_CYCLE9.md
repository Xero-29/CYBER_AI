# FND-01.01 — Anexo del caso integral: data map, FMEA conceptual, riesgo y pruebas — ciclo 9

**Caso vinculado:** [FND-01-01_END_TO_END_REFERENCE_CASE_V1.md](FND-01-01_END_TO_END_REFERENCE_CASE_V1.md)  
**Estado:** material sintético de diseño; no HAZOP/LOPA aprobado, no análisis sectorial completo, no prueba de sistema real.  
**Regla:** no inventar parámetros físicos, niveles de riesgo, plazos legales de retención ni umbrales operativos.

## 1. Privacy data map sintético

| ID | Dato/campo | Sujeto | Propósito legítimo a justificar | ¿Personal? | Riesgo de privacidad | Tratamiento propuesto | Retención |
|---|---|---|---|---|---|---|---|
| PD-01 | identificador nominal de operador | trabajador | autenticación y atribución de acción | Sí | exposición, vigilancia excesiva, uso secundario | identidad en repositorio separado; acceso por rol | definir por finalidad/obligación |
| PD-02 | ID seudónimo de sesión | trabajador | correlación técnica y auditoría | Puede ser | reidentificación por enlace | rotación/segregación de tabla de enlace | definir por finalidad |
| PD-03 | acción administrativa | trabajador/proveedor | auditoría de cambios | Puede ser | perfilado de comportamiento | registrar acción/recurso/resultado; evitar payload innecesario | definir por riesgo y obligación |
| PD-04 | dirección IP/dispositivo | trabajador/proveedor | seguridad de sesión y diagnóstico | Puede ser | localización/identificación indirecta | minimizar precisión y acceso | definir por finalidad |
| PD-05 | medición de proceso | no necesariamente persona | control y diagnóstico | Normalmente no, pero contexto puede asociarla | inferencia sobre turno/actividad | separar de identificadores y controlar correlación | según necesidad técnica |
| PD-06 | token/credencial | cuenta humana o workload | autenticación | Vinculable a persona o servicio | suplantación/abuso | no registrar secreto; registrar ID de evento/claims mínimos | nunca conservar token en logs |
| PD-07 | grabación de sesión | trabajador/proveedor | investigación de cambios críticos | Sí / altamente identificable | vigilancia, exposición de secretos y datos de terceros | activar solo por finalidad; enmascarar secretos; acceso restringido | plazo documentado y eliminación verificable |

### 1.1 Ciclo de vida y controles

1. **Recolección:** declarar propósito, base jurídica aplicable, campos y responsable antes de registrar.
2. **Uso:** limitar cada dato al propósito; no reutilizar registros de seguridad para evaluación laboral sin análisis jurídico/ético.
3. **Almacenamiento:** separar identificadores directos, proteger claves de seudonimización y limitar privilegios.
4. **Acceso:** registrar consultas privilegiadas y revisar accesos; la existencia de cifrado no resuelve uso autorizado excesivo.
5. **Compartición:** documentar destinatarios, proveedor, jurisdicción y transferencias.
6. **Retención:** establecer plazo por categoría y propósito; no fijar una duración genérica sin base jurídica/operacional.
7. **Eliminación:** verificar réplicas, exportaciones, backups y copias del proveedor; definir excepciones de preservación legal.
8. **Derechos y reclamaciones:** definir canal y responsables según el marco legal aplicable.

**Datos faltantes para caso real:** responsable/encargado, base jurídica, ubicación, población, finalidades exactas, transferencias, contratos, categorías especiales, reglas laborales y obligaciones sectoriales.

## 2. FMEA conceptual (sin puntuación inventada)

No asignar Severity/Occurrence/Detection ni RPN hasta definir la escala y reunir evidencia con ingeniería competente. Una puntuación ordinal sin método validado puede inducir falsa precisión.

| ID | Elemento/función | Modo de fallo | Causa plausible | Efecto local | Efecto de sistema | Detección/evidencia | Acción/decisión requerida |
|---|---|---|---|---|---|---|---|
| FM-01 | sensor | deriva/congelamiento | envejecimiento, entorno, alimentación, firmware | medición no representativa | control puede actuar sobre estado falso | diagnóstico, calibración, comparación independiente | procedimiento de proceso aprobado; no escoger sensor por conveniencia |
| FM-02 | IdP | no disponible | red, proveedor, configuración | autenticación remota falla | administración degradada | telemetría de IdP, prueba de partición | evaluar modo local validado y límites |
| FM-03 | pasarela | acepta orden replay | validación de frescura/contador defectuosa | orden antigua reejecutada | cambio no autorizado o fuera de contexto | pruebas de replay, secuencia y logs | rechazo por diseño y test negativo |
| FM-04 | plano admin | cuenta compartida comprometida | proveedor, secreto, mala segregación | cambios no atribuibles | compromiso multi-región | inventario IAM, logs, sesión | identidad individual, alcance y expiración |
| FM-05 | firmware | artefacto no íntegro | cadena de suministro, clave comprometida | ejecución de software no aprobado | comportamiento alterado | firma, procedencia, hash, secure boot | cuarentena, verificación y reaceptación |
| FM-06 | recuperación | restaura estado antiguo | backup obsoleto, credencial previa | identidad/configuración no reconciliada | regreso a operación no confiable | pruebas de restauración, revocación y diff | recovery aislado y controlled re-entry |
| FM-07 | telemetría | sobrecaptura/retención indefinida | logging por defecto | datos personales innecesarios | daño a privacidad y exposición secundaria | schema audit, acceso, retención | minimización, finalidad y eliminación |

### 2.1 FMEA: límites de uso

- FMEA organiza modos de fallo; no demuestra exhaustividad ni probabilidad.
- No sustituye análisis de peligros, fault tree, HAZOP, LOPA ni análisis de ciberamenazas.
- Fallos de causa común deben representarse explícitamente; no sumarlos como fallos independientes.
- Cualquier efecto sobre safety requiere revisión de la autoridad y método sectorial.

## 3. Registro de riesgo cualitativo y evidencia faltante

| ID | Escenario | Consecuencia a evitar | Incertidumbre dominante | Owner competente | Evidencia mínima antes de decisión |
|---|---|---|---|---|---|
| RK-01 | señal de sensor no confiable | estado físico peligroso | exactitud, causa, independencia y exposición | proceso/safety | calibración, hazard analysis, historial, diagnóstico |
| RK-02 | IdP compartido no disponible | pérdida de función esencial o acceso inseguro | modo local, cache, revocación | sistemas/operación | arquitectura, requisitos y ensayo autorizado |
| RK-03 | orden remota comprometida | cambio no autorizado/peligroso | identidad, autorización, frescura, límite local | seguridad/proceso | pruebas negativas, modelo de autoridad y límite |
| RK-04 | firmware/configuración comprometidos | pérdida de integridad/confianza | procedencia, raíz de confianza, rollback | ingeniería/proveedor | cadena de suministro, firma, inventario y test |
| RK-05 | datos personales sobreexpuestos | daño a individuos | reidentificación, propósito, transferencias | privacidad/legal | data map, base jurídica, evaluación y contratos |
| RK-06 | recuperación incompleta | reanudar sistema no confiable | revocación, estado de backup, consistencia | recuperación/operación | restore test, checks, autorización y evidencia |

No se asignan probabilidades ni severidades numéricas. El responsable del sistema debe definir escalas, tolerancias, umbrales y criterios de aceptación con evidencia. Si el dato no existe, se registra como incertidumbre, no como cero.

## 4. Modelo lógico de dependencias

Representar el sistema como grafo dirigido y etiquetar cada arista:
- dependencia funcional;
- dependencia de autoridad;
- dependencia de datos;
- dependencia de suministro;
- dependencia de energía/entorno;
- dependencia de recuperación.

Cada nodo registra owner, versión, modo de fallo, observabilidad, tiempo de recuperación y alternativa. Cada arista registra dirección, criticidad, evidencia y escenario de pérdida.

**Prueba estática:** para cada función esencial, recorrer todas las rutas hacia proveedores/identidades/claves/configuración compartidos. Identificar puntos de corte y escenarios donde una sola causa afecta varias regiones. No declarar independencia por diversidad nominal de región.

## 5. Matriz de transición y guardas abstractas

| Transición | Guarda necesaria | Evidencia | Autoridad |
|---|---|---|---|
| NORMAL → DEGRADED_LOCAL | pérdida de dependencia + modo local previamente validado + condiciones de sensores conocidas | análisis de proceso y prueba de banco | proceso/operación |
| NORMAL → ENGINEERING_REVIEW | señales contradictorias o estado no confiable | alarma, telemetría, diagnóstico | proceso/safety |
| cualquier estado → RECOVERY_ISOLATED | compromiso o recuperación requerida | registro de incidente/backup | incidente/recuperación |
| RECOVERY_ISOLATED → CONTROLLED_REENTRY_PENDING | checks técnicos completos | integridad de firmware, configuración, claves, identidad, datos | ingeniería/seguridad |
| CONTROLLED_REENTRY_PENDING → NORMAL | autorización formal y requisitos de stakeholders satisfechos | aceptación, validación y observabilidad | autoridad de operación/proceso |

La máquina no prescribe salidas físicas. Las acciones concretas dependen del análisis de peligros y del procedimiento aprobado.

## 6. Matriz de pruebas sintéticas integradas

| Test | Precondición | Estímulo sintético | Resultado esperado | Evidencia |
|---|---|---|---|---|
| IT-01 | estado NORMAL | IdP deja de responder | no aceptar orden remota nueva sin autorización; clasificar modo según guardas | estado, decisión, log |
| IT-02 | orden válida | replay de orden anterior | rechazo por frescura/secuencia | request, respuesta, registro |
| IT-03 | identidad revocada | token previo aún presente | rechazo según política/TTL | estado de revocación, test |
| IT-04 | sensores consistentes | introducir divergencia sintética | no seleccionar arbitrariamente; requerir revisión | input, diagnóstico, estado |
| IT-05 | firmware aprobado | modificar hash/firma | no promover artefacto a estado confiable | hash, verificación, rechazo |
| IT-06 | backup disponible | restaurar configuración antigua | permanecer aislado hasta reconciliar credenciales/configuración | diff, checks, autorización |
| IT-07 | logging habilitado | incluir identificador no necesario | detección por regla de minimización y test de eliminación | dataset sintético, schema diff |
| IT-08 | dos regiones simuladas | fallo de IdP/administración común | ambas regiones muestran dependencia común; no reportar independencia | grafo, trace, resultado |

### 6.1 Reglas de ejecución

- Entorno aislado, datos sintéticos y sin conectividad a instalaciones reales.
- Congelar versiones, configuración, semilla, casos y resultados esperados.
- Cada test tiene caso positivo y negativo, criterio de parada y limpieza.
- Conservar resultado bruto, logs saneados, hash, entorno y desviaciones.
- Separar resultado del simulador de validación de ingeniería/proceso.

**Estado:** tests diseñados, no ejecutados en este ciclo.

## 7. Trazabilidad requisito–prueba–evidencia

| Requisito | Pérdida/objetivo | Test relacionado | Evidencia esperada | Owner |
|---|---|---|---|---|
| RQ-01 | L-01/L-02; O-01 | IT-04 / test de límites | revisión de diseño y resultados de banco | proceso/safety |
| RQ-02 | L-04; O-03 | IT-01/IT-03 | autorización y rechazo | identidad/seguridad |
| RQ-03 | L-04; O-03 | IT-02 | replay rechazado | ingeniería |
| RQ-04 | L-03; O-02 | IT-01 | modo local y límites | operación/proceso |
| RQ-05 | L-01/L-02; O-04 | IT-04 | diagnóstico y revisión | proceso |
| RQ-06 | L-04/L-05; O-05 | IT-05 | artefacto validado o rechazado | proveedor/ingeniería |
| RQ-07 | L-06; O-06 | IT-07 | minimización, retención y eliminación | privacidad |
| RQ-08 | L-07; O-07 | IT-01–IT-06 | integridad y completitud de eventos | seguridad/auditoría |
| RQ-09 | L-05; O-05 | IT-06 | reentrada controlada | recuperación/operación |
| RQ-10 | L-03/L-05; O-02/O-05 | IT-08 | grafo de dependencia y prueba común | arquitectura |

## 8. Dictamen del anexo

El anexo añade un data map sintético, FMEA conceptual, registro de riesgos, grafo de dependencias, matriz de transiciones y test matrix. No asigna puntuaciones sin datos ni autoridad, no fija plazos legales y no prescribe parámetros físicos.

**No se han ejecutado IT-01 a IT-08.** La evidencia es de diseño estático; la aplicabilidad sectorial y revisión independiente siguen pendientes. FND-01.01 permanece T0/O0 y no pasa T4.
