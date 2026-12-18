# Acuerdo ciego R2–R3 en la matriz y la calidad (Lab 6, fase 7)

Generado por `extraccion_acuerdo.py` (modificación 14; plan EST-AC). Solo descriptivo: sin umbrales de interpretación ni contrastes. R2 y R3 son el mismo modelo: el acuerdo es una estimación probablemente optimista de la fiabilidad y no dice si los valores son correctos.

- Versión de las entradas: HEAD · script en el commit `d83a30923d22df4508b82ddd9cf67a99ada8ef6f` (cambios sin commit: False) · Python 3.13.9 · numpy 2.5.4 · semilla 20261204 · B = 2000 · 2026-12-04T06:46:48-05:00
- Estudios: R0009, R0034, R0052, R0132, R0134, R0152, R0180, R0183, R0192, R0214, R0217, R0220, R0228, R0231, R0358, R0457, R0458
- Fuera por PROBLEMA: ninguno · con una sola salida: ninguno

El kappa se calculó sobre las celdas agrupadas; su término de azar usa las marginales globales y no las de cada columna, por lo que no equivale al promedio de los kappas por columna, que no se calcularon.

## Conjunto principal (n = 17)

### Matriz M02–M12, 3 categorías (E, D, N), sin ponderar

- 17 estudios · 187 pares · acuerdos 180
- p0 = 0,963 (IC 95 %: 0,936 a 0,984) · pe = 0,363
- kappa = 0,941 (IC 95 %: 0,897 a 0,976); réplicas con kappa indefinido omitidas: 0 de 2000
- PABAK = 0,944 (IC 95 %, transformación del de p0: 0,904 a 0,976)

| R2 \ R3 | E | D | N | Total |
|---|---|---|---|---|
| E | 35 | 0 | 0 | 35 |
| D | 2 | 71 | 2 | 75 |
| N | 0 | 3 | 74 | 77 |
| Total | 37 | 74 | 76 | 187 |

### Matriz M02–M12, binaria (E frente a D + N)

- 17 estudios · 187 pares · acuerdos 185
- p0 = 0,989 (IC 95 %: 0,973 a 1,000) · pe = 0,689
- kappa = 0,966 (IC 95 %: 0,913 a 1,000); réplicas con kappa indefinido omitidas: 0 de 2000
- PABAK = 0,979 (IC 95 %, transformación del de p0: 0,947 a 1,000)
- Byrt et al. (1993): índice de prevalencia = -0,615 · índice de sesgo = -0,011

| R2 \ R3 | E | D+N | Total |
|---|---|---|---|
| E | 35 | 0 | 35 |
| D+N | 2 | 150 | 152 |
| Total | 37 | 150 | 187 |

### Calidad Q01–Q11 (1 frente a 0)

- 17 estudios · 187 pares · acuerdos 180
- p0 = 0,963 (IC 95 %: 0,936 a 0,989) · pe = 0,591
- kappa = 0,908 (IC 95 %: 0,819 a 0,972); réplicas con kappa indefinido omitidas: 0 de 2000
- PABAK = 0,925 (IC 95 %, transformación del de p0: 0,872 a 0,979)
- Byrt et al. (1993): índice de prevalencia = 0,428 · índice de sesgo = -0,005

| R2 \ R3 | 1 | 0 | Total |
|---|---|---|---|
| 1 | 130 | 3 | 133 |
| 0 | 4 | 50 | 54 |
| Total | 134 | 53 | 187 |

### Por columna de la matriz (solo acuerdo observado)

| Campo | Acuerdos | R2 E | R2 D | R2 N | R3 E | R3 D | R3 N |
|---|---|---|---|---|---|---|---|
| M02 · Voz | 16/17 | 3 | 7 | 7 | 3 | 6 | 8 |
| M03 · Imagen o video | 16/17 | 3 | 5 | 9 | 4 | 4 | 9 |
| M04 · IA generativa | 17/17 | 11 | 6 | 0 | 11 | 6 | 0 |
| M05 · Validación por el experto | 17/17 | 9 | 6 | 2 | 9 | 6 | 2 |
| M06 · Ruido industrial | 17/17 | 0 | 0 | 17 | 0 | 0 | 17 |
| M07 · Idioma distinto del inglés | 16/17 | 3 | 7 | 7 | 4 | 6 | 7 |
| M08 · Micro o pequeña empresa | 17/17 | 0 | 4 | 13 | 0 | 4 | 13 |
| M09 · Conectividad limitada | 16/17 | 0 | 8 | 9 | 0 | 7 | 10 |
| M10 · Costo medido | 16/17 | 1 | 10 | 6 | 1 | 11 | 5 |
| M11 · Transferencia medida | 15/17 | 3 | 9 | 5 | 3 | 11 | 3 |
| M12 · Evaluación en campo | 17/17 | 2 | 13 | 2 | 2 | 13 | 2 |

### Por criterio de calidad (solo acuerdo observado)

| Campo | Acuerdos | R2 1 | R2 0 | R3 1 | R3 0 |
|---|---|---|---|---|---|
| Q01 · Filtro · ¿se basa en una investigación? | 17/17 | 15 | 2 | 15 | 2 |
| Q02 · Filtro · objetivos claros | 17/17 | 17 | 0 | 17 | 0 |
| Q03 · Filtro · contexto descrito | 16/17 | 14 | 3 | 15 | 2 |
| Q04 · Rigor · diseño apropiado | 17/17 | 14 | 3 | 14 | 3 |
| Q05 · Rigor · reclutamiento | 15/17 | 7 | 10 | 7 | 10 |
| Q06 · Rigor · grupo de control o comparador | 16/17 | 10 | 7 | 9 | 8 |
| Q07 · Rigor · recogida de datos | 16/17 | 13 | 4 | 14 | 3 |
| Q08 · Rigor · análisis riguroso | 16/17 | 9 | 8 | 8 | 9 |
| Q09 · Credibilidad · relación investigador–participantes | 17/17 | 4 | 13 | 4 | 13 |
| Q10 · Credibilidad · enunciado claro de hallazgos | 16/17 | 13 | 4 | 14 | 3 |
| Q11 · Relevancia · valor para la investigación o la práctica | 17/17 | 17 | 0 | 17 | 0 |

## Entradas (SHA-256 con CRLF→LF y commit)

| Estudio | R2 | R3 ciego |
|---|---|---|
| R0009 | `0571db5becaf…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `325c115a164c…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0034 | `95a4bd55d068…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `eb573942d5af…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0052 | `71832936a00d…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `7e77c2709d49…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0132 | `434695f7b6da…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `bdc87fa65460…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0134 | `1c40a24c4669…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `92a331b6b843…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0152 | `0ef94ee80a45…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `286c6bdf2248…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0180 | `f07872de7349…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `ae2c24bf505e…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0183 | `104ffbcc5f1e…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `bdb9f3077ccb…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0192 | `c20771b6234b…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `f87cab6e8d3a…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0214 | `b4bc0e064681…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `036f0fcaf03e…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0217 | `16572cd3e49f…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `d075601b7007…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0220 | `09234d17d5b3…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `fddbb203c310…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0228 | `498c9a30f0e6…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `de6c5278f6a0…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0231 | `f0a19c0dbdc0…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `b33e2a984a08…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0358 | `482cc22066cc…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `51471a4dc5a2…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0457 | `bd129b7f3c26…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `3960474cc63f…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0458 | `29e9a5118528…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `fc01bd35115d…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
