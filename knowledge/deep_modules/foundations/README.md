# Foundations — índice de profundización y estado de aceptación

**ID:** `foundations` · **Currículo:** 2.0.0  
**Estado institucional:** borrador no aprobado. **Madurez:** T0/O0.  
**Corte de auditoría:** 2026-12-10 · **Estado:** revisión documental ampliada; evaluación y revisión independiente pendientes.

## Alcance curricular

El mapa vigente contiene nueve grupos y 102 subtemas:

| Grupo | Alcance | Subtemas |
|---|---|---:|
| FND-01 | Propiedades de seguridad, safety, privacidad, confiabilidad, disponibilidad y resiliencia | 10 |
| FND-02 | Sistema de interés, contexto operacional, misión y fronteras | 10 |
| FND-03 | Descomposición de sistemas y vistas de arquitectura | 10 |
| FND-04 | Amenazas, actores, vulnerabilidades, exposición, impacto y riesgo | 12 |
| FND-05 | Identidades humanas, máquinas, servicios, workloads, dispositivos y agentes | 12 |
| FND-06 | Objetivos criptográficos y establecimiento de claves | 12 |
| FND-07 | Controles preventivos, detectivos, correctivos y recuperación | 12 |
| FND-08 | Gobierno, gestión, estrategia, apetito y autoridad | 12 |
| FND-09 | Lógica, conjuntos, relaciones, invariantes y lógica temporal | 12 |

Cada subtema debe superar doce capas y cuatro capacidades (enseñar, explicar, analizar y diseñar). El mapa registra 1.224 comprobaciones de capa y 408 de capacidad.

## Estado real de evaluación

- 3/102 subtemas tienen desarrollo y evidencia asociados: FND-01.01, FND-01.02 y FND-01.03.
- 99/102 subtemas permanecen `not_assessed`.
- 36/1.224 comprobaciones de capa están `in_progress`; 1.188 siguen `not_assessed`.
- 12/408 comprobaciones de capacidad están `in_progress`; 396 siguen `not_assessed`.
- Los 102 subtemas permanecen en T0/O0. Ninguna capa, capacidad ni especialidad está aprobada.
- El manifiesto institucional no registra evidencia de laboratorio ni revisión de calidad para esta especialidad. Los laboratorios sintéticos ejecutados en CI no equivalen a validación operacional ni a evidencia de sistema real.

## Documentos de trabajo

- [Desarrollo disciplinar ampliado](FOUNDATIONS_DEEP_DEVELOPMENT_V1.md).
- [Auditoría estructurada de subtemas](FOUNDATIONS_SUBTOPIC_AUDIT_V2.json) y [versión legible](FOUNDATIONS_SUBTOPIC_AUDIT_V2.md).
- [Mapa de cobertura de las doce capas](FOUNDATIONS_LAYER_COVERAGE_MAP_2026-11-20.md).
- [Evaluación de competencias](FOUNDATIONS_COMPETENCY_ASSESSMENT_V1.md).
- [Registro de fuentes](source_registry.json) y [notas de revisión con licencia y hash](source_evidence/).
- [Addendum de revisión dirigida NIST SP 800-160 Vol. 1/2](FND_01_01_NIST_800_160_REVIEW_ADDENDUM_2026-12-10.md); no equivale a lectura integral.
- [Laboratorios sintéticos](labs/README.md) y [resultados registrados](labs/results.json).

Unidades de contenido principales:
- [FND-01.01 — Seguridad, safety, privacidad, confiabilidad y resiliencia](topics/FND-01-01_SECURITY_SAFETY_PRIVACY_RELIABILITY_RESILIENCE.md).
- [FND-01.02 — Propiedades de seguridad y CIA extendida](topics/FND-01-02_SECURITY_PROPERTIES_CIA_EXTENDED.md).
- [FND-01.03 — Activo, sujeto, objeto, recurso, dato, proceso, servicio, misión y stakeholder](topics/FND-01-03_ASSET_SUBJECT_OBJECT_RESOURCE_DATA_PROCESS_SERVICE_MISSION_STAKEHOLDER.md).

## Brechas que bloquean la aceptación

1. Completar los 99 subtemas no evaluados; no propagar estados por pertenecer al mismo tema.
2. Corregir y verificar referencias de evidencia faltantes o mal resueltas en el registro de subtemas.
3. Completar lectura crítica de fuentes primarias, alcance leído, versiones, licencia y hashes cuando aplique.
4. Administrar evaluaciones supervisadas con dos evaluadores cualificados, hojas originales y adjudicación.
5. Ejecutar revisión disciplinar independiente y documentar conflictos de interés.
6. Separar laboratorios sintéticos deterministas de pruebas físicas, sectoriales, safety y operación real.
7. Vincular evidencia estructurada de laboratorio y revisión al manifiesto antes de considerar una promoción.

## Regla de publicación

No promover a `expert_ready`, no marcar T1–T5/O1–O5 y no activar Skills por cantidad de texto, presencia de archivos, pruebas de software o referencias catalogadas. Aplicar las puertas G1–G8 del estándar institucional con evidencia específica por subtema.
