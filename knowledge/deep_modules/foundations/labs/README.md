# Foundations labs — ejecución reproducible

## Alcance y seguridad
Los nueve laboratorios documentados (LAB-FND-01A a LAB-FND-09A) usan datos sintéticos y prototipos locales deterministas; no escanean redes ni se conectan a IdP/KMS/SIEM reales, no usan credenciales externas ni modifican servicios. Se incorporaron dos mecanismos ejecutables de referencia con primitivas reales de Python: verificación JWS HS256 y cadena de auditoría HMAC.

Desde la raíz del repositorio:

```bash
python -m knowledge.deep_modules.foundations.labs.runner
python -m unittest discover -s tests -p test_foundations_labs.py -v
```

Semilla fija: `20261119`. El runner imprime JSON. Los resultados de referencia están en `results.json`.

| Laboratorio | Qué valida | Qué no valida |
|---|---|---|
| LAB-FND-01A | Invalidación de caché y denegación por defecto | Consistencia distribuida real |
| LAB-FND-02A | Claves estables frente a colisiones de hostname | Calidad de fuentes reales |
| LAB-FND-03A | Cobertura de rutas de ataque modeladas | Explotabilidad o exhaustividad |
| LAB-FND-04A | Verificación JWS HS256, alg/type/header allowlist estrictos, base64url canónico, issuer, audience, exp, nbf, scope, jti/revocación y JSON duplicado | JWKS/rotación, firmas asimétricas, discovery OIDC, servidor OAuth, TLS o integración IdP |
| LAB-FND-05A | HMAC-SHA-256, integridad/autenticidad y alteración | Cifrado, AES, KMS o validación FIPS |
| LAB-FND-06A | Ordenamiento/deduplicación más cadena HMAC encadenada con detección de alteración/reordenamiento | Ingesta SIEM, timestamps confiables, atribución o no repudio |
| LAB-FND-07A | Evidencia caducada/contradictoria no cierra controles | Auditoría organizacional real |
| LAB-FND-08A | Confiabilidad exponencial; disponibilidad en serie/paralelo; redundancia con evento de causa común; standby con cobertura de conmutación imperfecta; sensibilidad determinista | Parámetros empíricos, mantenimiento/reparación, degradación parcial, dependencias temporales, incertidumbre estadística o safety real |

Un test que pasa demuestra solo el comportamiento del harness bajo sus supuestos. No extrapolar resultados sintéticos a producción.

## Reproducción limpia y límites

La suite de Foundations usa exclusivamente la biblioteca estándar de Python. El job dedicado ejecuta la suite en runners limpios para Python 3.11, 3.12 y 3.13 y compara el resultado calculado con `results.json`. Esto prueba consistencia entre versiones del runtime bajo CI, pero **no equivale a reproducción por un operador externo** ni a interoperabilidad con un proveedor real.

`LAB-FND-04A` implementa verificación JWS HS256 de referencia: firma antes de claims, algoritmo/tipo permitidos, issuer/audience, expiración, not-before, scope, revocación por jti y rechazo de miembros JSON duplicados. No debe usarse como biblioteca JWT de producción: no incluye JWKS, rotación, algoritmos asimétricos, discovery, gestión de claves, OAuth server ni OIDC completo.

`LAB-FND-06A` implementa cadena de eventos HMAC con secuencia y MAC anterior. Detecta alteración y reordenamiento dentro de la cadena; no proporciona no repudio, protección si la clave se compromete, ni garantía de tiempo/ingesta.


### LAB-FND-08A — Modelos cuantitativos de confiabilidad y disponibilidad

El laboratorio incorpora tres funciones puras:
- (R(t)=e^{-\lambda t}), bajo tasa de fallo constante y vida exponencial.
- Disponibilidad en serie: producto de disponibilidades solo si todos los componentes son necesarios y los estados son independientes.
- Disponibilidad en paralelo: (1-\prod_i(1-A_i)), solo si al menos un componente basta, los fallos son independientes y la conmutación es perfecta.

Incluye validación de entradas no finitas, booleanas, fuera de rango o negativas. Las pruebas unitarias comprueban valores de referencia y entradas inválidas. No estima parámetros reales ni representa causa común, cobertura de conmutación imperfecta, mantenimiento, degradación parcial o incertidumbre de parámetros. Los resultados en `results.json` son escenarios esperados/reproducibles, no datos de campo. Los modelos ampliados de causa común y standby se limitan a eventos Bernoulli estacionarios y parámetros ilustrativos.


### LAB-FND-09A — Guardas de estado y reentrada controlada

El laboratorio clasifica estados lógicos de referencia sin accionar equipos: NORMAL, DEGRADED_LOCAL, ENGINEERING_REVIEW_REQUIRED, RECOVERY_ISOLATED, CONTROLLED_REENTRY_PENDING y CONTROLLED_REENTRY. Comprueba que un modo local no validado no se asume permitido, que una discrepancia de sensores exige revisión y que recuperación no retorna a reentrada sin checks e autorización de proceso.

No determina ni ordena el estado físico seguro. No contiene parámetros de proceso y no valida un sistema real. Es un modelo lógico didáctico, no software operacional.


### LAB-FND-08A — Extensión de causa común y conmutación imperfecta

Se añaden dos modelos analíticos condicionados, con probabilidades de componentes independientes solo cuando no ocurre el evento de causa común:

- Paralelo con evento común que deshabilita todos los canales: `A_sys = (1 - Q_cc) × (1 - ∏(1 - A_i))`.
- Standby bajo demanda con cobertura imperfecta: `A_sys = (1 - Q_cc) × [A_p + (1 - A_p) × A_s × C]`, donde `C` es la probabilidad de transferencia exitosa cuando se demanda.

Las disponibilidades de componentes se interpretan condicionadas a la ausencia del evento común; no deben incorporar ya el mismo riesgo común, para evitar doble contabilización.

Se prueban límites, entradas inválidas, monotonía ante el aumento de causa común y cobertura de conmutación, y reproducibilidad de la sensibilidad. Los resultados son escenarios sintéticos, no datos empíricos.

Los modelos no incluyen procesos de reparación/mantenimiento, degradación parcial, detección imperfecta, carga compartida, dependencia temporal ni incertidumbre estadística de parámetros. Los valores de causa común y cobertura son supuestos ilustrativos, no estimaciones empíricas. No constituyen una safety case ni una estimación de disponibilidad real.
