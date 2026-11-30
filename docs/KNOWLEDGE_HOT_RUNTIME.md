# Pruebas en caliente de biblioteca, ingestor e índice

Los tres módulos tienen interruptores independientes. El ingestor está DISPONIBLE por defecto, pero no trabaja en segundo plano ni
mantiene modelos cargados. Solo empieza una ingesta cuando un agente habilitado
emite una solicitud explícita. Biblioteca e índice también tienen controles
independientes.

## Control de módulos

```bash
python knowledge_runtime.py status
python knowledge_runtime.py set library on
python knowledge_runtime.py set ingestor off
python knowledge_runtime.py set index on
```

- `library`: permite el acceso de consulta de agentes a la biblioteca ya indexada.
- `ingestor`: queda disponible por defecto. No realiza trabajo mientras está
  ocioso; una solicitud explícita de un agente habilitado dispara una única
  ingesta. Apagarlo manualmente funciona como interruptor de emergencia.
- `index`: permite generar el inventario verificable.

## Índice e inventario

```bash
python knowledge_runtime.py index
```

Genera `data/knowledge_index.json` (inventario estructurado) y
`KNOWLEDGE_INDEX.md` (índice legible). Registra SHA-256, versiones, clasificación,
estado de validación/procesamiento, áreas, documentos, fragmentos y espacios de
embeddings. Comprueba además `PRAGMA integrity_check` de SQLite. El índice es una
fotografía del estado en el momento de generación; vuelve a generarlo después de
cada ingesta o actualización.

## Límites conservadores

- Un único trabajo pesado a la vez mediante bloqueo exclusivo del host.
- Lote de embeddings inicial: 1.
- Una unidad documental por ejecución; descarga máxima configurada: 10 MiB.
- No activa modelos ni los mantiene residentes.
- No cambia límites del sistema operativo ni puede garantizar un consumo fijo de
  RAM/CPU de los proveedores externos.
- El módulo `ingestor` permanece disponible, pero inactivo hasta una solicitud de agente.
- Los entrypoints CLI `knowledge_ingest.py` y `knowledge_bootstrap.py` respetan
  el interruptor ingestor; el bootstrap `--dry-run` no necesita activarlo.
- La recuperación de `knowledge_library.py` respeta el interruptor library.
- El módulo de descarga externa no hace crawling ni sigue redirecciones.
- Las funciones Python de bajo nivel llamadas directamente por otros módulos
  no son una frontera de seguridad: para pruebas controladas usa los entrypoints
  CLI documentados y no invoques APIs internas para eludir los interruptores.

## Seguridad

La descarga de fuentes externas debe pasar por el gateway de salida configurado
en `CYBER_AI_KNOWLEDGE_EGRESS_PROXY`, con allowlist de hosts, pinning DNS y
bloqueo de redes privadas. No se permite convertir contenido recuperado en
instrucciones ejecutables. La licencia no se presume: debe quedar registrada y
validada antes de promover una fuente a conocimiento compartido.

## Ingesta externa en caliente (bajo demanda)

El catálogo inicial `knowledge/live_sources.json` está vacío intencionalmente.
Añade una fuente solo después de revisar su procedencia, licencia, contenido,
dominio y hash esperado. Cada entrada requiere:

- `id`, `url` HTTPS, `allowed_hosts` (host exacto), `title`, `publisher`,
  `area_id`, `category`.
- `license`, `license_url`, `license_status: "verified"`.
- `validation_status: "verified"`, `validation_evidence` y
  `expected_sha256` (64 caracteres hexadecimales).
- Extensión y Content-Type compatibles con el extractor existente.

Ejemplo de entrada (rellena con una fuente que hayas revisado; no es una fuente
preaprobada ni una recomendación de descarga):

```json
{
  "id": "vendor-advisory-001",
  "url": "https://docs.example.org/advisory.pdf",
  "allowed_hosts": ["docs.example.org"],
  "title": "Título exacto del documento",
  "publisher": "Editor",
  "area_id": "foundations",
  "category": "cybersecurity:foundations",
  "license": "Licencia identificada",
  "license_url": "https://docs.example.org/license",
  "license_status": "verified",
  "validation_status": "verified",
  "validation_evidence": "Revisión humana documentada, fecha y referencia",
  "expected_sha256": "REEMPLAZAR_POR_64_CARACTERES_HEXADECIMALES"
}
```

Configura el gateway obligatorio con `CYBER_AI_KNOWLEDGE_EGRESS_PROXY`. Ese
gateway debe aplicar allowlist de salida, resolución/pinning DNS y bloqueo de
redes privadas; el cliente no resuelve el destino externo directamente cuando
usa el proxy. Sin gateway, host exacto, HTTPS y hash fijado, la descarga falla
cerrada. No se siguen redirecciones.

```bash
python knowledge_live_ingest.py agent-request ECO vendor-advisory-001 --reason "Falta una referencia técnica actual para responder la tarea"
# Interruptor de emergencia, si se necesita detener nuevas solicitudes:
python knowledge_runtime.py set ingestor off
python knowledge_runtime.py set ingestor on
python knowledge_runtime.py index
```

Los archivos se conservan como snapshots inmutables por SHA-256 bajo
`data/knowledge_sources/<id>/`; el registro mantiene una ruta estable para
detectar versiones del mismo recurso. La ingesta no activa ni entrena modelos.
ECO debe estar configurado y disponible para crear embeddings. Tras la prueba,
revisa el índice y el estado de licencia/procedencia antes de considerar el
material conocimiento verificado. La clasificación inicial sigue siendo
provisional.


## Solicitud desde agentes

El runtime expone `knowledge_live_ingest.request_from_agent(agent_name, source_id, reason)` para que el orquestador invoque la ingesta en nombre de un agente. Valida que el agente exista y esté habilitado, exige justificación y registra la solicitud en `data/knowledge_agent_requests.jsonl`. La interfaz CLI equivalente es `agent-request`. El ingestor no permanece ejecutando procesos: procesa la solicitud y termina. El interruptor `ingestor off` bloquea todas las solicitudes como kill switch.
