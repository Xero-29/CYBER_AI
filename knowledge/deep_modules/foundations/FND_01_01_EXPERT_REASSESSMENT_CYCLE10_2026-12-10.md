# FND-01.01 — Reevaluación técnica y cierre parcial de brecha cuantitativa (ciclo 10)

**Fecha:** 2026-12-10  
**Rama de trabajo:** `codex/fnd-0101-evidence-closure-2026-12-10`  
**Base:** `02d7217e643c1df5c56a2df4603e5b1d6d36ba97`  
**Alcance:** LAB-FND-08A, modelos cuantitativos de confiabilidad/disponibilidad y sus pruebas.  
**Estado:** implementación y pruebas CI completadas con éxito.  
**Madurez FND-01.01:** permanece T0/O0; no se promueve ningún nivel.

## 1. Hallazgo que se remedia

La implementación previa de LAB-FND-08A cubría confiabilidad exponencial, disponibilidad en serie y disponibilidad paralela independiente con conmutación perfecta. Excluía expresamente fallos de causa común y cobertura imperfecta de conmutación. Esto podía dejar una brecha pedagógica: el lector veía un resultado de redundancia sin un ejemplo ejecutable de cómo una dependencia común o una transferencia fallida degradan la disponibilidad.

## 2. Cambios implementados

Se añadieron dos funciones puras al runner:

1. `availability_parallel_common_cause`: representa un evento común Bernoulli que deshabilita todos los canales. Las disponibilidades de componentes se interpretan condicionadas a que no ocurra el evento común y los fallos individuales se suponen independientes bajo esa condición.
2. `availability_standby_with_common_cause`: representa un esquema standby bajo demanda con cobertura imperfecta. El standby solo contribuye cuando el primario no está disponible, el standby está disponible y la transferencia tiene éxito.

Modelos:

`A_parallel = (1 - Q_cc) × (1 - product(1 - A_i))`

`A_standby = (1 - Q_cc) × [A_p + (1 - A_p) × A_s × C]`

Se añadieron escenarios de sensibilidad determinista y validación estricta de probabilidades.

## 3. Resultados analíticos de referencia

Con disponibilidades condicionales de 0,99 por canal:

| Escenario | Resultado |
|---|---:|
| Dos canales paralelos independientes | 0,9999000 |
| Paralelo con indisponibilidad común 0,001 | 0,9989001 |
| Paralelo con indisponibilidad común 0,01 | 0,9899010 |
| Standby, cobertura 0,90, indisponibilidad común 0,01 | 0,9889209 |

Sensibilidad del modelo: al aumentar la indisponibilidad común, la disponibilidad del conjunto disminuye; al aumentar la cobertura de transferencia, la disponibilidad del standby aumenta. Estos resultados son cálculos analíticos reproducibles con parámetros ilustrativos, no datos empíricos.

## 4. Pruebas añadidas

Se incorporaron cinco métodos de prueba a `tests/test_foundations_labs.py`:

- Resultado esperado y reducción por causa común.
- Casos límite y monotonía de causa común.
- Cobertura de transferencia imperfecta y caso de conmutación perfecta.
- Rechazo de booleanos, cadenas, nulos, NaN, infinito y probabilidades fuera de [0,1].
- Sensibilidad determinista, monotonía y reproducibilidad.

La suite del archivo pasa de 13 a 18 métodos de prueba. El runner incorpora checks específicos para los dos modelos y la monotonía de sensibilidad.

## 5. Límites que permanecen

Esta corrección no modela:

- Reparación, mantenimiento preventivo/correctivo ni procesos de renovación.
- Degradación parcial o estados multiestado.
- Detección imperfecta, fallos de demanda ni latencia de transferencia.
- Carga compartida, dependencias temporales o causas comunes múltiples.
- Incertidumbre estadística/epistémica de parámetros ni intervalos de confianza.
- Datos de campo, sistemas físicos o safety funcional.

No se debe reutilizar el modelo como estimador de disponibilidad real ni como safety case sin datos, arquitectura, supuestos, frontera, validación y autoridad de ingeniería aplicables.

## 6. Verificación CI

GitHub Actions ejecutó la suite aislada de Foundations en Python 3.11, 3.12 y 3.13 y la verificación global `bash verify.sh`; los cuatro jobs terminaron en `success`. Run: https://github.com/Xero-29/CYBER_AI/actions/runs/48666679569. El artefacto `labs/results.json` coincidió con la salida del runner en las tres versiones.

## 7. Revisión primaria adicional

Se añadió `FND_01_01_PRIMARY_SOURCE_REVIEW_CYCLE10_2026-12-10.md` con secciones seleccionadas de NIST SP 800-160 Vol. 1 Rev. 1, NISTIR 8062 y NIST SP 800-30 Rev. 1. El módulo incorporó propiedades emergentes, composición, vector de riesgos, incertidumbre y análisis de privacidad centrado en acciones de datos. NC-01 sigue abierta porque no hubo lectura integral de todas las fuentes y referencias.

## 8. Dictamen de cierre

**NC-FND-01.01-05 queda parcialmente mitigada, no cerrada.** El módulo ahora incluye un ejemplo cuantitativo ejecutable de causa común y conmutación imperfecta, pero el contraste integral de modelos de reliability/safety y la revisión primaria siguen pendientes.

Las pruebas automatizadas de software validan el runner sintético; no administran T-03/T-08/T-46 a un candidato ni demuestran competencia de aprendizaje. Las pruebas C-01 a C-49 de la matriz de evaluación siguen requiriendo respuestas y evidencia de evaluación.

No se cambia el estado de las doce capas, las cuatro capacidades, las puertas de evidencia ni la madurez: **T0/O0** hasta que se cierre la evidencia correspondiente. La evaluación supervisada y revisión disciplinar independiente no pueden declararse realizadas por esta implementación.


## 9. Nuevas afirmaciones de trazabilidad

Se añadieron C-47 a C-49 a la matriz para que la nueva cobertura de propiedades emergentes, privacidad por acción de datos y riesgo multidimensional tenga requisitos y pruebas explícitos. Los tres casos T-47 a T-49 están propuestos, no administrados. Se añadieron los criterios correspondientes a la revisión V2.1 del instrumento, a la guía y al protocolo de evaluación. La duración de 150 minutos sigue siendo provisional y requiere pilotaje. No cambia T0/O0.


**Calibración del instrumento:** V2.1 incorpora C-47 a C-49. La duración de 150 minutos permanece provisional y no debe tratarse como calibrada hasta ejecutar un pilotaje supervisado y analizar tiempo, dificultad y acuerdo entre evaluadores.
