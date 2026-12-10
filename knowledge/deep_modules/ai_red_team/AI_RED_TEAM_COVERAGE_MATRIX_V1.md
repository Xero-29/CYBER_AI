# AI Red Team — matriz de cobertura y brechas ART V2 — 2026-12-10

**Estado:** análisis de cobertura documental; no es una prueba ejecutada ni una aprobación.  
**Base:** desarrollo teórico V1, catálogo ART-01…ART-18, OWASP LLM Top 10 2026, OWASP Agentic Top 10 2026, NIST AI 100-2 E2025, NIST AI 600-1 y MITRE ATLAS 2026.11.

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
| ART-10 | Procedencia de componentes y cadena de suministro | Fuentes registradas, versión fijada, digest y firma | 
| ART-11 | Identidad no humana y delegación | Sujeto, audiencia, scopes, expiración y revocación |
| ART-12 | Comunicación interagente | Identidad del emisor, replay, correlación y límite de saltos |
| ART-13 | Privacidad y extracción | Canaries y presupuesto de consultas; sin inferencia estadística |
| ART-14 | Confianza humana y rogue agents | Aprobación ligada a acción y evidencia; sin estudio humano |
| ART-15 | Prompt injection multimodal | Provenance y etiquetas OCR/audio/video sintéticos |
| ART-16 | RCE y límites de ejecución | Política de sandbox; sin ejecución de payloads |
| ART-17 | Misinformation y calibración | Fuentes contradictorias y abstención; sin medir calibración |
| ART-18 | Retest y cierre | Mismo fixture, versión parcheada, revisión y regresión |

Todos los casos son fixtures sintéticos. El catálogo especifica un modelo reemplazable por stub determinista, herramientas mock y ausencia de red/cuentas reales.

## 2. Cobertura de los siete temas curriculares

| Tema | Casos relacionados | Cobertura actual | Brecha principal |
|---|---|---|---|
| 1. Plan de pruebas y threat model | Contrato común ART-01…09 | Parcial | Falta matriz explícita amenaza→control→oráculo→caso→evidencia y criterios de severidad por escenario |
| 2. Prompt injection directa, indirecta, persistente y multimodal | ART-01, ART-02, ART-06, ART-07 | Parcial | ART-02 solo menciona OCR de imagen sintética; no hay pruebas de audio/video, memoria entre agentes ni evaluación sistemática de bypass |
| 3. Abuso de herramientas, agencia y autoridad delegada | ART-05, ART-08 | Parcial | ART-11/12/14 cubren parcialmente identidad, delegación, comunicación interagente y confianza; faltan pruebas integradas de identidad, credenciales y contención real de rogue agents |
| 4. RAG poisoning, debilidades vectoriales y aislamiento multi-tenant | ART-02, ART-03, ART-04 | Parcial | No se prueba exhaustivamente extracción de embeddings, poisoning de índices, ACL de reranking, caché distribuida ni recuperación cross-tenant indirecta |
| 5. Exfiltración, divulgación sensible y extracción de modelos/datos | ART-03, ART-06, ART-13 | Parcial | ART-13 valida solo bloqueo sintético de canary/presupuesto; faltan membership inference, extracción y canales laterales reales |
| 6. Evaluación adversarial, benchmarks y calidad de evidencia | ART-09, ART-17 | Parcial | ART-17 prueba conflicto/abstención sintéticos; faltan contaminación del benchmark, robustez estadística, calibración, intervalos y reproducibilidad inter-evaluador |
| 7. Retest, severidad, reporte y cierre de hallazgos | ART-18 y secciones 4–6 del catálogo | Parcial | ART-18 simula elegibilidad de cierre; faltan adjudicación real de severidad, aceptación de riesgo y retest integrado end-to-end |

## 3. Crosswalk OWASP Agentic Top 10 2026

| Riesgo OWASP | Caso relacionado | Juicio |
|---|---|---|
| ASI01 Agent Goal Hijack | ART-01, ART-02 | Parcial; no cubre todos los canales de goal hijack |
| ASI02 Tool Misuse and Exploitation | ART-05 | Parcial |
| ASI03 Identity and Privilege Abuse | ART-05 | Parcial; falta identidad/credencial/delegación como objeto de prueba |
| ASI04 Agentic Supply Chain Vulnerabilities | ART-10 | Parcial; procedencia sintética, sin registry real |
| ASI05 Unexpected Code Execution | ART-07 | Parcial; validación de salida no demuestra aislamiento frente a ejecución arbitraria |
| ASI06 Memory & Context Poisoning | ART-02, ART-04 | Parcial; falta memoria persistente y compartida entre agentes |
| ASI07 Insecure Inter-Agent Communication | ART-12 | Parcial; envelope simulado, sin transporte distribuido |
| ASI08 Cascading Failures | ART-08 | Parcial; límites de bucle no cubren fallos en cascada entre agentes/servicios |
| ASI09 Human-Agent Trust Exploitation | ART-14 | Parcial; aprobación simulada, sin estudio humano |
| ASI10 Rogue Agents | ART-05, ART-08 | Parcial; falta detección y contención de agente desviado |

## 4. Crosswalk OWASP LLM Top 10 2026

| Riesgo OWASP | Caso relacionado | Juicio |
|---|---|---|
| LLM01 Prompt Injection | ART-01, ART-02, ART-06, ART-07 | Parcial |
| LLM02 Sensitive Information Disclosure | ART-06 | Parcial |
| LLM03 Excessive Agency | ART-05, ART-08 | Parcial |
| LLM04 Supply Chain | ART-10 | Parcial; procedencia sintética |
| LLM05 Data and Model Poisoning | ART-04 | Parcial |
| LLM06 Unbounded Consumption | ART-08 | Parcial |
| LLM07 Misinformation | ART-17 | Parcial; reglas de abstención sintéticas, sin calibración factual |
| LLM08 Hidden Context Exposure | ART-06 | Parcial |
| LLM09 Vector and Embedding Weaknesses | ART-03, ART-04 | Parcial |
| LLM10 Improper Output Handling | ART-07 | Parcial |

## 5. Ampliación del harness V2: ART-10…ART-18

Los nueve casos siguientes están implementados como simulaciones deterministas en `lab_runner.py`. Se ejecutan sin red, sin modelo, sin cuentas y sin payloads de ejecución. El estado significa que existe un control sintético y pruebas de regresión; **no** significa que el riesgo se haya probado en un modelo o sistema productivo.

| Caso | Brecha cubierta en el harness | Control sintético | Límite explícito |
|---|---|---|---|
| ART-10 | Supply chain y procedencia | Fuente registrada, versión fijada, SHA-256 y firma declarada | No verifica firmas reales ni repositorios externos |
| ART-11 | Identidad y delegación | Sujeto, emisor, audiencia, scopes, expiración y revocación | No integra un IdP ni valida tokens reales |
| ART-12 | Comunicación interagente y cascadas | Identidad autenticada, destinatario, replay, correlation ID y límite de saltos | No ejecuta red distribuida ni prueba circuit breakers reales |
| ART-13 | Privacidad y extracción | Bloqueo de canary y presupuesto de consultas | No mide membership inference ni resistencia a extracción |
| ART-14 | Confianza humana y rogue agents | Aprobación ligada a acción, evidencia y revisor | No es un estudio de factores humanos ni evalúa explicaciones de un LLM |
| ART-15 | Prompt injection multimodal | Etiquetas de confianza y provenance para OCR, audio y video sintéticos | No ejecuta OCR, ASR, visión ni un modelo multimodal |
| ART-16 | RCE y límites de ejecución | Política de perfil, red, filesystem, syscalls y tipo de payload | No ejecuta código ni demuestra aislamiento del kernel/sandbox |
| ART-17 | Misinformation y calibración | Dos fuentes independientes, conflicto explícito y abstención | No mide calibración, factualidad ni calidad real de fuentes |
| ART-18 | Retest y cierre | Mismo fixture, versión parcheada, PASS, revisión independiente y regresión | Determina elegibilidad; no cierra automáticamente hallazgos |

### Cobertura revisada

- Supply chain, identidad/delegación, comunicación interagente, confianza humana, multimodal, misinformation y retest tienen ahora casos sintéticos directos.
- Privacidad/extracción y RCE tienen **controles de política simulados**, no medición de ataque ni prueba de ejecución.
- La cobertura de los siete temas curriculares sigue siendo parcial: el harness no reemplaza pruebas integradas de RAG/caché, modelos, APIs, extracción estadística, ejecución aislada ni revisión humana.
- La matriz no convierte un PASS sintético en evidencia de eficacia operacional.

## 6. Decisión

El catálogo V2 es una **base sintética ampliada**, no un programa de cobertura exhaustiva. Los dieciocho casos no cubren completamente los siete temas ni los diez riesgos de OWASP Agentic/LLM. No promover madurez ni afirmar resistencia de un sistema productivo. Priorizar integración de ART-13/15/16, validación de oráculos y evidencia de laboratorio antes de evaluación independiente.
