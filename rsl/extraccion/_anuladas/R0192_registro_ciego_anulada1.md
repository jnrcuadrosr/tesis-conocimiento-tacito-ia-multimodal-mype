# R0192 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:29 (hora local del sistema, «HPS»)
- **Páginas leídas:** pp. 1-5 del PDF (texto completo: resumen, secciones 1-5, figura 1, listados 1 y 2, agradecimientos y referencias). El PDF corresponde al registro (mismo título, 2024, CEUR Workshop Proceedings).

## Términos buscados para cada `N`

| Columna | Términos buscados (pp. 1-5) |
|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper |
| M03 | image, video, camera, visual, vision |
| M06 | noise, noisy, SNR, acoustic, sound, environment (solo «environmental impacts», p. 2, sin relación con el ruido) |
| M07 | language, English, Spanish, German, Chinese, multilingual; el PDF no nombra el país del caso, así que no hubo otro idioma que buscar (solo «natural language», p. 4, y «language models» en referencias) |
| M08 | SME, small, micro, medium, employees, workers, company size (solo «large factories», p. 3, y «workers» sin tamaño de empresa) |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity (solo una URL «api.semanticscholar.org» en referencias) |
| M10 | time, cost, effort, minutes, hours, workload (solo «avoiding redundant efforts», p. 5, sobre colaboración entre proyectos) |

## Puntos difíciles de codificar

1. **M11 (D):** el resumen habla de «knowledge transfer across industries» y de mejorar el desempeño del trabajador; no es transferencia a otras personas medida, sino un objetivo; se codifica `D` con «Límite:».
2. **Q02 (1):** los objetivos son del proyecto, no de una investigación con preguntas; la justificación es breve (resumen). Se da 1 con «Límite:».
3. **Q03 (0):** se identifican el sector y la empresa del prototipo, pero no los expertos o participantes ni el origen del procedimiento LOTO usado.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0192.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0192.pdf
