# FND-01.01 — Registro de fuentes, jerarquía y mapa de afirmaciones

**Corte:** 2026-12-10  
**Uso:** biblioteca de investigación de FND-01.01  
**Estado:** registro inicial verificable; NC-01 no se declara cerrada.

## 1. Método de selección y jerarquía

Orden de preferencia:
1. Texto oficial de norma, publicación técnica o ley, en edición vigente y dentro de su alcance.
2. Página oficial del organismo emisor que identifica edición, estado, fecha, alcance y DOI.
3. Guía técnica oficial complementaria.
4. Literatura académica revisada por pares para debates, métodos y límites.
5. Fuentes secundarias solo para localizar fuentes primarias o identificar controversias; no para fundamentar una afirmación normativa.

Para cada afirmación, registrar: ID, texto exacto del claim, fuente, sección/página, paráfrasis, supuesto, alcance, evidencia, contradicción potencial, fecha de consulta y responsable de revisión. No inferir contenido detallado a partir del abstract de una norma.

## 2. Registro de fuentes

| ID | Fuente y estado | Uso en FND-01.01 | Límite que debe respetarse |
|---|---|---|---|
| S-01 | NIST SP 800-160 Vol. 1 Rev. 1 (final, 2022) | Ingeniería de seguridad de sistemas, trustworthiness, propiedades emergentes, ciclo de vida, assurance | Leer capítulos/apéndices relevantes; página oficial y abstract no sustituyen revisión del PDF completo |
| S-02 | NIST SP 800-160 Vol. 2 Rev. 1 (final, 2021) | Ingeniería de resiliencia cibernética; metas, objetivos, técnicas, enfoques, principios y mapeos | Appendix E es mapeo selectivo, no prueba de implementación; documentar límites de cada tabla |
| S-03 | NISTIR 8062 (final, 2017) | Modelo de riesgo de privacidad, acciones de datos, impacto individual y objetivos de ingeniería | No atribuir su terminología como si fuera idéntica a NIST Privacy Framework 1.1 |
| S-04 | NIST SP 800-30 Rev. 1 (final, 2012) | Evaluación de riesgo, correlación/acoplamiento, incertidumbre y agregación | Adaptar contexto; no usar como fórmula universal ni asumir probabilidades cuantificables |
| S-05 | NIST CSF 2.0 (final, 2024) | Resultados de gestión de riesgo de ciberseguridad, perfiles y comunicación | Marco voluntario de resultados; no prescribe por sí mismo métodos ni controles |
| S-06 | NIST Privacy Framework 1.1 (final, 2026-12-08) | Riesgo de privacidad y alineación con CSF 2.0 | Marco voluntario; revisar documento y apéndices oficiales; no es ley |
| S-07 | ISO/IEC/IEEE 15288:2023 | Procesos de ciclo de vida para sistemas, elementos y sistemas de sistemas | Norma de pago; no atribuir requisitos de cláusulas no inspeccionadas; no prescribe metodología única |
| S-08 | ISO 31000:2018 (confirmada en 2023, vigente según catálogo consultado) | Principios y directrices generales de gestión del riesgo | Guía general; no sustituye análisis sectorial ni evaluación técnica |
| S-09 | IEC 60300-1:2024 | Gestión de dependability durante el ciclo de vida para sistemas, productos y servicios | Texto íntegro no revisado aquí; no afirmar taxonomía detallada sin acceso al texto |
| S-10 | IEC 61508, serie de seguridad funcional | Ciclo de vida y sistemas E/E/PE relacionados con seguridad | Verificar edición y parte aplicable; la síntesis del organismo no equivale al estándar |
| S-11 | ISO 14971:2019 (confirmada en 2025) | Gestión de riesgos de dispositivos médicos, incluido software como dispositivo médico | Ámbito sectorial médico; no extrapolar a cualquier sistema |
| S-12 | Ley 1581 de 2012, Colombia | Régimen general de protección de datos personales | Revisar texto consolidado, decretos, excepciones, jurisprudencia y guías SIC |
| S-13 | Ley 1273 de 2009, Colombia | Protección penal de información/datos y sistemas informáticos | No sustituye análisis integral de privacidad, seguridad, regulación sectorial o procedimiento |
| S-14 | NIST CSRC Glossary | Localización y comparación de definiciones según publicación fuente | El término debe interpretarse en el contexto de la publicación que lo define |

## 2.1 Fuentes académicas fundacionales adicionales


| S-15 | Avižienis, Laprie, Randell y Landwehr (2004), *Basic Concepts and Taxonomy of Dependable and Secure Computing*, IEEE TDSC, DOI 10.1109/TDSC.2004.2 | Taxonomía de dependability, reliability, availability, safety, maintainability, faults, errors, failures y medios de tratamiento | Artículo académico fundacional; contrastar su taxonomía con terminología normativa vigente y no asumir que toda disciplina usa idénticas definiciones |
| S-16 | Leveson (2012), *Engineering a Safer World*, MIT Press | STAMP/STPA/CAST, causalidad sistémica de accidentes y límites de enfoques puramente component-based | Libro académico; aplicar STPA solo con formación y alcance adecuados; no sustituye norma sectorial ni autoridad de safety |

## 3. Enlaces oficiales de control

- S-01: https://doi.org/10.6028/NIST.SP.800-160v1r1
- S-02: https://doi.org/10.6028/NIST.SP.800-160v2r1
- S-03: https://doi.org/10.6028/NIST.IR.8062
- S-04: https://doi.org/10.6028/NIST.SP.800-30r1
- S-05: https://doi.org/10.6028/NIST.CSWP.29
- S-06: https://doi.org/10.6028/NIST.CSWP.40
- S-07: https://www.iso.org/standard/81702.html
- S-08: https://www.iso.org/standard/65694.html
- S-09: https://webstore.iec.ch/en/publication/66489
- S-10: https://assets.iec.ch/public/acos/IEC%2061508%20%26%20Functional%20Safety-2022.pdf
- S-11: https://www.iso.org/standard/72704.html
- S-12: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981
- S-13: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=34492
- S-14: https://csrc.nist.gov/glossary
- S-15: https://doi.org/10.1109/TDSC.2004.2 (registro y texto de autores: https://www.landwehr.org/2004-aviz-laprie-randell.pdf)
- S-16: https://mitpress.mit.edu/9780262019868/engineering-a-safer-world/ (MIT Press; recurso abierto de MIT PSAS: https://psas.mit.edu/handbooks)

## 4. Mapa inicial de afirmaciones y evidencia

| Claim | Afirmación a sostener | Fuente principal | Trabajo requerido para cierre |
|---|---|---|---|
| C-01 | La seguridad debe tratarse como problema de ingeniería de sistemas y ciclo de vida | S-01 | Mapear afirmaciones del módulo a secciones específicas de S-01 |
| C-02 | Las propiedades de seguridad y safety pueden ser emergentes del sistema | S-01 | Registrar definiciones y ejemplos del texto final; contrastar con literatura de safety |
| C-03 | La confianza composicional no se obtiene sumando assurance de componentes | S-01 | Formalizar supuestos de composición e interfaces |
| C-04 | Resiliencia cibernética abarca anticipar, resistir, recuperar y adaptar | S-02 | Completar lectura de D.1 y vincular cada meta a requisitos y métricas |
| C-05 | Técnicas y enfoques de resiliencia tienen dependencias e interacciones | S-02 | Verificar tablas y límites de mapeo; diseñar ejercicios de aplicación |
| C-06 | Un control del catálogo no demuestra implementación ni eficacia | S-01, S-02, S-05 | Construir evidencia por control, configuración, cobertura y resultado |
| C-07 | Privacidad no se reduce a confidencialidad y puede surgir de procesamiento autorizado | S-03, S-06, S-12 | Mapear acciones de datos, impacto individual, finalidad y autoridad |
| C-08 | Riesgo depende de contexto y puede haber correlación/acoplamiento | S-04, S-08 | Registrar escenarios, relaciones causales y método de agregación |
| C-09 | Incertidumbre debe comunicarse y no ocultarse en una puntuación puntual | S-04 | Incluir ejemplos de incertidumbre paramétrica, epistémica y de modelo |
| C-10 | Confiabilidad, disponibilidad y mantenibilidad son conceptos distintos | S-09 | Revisar texto autorizado de IEC 60300-1 y glosario técnico |
| C-11 | Las expresiones de disponibilidad en serie/paralelo requieren supuestos de independencia | Literatura de confiabilidad + S-09 | Agregar fuente académica primaria y validación matemática completa |
| C-12 | Safety requiere análisis de peligros y métodos adecuados al sector | S-10, S-11 | Revisar edición aplicable y contrastar con métodos HAZOP/FMEA/STPA |
| C-13 | Ciclo de vida aplica iterativa, concurrente y recursivamente | S-07, S-01 | Revisar cláusulas y relaciones exactas en norma autorizada |
| C-14 | Colombia regula tratamiento de datos personales y tipifica conductas contra sistemas/datos | S-12, S-13 | Verificar vigencia consolidada, reglamentos, jurisprudencia y sector |
| C-15 | Los resultados de un laboratorio sintético no demuestran eficacia en producción | S-01, S-04 + método experimental | Diseñar validación externa, muestreo y análisis de generalización |

## 5. Revisión de vigencia y alertas

- NIST Privacy Framework 1.1 es final desde 2026-12-08; actualizar referencias a PF 1.0 como antecedente histórico, no versión vigente.
- NIST CSF 2.0 es la versión final publicada en 2024; no atribuir a CSF prescripción de controles.
- NIST SP 800-160 Vol. 1 Rev. 1 y Vol. 2 Rev. 1 son las ediciones finales identificadas en el portal NIST.
- ISO/IEC/IEEE 15288:2023 es edición 2 publicada en mayo de 2023.
- ISO 31000:2018 aparece confirmada en 2023 y vigente en el catálogo ISO consultado; revisar actualizaciones antes de uso futuro.
- IEC 60300-1:2024 es edición 4, publicada el 11 de junio de 2024.
- ISO 14971:2019 aparece confirmada en 2025; su ámbito es dispositivos médicos.
- La aplicabilidad de normas IEC/ISO de pago no se puede afirmar con base solo en metadatos/abstract.
- El texto legal colombiano debe comprobarse en versión consolidada y frente a reglamentación/jurisprudencia actual.

## 6. Pendientes concretos para cerrar NC-01

1. Obtener/consultar el PDF final oficial de S-01 y registrar lectura de capítulos relevantes con páginas impresas y PDF.
2. Completar matriz de claims para todas las afirmaciones del módulo, no solo C-01 a C-49 de la matriz actual.
3. Leer íntegramente las secciones pertinentes de S-02, incluidas tablas de constructos y límites de mapeo.
4. Contrastar el modelo de privacidad del módulo con S-03 y S-06, sin mezclar taxonomías.
5. Revisar la parte de incertidumbre/correlación de S-04 y documentar ejemplos.
6. Obtener acceso legítimo al texto autorizado de S-07, S-09 y S-10 o limitar expresamente las afirmaciones a metadatos/abstracts.
7. Añadir literatura académica revisada por pares sobre reliability engineering, common-cause failure, safety engineering, privacy harms y assurance cases.
8. Verificar regulación colombiana vigente por autoridad oficial y sector, con revisión jurídica.
9. Registrar contradicciones, claims sin soporte, claims fuera de alcance y términos no definidos.
10. Ejecutar revisión independiente de fuentes y firma de un revisor competente.

## 7. Estado de evidencia

Este registro distingue:
- **Consultado:** página oficial, resumen o extracto efectivamente inspeccionado.
- **Revisión dirigida:** secciones específicas examinadas; no implica lectura completa.
- **Pendiente:** texto completo o secciones relevantes aún no examinadas.
- **No verificado:** no se ha podido confirmar la afirmación en la fuente primaria.

La existencia de un enlace o DOI no equivale a haber leído la publicación. No se marca ninguna norma de pago como leída íntegramente. Este registro no cierra NC-01 ni cambia T0/O0.
