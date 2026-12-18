# R0034 · Registro de la codificación a ciegas (R3, tarea 1, v2)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:30 HPS
- **Páginas leídas:** 1-8 (todo el PDF, 8 páginas, incluidas tablas 1-6, figuras 1-4, limitaciones en la sec. 5.2, conclusión y referencias)

## Términos buscados para cada `N`

| Columna | Términos buscados |
|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper (solo aparece «verbal communication», p. 1, como fuente de conocimiento, no como modalidad capturada) |
| M03 | image, video, camera, visual, vision (aparecen la cámara como componente del robot, Fig. 3 y Tabla 1, y fotos ilustrativas, Fig. 4; no se procesan imágenes) |
| M06 | noise, noisy, SNR, acoustic, sound, environment (solo «networked environment», p. 4) |
| M08 | SME, small, micro, medium, employees, workers, company size (solo «Smaller models», p. 7) |
| M11 | transfer, training, novice, apprentice, learner, new employee, onboarding (solo «fine-tuning» y «pre-trained», referidos a modelos) |

## Ítems difíciles de codificar

1. **M07:** la p. 5 menciona «English and German expert knowledge files» para el KG-R, pero no dice qué parte del conocimiento evaluado está en alemán; los ejemplos y las tareas están en inglés. Se codificó `E` con «Límite:».
2. **M04:** el LLM genera respuestas diagnósticas evaluadas, pero el conocimiento lo estructuran manualmente dos investigadores; dudoso entre `E` y `D`. Se codificó `E` con «Límite:».
3. **Q09:** el único examen del propio papel es la falta de evaluación ciega y de acuerdo entre evaluadores (p. 7). Se puntuó `1` con «Límite:».

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0034.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0034.pdf
