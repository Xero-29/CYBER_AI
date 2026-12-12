# FND-01.01 — Cuaderno de aplicación avanzada: problemas, soluciones y pruebas (ciclo 10)

**Estado:** material de estudio y evaluación propuesto. Casos sintéticos; no representan incidentes reales ni resultados empíricos.

## Caso 1 — Redundancia que no es resiliencia

### Situación
Un servicio tiene dos instancias activas en distintas máquinas virtuales. Ambas usan la misma región cloud, DNS, proveedor de identidad, KMS, imagen de contenedor y pipeline de despliegue. El equipo reporta “alta disponibilidad” porque cada VM supera 99,9 % de disponibilidad individual.

### Análisis esperado
1. La redundancia aparente no elimina dependencias comunes.
2. Las disponibilidades individuales no bastan para inferir disponibilidad del servicio.
3. El servicio depende de DNS, identidad, KMS, almacenamiento, plano de control y conectividad.
4. Una actualización defectuosa o credencial comprometida puede afectar ambas instancias.
5. Deben modelarse dependencias como AND/OR, estados degradados, capacidad restante y conmutación.
6. Debe diferenciarse disponibilidad técnica de cumplimiento de la tarea de usuario.

### Entregables
- diagrama de bloques de confiabilidad y grafo de dependencias;
- registro de causas comunes y justificación de independencia;
- árbol de fallos para “servicio no puede completar una transacción crítica”;
- estrategia de diversidad y recuperación;
- SLI/SLO con ventana, población, función y dependencias;
- prueba de fallo común con criterios de parada.

### Errores críticos
- multiplicar disponibilidades de VM como si el resto no existiera;
- llamar beta-factor a una probabilidad de indisponibilidad común;
- asumir que dos regiones significan independencia sin revisar identidad, DNS y plano de control;
- contar una instancia “up” como servicio disponible.

## Caso 2 — Sistema ciberfísico: bloqueo de seguridad que causa peligro

### Situación
Un controlador industrial recibe una orden de un sistema remoto. Por ciberseguridad, el equipo propone bloquear todas las órdenes cuando el enlace con el servidor central se interrumpe. La función controlada debe mantener un proceso físico dentro de límites.

### Análisis esperado
1. Definir pérdidas, peligros, restricciones y funciones esenciales.
2. No asumir que fail-closed es siempre seguro.
3. Modelar modos normal, degradado, manual, recuperación y emergencia.
4. Identificar acciones de control inseguras: no emitir una orden requerida, emitirla demasiado pronto/tarde, mantenerla demasiado tiempo, emitirla en orden incorrecto.
5. Analizar feedback de sensores, desfase temporal, pérdida de comunicación y autoridad humana.
6. Diseñar operación local limitada con restricciones físicas, límites de tiempo, registro y autoridad.
7. Separar el riesgo de una orden no autorizada del riesgo físico de detener el proceso.

### Entregables
- modelo de control STPA simplificado;
- lista de restricciones de seguridad;
- escenarios de control inseguro;
- análisis de ciberamenazas que pueden violar restricciones;
- modo degradado y criterios de transición;
- validación con operador y especialista del proceso.

### Errores críticos
- elegir fail-open/fail-closed sin análisis de peligros;
- tratar a operador como “componente infalible”;
- omitir feedback, retrasos y estados;
- presentar STPA como sustituto de todas las evaluaciones sectoriales.

## Caso 3 — Tratamiento autorizado con daño de privacidad

### Situación
Una plataforma de servicios recopila ubicación precisa para asignar tareas. El equipo afirma que no existe riesgo porque el dato está cifrado, el acceso está restringido y el usuario aceptó términos generales. Después se usa el historial para inferir hábitos y evaluar desempeño.

### Análisis esperado
1. Distinguir confidencialidad de privacidad.
2. Mapear recolección, inferencia, vinculación, uso secundario, retención y decisión automatizada.
3. Identificar expectativas y asimetría de poder de la persona.
4. Evaluar minimización, finalidad, proporcionalidad, transparencia y derechos conforme a la ley aplicable.
5. Probar si los datos de telemetría permiten reidentificación o inferencias no previstas.
6. Establecer límites técnicos para uso secundario y borrado verificable.
7. Incluir revisión humana, impugnación y corrección cuando las decisiones afecten derechos o condiciones relevantes.

### Entregables
- data-flow map;
- inventario de propósitos y autoridad;
- matriz acción de datos→problema individual→impacto;
- evaluación de retención y reidentificación;
- pruebas de acceso, borrado y uso secundario;
- revisión jurídica de aplicabilidad.

### Errores críticos
- afirmar que cifrado resuelve privacidad;
- equiparar aceptación de términos con evaluación integral de legitimidad;
- omitir inferencias derivadas;
- suponer que seudonimización elimina todo riesgo.

## Caso 4 — Métrica de confiabilidad inválida

### Situación
Un proveedor reporta MTBF de 100.000 horas para un servicio lógico y concluye que la probabilidad de fallo es insignificante. No define qué considera fallo, no presenta censura, perfil de carga, número de unidades, versión ni intervalos de confianza. El sistema es actualizado semanalmente.

### Análisis esperado
1. Rechazar la extrapolación sin definición de evento y población.
2. Determinar si el objeto es reparable o no reparable y qué significa misión.
3. Separar fallos de hardware, software, configuración, proveedor y operación.
4. Revisar cambios de versión y homogeneidad de la población.
5. Verificar exposición total, fallos observados, datos censurados y condiciones.
6. Seleccionar distribución por fundamento físico, ajuste y diagnóstico.
7. Reportar incertidumbre y limitar conclusión a condiciones observadas.

### Entregables
- plan de recolección de datos;
- definición operacional de fallo;
- análisis de distribución y censura;
- intervalo de incertidumbre;
- análisis de sensibilidad por versión/carga;
- conclusión acotada.

### Errores críticos
- tratar MTBF como garantía de vida útil;
- convertir 1/MTBF en probabilidad exacta sin distribución;
- ignorar censura y cambios de versión;
- confundir fiabilidad de componente con fiabilidad de misión del sistema.

## Evaluación de transferencia (rúbrica propuesta)

| Dimensión | Puntos | Evidencia mínima |
|---|---:|---|
| Delimitación y contexto | 10 | sistema, misión, límites, población, dependencias y supuestos |
| Distinción conceptual | 15 | no confunde security, safety, privacy, reliability, availability y resilience |
| Modelado causal/sistémico | 15 | escenarios, interfaces, estados, dependencias y causas comunes |
| Formalización y datos | 15 | fórmulas con supuestos, unidad, horizonte, datos e incertidumbre |
| Arquitectura y decisiones | 15 | requisitos, controles, degradación y trade-offs |
| Verificación y validación | 15 | pruebas reproducibles, oráculos, criterios de parada y evidencia |
| Assurance y límites | 10 | argumento, evidencia, riesgos residuales, defeaters y alcance |
| Comunicación técnica | 5 | decisión defendible, fuentes trazables y lenguaje preciso |
| **Total** | **100** | |

### Fallas críticas que impiden aprobar aunque el puntaje sea alto
- declara independencia sin justificarla;
- utiliza una fórmula fuera de sus supuestos;
- confunde privacidad con confidencialidad;
- elige estado seguro sin análisis de peligros;
- omite un stakeholder que soporta una consecuencia grave;
- afirma eficacia sin evidencia;
- atribuye a una norma un requisito no verificado;
- oculta incertidumbre o riesgo residual.

**Regla de uso:** administrar una variante nueva y no conocida por el estudiante; evaluador sin acceso a la clave; doble calificación independiente; registrar razonamiento, no solo resultado final. La rúbrica es propuesta y aún no ha sido calibrada ni administrada.
