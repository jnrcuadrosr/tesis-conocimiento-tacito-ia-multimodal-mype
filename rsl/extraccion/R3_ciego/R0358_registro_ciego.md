# R0358 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:34 HPS
- **Páginas leídas:** pp. 1-13 del PDF (todo el archivo: texto, tablas, figuras, limitaciones 6.3 y referencias). El PDF es la versión arXiv (2608.25462v3) con el mismo título y el DOI del registro. El material suplementario («Supplementary Section 2», p. 5) no está en el PDF; no afecta a ningún valor codificado.

## Términos buscados para cada `N`

| Columna | Términos buscados |
|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper (solo aparecen entrevistas y «think-aloud» del estudio formativo, no procesadas por el sistema) |
| M06 | noise, noisy, SNR, acoustic, sound, environment (solo «CAD environments») |
| M07 | language, English, Spanish, German, Chinese, multilingual, chino (solo «natural language»; ningún idioma declarado) |
| M08 | SME, small, micro, medium, employees, workers, company size (solo «small-batch production» y «medium tasks») |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity (solo «local edits/refinements»; ninguna mención de conectividad) |

## Ítems difíciles (máx. 3)

1. **M11:** el estudio mide el desempeño de novatos asistidos por el sistema con conocimiento experto, pero declara que no sabe si hay aprendizaje duradero (p. 10); codificado `E` con «Límite:».
2. **Q05:** el estudio formativo declara muestreo intencional (p. 3), pero el estudio de usuario solo dice por qué se reclutó un grupo nuevo (evitar arrastre), no cómo; puntuado `0`.
3. **Q09:** hay expertos evaluadores «blinded» (p. 8), pero sin motivo declarado ni examen del papel de los autores, que desarrollan el sistema; puntuado `0`.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0358.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0358.pdf
