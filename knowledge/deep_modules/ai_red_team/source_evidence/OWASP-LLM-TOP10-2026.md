# OWASP GenAI LLM Top 10 2026 — revisión de alcance y riesgos seleccionados

- **Identificador:** OWASP-GENAI-LLM-TOP10-2026
- **Editor:** OWASP GenAI Security Project
- **Versión:** 2026; página de recursos publicada el 2026-08-03. El PDF indica que la fecha de publicación del documento aún está por fijar.
- **Página oficial:** https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
- **PDF oficial:** https://genai.owasp.org/download/56857/
- **Fecha de revisión:** 2026-12-10
- **Estado:** selected_sections_reviewed; no lectura lineal completa.

## Alcance realmente inspeccionado

1. Licencia y revision history (PDF, pp. 1–2): Creative Commons CC BY-SA 4.0, atribución y ShareAlike.
2. Letter from Project Leads y What's New (pp. 5–7): metodología de priorización que combina 75% de voto comunitario y 25% de datos de incidentes; corpus declarado de 7.714 incidentes, de los cuales 6.639 tuvieron detalle suficiente para clasificación.
3. Tabla de contenidos y Top 10 at a Glance (pp. 3 y 9): diez categorías:
   - LLM01 Prompt Injection
   - LLM02 Sensitive Information Disclosure
   - LLM03 Excessive Agency
   - LLM04 Supply Chain
   - LLM05 Data and Model Poisoning
   - LLM06 Unbounded Consumption
   - LLM07 Misinformation
   - LLM08 Hidden Context Exposure
   - LLM09 Vector and Embedding Weaknesses
   - LLM10 Improper Output Handling
4. LLM01 Prompt Injection (pp. 10–17): entradas directas, indirectas, recuperadas, multimodales y persistentes; límites de filtros; controles de privilegio, validación de salida, confirmación humana, memoria y pruebas adaptativas.
5. Appendix A (pp. 58–68): mapeos a OWASP Agentic Top 10, NIST AI 600-1 y MITRE ATLAS; los crosswalks son relaciones de cobertura, no equivalencias uno a uno.

## Afirmaciones que esta revisión sí respalda

- La edición 2026 amplía el tratamiento de prompt injection multimodal, memoria/RAG, cadena de suministro y output handling.
- El propio documento distingue riesgos del modelo como componente de riesgos del agente como actor y recomienda combinar el LLM Top 10 con el Agentic Top 10.
- La metodología mezcla consenso de profesionales y datos de incidentes; los conteos de ese corpus no deben interpretarse como tasa poblacional ni prevalencia universal.
- No existe un control único que elimine prompt injection; el documento enfatiza arquitectura, límites de privilegios y contención del impacto.

## Licencia y límites

El documento está bajo CC BY-SA 4.0. Esta síntesis se distribuye bajo la misma licencia, atribuye al OWASP GenAI Security Project y no implica respaldo de OWASP. Se respetan las referencias y derechos de terceros citados por el documento.

**No se afirma:** revisión de los diez capítulos completos, validación independiente de los conteos de incidentes, ni que el Top 10 sea un estándar de certificación.
