# Acuerdo ciego R2–R3 en la matriz y la calidad (Lab 6, fase 7)

Generado por `extraccion_acuerdo.py` (modificación 14; plan EST-AC). Solo descriptivo: sin umbrales de interpretación ni contrastes. R2 y R3 son el mismo modelo: el acuerdo es una estimación probablemente optimista de la fiabilidad y no dice si los valores son correctos.

- Versión de las entradas: commit d7156fe · script en el commit `d83a30923d22df4508b82ddd9cf67a99ada8ef6f` (cambios sin commit: False) · Python 3.13.9 · numpy 2.5.4 · semilla 20261204 · B = 2000 · 2026-12-04T06:47:06-05:00
- Estudios: R0027, R0063, R0105
- Fuera por PROBLEMA: ninguno · con una sola salida: ninguno

El kappa se calculó sobre las celdas agrupadas; su término de azar usa las marginales globales y no las de cada columna, por lo que no equivale al promedio de los kappas por columna, que no se calcularon.

## Conjunto principal (n = 3)

### Matriz M02–M12, 3 categorías (E, D, N), sin ponderar

- 3 estudios · acuerdos 33/33 pares
- Nota: con n < 5 estudios el IC por bootstrap que remuestrea estudios es degenerado y no se calcula; el acuerdo se informa solo como recuento (RS-PI-07).

| R2 \ R3 | E | D | N | Total |
|---|---|---|---|---|
| E | 7 | 0 | 0 | 7 |
| D | 0 | 8 | 0 | 8 |
| N | 0 | 0 | 18 | 18 |
| Total | 7 | 8 | 18 | 33 |

### Matriz M02–M12, binaria (E frente a D + N)

- 3 estudios · acuerdos 33/33 pares
- Nota: con n < 5 estudios el IC por bootstrap que remuestrea estudios es degenerado y no se calcula; el acuerdo se informa solo como recuento (RS-PI-07).

| R2 \ R3 | E | D+N | Total |
|---|---|---|---|
| E | 7 | 0 | 7 |
| D+N | 0 | 26 | 26 |
| Total | 7 | 26 | 33 |

### Calidad Q01–Q11 (1 frente a 0)

- 3 estudios · acuerdos 31/33 pares
- Nota: con n < 5 estudios el IC por bootstrap que remuestrea estudios es degenerado y no se calcula; el acuerdo se informa solo como recuento (RS-PI-07).

| R2 \ R3 | 1 | 0 | Total |
|---|---|---|---|
| 1 | 23 | 1 | 24 |
| 0 | 1 | 8 | 9 |
| Total | 24 | 9 | 33 |

### Por columna de la matriz (solo acuerdo observado)

| Campo | Acuerdos | R2 E | R2 D | R2 N | R3 E | R3 D | R3 N |
|---|---|---|---|---|---|---|---|
| M02 · Voz | 3/3 | 0 | 1 | 2 | 0 | 1 | 2 |
| M03 · Imagen o video | 3/3 | 1 | 0 | 2 | 1 | 0 | 2 |
| M04 · IA generativa | 3/3 | 3 | 0 | 0 | 3 | 0 | 0 |
| M05 · Validación por el experto | 3/3 | 3 | 0 | 0 | 3 | 0 | 0 |
| M06 · Ruido industrial | 3/3 | 0 | 0 | 3 | 0 | 0 | 3 |
| M07 · Idioma distinto del inglés | 3/3 | 0 | 1 | 2 | 0 | 1 | 2 |
| M08 · Micro o pequeña empresa | 3/3 | 0 | 0 | 3 | 0 | 0 | 3 |
| M09 · Conectividad limitada | 3/3 | 0 | 1 | 2 | 0 | 1 | 2 |
| M10 · Costo medido | 3/3 | 0 | 2 | 1 | 0 | 2 | 1 |
| M11 · Transferencia medida | 3/3 | 0 | 1 | 2 | 0 | 1 | 2 |
| M12 · Evaluación en campo | 3/3 | 0 | 2 | 1 | 0 | 2 | 1 |

### Por criterio de calidad (solo acuerdo observado)

| Campo | Acuerdos | R2 1 | R2 0 | R3 1 | R3 0 |
|---|---|---|---|---|---|
| Q01 · Filtro · ¿se basa en una investigación? | 3/3 | 3 | 0 | 3 | 0 |
| Q02 · Filtro · objetivos claros | 3/3 | 3 | 0 | 3 | 0 |
| Q03 · Filtro · contexto descrito | 3/3 | 3 | 0 | 3 | 0 |
| Q04 · Rigor · diseño apropiado | 3/3 | 3 | 0 | 3 | 0 |
| Q05 · Rigor · reclutamiento | 3/3 | 1 | 2 | 1 | 2 |
| Q06 · Rigor · grupo de control o comparador | 2/3 | 1 | 2 | 2 | 1 |
| Q07 · Rigor · recogida de datos | 3/3 | 2 | 1 | 2 | 1 |
| Q08 · Rigor · análisis riguroso | 3/3 | 1 | 2 | 1 | 2 |
| Q09 · Credibilidad · relación investigador–participantes | 2/3 | 1 | 2 | 0 | 3 |
| Q10 · Credibilidad · enunciado claro de hallazgos | 3/3 | 3 | 0 | 3 | 0 |
| Q11 · Relevancia · valor para la investigación o la práctica | 3/3 | 3 | 0 | 3 | 0 |

## Entradas (SHA-256 con CRLF→LF y commit)

| Estudio | R2 | R3 ciego |
|---|---|---|
| R0027 | `c868c71af605…` d7156fe88eee9fbe6bdad31063ec90fe488ab31a | `9a39c66ead5a…` d7156fe88eee9fbe6bdad31063ec90fe488ab31a |
| R0063 | `aee5c188f72c…` d7156fe88eee9fbe6bdad31063ec90fe488ab31a | `1d7f89d4225f…` d7156fe88eee9fbe6bdad31063ec90fe488ab31a |
| R0105 | `151c4b19f578…` d7156fe88eee9fbe6bdad31063ec90fe488ab31a | `8ec5421dcb74…` d7156fe88eee9fbe6bdad31063ec90fe488ab31a |
