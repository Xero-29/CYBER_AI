# Descargador de conocimiento

## Simulación y descarga

```bash
python knowledge_downloader.py --dry-run
python knowledge_downloader.py --area <area_id>
python knowledge_downloader.py --area <area_id> --retry-failed
```

La descarga permanece deshabilitada por defecto en el catálogo. El modo `--dry-run` no crea carpetas, no resuelve DNS, no descarga datos ni modifica el manifiesto. Solo los recursos con `verified_for_download=true` se consideran candidatos.

## Requisitos obligatorios para habilitar un recurso

Cada recurso aprobado debe incluir:

- `expected_sha256` obligatorio, de 64 caracteres hexadecimales.
- `allowed_hosts` con el host exacto permitido para ese recurso.
- `source_registry_id` que exista en `config/trusted_sources.json`, y cuyo dominio cubra el host.
- `license_status="approved"`, descripción de licencia, editor/revisor, fecha ISO-8601 con zona horaria y evidencia de revisión.
- `license_evidence_path` relativo al repositorio y `license_evidence_sha256` coincidente con un archivo regular, sin enlaces simbólicos ni duros.

Una bandera `verified_for_download=true` sin todos estos elementos no habilita la descarga.

## Controles de transporte e integridad

- HTTPS público, puerto 443, sin IP literal ni credenciales embebidas.
- Proxy de salida explícito mediante `CYBER_AI_KNOWLEDGE_EGRESS_PROXY`; se deshabilitan proxies heredados del entorno.
- El proxy debe aplicar allowlist de destinos y pinning DNS; el cliente comprueba que las direcciones resueltas sean globales.
- **Todas las redirecciones HTTP están deshabilitadas**, incluso las que conservan el host.
- Límites por archivo y globales, tipo de contenido, SHA-256 obligatorio y escritura temporal con reemplazo atómico y sincronización del directorio.
- Lock privado del manifiesto, con bloqueo interproceso y rechazo de enlaces simbólicos/duros.
- Los manifiestos y evidencias se leen como archivos regulares y las URL firmadas se redactan antes de registrarse.

## Riesgo residual

La comprobación DNS del cliente y la conexión del proxy son operaciones separadas. El cliente no puede demostrar por sí solo que el proxy aplique pinning de IP, preserve SNI y valide correctamente el certificado TLS. Por ello, no se declara protección SSRF perfecta: el proxy y su configuración deben auditarse por separado.

El catálogo actual no contiene recursos aprobados para descarga. La biblioteca debe permanecer sin ingestión automática hasta que cada fuente tenga hash esperado, host registrado y aprobación de licencia respaldada por evidencia.
