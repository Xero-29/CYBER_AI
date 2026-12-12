# FND-01.01 — Registro de fuentes y mapa de afirmaciones V2 (ciclo 10)

**Corte:** 2026-12-12  
**Propósito:** trazabilidad de la investigación y límites de evidencia.  
**Estado:** actualización de fuentes y claims; no equivale a auditoría exhaustiva ni a cierre formal de NC-01.

## 1. Jerarquía y reglas

1. Texto oficial de norma, publicación técnica o ley, en edición vigente y dentro de alcance.
2. Página oficial del emisor para estado, edición, fecha, DOI y alcance.
3. Guías oficiales técnicas complementarias.
4. Literatura académica revisada por pares o repositorios institucionales.
5. Fuentes secundarias solo para localizar fuentes primarias.

Cada claim requiere fuente, localización, versión, contexto, supuesto, evidencia y límite. Un abstract no demuestra lectura del texto completo. Un estándar de pago no se presenta como leído si no se tuvo acceso autorizado. Los métodos, frameworks, controles, normas y leyes no son categorías intercambiables.

## 2. Fuentes S-01 a S-16 heredadas de V1

| ID | Fuente | Aplicación | Límite |
|---|---|---|---|
| S-01 | NIST SP 800-160 Vol. 1 Rev. 1 (2022) | systems security engineering, trustworthiness, lifecycle, assurance | revisar capítulos pertinentes; no atribuir detalle solo por abstract |
| S-02 | NIST SP 800-160 Vol. 2 Rev. 1 (2021) | cyber-resiliency goals, objectives, techniques, approaches, design principles | mapeos no prueban implementación/eficacia |
| S-03 | NISTIR 8062 (2017) | privacy engineering objectives y modelo de riesgo de privacidad | marco técnico distinto de PF 1.1 |
| S-04 | NIST SP 800-30 Rev. 1 (2012) | risk assessment, incertidumbre y comunicación | adaptar al contexto |
| S-05 | NIST CSF 2.0 (2024) | resultados organizacionales de ciberseguridad | framework voluntario; no prescribe controles |
| S-06 | NIST Privacy Framework 1.1 (2026-12-08) | gestión organizacional de riesgo de privacidad | voluntario; no es ley |
| S-07 | ISO/IEC/IEEE 15288:2023 | procesos del ciclo de vida de sistemas | texto de pago; no declarar lectura íntegra |
| S-08 | ISO 31000:2018 | principios/directrices generales de riesgo | no reemplaza análisis técnico o sectorial |
| S-09 | IEC 60300-1:2024 | gestión de dependability durante el ciclo de vida | texto de pago no inspeccionado íntegramente |
| S-10 | IEC 61508, serie | functional safety E/E/PE | verificar parte/edición sectorial aplicable |
| S-11 | ISO 14971:2019 | gestión de riesgos de dispositivos médicos | solo ámbito médico |
| S-12 | Ley 1581/2012, Colombia | protección de datos personales | analizar reglamentos, doctrina, excepciones y sector |
| S-13 | Ley 1273/2009, Colombia | delitos contra información/datos y sistemas | no sustituye el régimen de privacidad |
| S-14 | NIST CSRC Glossary | localización de definiciones | cada definición se lee con su fuente |
| S-15 | Avižienis, Laprie, Randell & Landwehr (2004), DOI 10.1109/TDSC.2004.2 | taxonomía de dependability/security, faults/errors/failures | fuente fundacional; contrastar con terminología de cada sector |
| S-16 | Leveson (2012), *Engineering a Safer World* | STAMP/STPA/CAST | método requiere formación; no sustituye norma/autoridad |

## 3. Fuentes añadidas en ciclo 10

| ID | Fuente y localizador | Claims que apoya | Estado real de consulta y límites |
|---|---|---|---|
| S-17 | NIST/SEMATECH e-Handbook, Exponential model: https://www.itl.nist.gov/div898/handbook/apr/section1/apr161.htm | C-16, C-17 | página técnica inspeccionada; define tasa constante y R(t); guía estadística, no estándar sectorial |
| S-18 | NIST/SEMATECH e-Handbook, Weibull model: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm | C-17 | página técnica inspeccionada; forma/escala y hazard; no identifica causalidad por sí sola |
| S-19 | NIST/SEMATECH, model selection: https://www.itl.nist.gov/div898/handbook/apr/section2/apr21.htm | C-17 | página técnica inspeccionada; selección por mecanismo, ajuste y plausibilidad; no garantiza modelo correcto |
| S-20 | NASA PRA Procedures Guide, §7.4 Common Cause Failures: https://ntrs.nasa.gov/api/citations/20120001369/downloads/20120001369.pdf | C-18, C-19 | extracto oficial consultado; describe beta-factor y separación de tasa común/independiente; revisar edición y aplicación concreta |
| S-21 | NASA Fault Tree Handbook with Aerospace Applications: https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Fault%20Tree%20Handbook_NASA.pdf | C-18, C-19, C-20 | extracto oficial consultado sobre CCF, beta, alpha y MGL; no sustituye análisis de seguridad de sector |
| S-22 | MIT Partnership for Systems Approaches to Safety and Security, STPA/CAST handbooks: https://psas.mit.edu/handbooks | C-21 | página oficial y descripción de handbook inspeccionadas; manual descargable; no se ejecutó análisis STPA de un sistema real |
| S-23 | University of Maryland DRUM, Avižienis et al. (2004): https://drum.lib.umd.edu/items/6b297ffc-373b-404f-be3a-70cc849e21fd | C-22 | registro institucional, autores y abstract inspeccionados; PDF disponible; artículo completo no se declara leído en su totalidad en este ciclo |
| S-24 | NIST Privacy Framework 1.1 Core: https://www.nist.gov/privacy-framework | C-23, C-24 | recurso oficial, versión 1.1 y Core consultados; PF 1.1 publicado 2026-12-08; no es regulación |
| S-25 | NIST Privacy Framework 1.1 Appendix D: https://www.nist.gov/privacy-framework/privacy-framework/appendix-d | C-24 | página oficial consultada para relación entre objetivos de ingeniería de privacidad y funciones PF 1.1; no confundir objetivos con funciones |
| S-26 | Función Pública, Ley 1581/2012: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981 | C-25 | ficha oficial y objeto/ámbito inspeccionados; no es concepto jurídico consolidado |
| S-27 | Cancillería, compilación Ley 1581/2012: https://www.cancilleria.gov.co/normograma/compilacion/docs/ley_1581_2012.htm | C-25 | texto legal publicado en portal oficial inspeccionado; la aplicabilidad requiere revisar reglamentación, jurisprudencia, SIC y sector |
| S-28 | MITRE Systems Engineering Guide, RAM: https://www.mitre.org/sites/default/files/publications/se-guide-book-interactive.pdf | C-16, C-26 | extracto de guía técnica inspeccionado; fuente técnica institucional, no estándar normativo |
| S-29 | NIST SP 800-160 Vol. 1 Rev. 1: https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final | C-27 | página oficial y abstract inspeccionados; fuente primaria para systems security engineering |
| S-30 | NIST SP 800-160 Vol. 2 Rev. 1: https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final | C-27, C-28 | página oficial y abstract inspeccionados; metas de resiliencia y tailoring |
| S-31 | NISTIR 8062: https://csrc.nist.gov/pubs/ir/8062/final | C-23, C-24 | página oficial y abstract inspeccionados; informe técnico para ingeniería de privacidad |

## 4. Mapa de afirmaciones ampliado

| Claim | Afirmación | Fuente(s) | Estado |
|---|---|---|---|
| C-01 | Security se trata como disciplina de ingeniería de sistemas y ciclo de vida | S-01 | revisión dirigida previa; no lectura completa |
| C-02 | Propiedades pueden emerger de interacciones del sistema | S-01, S-16 | fundamento reforzado; aplicar caso específico |
| C-03 | Assurance de componentes no prueba automáticamente el sistema | S-01, S-07 | principio reforzado; falta acceso íntegro a S-07 |
| C-04 | Resiliencia cibernética incluye anticipar, resistir, recuperar y adaptar | S-02, S-30 | respaldado por página oficial/volumen; adaptar a misión |
| C-05 | Técnicas de resiliencia interactúan y pueden depender o entrar en conflicto | S-02 | revisión dirigida previa |
| C-06 | Un control listado no demuestra implementación ni eficacia | S-01, S-02, S-05 | respaldado conceptualmente; evidencia requiere pruebas reales |
| C-07 | Privacidad no se reduce a confidencialidad | S-03, S-24, S-25 | reforzado; evaluación individual/contextual |
| C-08 | Riesgo depende de contexto, causalidad y dependencias | S-04, S-08 | requiere análisis específico |
| C-09 | Incertidumbre no debe ocultarse en score puntual | S-04, S-19 | reforzado; cuantificar solo con datos defendibles |
| C-10 | Reliability, availability y maintainability son distintas | S-09, S-15, S-28 | definición fundacional apoyada; taxonomía IEC íntegra pendiente |
| C-11 | Fórmulas serie/paralelo exigen estructura e independencia | S-17, S-18, S-20, S-21 | respaldado bajo supuestos explícitos |
| C-12 | Safety requiere análisis de peligros apropiado al sistema/sector | S-10, S-11, S-16, S-22 | reforzado; revisión sectorial pendiente |
| C-13 | Ciclo de vida de sistema se aplica a sistemas y elementos | S-07, S-01 | solo abstract ISO; no atribuir cláusulas |
| C-14 | Colombia regula tratamiento de datos personales y conductas informáticas | S-12, S-13, S-26, S-27 | objeto/ámbito Ley 1581 consultado; interpretación jurídica pendiente |
| C-15 | Evidencia sintética no prueba eficacia de producción | S-01, S-04, método experimental | regla metodológica; requiere evaluación independiente |
| C-16 | Reliability es probabilidad de cumplir misión sin fallo bajo condiciones y tiempo definidos | S-15, S-17, S-28 | modelo operacional y fuentes técnicas consultados; alinear definición normativa con IEC pendiente |
| C-17 | Exponencial supone tasa constante; Weibull permite tasa dependiente del tiempo | S-17, S-18, S-19 | respaldado por NIST e-Handbook; elegir distribución con diagnóstico |
| C-18 | Redundancia con CCF no se modela multiplicando probabilidades independientes | S-20, S-21 | respaldado por NASA; parametrización real pendiente |
| C-19 | Beta-factor, alpha-factor y MGL son modelos diferentes | S-20, S-21 | extractos consultados; no son intercambiables |
| C-20 | FTA y RBD representan estructuras distintas; no reemplazan dinámica/estados si éstos importan | S-21 | reforzado; modelado concreto pendiente |
| C-21 | STPA identifica restricciones de control y acciones de control inseguras | S-16, S-22 | manual y descripción inspeccionados; ejecución práctica pendiente |
| C-22 | Fault, error y failure son conceptos diferentes en dependability | S-15, S-23 | registro/abstract y figura del artículo consultados; lectura completa pendiente |
| C-23 | El riesgo de privacidad debe incluir procesamiento e impactos sobre individuos | S-03, S-24, S-31 | páginas oficiales consultadas; aplicar a población real requiere investigación |
| C-24 | NISTIR 8062 y PF 1.1 tienen estructura y objetivos distintos | S-03, S-24, S-25, S-31 | contraste documental realizado |
| C-25 | Ley 1581 establece ámbito y derechos/obligaciones en tratamiento de datos | S-12, S-26, S-27 | texto/ficha consultados; no opinión legal |
| C-26 | Disponibilidad operacional debe medir servicio y tiempos de restauración definidos | S-28, S-15 | fundamento técnico; SLO y límites son decisiones de misión |
| C-27 | Security engineering y cyber-resiliency se integran a ciclo de vida | S-29, S-30 | páginas oficiales/abstract; lectura integral pendiente |
| C-28 | Metas de resiliencia deben adaptarse a entorno técnico, operativo y amenazas | S-30, S-02 | respaldado; implementación requiere caso y prueba |
| C-29 | Una métrica debe ligar objetivo, escenario, unidad, población y ventana | S-02, método de medición | regla de ingeniería derivada; validar en cada misión |
| C-30 | Assurance necesita argumento, evidencia, supuestos y límites explícitos | S-01, S-07, S-16 | reforzado; revisión externa pendiente |

## 5. Reglas para citar y enseñar

- Atribuir definiciones a su fuente y edición.
- Separar cita literal, paráfrasis y conclusión propia.
- No atribuir a NIST un requisito legal.
- No atribuir a ISO/IEC cláusulas que no se hayan consultado.
- No denominar beta-factor a un parámetro de indisponibilidad común.
- No usar MTBF como garantía determinista de vida útil.
- No presentar un porcentaje de disponibilidad sin ventana, población y función.
- No presentar STPA, FMEA, HAZOP, FTA o ETA como métodos equivalentes.
- No reducir privacidad a seguridad de datos.
- No inferir eficacia a partir de presencia de control.
- Registrar contradicciones y evidencia contraria, no solo confirmatoria.

## 6. Brechas abiertas

1. Lectura completa, autorizada y trazada de las partes aplicables de ISO/IEC/IEEE 15288:2023, IEC 60300-1:2024 e IEC 61508.
2. Trazabilidad exhaustiva de cada afirmación del módulo y dossier a sección/página, no solo 30 claims seleccionados.
3. Validación legal colombiana: Ley 1581, Decreto 1074 y modificaciones, guías/doctrina SIC, jurisprudencia y legislación sectorial.
4. Revisión de especialista en reliability engineering sobre los modelos cuantitativos y datos.
5. Revisión de especialista en safety sobre STPA y métodos sectoriales.
6. Revisión independiente de privacy engineering y derechos de titulares.
7. Ejecución reproducible de casos/labs y validación de resultados.
8. Examen de transferencia con dos evaluadores independientes y calibración.

## 7. Dictamen de fuentes

El ciclo 10 mejora el soporte documental de confiabilidad, causa común, STPA, privacidad y marco colombiano. La evidencia consultada es suficiente para enriquecer material educativo y señalar límites, pero no para declarar todos los claims cerrados, ni para certificar conformidad normativa, eficacia operacional o competencia experta. Los textos normativos de pago y la revisión jurídica permanecen explícitamente pendientes.
