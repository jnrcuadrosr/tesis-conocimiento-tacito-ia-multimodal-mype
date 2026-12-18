# R0220 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:33 HPS
- **Instrucciones:** «Task 1» de `prompt_R3_extraccion_v2.md` (v2, SHA-256 e651d0d6…625c)
- **Páginas leídas:** 1-11 (todo el PDF: texto, figuras 1-14, tablas 1-2, limitaciones y amenazas a la validez, referencias). El PDF corresponde al registro (mismo título; versión arXiv 2601.15153v1).

## Términos buscados para cada `N`

| Columna | Términos buscados | Resultado |
|---|---|---|
| M03 | image, video, camera, visual, vision | «visual»/«visualization» solo como salida generada (gráficos); «screen-recorded» solo para las entrevistas; ninguna imagen o video como entrada |
| M06 | noise, noisy, SNR, acoustic, sound, environment | «environment» solo como entorno de software; sin ruido |
| M07 | language, English, Spanish, German, Chinese, multilingual | «language» solo como lenguaje natural, de programación o LLM; sin idioma declarado (ejemplos en inglés) |
| M08 | SME, small, micro, medium, employees, workers, company size | «small expert groups», «small data analytics … team»; el caso es «a large technology organization» (p. 10) |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity | «PvPython API» solo en trabajos relacionados; nada sobre conectividad |

## Puntos difíciles de codificar

1. **M11 (E con «Límite:»):** se evalúa la calidad de los gráficos que produce un no experto con el agente; es desempeño asistido, no aprendizaje del conocimiento por la persona.
2. **M04 (D con «Límite:»):** el LLM es generativo y su salida se evalúa, pero produce código y gráficos que aplican reglas codificadas a mano, no el conocimiento estructurado.
3. **Q05 (1 con «Límite:») y Q08 (0):** la selección de los expertos se justifica, la de los 12 evaluadores y los escenarios no; el análisis es solo descriptivo y no explica la escala 0-3 ni el cálculo de las mejoras.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0220.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0220.pdf
