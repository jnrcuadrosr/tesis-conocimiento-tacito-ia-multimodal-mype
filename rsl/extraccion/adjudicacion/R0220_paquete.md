# Paquete de adjudicación · R0220

- Texto completo: `texto_completo/R0220.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 3 (F: 0 · M: 1 · Q: 2).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0220_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: M10, Q05, Q08.

## M10 · Costo medido

**A**

- Valor: N
- Páginas: buscado en pp. 1-10
- Evidencia: Ausencia: no mide el costo ni el esfuerzo de documentar o capturar el conocimiento.

**B**

- Valor: D
- Páginas: 3
- Evidencia: Límite: el tiempo del experto se menciona como problema y solo se informa la duración de las entrevistas; no se mide el esfuerzo de captura. "(1) Expert bottleneck: Significant expert time is required to guide users through effective visualization creation"

## Q05 · Rigor · reclutamiento

**A**

- Valor: 1
- Páginas: 3; 7-8
- Evidencia: Límite: se justifica la elección de los dos expertos y se describen los evaluadores, pero no cómo se eligieron los 12 evaluadores ni los escenarios. "we require comprehensive coverage of two distinct"

**B**

- Valor: 0
- Páginas: buscado en pp. 2-3, 7-8
- Evidencia: Ausencia: no explica cómo ni por qué se seleccionaron los 12 evaluadores ni el usuario no experto; solo describe sus perfiles.

## Q08 · Rigor · análisis riguroso

**A**

- Valor: 0
- Páginas: 7-9
- Evidencia: Ausencia: descripción del proceso de análisis; solo se dan media, DE y moda por escenario, sin explicar la escala 0-3 ni el cálculo de los porcentajes de mejora

**B**

- Valor: 1
- Páginas: p. 8, sec. 6.2.5, Tablas 1-2; p. 9
- Evidencia: Límite: solo estadística descriptiva (media, SD, moda) sin pruebas de contraste. Paráfrasis: las Tablas 1 y 2 dan media, SD y moda por escenario y métrica, comentadas script por script.
