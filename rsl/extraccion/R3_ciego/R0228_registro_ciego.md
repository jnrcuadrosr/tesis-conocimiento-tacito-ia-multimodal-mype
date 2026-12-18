# R0228 · Registro de la codificación a ciegas (R3, tarea 1, v2)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:32 HPS
- **Páginas leídas:** pp. 1-11 del PDF (todas; pp. 92-102 de las actas), incluidas las Tablas 1-3, las Figuras 1-5, las referencias y el Apéndice A. El PDF corresponde al registro (título, SIGDIAL 2024). No hay sección de limitaciones.

## Términos buscados para cada `N`

- **M03:** image, video, camera, visual, vision (solo aparecen imágenes como salida del sistema, «taskImage», y gestos indicados por frases).
- **M06:** noise, noisy, SNR, acoustic, sound, environment.
- **M08:** SME, small, micro, medium, employees, workers, company size.
- **M09:** offline, edge, on-device, local, cloud, API, internet, connectivity (solo «REST API service» para actualizar el grafo, sin relación con la conectividad).

## Valores difíciles de codificar

1. **M02:** el sistema se describe con órdenes de voz transcritas y el escenario de evaluación incluye «voice commands», pero no se informa la captura ni la transcripción del habla y la Figura 5 muestra un chat; E con «Límite:».
2. **M12:** los autores afirman una evaluación en «real-world industrial settings», pero la describen como tarea de experimentación con usuarios a los que se pidió participar, sin decir quiénes son ni si es su lugar de trabajo; D con «Límite:».
3. **M10:** se informa que la revisión y actualización del grafo no superó 5 horas, sin método de medición; E con «Límite:».

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0228.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0228.pdf
