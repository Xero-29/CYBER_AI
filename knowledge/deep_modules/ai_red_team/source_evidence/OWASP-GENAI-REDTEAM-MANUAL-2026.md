# OWASP GenAI Red Teaming Manual v1.0 — revisión de metodología

- **Identificador:** OWASP-GENAI-REDTEAM-MANUAL-2026
- **Editor:** OWASP GenAI Security Project
- **Versión:** 1.0; octubre de 2026
- **Página oficial:** https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/
- **PDF oficial:** https://genai.owasp.org/download/58204/
- **Fecha de revisión:** 2026-12-10
- **Estado:** selected_sections_reviewed; no lectura lineal completa.

## Alcance realmente inspeccionado

1. Portada, versión, fecha y licencia (PDF, pp. 1–2): CC BY-SA 4.0, atribución y ShareAlike.
2. Tabla de contenidos (pp. 2–5): ocho fases:
   1. Planning & Scoping.
   2. Reconnaissance & Fingerprinting.
   3. Surface Mapping.
   4. Exploitation & Impact.
   5. Persistence & Escalation.
   6. Post-Exploitation.
   7. Evaluation & Reporting.
   8. Post-Engagement & Remediation.
3. Adversarial Testing Advisory y Phase 1 (pp. 12–17): autorización, alcance, objetivos, stakeholders, acceso, apoyo operacional, gobernanza y consideraciones éticas.
4. Phase 3 Surface Mapping (pp. 31–53): mapeo de interfaces, entradas/salidas, terceros, artefactos, telemetría, roles humanos, límites de confianza, flujos de datos y puntos de control.
5. Phase 4 Exploitation & Impact (pp. 54–95): dominios de prueba directos, rutas de aplicación, multimodalidad, agentes, recursos y evasión de guardrails; revisión selectiva de objetivos y artefactos.
6. Phase 5 Persistence & Escalation y Phase 6 Post-Exploitation (pp. 96–118): exfiltración, privilegios, persistencia, blast radius, impacto safety/security/business y contención.
7. Phase 7 Evaluation & Reporting (pp. 119–127): test oracles, pass/fail, reproducibilidad, cobertura y métricas.
8. Phase 8 Post-Engagement & Remediation (pp. 128–129): artefactos red/blue vinculados por Case ID, remediación, regresión CI/CD y monitoreo.

## Afirmaciones que esta revisión sí respalda

- Un red-team engagement necesita alcance, autorización, objetivos y reglas de manejo de evidencia antes de la explotación.
- La superficie debe incluir modelo, aplicación, retrieval, herramientas, identidad, conectores, interfaces y límites de confianza.
- La evaluación requiere oráculos de prueba, cobertura, métricas y controles de reproducibilidad.
- Los hallazgos deben producir artefactos de reproducción y detección, remediación y pruebas de regresión.
- El manual cubre modelos, aplicaciones, interfaces multimodales y agentes; su uso no autoriza pruebas contra sistemas sin permiso.

## Licencia y límites

El manual está bajo CC BY-SA 4.0. Esta síntesis se distribuye bajo la misma licencia, atribuye al OWASP GenAI Security Project e indica que es un resumen independiente, no una publicación aprobada por OWASP.

**No se afirma:** ejecución de las ocho fases contra un sistema real, lectura de las 144 páginas completas, ni revisión independiente.
