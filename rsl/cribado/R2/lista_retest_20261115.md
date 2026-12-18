# Test–retest de R2: lista de 50 registros (Lab 6)

- **Regla preespecificada** (`_HARNESS/PROCEDIMIENTO_RSL.md`, fase 5, punto 4; decisión A-04 del 01/11/2026): `random.Random(20261101).sample(sorted(ids_458), 50)`, con `ids_458` = los 458 IDs de `RSL_unicos_20261101_revisado.csv`.
- **Generada por** `fuente/lab06/analisis/preparar_retest_R2.py`. Se versiona antes del recribado.
- **Lote:** `lote_retest_20261115.md`, en el orden del CSV revisado. Cada bloque es el último que R2 cribó para ese ID (columna «Bloque tomado de»), sin cambios.
- **Recribado:** un solo lote, en una sesión nueva, con el *prompt* `prompt_R2_cribado.md` sin cambios. No cambia ninguna decisión de R2: solo se compara con la v3.

| n | ID | Bloque tomado de |
|---|---|---|
| 1 | R0001 | `lote_correccion.md` |
| 2 | R0004 | `lote_1.md` |
| 3 | R0014 | `lote_1.md` |
| 4 | R0015 | `lote_1.md` |
| 5 | R0023 | `lote_1.md` |
| 6 | R0026 | `lote_1.md` |
| 7 | R0031 | `lote_1.md` |
| 8 | R0047 | `lote_1.md` |
| 9 | R0053 | `lote_1.md` |
| 10 | R0056 | `lote_1.md` |
| 11 | R0060 | `lote_1.md` |
| 12 | R0065 | `lote_1.md` |
| 13 | R0070 | `lote_1.md` |
| 14 | R0073 | `lote_1.md` |
| 15 | R0081 | `lote_1.md` |
| 16 | R0094 | `lote_2.md` |
| 17 | R0096 | `lote_2.md` |
| 18 | R0113 | `lote_2.md` |
| 19 | R0123 | `lote_2.md` |
| 20 | R0127 | `lote_2.md` |
| 21 | R0141 | `lote_2.md` |
| 22 | R0153 | `lote_2.md` |
| 23 | R0158 | `lote_2.md` |
| 24 | R0167 | `lote_2.md` |
| 25 | R0169 | `lote_2.md` |
| 26 | R0175 | `lote_2.md` |
| 27 | R0182 | `lote_2.md` |
| 28 | R0199 | `lote_3.md` |
| 29 | R0202 | `lote_3.md` |
| 30 | R0212 | `lote_3.md` |
| 31 | R0229 | `lote_3.md` |
| 32 | R0251 | `lote_3.md` |
| 33 | R0252 | `lote_3.md` |
| 34 | R0254 | `lote_3.md` |
| 35 | R0287 | `lote_4.md` |
| 36 | R0320 | `lote_4.md` |
| 37 | R0323 | `lote_4.md` |
| 38 | R0334 | `lote_4.md` |
| 39 | R0351 | `lote_4.md` |
| 40 | R0356 | `lote_4.md` |
| 41 | R0378 | `lote_5.md` |
| 42 | R0392 | `lote_correccion.md` |
| 43 | R0393 | `lote_correccion.md` |
| 44 | R0402 | `lote_correccion.md` |
| 45 | R0427 | `lote_paridad_20261101.md` |
| 46 | R0429 | `lote_correccion.md` |
| 47 | R0431 | `lote_correccion.md` |
| 48 | R0439 | `lote_correccion.md` |
| 49 | R0447 | `lote_correccion.md` |
| 50 | R0450 | `lote_correccion.md` |
