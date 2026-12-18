# Paquete de adjudicación · R0214

- Texto completo: `texto_completo/R0214.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 2 (F: 1 · M: 0 · Q: 1).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0214_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: F20, Q06.

## F20 · Limitaciones

**A**

- Valor: Solo se evalúa la salida de la IA (UC2), sin ediciones de usuarios; los evaluadores usaron focos distintos por equipo; el recall del ventilador se favorece porque los datos correctos se revisaron tras ver la salida; cerca de la mitad de las salidas requiere corrección; faltan datos de componentes y conexiones
- Páginas: p. 4, sec. 4.1; pp. 5-6, sec. 4.3
- Evidencia: "As noted in Section 4.1, evaluator of each equipment assessed equipment correctness based on differing focal points."

**B**

- Valor: Evaluación limitada a la salida de la IA sin interacción de usuarios (solo UC2); los evaluadores de cada equipo usaron focos distintos; el recall del ventilador es mayor porque los datos correctos se revisaron tras ver la salida de la IA; cerca de la mitad de las salidas requiere corrección; falta información detallada de componentes y conexiones
- Páginas: p. 4, sec. 4.1; pp. 5-6, sec. 4.3
- Evidencia: "As noted in Section 4.1, evaluator of each equipment assessed equipment correctness based on differing focal points."

## Q06 · Rigor · grupo de control o comparador

**A**

- Valor: 0
- Páginas: buscado en pp. 4-6
- Evidencia: Ausencia: condición de comparación formada y descrita; los datos manuales sirven de referencia correcta y no se dice quién los elaboró ni cómo se eligió

**B**

- Valor: 1
- Páginas: p. 4, sec. 4.1; p. 5, tabla 3
- Evidencia: Comparador: práctica manual o humana. Límite: no se identifica a quienes crearon los datos manuales: "The process for generating the correct data varied: for the gas circuit breaker, it was based on pre-existing FMEA data"
