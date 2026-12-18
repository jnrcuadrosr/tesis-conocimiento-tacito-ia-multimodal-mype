# Acuerdo ciego R2–R3 en la matriz y la calidad (Lab 6, fase 7)

Generado por `extraccion_acuerdo.py` (modificación 14; plan EST-AC). Solo descriptivo: sin umbrales de interpretación ni contrastes. R2 y R3 son el mismo modelo: el acuerdo es una estimación probablemente optimista de la fiabilidad y no dice si los valores son correctos.

- Versión de las entradas: HEAD · script en el commit `d83a30923d22df4508b82ddd9cf67a99ada8ef6f` (cambios sin commit: False) · Python 3.13.9 · numpy 2.5.4 · semilla 20261204 · B = 2000 · 2026-12-04T06:46:41-05:00
- Estudios: R0009, R0027, R0034, R0052, R0063, R0105, R0132, R0134, R0152, R0180, R0183, R0192, R0214, R0217, R0220, R0228, R0231, R0358, R0457, R0458
- Fuera por PROBLEMA: ninguno · con una sola salida: ninguno

El kappa se calculó sobre las celdas agrupadas; su término de azar usa las marginales globales y no las de cada columna, por lo que no equivale al promedio de los kappas por columna, que no se calcularon.

## Conjunto principal (n = 20)

### Matriz M02–M12, 3 categorías (E, D, N), sin ponderar

- 20 estudios · 220 pares · acuerdos 211
- p0 = 0,959 (IC 95 %: 0,932 a 0,982) · pe = 0,364
- kappa = 0,936 (IC 95 %: 0,894 a 0,971); réplicas con kappa indefinido omitidas: 0 de 2000
- PABAK = 0,939 (IC 95 %, transformación del de p0: 0,898 a 0,973)

| R2 \ R3 | E | D | N | Total |
|---|---|---|---|---|
| E | 41 | 1 | 0 | 42 |
| D | 2 | 78 | 2 | 82 |
| N | 0 | 4 | 92 | 96 |
| Total | 43 | 83 | 94 | 220 |

### Matriz M02–M12, binaria (E frente a D + N)

- 20 estudios · 220 pares · acuerdos 217
- p0 = 0,986 (IC 95 %: 0,973 a 1,000) · pe = 0,688
- kappa = 0,956 (IC 95 %: 0,906 a 1,000); réplicas con kappa indefinido omitidas: 0 de 2000
- PABAK = 0,973 (IC 95 %, transformación del de p0: 0,945 a 1,000)
- Byrt et al. (1993): índice de prevalencia = -0,614 · índice de sesgo = -0,005

| R2 \ R3 | E | D+N | Total |
|---|---|---|---|
| E | 41 | 1 | 42 |
| D+N | 2 | 176 | 178 |
| Total | 43 | 177 | 220 |

### Calidad Q01–Q11 (1 frente a 0)

- 20 estudios · 220 pares · acuerdos 213
- p0 = 0,968 (IC 95 %: 0,945 a 0,991) · pe = 0,597
- kappa = 0,921 (IC 95 %: 0,845 a 0,975); réplicas con kappa indefinido omitidas: 0 de 2000
- PABAK = 0,936 (IC 95 %, transformación del de p0: 0,891 a 0,982)
- Byrt et al. (1993): índice de prevalencia = 0,441 · índice de sesgo = -0,005

| R2 \ R3 | 1 | 0 | Total |
|---|---|---|---|
| 1 | 155 | 3 | 158 |
| 0 | 4 | 58 | 62 |
| Total | 159 | 61 | 220 |

### Por columna de la matriz (solo acuerdo observado)

| Campo | Acuerdos | R2 E | R2 D | R2 N | R3 E | R3 D | R3 N |
|---|---|---|---|---|---|---|---|
| M02 · Voz | 19/20 | 3 | 8 | 9 | 3 | 7 | 10 |
| M03 · Imagen o video | 19/20 | 4 | 5 | 11 | 5 | 4 | 11 |
| M04 · IA generativa | 20/20 | 14 | 6 | 0 | 14 | 6 | 0 |
| M05 · Validación por el experto | 19/20 | 12 | 6 | 2 | 11 | 7 | 2 |
| M06 · Ruido industrial | 20/20 | 0 | 0 | 20 | 0 | 0 | 20 |
| M07 · Idioma distinto del inglés | 19/20 | 3 | 8 | 9 | 4 | 7 | 9 |
| M08 · Micro o pequeña empresa | 20/20 | 0 | 4 | 16 | 0 | 4 | 16 |
| M09 · Conectividad limitada | 19/20 | 0 | 9 | 11 | 0 | 8 | 12 |
| M10 · Costo medido | 18/20 | 1 | 11 | 8 | 1 | 13 | 6 |
| M11 · Transferencia medida | 18/20 | 3 | 10 | 7 | 3 | 12 | 5 |
| M12 · Evaluación en campo | 20/20 | 2 | 15 | 3 | 2 | 15 | 3 |

### Por criterio de calidad (solo acuerdo observado)

| Campo | Acuerdos | R2 1 | R2 0 | R3 1 | R3 0 |
|---|---|---|---|---|---|
| Q01 · Filtro · ¿se basa en una investigación? | 20/20 | 18 | 2 | 18 | 2 |
| Q02 · Filtro · objetivos claros | 20/20 | 20 | 0 | 20 | 0 |
| Q03 · Filtro · contexto descrito | 19/20 | 17 | 3 | 18 | 2 |
| Q04 · Rigor · diseño apropiado | 20/20 | 17 | 3 | 17 | 3 |
| Q05 · Rigor · reclutamiento | 18/20 | 8 | 12 | 8 | 12 |
| Q06 · Rigor · grupo de control o comparador | 19/20 | 12 | 8 | 11 | 9 |
| Q07 · Rigor · recogida de datos | 19/20 | 15 | 5 | 16 | 4 |
| Q08 · Rigor · análisis riguroso | 19/20 | 10 | 10 | 9 | 11 |
| Q09 · Credibilidad · relación investigador–participantes | 20/20 | 5 | 15 | 5 | 15 |
| Q10 · Credibilidad · enunciado claro de hallazgos | 19/20 | 16 | 4 | 17 | 3 |
| Q11 · Relevancia · valor para la investigación o la práctica | 20/20 | 20 | 0 | 20 | 0 |

## Sensibilidad no registrada: sin R0027, R0063 y R0105 (n = 17)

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

## Entradas (SHA-256 con CRLF→LF y commit)

| Estudio | R2 | R3 ciego |
|---|---|---|
| R0009 | `0571db5becaf…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `325c115a164c…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0027 | `40ca5f88058e…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `4a837e06e91b…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0034 | `95a4bd55d068…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `eb573942d5af…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0052 | `71832936a00d…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `7e77c2709d49…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0063 | `51d5a52f072b…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `fd401279bfde…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
| R0105 | `1dd4c6211fbb…` f26d2468d54539ad8657b0a71a92f46f8f15682c | `8cf520759ba5…` f26d2468d54539ad8657b0a71a92f46f8f15682c |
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
