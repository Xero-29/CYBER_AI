# Historial de experiencia y procedimientos de tareas

## Objetivo
Conservar el rastro de lo que CYBER_AI hizo, con qué configuración, qué funcionó, qué falló, por qué se cree que ocurrió y qué se recomienda intentar en el futuro. Proporcionar procedimientos ejecutables y ejemplos completos para las familias de tareas del sistema.

## Reutilizar el ledger existente
`execution_ledger.py` ya proporciona una cadena SHA-256 append-only, estados de ciclo de vida, hash de evidencia, validadores, modelo, herramienta, entorno y metadatos; también redacta secretos y detecta manipulación. No crear un segundo ledger ni duplicar esa fuente de verdad.

Cada ejecución debe añadir a `metadata.experience`:
- `schema_version`, `task_id`, `task_type`, `playbook_id`, `playbook_version`;
- `goal`, `inputs_ref`, `steps_attempted`, `tools_used`, `configuration_ref`;
- `outputs_ref`, `evidence_refs`, `acceptance_results`;
- `failure_stage`, `failure_class`, `root_cause_status`, `recovery_attempts`;
- `resource_usage`, `reproducibility`, `limitations`.

No guardar secretos, tokens, credenciales ni datos personales innecesarios. Guardar artefactos grandes fuera del ledger y referenciarlos por ruta relativa controlada y SHA-256. El ledger almacena evidencia hash, no el contenido entero del artefacto.

## Cómo distinguir resultados
- **Éxito observado:** la tarea terminó; no significa que sea correcta.
- **Éxito validado:** criterios de aceptación superados y evidencia comprobable.
- **Fallo observado:** ejecución fallida, timeout, denegada o interrumpida.
- **Causa raíz confirmada:** hipótesis probada mediante reproducción o evidencia.
- **Causa raíz probable:** hipótesis respaldada pero no probada.
- **Desconocida:** no inventar explicación.
- **Procedimiento candidato:** patrón que merece repetición.
- **Procedimiento aprendido:** varias ejecuciones independientes validadas y revisión aprobada.
- **Procedimiento obsoleto:** ya no aplicable a versiones/entornos actuales.

Un fallo no es automáticamente negativo: conservarlo como caso de diagnóstico y no como receta.

## Flujo de aprendizaje de experiencia
1. Registrar evento `started` antes de ejecutar.
2. Registrar hitos relevantes sin almacenar secretos.
3. Registrar terminal `completed/failed/timeout/denied/cancelled/interrupted`.
4. Asociar artefactos, logs filtrados y resultados de validación mediante hashes.
5. Analizar agrupaciones por task_type, playbook_version, modelo, herramienta y entorno.
6. Comparar ejecuciones exitosas y fallidas bajo condiciones equivalentes.
7. Proponer una mejora con evidencia y nivel de confianza.
8. Reproducir la mejora en pruebas controladas.
9. Promoverla a procedimiento recomendado solo tras revisión independiente.
10. Mantener versión anterior y rollback; nunca reescribir el historial.

## Familias de playbooks iniciales
El catálogo `task_playbooks/catalog.json` incluye 12 procedimientos con entrada de ejemplo, pasos, salida esperada, aceptación y ejemplo de fallo:
1. investigación web;
2. validación de fuentes;
3. adquisición documental;
4. extracción;
5. indexación RAG;
6. síntesis técnica;
7. auditoría de cobertura;
8. implementación de software;
9. pruebas y depuración;
10. revisión de seguridad;
11. evaluación de modelos;
12. preparación y entrenamiento.

Los playbooks son plantillas didácticas; no afirman que todos esos módulos estén implementados o probados en CYBER_AI.

## Ejemplo de registro de experiencia
```json
{
  "schema_version": 1,
  "task_id": "task-uuid",
  "task_type": "testing",
  "playbook_id": "TEST-DEBUG",
  "playbook_version": 1,
  "goal": "Reproducir y corregir una regresión",
  "inputs_ref": "artifacts/tasks/task-uuid/input.json",
  "steps_attempted": [
    {"step": "reproducir", "status": "completed", "evidence_ref": "artifacts/tasks/task-uuid/repro.log"},
    {"step": "corregir", "status": "completed", "evidence_ref": "artifacts/tasks/task-uuid/fix.patch"}
  ],
  "tools_used": ["pytest"],
  "outputs_ref": "artifacts/tasks/task-uuid/result.json",
  "acceptance_results": [{"criterion": "regression_test", "passed": true}],
  "failure_class": null,
  "root_cause_status": "confirmed",
  "recovery_attempts": [],
  "resource_usage": {"duration_ms": 1200},
  "reproducibility": "reproduced",
  "limitations": []
}
```

## Consultas de historial
Las consultas deben poder responder:
- ¿Qué intentó el agente para esta tarea?
- ¿Qué herramienta/modelo/versión/configuración usó?
- ¿Qué evidencia demuestra que funcionó?
- ¿Qué falló y en qué etapa?
- ¿La causa raíz está confirmada?
- ¿Qué procedimiento se repitió con éxito validado?
- ¿En qué entorno/versiones deja de funcionar?
- ¿Qué cambió entre la ejecución anterior y la actual?

## Criterios de aceptación
- Toda ejecución tiene evento inicial y terminal, o queda reconciliada como interrumpida.
- Se puede verificar la cadena del ledger.
- Los registros enlazan artefactos por hash y no contienen secretos.
- Se distinguen estado terminal y calidad validada.
- Los playbooks tienen ejemplos de entrada, pasos, salidas, aceptación y fallo.
- No se promueve una lección por una sola ejecución ni por autoevaluación del mismo agente.
- Se conserva historial de versiones y la opción de rollback.
