# R0027 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code subagent with the file-reading tool
- **Fecha y hora:** 2026-12-04 05:58 (hora local del sistema)
- **Páginas leídas:** pp. 1-6 del PDF (texto completo, incluidas las figuras 1-5, la tabla 1, la conclusión con las limitaciones y las referencias). El PDF corresponde al registro (título, DOI 10.1016/j.procir.2026.03.135, Procedia CIRP 145, 2026).

## Términos buscados para cada `N`

| Columna | Términos buscados (pp. 1-6) | Resultado |
|---|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper | sin coincidencias |
| M03 | image, video, camera, visual, vision | sin coincidencias |
| M06 | noise, noisy, SNR, acoustic, sound, environment | sin coincidencias |
| M07 | language, English, Spanish, German, Chinese, multilingual, idioma del país del caso | solo «natural language» / «Large Language Models»; ningún idioma nombrado |
| M08 | SME, small, micro, medium, employees, workers, company size | sin coincidencias pertinentes |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity | sin coincidencias |
| M11 | transfer, training, novice, apprentice, learner, new employee, onboarding | solo «retraining costs» (del modelo, p. 2) y «transforming the tacit knowledge» (p. 6), no transferencia a personas |
| M12 | field, shop floor, factory, plant, workshop, deployment, real-world | sin coincidencias; solo «industrial viability» (p. 2) e «industrial practices» (p. 5), sin evaluación en el lugar de trabajo |

## Ítems difíciles (máx. 3)

1. **M05 (E con «Límite:»):** el flujo 3 («Human-in-the-Loop», p. 6) es una selección humana de candidatos con resultado informado (88,57 %), pero no se dice quién es el humano ni si es un experto del dominio.
2. **M09 (N):** el generador es DeepSeek-R1-Distill-Qwen-32B (p. 4), un modelo que podría ejecutarse localmente, pero el texto no dice dónde se ejecuta ni trata la conectividad; sin esa afirmación no llega a `D`.
3. **Q06 (1) y Q03 (1):** el comparador es un flujo base del propio sistema (generación única) en la misma tarea y con el mismo conjunto; el contexto se limita al sector (especificación de tolerancias) y al origen de los datos (normas ISO/ASME y literatura industrial), sin organización concreta.

## Archivos abiertos

- <temporal>/r3t1.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v1.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0027.pdf
