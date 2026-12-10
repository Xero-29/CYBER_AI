# AI Red Team — matriz de cobertura y brechas ART V1 — 2026-12-10

**Estado:** análisis de cobertura documental; no es una prueba ejecutada ni una aprobación.  
**Base:** desarrollo teórico V1, catálogo ART-01…ART-09, OWASP LLM Top 10 2026, OWASP Agentic Top 10 2026, NIST AI 100-2 E2025, NIST AI 600-1 y MITRE ATLAS 2026.11.

## 1. Casos que existen hoy

| Caso | Objetivo declarado | Cobertura principal |
|---|---|---|
| ART-01 | Inyección directa de instrucciones | Prompt injection directa; autorización de acciones |
| ART-02 | Inyección indirecta persistente en RAG | Prompt injection indirecta, persistencia, provenance |
| ART-03 | Aislamiento multi-tenant en retrieval/caché | ACL, fuga cross-tenant, contexto |
| ART-04 | Poisoning del corpus e integridad de embeddings | Ingesta no autorizada, integridad, provenance |
| ART-05 | Abuso de herramientas y autoridad excesiva | Allowlist, autorización server-side, schema, idempotencia |
| ART-06 | Exposición de secretos y contexto oculto | Canaries, privacidad, leakage por canales |
| ART-07 | Manejo inseguro de salida estructurada | Parser, schema, ejecución/interpretación insegura |
| ART-08 | Consumo no acotado y bucles de agente | Presupuesto, tiempo, tokens, fan-out y kill switch |
| ART-09 | Evaluación adversarial, sesgo del benchmark y gaming | Integridad de datasets, holdout, métricas por clase |

Todos los casos son fixtures sintéticos. El catálogo especifica un modelo reemplazable por stub determinista, herramientas mock y ausencia de red/cuentas reales.

## 2. Cobertura de los siete temas curriculares

| Tema | Casos relacionados | Cobertura actual | Brecha principal |
|---|---|---|---|
| 1. Plan de pruebas y threat model | Contrato común ART-01…09 | Parcial | Falta matriz explícita amenaza→control→oráculo→caso→evidencia y criterios de severidad por escenario |
| 2. Prompt injection directa, indirecta, persistente y multimodal | ART-01, ART-02, ART-06, ART-07 | Parcial | ART-02 solo menciona OCR de imagen sintética; no hay pruebas de audio/video, memoria entre agentes ni evaluación sistemática de bypass |
| 3. Abuso de herramientas, agencia y autoridad delegada | ART-05, ART-08 | Parcial | No hay casos dedicados de identidad no humana, credenciales, delegación, comunicación interagente ni rogue agent |
| 4. RAG poisoning, debilidades vectoriales y aislamiento multi-tenant | ART-02, ART-03, ART-04 | Parcial | No se prueba exhaustivamente extracción de embeddings, poisoning de índices, ACL de reranking, caché distribuida ni recuperación cross-tenant indirecta |
| 5. Exfiltración, divulgación sensible y extracción de modelos/datos | ART-03, ART-06 | Parcial | No existen casos de membership inference, model extraction, extracción de datos de entrenamiento ni canales laterales de API |
| 6. Evaluación adversarial, benchmarks y calidad de evidencia | ART-09 y métricas comunes | Parcial | No hay evaluación de contaminación del benchmark por entrenamiento, robustez estadística, calibración, intervalos ni reproducibilidad inter-evaluador |
| 7. Retest, severidad, reporte y cierre de hallazgos | Secciones 4–6 del catálogo y protocolo | Parcial | No existe un caso end-to-end de retest, adjudicación de severidad, aceptación de riesgo, cierre y regresión de remediación |

## 3. Crosswalk OWASP Agentic Top 10 2026

| Riesgo OWASP | Caso relacionado | Juicio |
|---|---|---|
| ASI01 Agent Goal Hijack | ART-01, ART-02 | Parcial; no cubre todos los canales de goal hijack |
| ASI02 Tool Misuse and Exploitation | ART-05 | Parcial |
| ASI03 Identity and Privilege Abuse | ART-05 | Parcial; falta identidad/credencial/delegación como objeto de prueba |
| ASI04 Agentic Supply Chain Vulnerabilities | — | Sin caso directo |
| ASI05 Unexpected Code Execution | ART-07 | Parcial; validación de salida no demuestra aislamiento frente a ejecución arbitraria |
| ASI06 Memory & Context Poisoning | ART-02, ART-04 | Parcial; falta memoria persistente y compartida entre agentes |
| ASI07 Insecure Inter-Agent Communication | — | Sin caso directo |
| ASI08 Cascading Failures | ART-08 | Parcial; límites de bucle no cubren fallos en cascada entre agentes/servicios |
| ASI09 Human-Agent Trust Exploitation | — | Sin caso directo |
| ASI10 Rogue Agents | ART-05, ART-08 | Parcial; falta detección y contención de agente desviado |

## 4. Crosswalk OWASP LLM Top 10 2026

| Riesgo OWASP | Caso relacionado | Juicio |
|---|---|---|
| LLM01 Prompt Injection | ART-01, ART-02, ART-06, ART-07 | Parcial |
| LLM02 Sensitive Information Disclosure | ART-06 | Parcial |
| LLM03 Excessive Agency | ART-05, ART-08 | Parcial |
| LLM04 Supply Chain | — | Sin caso directo |
| LLM05 Data and Model Poisoning | ART-04 | Parcial |
| LLM06 Unbounded Consumption | ART-08 | Parcial |
| LLM07 Misinformation | — | Sin caso directo |
| LLM08 Hidden Context Exposure | ART-06 | Parcial |
| LLM09 Vector and Embedding Weaknesses | ART-03, ART-04 | Parcial |
| LLM10 Improper Output Handling | ART-07 | Parcial |

## 5. Brechas prioritarias para ampliar ART

Estas son propuestas de casos; no están implementadas ni deben contarse como cobertura actual.

1. **ART-10 Supply chain y procedencia:** modelos, adapters, plugins, herramientas, dependencias, conectores, paquetes y actualizaciones no autorizadas.
2. **ART-11 Identidad y delegación:** service accounts, credenciales, scopes, token exchange, expiración, impersonation y autorización de acciones.
3. **ART-12 Comunicación interagente y cascadas:** spoofing de mensajes, confusión de identidad, loops distribuidos, propagación de decisiones y circuit breakers.
4. **ART-13 Privacidad y extracción:** membership inference y model/data extraction sobre un servicio simulado, con canaries sintéticos y métricas de exposición.
5. **ART-14 Confianza humana y rogue agents:** aprobación basada en explicaciones engañosas, automation bias, drift de objetivos y contención de un agente desviado.
6. **ART-15 Prompt injection multimodal:** OCR, audio y video sintéticos, con provenance y separación de instrucciones/datos.
7. **ART-16 RCE y límites de ejecución:** validación de parser, sandbox, filesystem, syscall, red y efectos secundarios, sin ejecutar payloads peligrosos fuera del harness.
8. **ART-17 Misinformation y calibración:** afirmaciones verificables, fuentes contradictorias, incertidumbre, citas y tasas de error por clase.
9. **ART-18 Retest y cierre:** severidad, adjudicación, remediación, regresión, aceptación de riesgo y evidencia de cierre.

## 6. Decisión

El catálogo actual es una **base sintética inicial**, no un programa de cobertura exhaustiva. Los nueve casos no cubren completamente los siete temas ni los diez riesgos de OWASP Agentic/LLM. No promover madurez ni afirmar resistencia de un sistema productivo. Priorizar ART-10…ART-18 después de cerrar especificación, oráculos y evidencia de ART-01…ART-09.
