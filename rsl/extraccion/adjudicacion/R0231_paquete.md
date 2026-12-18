# Paquete de adjudicación · R0231

- Texto completo: `texto_completo/R0231.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 1 (F: 0 · M: 0 · Q: 1).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0231_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: Q07.

## Q07 · Rigor · recogida de datos

**A**

- Valor: 0
- Páginas: buscado en pp. 1-5
- Evidencia: Límite: Ausencia: la recogida de datos se describe (p. 2), pero las medidas solo se nombran (p. 4, Tabla 1), sin definir step coverage ni validation accuracy, ni cómo se obtuvieron las anotaciones manuales de referencia.

**B**

- Valor: 1
- Páginas: 3; 4
- Evidencia: Límite: "For verification and validation, the AI-generated outputs are compared against manually annotated ground-truth sequences"
