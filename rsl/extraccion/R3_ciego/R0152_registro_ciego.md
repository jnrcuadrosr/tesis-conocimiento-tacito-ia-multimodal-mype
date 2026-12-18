# R0152 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:30 HPS
- **Instrucciones:** tarea 1 de `prompt_R3_extraccion_v2.md` (v2, SHA-256 e651d0d6e1875c940f852bc5c023e919e52f3532ab5c440556a2d61fe143625c)
- **Páginas leídas:** 1-5 (el PDF completo: texto, figuras 1-4, Tabla 1, discusión y limitaciones, agradecimientos y referencias). El PDF corresponde al registro (título y DOI coinciden).

## Términos buscados para cada `N`

| Columna | Términos buscados |
|---|---|
| M05 | expert, validation, review, feedback, approve, correct |
| M06 | noise, noisy, SNR, acoustic, sound, environment |
| M08 | SME, small, micro, medium, employees, workers, company size |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity |
| M10 | time, cost, effort, minutes, hours, workload |

## Puntos difíciles de codificar

1. **M02 y M03:** el habla y el video de los expertos se capturan y procesan (transcripción, segmentación) para formar el corpus evaluado, pero la evaluación mide solo la similitud y la recuperación de texto; se codifican `E` con «Límite:».
2. **M07:** los ejemplos de consultas (p. 3) y la interfaz (Fig. 4) están en francés y se usa un modelo multilingüe, pero el estudio no declara el idioma del corpus de expertos; se codifica `D` con «Límite:».
3. **M04:** la salida generativa se evalúa solo con una comprobación indicativa de 10 respuestas con un LLM como juez; se codifica `E` con «Límite:».

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0152.md
- 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- 03_LITERATURA/05_RSL_PRISMA/texto_completo/R0152.pdf
