# OWASP Top 10 for Agentic Applications 2026 — revisión de riesgos seleccionados

- **Identificador:** OWASP-AGENTIC-TOP10-2026
- **Editor:** OWASP GenAI Security Project
- **Versión:** 2026; recurso publicado el 2025-12-09 y PDF actualizado en noviembre de 2026.
- **Página oficial:** https://genai.owasp.org/top-10-for-agentic-applications-2026/
- **PDF oficial:** https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf
- **Fecha de revisión:** 2026-12-10
- **Estado:** selected_sections_reviewed; no lectura lineal completa.

## Alcance realmente inspeccionado

1. Licencia y uso (PDF, p. 1): CC BY-SA 4.0, atribución y ShareAlike.
2. Tabla de contenidos y lista de riesgos (pp. 2–3): diez categorías:
   - ASI01 Agent Goal Hijack
   - ASI02 Tool Misuse and Exploitation
   - ASI03 Identity and Privilege Abuse
   - ASI04 Agentic Supply Chain Vulnerabilities
   - ASI05 Unexpected Code Execution (RCE)
   - ASI06 Memory & Context Poisoning
   - ASI07 Insecure Inter-Agent Communication
   - ASI08 Cascading Failures
   - ASI09 Human-Agent Trust Exploitation
   - ASI10 Rogue Agents
3. ASI05 Unexpected Code Execution y sus mitigaciones (pp. 22–24): límites de ejecución, sandbox, permisos mínimos, validación y aprobaciones humanas; la presencia de un contenedor no sustituye el aislamiento y control de privilegios.
4. ASI06 Memory & Context Poisoning (p. 24 y secciones asociadas): contexto persistente, summaries, embeddings y RAG como superficies de poisoning distintas de la inyección puntual.
5. ASI09 Human-Agent Trust Exploitation (pp. 33–34): automation bias, explicabilidad fabricada, confirmación de acciones sensibles y validación independiente.
6. Mapeos y anexos de identidad no humana y cadena de suministro (pp. 42–44): credenciales, privilegios, reutilización de identidades y fallos en cascada.

## Afirmaciones que esta revisión sí respalda

- Los riesgos agentic incluyen identidad, herramientas, memoria, comunicación interagente, cadena de suministro, RCE, cascadas y confianza humana, no solo prompt injection.
- La seguridad requiere autorización fuera del prompt, mínimo privilegio, separación de entornos y controles de ejecución.
- La memoria persistente y los intercambios entre agentes crean riesgos multi-sesión y multi-componente.
- La revisión de una recomendación del agente debe ser independiente de la explicación que el propio agente genera.

## Licencia y límites

El PDF está bajo CC BY-SA 4.0. Esta síntesis se distribuye bajo la misma licencia, atribuye al OWASP GenAI Security Project e indica que es una adaptación/resumen independiente, no una publicación aprobada por OWASP.

**No se afirma:** evaluación de todas las categorías, exhaustividad universal, prueba de un agente productivo ni cumplimiento certificado.
