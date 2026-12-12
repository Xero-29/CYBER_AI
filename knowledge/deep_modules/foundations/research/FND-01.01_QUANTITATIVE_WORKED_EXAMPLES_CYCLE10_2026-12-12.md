# FND-01.01 — Apéndice cuantitativo resuelto: confiabilidad, disponibilidad y causa común

**Ciclo:** 10 — 2026-12-12  
**Estado:** ejercicios numéricos sintéticos reproducibles a mano; no son mediciones de CYBER_AI ni de un sistema productivo.

## 1. Redundancia ideal frente a causa común

Supóngase que dos unidades están en paralelo y basta una para prestar el servicio. Cada unidad tiene disponibilidad condicional `A_1 = A_2 = 0.99`. Para el primer cálculo se asume independencia perfecta y conmutación ideal.

```text
A_parallel = 1 - (1 - A_1)(1 - A_2)
           = 1 - (0.01)(0.01)
           = 0.9999
```

El resultado ideal es 99,99 %. Ahora se introduce un evento común que deja fuera de servicio ambas unidades, con `Q_cc = 0.001` en la ventana analizada. Bajo el modelo pedagógico de dos capas (evento común y disponibilidad condicional independiente si no ocurre):

```text
A_sys = (1 - Q_cc) A_parallel
      = 0.999 × 0.9999
      = 0.9989001
```

El resultado es 99,89001 %.

La diferencia es de 0,0009999 en disponibilidad absoluta (aproximadamente 0,09999 puntos porcentuales). En términos de indisponibilidad, pasa de 0,01 % a 0,10999 %: el componente común multiplica la indisponibilidad por aproximadamente 11. Este ejemplo ilustra por qué una cifra de redundancia ideal puede ocultar dependencias compartidas.

**Límites:** el valor `Q_cc` es inventado para el ejercicio; no procede de datos. Se asume que es la probabilidad de indisponibilidad del evento común en la misma ventana y que las disponibilidades de unidades son condicionales a que ese evento no ocurra. No es un modelo beta-factor ni un cálculo de disponibilidad estacionaria con reparación.

## 2. La diferencia entre tasa constante y desgaste

Comparemos dos modelos de confiabilidad:

- Exponencial: `R(t) = exp(-λt)`, con `λ = 0.001 h⁻¹`.
- Weibull: `R(t) = exp[-(t/η)^β]`, con forma `β = 2` y escala `η = 1000 h`.

| Tiempo (h) | Exponencial | Weibull (β=2, η=1000 h) |
|---:|---:|---:|
| 500 | 0.6065 | 0.7788 |
| 1.000 | 0.3679 | 0.3679 |
| 2.000 | 0.1353 | 0.0183 |

Ambos modelos coinciden en `t = 1000 h`, pero difieren mucho antes y después. Para Weibull con `β = 2`, la tasa de fallo aumenta con el tiempo; el exponencial mantiene tasa constante. Elegir el modelo solo porque coincide en un punto es inválido. Se necesita mecanismo físico plausible, datos, diagnóstico de ajuste y análisis de incertidumbre.

## 3. Disponibilidad estacionaria frente a éxito de misión

Supóngase que un servicio reparable tiene MTBF operacional de 500 horas y MTTR de 5 horas. Con definiciones compatibles y bajo una aproximación estacionaria:

```text
A = MTBF / (MTBF + MTTR)
  = 500 / (500 + 5)
  = 0.990099
```

Disponibilidad aproximada: 99,0099 %.

Pero esto no dice que la probabilidad de completar sin fallo una misión de 500 horas sea 99,0099 %. Si se modela una misión no reparable equivalente con tasa constante `λ = 1/500 h⁻¹`:

```text
R(500) = exp(-λ × 500)
       = exp(-1)
       = 0.367879
```

La disponibilidad de largo plazo puede rondar 99 %, mientras que la probabilidad de atravesar una misión de 500 horas sin ningún fallo es cerca de 36,8 %. No hay contradicción: responden a preguntas distintas. El servicio puede fallar y repararse repetidamente, manteniendo disponibilidad alta, aunque la probabilidad de misión sin fallo sea mucho menor.

## 4. Disponibilidad del servicio: incluir el tiempo que suele omitirse

Supóngase un incidente de indisponibilidad con esta descomposición sintética:

| Fase | Tiempo (min) |
|---|---:|
| Detección | 8 |
| Diagnóstico | 12 |
| Autorización/decisión | 10 |
| Espera de dependencia/proveedor | 35 |
| Reparación | 20 |
| Restauración y validación | 15 |
| **Total fuera de servicio** | **100** |

Si el equipo reporta solo los 20 minutos de reparación, subestima el tiempo de indisponibilidad por un factor de 5. El tiempo operacional fuera de servicio, si la definición incluye todas las fases, es 100 minutos, no 20. Si algunas fases se solapan, el registro debe modelar el tiempo transcurrido real y no sumar duraciones paralelas.

## 5. Cálculo de riesgo esperado y pérdida vectorial

Considérense dos escenarios hipotéticos mutuamente excluyentes y exhaustivos dentro de un análisis limitado:

- Escenario A: probabilidad 0,02; pérdida económica estimada 10.000 unidades.
- Escenario B: probabilidad 0,001; pérdida económica estimada 100.000 unidades.

```text
E[L] = 0.02 × 10,000 + 0.001 × 100,000
     = 200 + 100
     = 300
```

La pérdida esperada es 300 unidades monetarias por periodo definido. No significa que “el riesgo sea 300” en todos los sentidos: no expresa por sí solo la distribución, el peor caso, la incertidumbre de probabilidades, ni pérdidas no monetarias.

Si B incluye además daño físico grave o afectación de derechos, no se debe esconder ese impacto dentro de un valor económico agregado. Se debe reportar el vector de consecuencias, los criterios de tolerabilidad y la autoridad de decisión por separado.

## 6. Preguntas de auditoría antes de aceptar un cálculo

1. ¿La variable representa probabilidad, tasa, frecuencia, fracción de tiempo o puntuación?
2. ¿Cuál es la unidad temporal y el horizonte?
3. ¿La métrica es puntual, promedio, estacionaria o de misión?
4. ¿El sistema es reparable o no reparable?
5. ¿Se definió el fallo desde la función y el usuario?
6. ¿La independencia está justificada o solo asumida?
7. ¿Se modelaron fallos comunes, conmutación, cobertura y capacidad?
8. ¿Se consideraron datos censurados y cambios de versión?
9. ¿El modelo se eligió por fundamento físico y ajuste, o por conveniencia?
10. ¿Se reportan intervalos y sensibilidad?
11. ¿Se separan pérdidas físicas, de privacidad, misión, financieras y legales?
12. ¿Se registran supuestos, exclusiones y condiciones que invalidarían la conclusión?

## 7. Fuentes para reproducir y profundizar

- NIST/SEMATECH e-Handbook — Exponential: https://www.itl.nist.gov/div898/handbook/apr/section1/apr161.htm
- NIST/SEMATECH e-Handbook — Weibull: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm
- NIST/SEMATECH e-Handbook — Model selection: https://www.itl.nist.gov/div898/handbook/apr/section2/apr21.htm
- NASA PRA Procedures Guide — Common Cause Failures: https://ntrs.nasa.gov/api/citations/20120001369/downloads/20120001369.pdf
- MITRE Systems Engineering Guide — RAM: https://www.mitre.org/sites/default/files/publications/se-guide-book-interactive.pdf

**Advertencia:** estos cálculos verifican aritmética y comprensión de supuestos; no validan parámetros de un sistema real ni sustituyen análisis formal de confiabilidad.
