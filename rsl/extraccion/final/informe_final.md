# Valores finales de la extracción (Lab 6, fase 7)

Generado por `extraccion_final.py` (modificación 14). Los valores finales los fija la IA; ningún humano los revisa.

- Versión de las entradas: HEAD · comprobación de citas: sí
- Estudios con valores finales: 20 (R0009, R0027, R0034, R0052, R0063, R0105, R0132, R0134, R0152, R0180, R0183, R0192, R0214, R0217, R0220, R0228, R0231, R0358, R0457, R0458)
- Fuera por PROBLEMA: ninguno

## Robustez de la brecha (precisión 7b y modificación 14)

| Columna | n E | Límite (no E) | Desacuerdo R2–R3 (no E) | E en lectura 7b | E en lectura mod. 14 | Conclusión |
|---|---|---|---|---|---|---|
| M02 · Voz | 3 | 5 | 1 | 8 | 8 | no es brecha |
| M03 · Imagen o video | 4 | 4 | 1 | 8 | 8 | no es brecha |
| M04 · IA generativa | 14 | 3 | 0 | 17 | 17 | no es brecha |
| M05 · Validación por el experto | 11 | 4 | 1 | 15 | 15 | no es brecha |
| M06 · Ruido industrial | 0 | 0 | 0 | 0 | 0 | brecha robusta |
| M07 · Idioma distinto del inglés | 4 | 5 | 0 | 9 | 9 | no es brecha |
| M08 · Micro o pequeña empresa | 0 | 2 | 0 | 2 | 2 | brecha no robusta: informar las dos lecturas |
| M09 · Conectividad limitada | 0 | 4 | 1 | 4 | 4 | brecha no robusta: informar las dos lecturas |
| M10 · Costo medido | 1 | 6 | 2 | 7 | 7 | no es brecha |
| M11 · Transferencia medida | 3 | 6 | 2 | 9 | 10 | no es brecha |
| M12 · Evaluación en campo | 2 | 7 | 0 | 9 | 9 | no es brecha |

- Estudios con F07 = «PYME sin distinguir» (se informan aparte en M08): 1 (R0458)

## Calidad: tercio inferior (precisión 7d)

- n = 20; k = ⌈n/3⌉ = 7; puntuación del 7.º: 7; en el tercio inferior (con empatados): 7; no supera la mitad: sin variante

## Adjudicaciones

| Bloque | A favor de R2 | A favor de R3 | Tercer valor | Elección A | Elección B | Tercero | Total |
|---|---|---|---|---|---|---|---|
| F | 0 | 3 | 0 | 2 | 1 | 0 | 3 |
| M | 3 | 6 | 0 | 1 | 8 | 0 | 9 |
| Q | 3 | 4 | 0 | 4 | 3 | 0 | 7 |
| total | 6 | 13 | 0 | 7 | 12 | 0 | 19 |

## Comparador de Q06 (prefijo de la evidencia final; RS-PI-06)

| Estudio | Q06 | Comparador | Límite |
|---|---|---|---|
| R0009 | 0 | — | no |
| R0027 | 1 | modelo o sistema base | sí |
| R0034 | 1 | modelo o sistema base | no |
| R0052 | 1 | modelo o sistema base | no |
| R0063 | 0 | — | no |
| R0105 | 1 | modelo o sistema base | no |
| R0132 | 1 | modelo o sistema base | sí |
| R0134 | 0 | — | no |
| R0152 | 1 | modelo o sistema base | no |
| R0180 | 0 | — | no |
| R0183 | 0 | — | no |
| R0192 | 0 | — | no |
| R0214 | 0 | — | no |
| R0217 | 1 | modelo o sistema base | sí |
| R0220 | 1 | modelo o sistema base | no |
| R0228 | 1 | modelo o sistema base | no |
| R0231 | 1 | modelo o sistema base | sí |
| R0358 | 1 | práctica manual o humana | sí |
| R0457 | 0 | — | no |
| R0458 | 0 | — | no |

- Q06 = 1 sin «Comparador: …» al principio ni detrás de «Límite: »: ninguno

## Origen de los valores finales

- R2: 394
- R2 (página o evidencia de R3): 1
- R2 = R3: 424
- adjudicación: A: 7
- adjudicación: B: 12
- copia de F08: 20
- corrección de coherencia (orquestador): 2

## Citas no halladas

- En las comprobaciones (filas con alguna cita no hallada, por fuente): R2 5, R3_ciego 2
- En los datos finales (marca «cita no hallada», por origen del valor): R2 4, R2 = R3 1
- Por destino (cada fila de las comprobaciones con alguna cita no hallada): no pasa a los datos finales 2, pasa a los datos finales 5
- Términos «…» de 1–2 palabras no hallados, tratados como comentario y no como cita (RS-PI-04; «no aplica» en las comprobaciones): R2 1, R3_ciego 1

| Estudio | Campo | Origen de la cita | Destino |
|---|---|---|---|
| R0034 | F02 | R2 | pasa a los datos finales con la marca «cita no hallada» |
| R0063 | Q11 | R3_ciego | no pasa: la fila final usa la evidencia de R2 (origen «R2 = R3») |
| R0132 | F12 | R2 | pasa a los datos finales con la marca «cita no hallada» |
| R0180 | F04 | R2 | pasa a los datos finales con la marca «cita no hallada» |
| R0180 | F12 | R2 | pasa a los datos finales con la marca «cita no hallada» |
| R0220 | Q06 | R2 | pasa a los datos finales con la marca «cita no hallada» |
| R0220 | Q06 | R3_ciego | no pasa: la fila final usa la evidencia de R2 (origen «R2 = R3») |

- Complementos aplicados: 0 · «Complemento no recuperado»: 0

## Correcciones de coherencia (RS-F7-01 y RS-F7-05)

Capa aplicada después de fijar los valores finales; no modifica R2/ ni R3_verificacion/ y se cuenta aparte de las correcciones de R3 (no entra en la proporción corregida por R3).

- Capa: `correcciones_coherencia.csv` · SHA-256 (LF): 0344949a4adc9e9e2019837890f42f463c2996cdba8f744b88882d8098037045
- Aplicadas: 2 · no aplicadas (estudio fuera de esta ejecución): 0
- Por campo: F02 1, F07 1

| Estudio | Campo | Valor anterior | Valor nuevo | Páginas | Regla | Motivo | Fuente | Autor | Fecha | Auditoría |
|---|---|---|---|---|---|---|---|---|---|---|
| R0457 | F07 | Número: de 25 – 100 a 250,000 – 350,000 trabajadores (14 empresas) | Varias: Número: 5,000 – 10,000 trabajadores ; Número: 15,000 – 20,000 trabajadores ; Número: 250 - 500 trabajadores ; Número: 2,000 – 2,500 trabajadores ; Número: 250,000 – 350,000 trabajadores ; Número: 1,000 – 1,500 trabajadores ; Número: 2,500 – 3,000 trabajadores ; Número: 25 – 100 trabajadores ; Número: 2,000 – 2,500 trabajadores ; Número: 100 – 250 trabajadores ; Número: 1,000 – 1,500 trabajadores ; Número: 5,000 – 15,000 trabajadores ; Número: 250 – 600 trabajadores ; Número: 50 – 250 trabajadores | p. 3, tabla 1; p. 4, tabla 2 | V | valor no admitido y cifras combinadas (formulario v2, §2 F07; reglas 5 y 6) | R2 (confirmado por R3) | orquestador | 2026-12-04 | RS-F7-01 |
| R0180 | F02 | 2026 | 2025 | p. 1 | ninguna regla de coherencia: error del registro bibliográfico (formulario v2, §2, F02) | el formulario v2 (§2, F02) toma el año de la línea del registro y anota en la evidencia si el PDF difiere; en R0180 el registro de Scopus da 2026 y la publicación es de 2025 (verificación de referencias G2). Se corrige al año de publicación verificado para que el mapeo por año use el año de publicación en los 20: en los otros 19, registro y PDF coinciden | G2 (verificador-evidencia, 04/12/2026): Crossref y PDF | orquestador | 2026-12-04 | G2-cap02 |
