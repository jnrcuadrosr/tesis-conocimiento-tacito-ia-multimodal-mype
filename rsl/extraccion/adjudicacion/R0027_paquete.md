# Paquete de adjudicación · R0027

- Texto completo: `texto_completo/R0027.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 1 (F: 1 · M: 0 · Q: 0).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0027_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: F17.

## F17 · Resultados

**A**

- Valor: Execution Accuracy sobre 105 reglas: Workflow1 (generación única, línea base) 39.05%; Workflow2 (filtrado de k = 10 candidatos por un agente LLM) 68.57%; Workflow3 (Human-in-the-Loop) 88.57%. Errores restantes: omisión de clase y confusión semántica. En los casos 1 y 3 del estudio de casos, Protégé señaló errores sintácticos corregidos a mano.
- Páginas: p. 6, sec. 6 y Fig. 5; p. 5, sec. 5
- Evidencia: Paráfrasis: Fig. 5 y sec. 6 (p. 6) dan 39.05%, 68.57% y 88.57%; la sec. 5 (p. 5) informa el error sintáctico de Protégé en el Caso 1 y «which also found in Case3»; del Caso 2 no lo dice.

**B**

- Valor: Execution Accuracy sobre 105 reglas: Workflow1 (generación única, línea base) 39.05%; Workflow2 (filtrado de k = 10 candidatos por un agente LLM) 68.57%; Workflow3 (Human-in-the-Loop) 88.57%. Errores restantes: omisión de clase y confusión semántica. En los 3 casos, Protégé señaló errores sintácticos corregidos a mano.
- Páginas: p. 6, sec. 6 y Fig. 5; p. 5, sec. 5
- Evidencia: Paráfrasis: Fig. 5 y texto de la sec. 6 dan 39.05%, 68.57% y 88.57% para los tres flujos; sec. 5 describe la corrección manual tras la verificación en Protégé
