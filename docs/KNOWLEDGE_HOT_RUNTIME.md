# Pruebas en caliente de biblioteca, ingestor e índice

Los tres módulos tienen interruptores independientes. El estado inicial evita
descargas e ingestas automáticas: biblioteca e índice están habilitados; el
ingestor está apagado. El sistema nunca arranca una descarga por instalarlo.

## Control de módulos

```bash
python knowledge_runtime.py status
python knowledge_runtime.py set library on
python knowledge_runtime.py set ingestor off
python knowledge_runtime.py set index on
```

- `library`: permite el acceso de consulta de agentes a la biblioteca ya indexada.
- `ingestor`: autoriza el pipeline de ingesta/descarga. La activación no descarga
  nada por sí sola; el catálogo, licencia, procedencia y gateway de salida siguen
  siendo obligatorios.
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
- El módulo `ingestor` permanece apagado hasta que el usuario lo active.
- Estos interruptores son controles del runtime nuevo; los comandos antiguos
  como `knowledge_bootstrap.py` siguen siendo invocables directamente. Para una
  prueba controlada, no ejecutar esos comandos antiguos en paralelo con este
  controlador.

## Seguridad

La descarga de fuentes externas debe pasar por el gateway de salida configurado
en `CYBER_AI_KNOWLEDGE_EGRESS_PROXY`, con allowlist de hosts, pinning DNS y
bloqueo de redes privadas. No se permite convertir contenido recuperado en
instrucciones ejecutables. La licencia no se presume: debe quedar registrada y
validada antes de promover una fuente a conocimiento compartido.
