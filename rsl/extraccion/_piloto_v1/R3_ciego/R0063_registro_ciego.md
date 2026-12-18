# R0063 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code subagent with the file-reading tool
- **Fecha y hora:** 2026-12-04 05:58 HPS (hora del sistema al empezar)
- **Instrucciones:** Task 1 de `prompt_R3_extraccion_v1.md` (v1, SHA-256 34db2a9d696919c15f65ab80cb79454f7b36368294e4cbe6e036dcd1b9c6751c)
- **PDF:** corresponde al registro (Ji, Hu y EL-Zanfaly, DIS 2025, DOI 10.1145/3715336.3735844); 25 páginas, legible y completo.
- **Páginas leídas:** 1-25 (todo el texto, tablas, figuras, limitaciones, referencias y apéndices A-C).

## Términos buscados para cada N

| Columna | Términos buscados |
|---|---|
| M06 | noise, noisy, SNR, acoustic, sound, environment (solo aparece «environment» en el sentido de entorno físico o de aprendizaje, sin ruido) |
| M07 | language, English, Spanish, German, Chinese, multilingual, español (solo «language» para el lenguaje simplificado de las instrucciones y «large language models»; «English» solo en «Oxford English Dictionary») |
| M08 | SME, small, micro, medium, employees, workers, company size (solo se mencionan estudios de cerámica locales, sin clasificación de tamaño) |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity (solo «OpenAI API» y «local» en estudios o comunidad locales; no se trata la conectividad) |
| M10 | time, cost, effort, minutes, hours, workload (solo duración de sesiones y tareas: 30 minutos, 1 hora; no se mide el esfuerzo de documentar o capturar) |

## Ítems difíciles de codificar

1. **M05:** practicantes experimentados (incluidos dos instructores) usan el modo avanzado y comentan las sugerencias del sistema, con resultados informados en entrevistas; pero no hay una revisión sistemática del conocimiento generado. Codificado `E` con «Límite:».
2. **M11:** hay datos de mejora percibida de habilidades de novatos (encuesta), pero los autores declaran que no miden resultados de aprendizaje. Codificado `D` con «Límite:».
3. **Q09:** la autoetnografía describe el papel del investigador como «expert learner» y diseñador, y se mitiga el sesgo de reclutamiento; pero los autores no examinan su propio sesgo al evaluar su artefacto (el primer autor asistía a los participantes). Puntuado `0`.

## Archivos abiertos

- <temporal>/r3t1.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v1.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0063.pdf
