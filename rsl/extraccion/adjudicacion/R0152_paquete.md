# Paquete de adjudicación · R0152

- Texto completo: `texto_completo/R0152.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 1 (F: 0 · M: 1 · Q: 0).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0152_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: M03.

## M03 · Imagen o video

**A**

- Valor: E
- Páginas: 4
- Evidencia: Límite: "4 expert annotations across 4 glassblowing videos, totalling 154 s of annotated performance"; el corpus evaluado procede de video egocéntrico segmentado, pero las métricas solo miden recuperación de texto.

**B**

- Valor: D
- Páginas: p. 2, sec. 3.1; p. 4, sec. 3.4
- Evidencia: Límite: se capturan videos, pero la evaluación mide la recuperación sobre anotaciones de texto; el video no se procesa en ella. "4 expert annotations across 4 glassblowing videos" (p. 4)
