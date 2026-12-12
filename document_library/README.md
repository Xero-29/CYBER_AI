# Biblioteca documental para IA — CYBER_AI

**Estado:** arquitectura inicial en revisión; todavía no hay corpus descargado ni fuentes aprobadas automáticamente.  
**Objetivo:** mantener una colección independiente de documentos originales, verificables y recuperables por una IA, organizada según las 48 áreas existentes en `knowledge/packs/manifest.json`.

## 1. Separación de responsabilidades

Esta biblioteca no reemplaza `knowledge/`, los compendios ni los módulos formativos. Es una fuente documental primaria/secundaria que la IA consulta como evidencia externa.

- **Repositorio Git:** arquitectura, catálogos, esquemas, código, pruebas y manifiestos pequeños.
- **Almacenamiento local externo:** archivos originales y derivados grandes. Por defecto: `$CYBER_AI_LIBRARY_ROOT`, fuera del clon Git.
- **Índice local:** metadatos SQLite + FTS5; embeddings opcionales y reconstruibles. El índice nunca será la única copia del contenido.
- **Consulta IA:** recuperación híbrida (texto + semántica), filtros por área/tipo/fecha/estado y referencias precisas al documento/página/sección.

No se deben versionar PDFs, libros, datasets grandes ni contenido sujeto a licencia dentro del repositorio.

## 2. Estructura de almacenamiento propuesta

```text
$CYBER_AI_LIBRARY_ROOT/
  originals/<source_id>/<sha256>/<original_filename>
  extracted/<document_id>/<parser_version>/
  chunks/<document_id>/<chunker_version>/
  indexes/catalog.sqlite3
  indexes/fts/
  indexes/vectors/                 # opcional, reconstruible
  manifests/acquisition.jsonl
  manifests/documents.jsonl
  manifests/rejections.jsonl
  quarantine/
  tmp/
```

Los identificadores de documento se derivan de metadatos estables y el hash del archivo. Los originales son inmutables; una nueva edición crea una nueva versión y conserva la relación con la anterior.

## 3. Taxonomía

`catalog/domains.json` se genera desde el manifiesto real de 48 áreas. No inventar, renombrar ni fusionar áreas en el proceso de adquisición. Un documento puede relacionarse con varias áreas, pero debe tener una disciplina primaria y una justificación para cada relación secundaria.

Cada área usa etiquetas transversales, no carpetas duplicadas:
- fundamentos y libros/manuales;
- investigación revisada por pares y preprints identificados;
- normas/especificaciones;
- guías y documentación oficial;
- datasets;
- código, herramientas y laboratorios;
- casos de estudio e informes.

## 4. Flujo de adquisición obligatorio

1. Descubrir documentos mediante catálogos, API o páginas oficiales identificadas; no hacer crawling indiscriminado.
2. Crear un registro candidato con URL canónica, editor, tipo documental, áreas, versión, fecha y licencia declarada.
3. Comprobar autoridad, correspondencia temática, vigencia, licencia/redistribución y condiciones de acceso.
4. Aprobar explícitamente el registro para adquisición. La mera inclusión en `source_catalog.json` no autoriza descargar todo el dominio.
5. Descargar por lotes pequeños, con límites de tamaño, concurrencia, tiempo y tasa; reintentar de forma controlada y reanudar.
6. Validar HTTPS, host permitido, redirecciones, tipo real de contenido, tamaño, hash y estructura. Rechazar archivos inesperados, ejecutables y archivos comprimidos peligrosos.
7. Guardar el original de forma inmutable; nunca sobrescribir una edición previa.
8. Extraer texto/OCR en un entorno aislado y sin ejecutar contenido documental.
9. Validar extracción, páginas, idioma, duplicados y calidad; poner fallos en cuarentena.
10. Indexar solo documentos aceptados y conservar referencias a página, sección, tabla y figura.
11. Registrar cada decisión, error, versión de parser y hash en manifiestos reproducibles.

### Política de red

- Egreso por proxy configurado y allowlist explícita de hosts.
- Sin navegación libre, crawling recursivo, descarga de mirrors no verificados ni seguimiento ciego de redirecciones.
- Revalidar DNS/host y destino después de redirecciones; impedir SSRF, IP privadas/link-local y cambios de host no autorizados.
- Sin credenciales ni cookies de usuario para el primer alcance.
- Respetar robots/ToS, límites de API, derechos de autor y licencias.
- No evadir paywalls, autenticación ni controles de acceso.
- Descargas grandes o de licencia incierta se excluyen hasta revisión humana.

## 5. Jerarquía de evidencia

Los niveles describen el tipo de fuente, no garantizan que cada afirmación sea correcta:

1. **Normativa/especificación primaria:** estándares y RFC publicados por sus organismos responsables.
2. **Institucional primaria:** informes, manuales, datasets y guías de organismos públicos.
3. **Académica revisada:** artículos revisados por pares, tesis y libros académicos.
4. **Documentación técnica del proyecto/fabricante:** documentación oficial, advisories y manuales de implementación.
5. **Preprints y repositorios abiertos:** identificados como no necesariamente revisados por pares.
6. **Secundaria:** revisiones, libros de síntesis y material docente; no sustituye fuentes primarias.

La reputación de un editor no sustituye la evaluación de cada documento. Se registran conflictos, limitaciones, correcciones y fechas de consulta.

## 6. Metadatos mínimos por documento

- `document_id`, título, autores, editor/institución y tipo.
- URL original y URL canónica final; fecha de consulta y método de adquisición.
- versión/edición, publicación, actualización, estado de vigencia y relación con versiones sustituidas.
- licencia exacta, permisos de descarga, almacenamiento, extracción, indexación y redistribución.
- idioma, formato, tamaño, MIME detectado, número de páginas.
- SHA-256, tamaño, fecha de descarga y estado de integridad.
- áreas primarias/secundarias con justificación y etiquetas temáticas.
- estado: candidate, approved, downloaded, integrity_verified, extracted, indexed, rejected, superseded.
- versión de parser/OCR/chunker y métricas de extracción.
- ubicaciones precisas de evidencia: página, sección, párrafo, tabla o figura.
- revisor, fecha, decisión y notas de calidad.

No declarar una fuente como leída, verificada o validada solo porque se conoce su URL o se descargó el archivo.

## 7. Recuperación para IA

La recuperación debe devolver pasajes pequeños y suficientes, acompañados de:
- texto y contexto;
- título, autor/editor, fecha y versión;
- área y tipo de fuente;
- página/sección y URL;
- hash y estado de validación;
- fragmentos vecinos cuando sean necesarios.

La respuesta generada debe distinguir evidencia directa, síntesis de fuentes, inferencia y desconocimiento. Si las fuentes discrepan, recuperar y mostrar ambas; no resolver la contradicción silenciosamente. La IA no debe citar un fragmento si el parser no puede localizarlo en el original.

## 8. Restricciones de capacidad y almacenamiento

El procesamiento será secuencial y configurable para equipos con RAM/CPU/disco limitados. Antes de cada lote:
- medir espacio libre;
- aplicar cuota de bytes y número de documentos;
- limitar tamaño por archivo y tamaño total;
- evitar mantener modelos de embeddings cargados durante descargas;
- permitir pausar/reanudar y limpiar únicamente temporales comprobados;
- no borrar originales ni índices válidos automáticamente.

Los embeddings son opcionales. La primera versión debe funcionar con SQLite/FTS5 y búsqueda exacta/por términos, sin servidor vectorial residente.

## 9. Puertas de aceptación

- G1: las 48 áreas coinciden exactamente con el manifiesto del proyecto.
- G2: cada fuente tiene editor, tipo, URL canónica, política de acceso y estado explícito.
- G3: licencias y derechos de uso están evaluados antes de descargar/indexar.
- G4: adquisición restringida, segura, reanudable y auditable.
- G5: integridad, deduplicación y versionado demostrados.
- G6: extracción conserva trazabilidad a página/sección y reporta fallos.
- G7: recuperación híbrida evaluada con consultas de prueba por área.
- G8: respuestas citan evidencia verificable y gestionan contradicciones.
- G9: uso de disco/RAM medido y dentro de cuotas configuradas.
- G10: pruebas de restauración/reconstrucción del índice desde originales y manifiestos.

No se declarará lista la biblioteca hasta superar estas puertas con resultados registrados.

## 10. Fases de implementación

1. **Arquitectura y catálogo:** taxonomía, fuentes candidatas, esquema de metadatos y política de adquisición.
2. **Adquisición segura:** cliente de descarga limitado, reanudación, hashes, licencias y cuarentena.
3. **Procesamiento:** extracción, OCR bajo demanda, deduplicación y segmentación.
4. **Índices:** SQLite/FTS5; embeddings opcionales.
5. **Integración IA:** interfaz de consulta con citas a páginas y control de acceso.
6. **Validación:** corpus piloto de una especialidad, métricas de recuperación y pruebas de recursos.
7. **Expansión:** lotes por especialidad, solo después de aprobar la anterior.

**Alcance de esta fase:** arquitectura y catálogos. No iniciar descargas masivas ni modificar las bibliotecas formativas existentes.
