# FND-01.01 — Revisión adicional de fuentes primarias (ciclo 10)

**Fecha de consulta:** 2026-12-10  
**Alcance:** secciones primarias seleccionadas de NIST SP 800-160 Vol. 1 Rev. 1, NISTIR 8062 y NIST SP 800-30 Rev. 1.  
**Estado:** revisión dirigida adicional; no equivale a lectura integral de las publicaciones ni a revisión independiente.

## 1. NIST SP 800-160 Vol. 1 Rev. 1 — Engineering Trustworthy Secure Systems

PDF oficial: https://doi.org/10.6028/NIST.SP.800-160v1r1

Se inspeccionaron:
- Chapter 3, §3.1, pp. 12–13: concepto de security, intención del usuario e intención del diseño.
- Chapter 3, §3.9, pp. 27–28: demostración de seguridad considerando el sistema como un todo emergente. NIST enumera safety, security, reliability, resilience, survivability, agility, maintainability y availability como propiedades emergentes.
- Appendix E, §E.7, pp. 87–88: la confianza de un agregado no se deduce de las afirmaciones de confianza de cada componente; debe analizarse la composición que produce la función del sistema.
- Appendix E, §E.27, pp. 98–99: self-reliant trustworthiness y dependencia de elementos externos.
- Appendix F, §§F.1–F.2, pp. 102–104: trustworthiness, claims, evidencia y assurance.

**Consecuencia para FND-01.01:** el módulo debe enseñar a justificar propiedades a nivel de sistema, composición, interfaces y función; no basta con verificar componentes o enumerar controles. Los estados indeterminados deben mantenerse como indeterminados hasta contar con evidencia y una transición justificada.

## 2. NISTIR 8062 — Privacy Engineering and Risk Management in Federal Systems

PDF oficial: https://doi.org/10.6028/NIST.IR.8062

Se inspeccionaron:
- Executive Summary, pp. iii–iv.
- §2.1, pp. 6–8.
- §§3.1.1.1–3.1.1.3, pp. 18–20.
- §§3.2–3.2.2.3, pp. 20–23.

**Hallazgos:**
- El riesgo de privacidad no se limita al acceso no autorizado a PII. Una acción autorizada de procesamiento puede causar problemas a individuos.
- El análisis se centra en acciones de datos y su contexto: recopilación, retención, registro, análisis, combinación, divulgación, transferencia y eliminación.
- El impacto debe considerar los problemas experimentados por individuos, no solo el costo institucional.
- Predictability, manageability y disassociability son objetivos propuestos por este informe; disassociability contempla exposición de identidad/actividad dentro de perímetros autorizados.

**Límite:** NISTIR 8062 es un informe introductorio orientado a sistemas federales de EE. UU. No es ley colombiana ni estándar de certificación. Sus constructos no deben atribuirse al NIST Privacy Framework 1.1.

## 3. NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments

PDF oficial: https://doi.org/10.6028/NIST.SP.800-30r1

Se inspeccionó Chapter 2, §§2.3.1–2.3.2, pp. 12–13.

**Hallazgos:**
- Los riesgos pueden materializarse concurrentemente o repetirse; la agregación debe considerar relaciones de causa y efecto, acoplamiento y correlación.
- Los impactos pueden representarse como vector cuando se requiere mantener separados tipos de impacto distintos.
- La incertidumbre surge, entre otras causas, de datos históricos no representativos, conocimiento incompleto de amenazas, vulnerabilidades no descubiertas y dependencias no reconocidas.
- Los resultados pueden comunicar incertidumbre mediante rangos, descripciones cualitativas u otras representaciones, en vez de fingir precisión puntual.
- Los enfoques cuantitativos, cualitativos y semicuantitativos tienen ventajas y límites; los supuestos y el significado de los números deben explicitarse.

## 4. Cambios aplicados al módulo

Se amplió FND-01.01 con:
- propiedades emergentes y confianza composicional;
- análisis de estados seguros, inseguros e indeterminados;
- riesgo multidimensional y dependencias acopladas;
- tratamiento explícito de incertidumbre;
- modelo de privacidad centrado en acción de datos, individuo y contexto;
- distinción entre riesgo de acceso no autorizado y problemas derivados del procesamiento autorizado;
- plantilla integrada de claim, argumento, evidencia, supuestos, derrotadores, incertidumbre y riesgo residual.

## 5. Límites y dictamen

Esta revisión es una inspección dirigida de secciones seleccionadas. No se leyó linealmente la totalidad de las tres publicaciones ni todas sus referencias. No se revisaron integralmente IEC 60300-1:2024, ISO/IEC 25010:2023, ISO 14971:2019 o IEC 61508; sus textos normativos completos siguen pendientes de acceso/revisión autorizada.

La revisión reduce brechas de contenido, pero **NC-FND-01.01-01 sigue abierta** hasta completar la cobertura primaria crítica y el contraste de referencias. Tampoco sustituye revisión jurídica colombiana ni revisión disciplinar independiente.
