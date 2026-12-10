# FND-01.01 — Revisión primaria de definiciones, dependability y riesgo — ciclo 7

**Fecha:** 2026-12-10  
**Fuentes:** NIST SP 800-160 Vol. 1 Rev. 1; NIST SP 800-30 Rev. 1; NISTIR 8062; IEC 60300-1:2024; ISO/IEC 25010:2023; ISO 14971:2019; NIST Privacy Framework 1.1 final.  
**Método:** revisión dirigida de definiciones y metadatos/abstracts oficiales; no lectura integral de normas de pago ni revisión exhaustiva de todas las cláusulas.  
**Estado:** FND-01.01 continúa T0/O0; no se declara conformidad sectorial.

## 1. Seguridad y seguridad adecuada — NIST SP 800-160 Vol. 1 Rev. 1

El glosario de NIST define security como libertad frente a condiciones que pueden causar pérdida de activos con consecuencias inaceptables; define adversity de forma amplia, incluyendo amenazas, ataques, vulnerabilidades, hazards, disrupciones y exposiciones. El volumen también explica que un sistema adecuadamente seguro debe satisfacer niveles mínimos tolerables y ser tan seguro como razonablemente practicable, balanceando objetivos y restricciones del sistema.

**Consecuencia curricular:** no reducir seguridad a intrusión, CIA o lista de controles. La afirmación debe explicitar activos, pérdidas, consecuencias, función requerida, restricciones, incertidumbre y evidencia. Seguridad y safety interactúan, pero son dominios distintos.

## 2. Safety — alcance y límites

NIST SP 800-160 Vol. 1 Rev. 1 define safety como la expectativa de que, bajo condiciones definidas, un sistema no conduzca a un estado donde la vida, salud, propiedad o ambiente estén en peligro. Esto permite analizar peligros accidentales y adversariales sin tratarlos como sinónimos.

**Consecuencia curricular:** distinguir:
- hazard: condición con potencial de daño;
- threat/event adversarial: fuente o evento intencional que puede afectar activos;
- fault/error/failure: condición o desviación técnica/organizativa, con causalidad a determinar;
- hazardous situation/exposure: contexto en que personas/activos quedan expuestos;
- harm: daño materializado;
- safety requirement/barrier: condición o medida derivada del análisis de peligros.

Functional safety no es sinónimo de safety general ni de cybersecurity. Su aplicación depende de la arquitectura y norma sectorial pertinente.

## 3. Dependability, reliability, availability y maintainability

El abstract oficial de IEC 60300-1:2024 confirma que la publicación ofrece guía para gestionar dependability en sistemas, productos y servicios a lo largo del ciclo de vida. La revisión realizada fue de metadatos/abstract, no del texto normativo completo; por tanto, esa inspección no basta para atribuirle una taxonomía detallada ni para validar una definición normativa de dependability. La formulación amplia que sigue se mantiene como definición de trabajo hasta completar la lectura autorizada.

ISO/IEC 25010:2023 define un modelo de calidad de producto para productos ICT/software con nueve características y subcaracterísticas. No debe tratarse como norma completa de dependability de todo sistema sociotécnico ni como sustituto de IEC 60300.

**Consecuencia curricular provisional:** enseñar y evaluar por separado estas dimensiones operativas, sin presentarlas como transcripción de cláusulas IEC hasta revisar el texto completo:
- reliability: probabilidad de cumplir una función sin fallo durante un intervalo bajo condiciones especificadas;
- availability: capacidad de estar en estado de realizar la función cuando se requiere;
- maintainability: capacidad/eficacia de restaurar o mantener un elemento según condiciones y recursos definidos;
- supportability: capacidad de sostener operación y mantenimiento mediante recursos/procesos de soporte;
- dependability: concepto amplio de gestión que no debe usarse como sinónimo de reliability; la composición normativa exacta de sus atributos queda pendiente.

La fórmula de disponibilidad estacionaria con tiempos medios es una aproximación condicionada. Deben declararse las definiciones de MUT/MDT o MTBF/MTTR, frontera del sistema, topología, mantenimiento, cobertura de conmutación, correlación y degradación.

## 4. Riesgo e incertidumbre — NIST SP 800-30 Rev. 1

NIST SP 800-30 Rev. 1 requiere considerar amenazas/eventos, vulnerabilidades, condiciones predisponentes, probabilidad de iniciación/ocurrencia, probabilidad de impacto, consecuencias y la incertidumbre asociada. La publicación explica que las tareas son iterativas y que las reglas para combinar escalas dependen del contexto y tolerancia de riesgo; no prescribe una fórmula universal de combinación.

**Consecuencia curricular:** la pérdida esperada puede ilustrar una decisión cuando los escenarios son mutuamente excluyentes/exhaustivos y las probabilidades son defendibles, pero no sustituye una evaluación de riesgo. No forzar agregación de seguridad, safety, privacidad y pérdida financiera en un score único. Separar incertidumbre aleatoria y epistémica cuando el método y datos permitan hacerlo.

## 5. Privacidad — NISTIR 8062 y PF 1.1

NISTIR 8062 diferencia riesgo de seguridad de información y riesgo de privacidad para individuos; el riesgo de privacidad puede surgir por acciones de datos incluso sin acceso no autorizado. Sus objetivos de ingeniería de privacidad son constructos de ese informe, no deben atribuirse automáticamente a PF 1.1.

PF 1.1 final (2026-12-08) es un marco voluntario para gestión organizacional de riesgo de privacidad, alineado con CSF 2.0. El alcance revisado en ciclo 6 fue ficha/abstract, portal y páginas iniciales del Core; no lectura integral.

**Consecuencia curricular:** distinguir riesgo organizacional de riesgo para individuos; analizar acciones de datos, finalidad, contexto, población, agregación, inferencia, retención, reidentificación, acceso y consecuencias. No afirmar que el marco voluntario crea obligaciones legales.

## 6. Aplicación sectorial: ISO 14971:2019

ISO confirma que ISO 14971:2019 sigue vigente tras revisión de 2025. Es un proceso de gestión de riesgos para dispositivos médicos, incluidos software as a medical device e IVD; abarca identificar hazards, estimar/evaluar riesgos, controlarlos y monitorizar eficacia a lo largo del ciclo de vida. Requiere criterios objetivos de aceptabilidad, pero no fija niveles universales de riesgo aceptable.

**Consecuencia curricular:** utilizarlo como ejemplo sectorial, no como método universal de safety para agua, energía, automoción o edificios. El escenario y jurisdicción determinan aplicabilidad.

## 7. Reglas de precisión añadidas

1. Expresar seguridad en términos de activos, pérdidas, consecuencias y restricciones; no solo controles.
2. Separar safety general, functional safety y cybersecurity.
3. No intercambiar dependability con reliability; mantener provisional la taxonomía de atributos hasta revisar IEC 60300-1:2024 completo.
4. Definir la unidad y el criterio de fallo antes de calcular confiabilidad.
5. Definir disponibilidad como estado de servicio requerido, incluyendo degradación y frontera del sistema.
6. No aplicar fórmulas serie/paralelo sin declarar independencia, necesidad de componentes y lógica de conmutación.
7. Incluir incertidumbre en evaluación de riesgo; no asumir algoritmo universal de agregación.
8. Mantener outcomes separados para seguridad, safety, privacidad, reliability, availability y resiliencia.
9. Tratar PF 1.1 como marco voluntario y NISTIR 8062 como informe técnico distinto.
10. Aplicar ISO 14971 solo cuando el sistema y actividad entren en el ámbito de dispositivos médicos.

## 8. Trazabilidad propuesta

- C-39/R-39/T-39/E-39: explicar security/adequate security y traducir pérdidas de activos a requisitos contextualizados.
- C-40/R-40/T-40/E-40: distinguir hazard, threat, failure, hazardous situation y harm en un caso mixto.
- C-41/R-41/T-41/E-41: distinguir dependability, reliability, availability, maintainability y supportability.
- C-42/R-42/T-42/E-42: evaluar riesgo con incertidumbre y justificar por qué un score/fórmula universal no es válido.
- C-43/R-43/T-43/E-43: distinguir riesgo de privacidad para individuos de seguridad de información y aplicar PF 1.1/NISTIR 8062 sin mezclar constructos.

Todas las pruebas T-39 a T-43 están propuestas, no administradas. Se requiere lectura profunda de texto normativo de pago, revisión sectorial y evaluación independiente.

## 9. Límites y dictamen

- Las fuentes IEC/ISO se revisaron a nivel de página oficial, metadatos y abstract; no se inspeccionó el texto normativo completo. Las definiciones/taxonomías derivadas de esas normas permanecen provisionales.
- NIST SP 800-160 Vol. 1 y SP 800-30 se apoyaron en extractos oficiales pertinentes; no se declara lectura integral adicional en este ciclo.
- PF 1.1 no se ha leído integralmente.
- No hay revisión externa de safety, dependability, privacy engineering o ingeniería de sistemas.
- No se ejecutaron T-39 a T-43.

**Dictamen:** se amplía precisión conceptual y se corrige la jerarquía de dependability. Esto mejora el fundamento pero no permite declarar T4. FND-01.01 permanece T0/O0.
