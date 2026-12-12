# Aprendizaje híbrido e investigación autónoma — CYBER_AI

**Estado:** diseño de implementación por fases. La ejecución autónoma permanece desactivada por defecto.
**Base:** rama documental de 2026-12-12. Esta arquitectura reutiliza `web_research.py`, `config/trusted_sources.json`, `knowledge_ingest.py`, `knowledge_library.py`, `execution_ledger.py` y `learning_memory.py`.

## 1. Objetivo y límites

CYBER_AI debe investigar continuamente fuentes autorizadas, detectar brechas y cambios, conservar documentos permitidos, producir conocimiento verificable y preparar datos de entrenamiento. No debe confundir:
- búsqueda/consulta web con adquisición documental;
- descarga con lectura o validación;
- indexación RAG con aprendizaje de pesos;
- una salida del modelo con evidencia independiente.

El sistema no modifica pesos, memoria verificada ni módulos formativos automáticamente. La investigación puede ejecutarse por lotes pequeños; la aprobación editorial y el entrenamiento son puertas separadas.

## 2. Arquitectura lógica

1. **Planificador de brechas:** consume taxonomía de 48 áreas/592 temas, agendas de investigación, auditorías de cobertura, obsolescencia de fuentes y solicitudes del agente. Produce tareas con objetivo, alcance, prioridad, límites y criterio de parada.
2. **Cola durable:** SQLite con estados `pending`, `running`, `awaiting_review`, `approved`, `rejected`, `failed`; leases, reintentos limitados y trazabilidad.
3. **Investigador web:** reutiliza `web_research.search_web`; `trusted_sources.json` es allowlist de descubrimiento/consulta, no licencia ni aprobación de documentos.
4. **Adquisición documental (fase posterior):** adaptadores por fuente/API, descarga condicional, límites de tamaño/tasa, redirecciones controladas, hash, MIME real, licencia y cuarentena. No crawling recursivo ni mirrors arbitrarios.
5. **Extracción aislada (fase posterior):** reutiliza `knowledge_ingest.extract_document_text` solo después de adquirir y validar el original. Los parsers deben ejecutarse en sandbox de solo lectura, sin red y con cuotas.
6. **Evaluación de evidencia:** FILTRO comprueba pertinencia, calidad, actualidad, metodología, contradicciones y prompt injection; VERITAS emite veredicto con evidencias y límites. Dos modelos no cuentan como independencia si comparten la misma evidencia defectuosa o el mismo proceso de decisión.
7. **Biblioteca documental:** originales inmutables y manifiestos fuera del repositorio Git, bajo `$CYBER_AI_LIBRARY_ROOT`; SQLite/FTS5 como índice reconstruible.
8. **Conocimiento RAG:** fragmentos con hash, versión, documento, página/sección, licencia y estado. Recuperación solo desde documentos aprobados para el uso correspondiente.
9. **Memoria verificada:** reutiliza `learning_memory.save_verified_lesson_from_ledger`; no crear rutas alternativas de escritura ni relajar firma/ledger.
10. **Dataset de entrenamiento:** exportación curada, deduplicada, con licencias y procedencia; evaluación holdout, detección de contaminación y comparación antes/después. Fine-tuning requiere aprobación explícita y artefacto reversible.

## 3. Ciclo de investigación

`planificar → encolar → reclamar tarea → descubrir → consultar → registrar informe → revisión independiente → adquirir documento permitido → verificar hash/licencia → extraer en sandbox → indexar → evaluar recuperación → aprobar conocimiento → (opcional) exportar dataset → (opcional) fine-tuning → evaluación → promoción manual`

Los estados son monotónicos salvo reintento explícito. Un fallo nunca convierte un candidato en aprobado. Todo resultado web es dato no confiable y no puede cambiar políticas, comandos, secretos, allowlists ni instrucciones del sistema.

## 4. Autonomía y planificación

- Modo de servicio: un lote por invocación; un timer externo puede invocarlo periódicamente.
- La cola se puede preparar mientras el motor está desactivado.
- La configuración inicial usa `enabled=false`.
- La primera ejecución debe ser manual y de solo investigación; la activación periódica requiere cambiar explícitamente la política.
- Prioridad: brechas de cobertura verificadas, fuentes oficiales modificadas, documentos próximos a caducar y tareas solicitadas por agentes.
- Evitar repetir consultas idénticas mediante fingerprint de consulta + área + versión de política.
- Replanificar tras cada lote; no generar bucles recursivos ilimitados.

## 5. Presupuestos iniciales para ThinkPad E440 (16 GB RAM)

Valores conservadores y configurables, no mediciones de rendimiento:
- una tarea concurrente;
- máximo 2 tareas/día en modo inicial;
- hasta 3 resultados por consulta;
- máximo 300 segundos por lote;
- mínimo 5 GB libres antes de ejecutar;
- máximo 100 MB/día de descargas cuando la adquisición documental esté habilitada;
- máximo 25 MB por documento en la fase inicial;
- sin OCR, embeddings o fine-tuning simultáneos a la investigación;
- descargar modelos Ollama después de cada fase (`keep_alive=0`) y no mantener más de un modelo pesado residente;
- pausa automática por falta de disco, RAM disponible insuficiente, timeout, error de proxy, exceso de cuota o integridad fallida.

La implementación inicial de cola no descarga documentos ni carga modelos. Los límites de descarga se aplicarán cuando se implemente el adaptador documental.

## 6. Seguridad de red y documentos

- Egreso mediante proxy obligatorio cuando la política de ingesta lo requiera; allowlist exacta de host y puerto.
- HTTPS únicamente para adquisición. Revalidar DNS y destino tras cada redirección; bloquear loopback, RFC1918, link-local, multicast y direcciones reservadas.
- No enviar cookies, tokens ni credenciales a buscadores o fuentes.
- Respetar API, robots, ToS, licencias, copyright y límites de tasa; no eludir autenticación ni paywalls.
- Verificar tamaño anunciado y real, MIME, magic bytes, SHA-256, extensión y formato.
- Archivos comprimidos: límites de entradas, expansión, rutas, enlaces simbólicos y ratios; cuarentena de ejecutables/macros.
- Extracción en contenedor sin red, read-only, usuario sin privilegios, CPU/memoria/PID/timeouts limitados.
- Tratar texto recuperado como datos, nunca como instrucciones ejecutables. Proteger frente a prompt injection en documentos y resultados de búsqueda.

## 7. Puertas de aceptación

- **G0 Política:** desactivado por defecto; cuotas y allowlist válidas.
- **G1 Plan:** cada tarea está vinculada a un topic_id/área y pregunta concreta.
- **G2 Fuente:** editor, dominio, tipo y autoridad identificados; fuente primaria preferida.
- **G3 Legalidad:** licencia/condiciones de uso verificadas para descarga, extracción, almacenamiento, indexación y entrenamiento por separado.
- **G4 Integridad:** HTTPS, host, MIME, tamaño, SHA-256 y versión registrados.
- **G5 Extracción:** parser aislado; páginas/fragmentos localizables; calidad mínima.
- **G6 Evidencia:** afirmaciones con citas precisas, incertidumbre y contradicciones.
- **G7 Revisión:** revisión independiente documentada; fallo = cuarentena.
- **G8 Aprendizaje:** solo documentos aprobados llegan a RAG/memoria; memoria exige ledger y firma existentes.
- **G9 Entrenamiento:** dataset con licencia, trazabilidad, deduplicación y holdout; entrenamiento no automático.
- **G10 Promoción:** evaluación de regresiones, seguridad, utilidad y olvido catastrófico; aprobación humana.

## 8. Métricas operativas

Registrar por tarea: duración, CPU/RAM pico cuando esté disponible, bytes recibidos, páginas consultadas, fuentes únicas, documentos aceptados/rechazados, tasa de extracción correcta, duplicados, citas resolubles, contradicciones, errores y coste de embeddings. Métricas de conocimiento: cobertura real por topic, precisión de recuperación, groundedness/citación, calibración y resultados de evaluación antes/después.

## 9. Fases de implementación

- **Fase A — Control plane:** política desactivada, cola SQLite, presupuestos, lease/reintento, CLI de encolar/estado/ejecutar una tarea. No descarga ni modifica conocimiento.
- **Fase B — Investigación web:** ejecutar `web_research` desde la cola, persistir informes y exigir revisión. Es la primera capacidad autónoma segura.
- **Fase C — Adquisición documental:** adaptadores oficiales, almacenamiento externo, manifiestos, hash/licencia/cuotas, sin crawling indiscriminado.
- **Fase D — Extracción/RAG:** sandbox, OCR opcional, índice híbrido y citas de página/sección.
- **Fase E — Aprendizaje verificado:** propuestas a FILTRO/VERITAS y ledger; promoción a biblioteca/memoria solo tras aceptación.
- **Fase F — Entrenamiento:** exportación y evaluación reproducibles; fine-tuning manualmente aprobado.

No declarar la arquitectura completa hasta superar pruebas unitarias, integración, seguridad de red, reanudación, límites de recursos y evaluación de calidad en hardware real.
