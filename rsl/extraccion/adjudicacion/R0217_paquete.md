# Paquete de adjudicación · R0217

- Texto completo: `texto_completo/R0217.pdf` (página = número de página del archivo).
- Filas en desacuerdo: 2 (F: 0 · M: 2 · Q: 0).

- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.
- Salida: `extraccion/adjudicacion/R0217_adjudicacion.csv`, cabecera `id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: M02, M09.

## M02 · Voz

**A**

- Valor: N
- Páginas: buscado en pp. 1-32
- Evidencia: Ausencia: no se captura ni se procesa habla de personas; la evaluación usa solo registros de mantenimiento escritos

**B**

- Valor: D
- Páginas: p. 4, sec. 1
- Evidencia: Límite: mención de pasada, sin voz en la evaluación. "Industrial text can come in various formats, including handwritten notes, digital logs, voice recordings, etc."

## M09 · Conectividad limitada

**A**

- Valor: N
- Páginas: buscado en pp. 1-32
- Evidencia: Ausencia: no se evalúa ni se trata el funcionamiento sin conexión o con conectividad limitada

**B**

- Valor: D
- Páginas: p. 17, sec. 4.2.1
- Evidencia: Límite: modelo abierto ajustado en GPU o CPU propias, sin afirmar funcionamiento sin conexión; el despliegue usa una nube privada (p. 26). "Also, the fact the base model can be adapted without requiring GPU allows many users to take advantage of these domain adaptation methodologies."
