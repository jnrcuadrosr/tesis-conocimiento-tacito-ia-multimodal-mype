# R0034 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:27 HPS
- **Páginas leídas:** pp. 1-8 (el PDF completo: 8 páginas, incluidas figuras, tablas 1-6, limitaciones en la sec. 5.2, conclusión y referencias)

## Términos buscados para cada `N`

- **M02:** speech, voice, audio, spoken, ASR, Whisper (solo aparece «verbal communication» en la introducción, p. 1, como fuente del conocimiento en general)
- **M03:** image, video, camera, visual, vision (la cámara aparece como componente del robot y como modo de falla; «/camera_image» como fuente de monitoreo; la Fig. 4 son fotos ilustrativas; ninguna se procesa en la evaluación)
- **M06:** noise, noisy, SNR, acoustic, sound, environment (solo «networked environment», p. 4)
- **M08:** SME, small, micro, medium, employees, workers, company size (solo «Smaller models», p. 7)
- **M11:** transfer, training, novice, apprentice, learner, new employee, onboarding

## Ítems difíciles de codificar

1. **M07 (E con Límite):** el texto dice que existen archivos de conocimiento experto en inglés y alemán (p. 5), pero no aclara en qué idioma están las tareas ni los fragmentos recuperados por los LLM; los ejemplos de la Tabla 1 y la Tabla 2 están en inglés.
2. **M05 (E con Límite):** los dos expertos califican la aceptabilidad de las respuestas diagnósticas (HumanEval), que son la salida evaluada, pero no revisan el conocimiento estructurado en sí; el refinamiento Delphi remite a un estudio previo.
3. **Q09 (1 con Límite):** la única reflexión sobre sesgo es la falta de evaluación ciega y de acuerdo entre evaluadores en la evaluación de su propio artefacto (p. 7); no se examina el papel de los dos investigadores que resumieron las respuestas.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0034.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0034.pdf
