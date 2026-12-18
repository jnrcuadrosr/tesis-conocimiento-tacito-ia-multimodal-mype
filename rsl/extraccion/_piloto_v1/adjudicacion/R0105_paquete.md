# Paquete de adjudicación · R0105

- Texto completo: `texto_completo/R0105.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 1 (F: 0 · M: 0 · Q: 1).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0105_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: Q06.

## Q06 · Rigor · grupo de control o comparador

**A**

- Valor: 0
- Páginas: buscado en pp. 1-12
- Evidencia: Ausencia: la Fig. 8 compara LLM, LLM + case database, LLM + KG y puntajes de ingenieros de 1 y 2 años, pero no explica cómo se formaron esas condiciones ni cómo se obtuvieron los puntajes de los ingenieros

**B**

- Valor: 1
- Páginas: 10
- Evidencia: Comparador: modelo o sistema base. Paráfrasis: la Fig. 8 compara LLM (32.90), LLM + case database (56.13), LLM + KG (69.26) y LLM + KG + learning mechanism (83.29), con las puntuaciones de ingenieros de 1 y 2 años de experiencia (58.93 y 73.23)
