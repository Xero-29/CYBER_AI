# Debate progresivo, verificación y aprendizaje basado en evidencia

## Alcance

Esta primera implementación añade un diario persistente de experiencias y lo
conecta con el orquestador. No modifica los pesos de Ollama ni los archivos
de los modelos.

## Ciclo de cada etapa

1. El agente recibe el objetivo, el historial y, si existen, lecciones previas
   respaldadas por referencias de evidencia.
2. La respuesta se somete a la supervisión de objetivos ya existente.
3. Solo si la etapa supera los controles se registra su contribución.
4. La contribución comienza siempre en estado `pending`; el acuerdo entre
   agentes no la verifica.
5. Los pasos posteriores pueden recibir experiencias verificadas del mismo
   agente y de la misma capacidad como contexto orientativo, nunca como hechos
   ni instrucciones. La capacidad se configura con `capability` en cada paso
   del flujo; si se omite, se usa `general`.

## Estados y refuerzo

- `pending`: propuesta o contribución sin verificación; recompensa cero.
- `hypothesis_refuted`, `inconclusive`: resultados neutrales; no se penaliza
  una hipótesis razonable que no se confirme.
- `verified_success`, `useful_test`, `detected_contradiction`,
  `corrected_after_evidence`: refuerzo positivo, solo con referencias de
  evidencia.
- `fabricated_evidence`, `ignored_verified_contradiction`: refuerzo
  negativo, solo con referencias de evidencia.

El diario rechaza recompensas no reconocidas y cualquier refuerzo sin
referencias. Para conceder una recompensa, cada referencia debe ser una ruta
relativa a un archivo regular existente dentro del repositorio. Se calcula y
guarda su SHA-256; si el archivo desaparece o cambia, la lección deja de
inyectarse en prompts. `verified_success` y las contribuciones `verified`
exigen además un informe JSON con `executed: true`, `status: "passed"`, el identificador de experimento, la ruta exacta del informe y el agente responsable.
No se aceptan rutas absolutas, escapes del repositorio ni enlaces simbólicos.

## Persistencia y privacidad

Por defecto, los eventos se guardan en `data/agent_learning.jsonl`. La ruta
se puede cambiar mediante `CYBER_AI_LEARNING_JOURNAL`. El archivo se escribe
en modo append, se fuerza a disco con `fsync` y en sistemas POSIX se fuerza
a permisos `0600` incluso si el archivo ya existía con permisos más abiertos.
Cada evento incluye `weights_modified: false`; no se modifican pesos del modelo.
La integridad de cada artefacto referenciado se conserva mediante SHA-256.

## Límites de esta fase

- Las contribuciones se registran automáticamente como pendientes.
- Un test de etapa ejecutado y aprobado genera refuerzo positivo para el
  agente responsable, con el informe del experimento como referencia. Un test
  fallido, timeout o error de ejecución se registra como inconcluso y no
  penaliza al agente.
- Las penalizaciones por evidencia fabricada o contradicciones ignoradas
  requieren registrar una referencia verificable mediante `record_feedback`;
  no se deducen del desacuerdo entre modelos.
- Los flujos pueden declarar un bloque `verification` por etapa con
  `test_path`, `hypothesis` y `timeout`. Para ejecutarlo durante el flujo
  se requiere pasar `--verify-each-stage`; sin esa opción no se ejecuta.
- Los tests se restringen a archivos `test_*.py` dentro de `tests/` mediante
  el motor de experimentos existente. El resultado queda disponible para
  los agentes siguientes. Un fallo no se interpreta automáticamente como
  vulnerabilidad y permanece en el informe hasta que una comprobación
  posterior del mismo test pase.
- Las pruebas de laboratorio externas continúan sujetas a autorización y a
  los mecanismos de ejecución existentes.
- El diario orienta prompts futuros; no entrena ni modifica el modelo.
- Las lecciones se aíslan por agente y por `capability`; no se mezclan
  automáticamente capacidades distintas.
- Los registros corruptos se omiten al recuperar lecciones, pero no se
  reescriben ni se eliminan.

## Configurar una verificación por etapa

En un paso de `config/workflows.json`, el bloque opcional tiene esta forma:

```json
{
  "verification": {
    "test_path": "tests/test_regression_example.py",
    "hypothesis": "La corrección satisface la regresión definida.",
    "timeout": 60
  }
}
```

El test debe existir en `tests/`. La ejecución se habilita explícitamente:

```bash
.venv/bin/python cyber_ai.py --team "Objetivo" --workflow investigacion --verify-each-stage
```

Si no hay bloque `verification`, el informe indica `not_configured`; no
inventa ni genera pruebas.

## Validación

Ejecutar las pruebas específicas:

```bash
.venv/bin/python -m unittest tests.test_progressive_learning tests.test_progressive_learning_orchestration tests.test_progressive_verification_contract tests.test_progressive_stage_verification tests.test_stage_verification_feedback tests.test_cyber_ai_team_verification_cli -v
```

Después ejecutar la suite oficial:

```bash
bash verify.sh
```
