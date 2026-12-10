# MITRE ATLAS Data Release 2026.11 — revisión de snapshot

- **Identificador:** MITRE-ATLAS-DATA-2026.11
- **Editor:** MITRE
- **Repositorio oficial:** https://github.com/mitre-atlas/atlas-data
- **Archivo de datos:** `dist/v6/ATLAS-2026.11.yaml`
- **Release:** 2026.11; publicado 2026-11-27
- **Formato STIX:** 6.2.0
- **Commit del repositorio consultado:** `1d789c03d4a76db50bad63c0cd7a1a7e79e23e0e`
- **Git blob SHA-1 del archivo:** `6c567923e8852dda0bf3e6f9727afcb0b87ff293`
- **Fecha de revisión:** 2026-12-10
- **Estado:** selected_sections_reviewed; snapshot de datos, no lectura de todas las técnicas.

## Alcance realmente inspeccionado

1. README y manifiesto de versiones: política de releases mensuales, separación entre versión de contenido y versión de formato, y publicación del snapshot 2026.11 el 2026-11-27.
2. Cabecera del archivo YAML fijado: `collection.version=2026.11`, `modified-date=2026-11-27`, `format-version=6.2.0`.
3. Conteo reproducible de objetos del snapshot:
   - 16 tactics.
   - 274 techniques.
   - 88 mitigations.
   - 170 case studies.
   - 73 software objects.
4. Estructura de objetos y referencias: identificadores AML, nombres, descripciones, fechas de creación/modificación, UUID y relaciones/referencias.
5. Archivo LICENSE del repositorio: Apache License 2.0.

## Afirmaciones que esta revisión sí respalda

- ATLAS es una base de conocimiento versionada sobre tácticas, técnicas, mitigaciones y casos de adversarios para sistemas de IA.
- La edición 2026.11 es posterior al snapshot consultado el 2026-11-19; por ello el registro anterior estaba desactualizado.
- La versión de contenido 2026.11 y el formato STIX 6.2.0 son identificadores distintos y deben registrarse por separado.
- Los conteos anteriores describen este snapshot exacto; no son conteos permanentes de la base viva.

## Licencia y límites

El repositorio de datos MITRE ATLAS declara Apache License 2.0. Esta nota es una síntesis original con atribución a MITRE y referencia al commit/archivo consultados; se aplica Apache-2.0 a esta nota. El snapshot se fija mediante commit y blob SHA-1 de Git para reproducibilidad; el SHA-1 de Git no se presenta como SHA-256 criptográfico del contenido.

**No se afirma:** revisión manual de las 274 técnicas, verificación de todos los enlaces, cobertura exhaustiva de amenazas ni revisión independiente.
