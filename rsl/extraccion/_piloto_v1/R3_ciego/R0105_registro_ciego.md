# R0105 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code subagent with the file-reading tool
- **Fecha y hora:** 2026-12-04 06:00 (hora local del sistema, «HPS»)
- **Páginas leídas:** 1-12 (todo el PDF: texto, figuras 1-8, Tabla 1, conclusiones, declaraciones y referencias)
- **PDF:** coincide con el registro (título, Engineering 53 (2025) 311-322, DOI 10.1016/j.eng.2025.04.003); legible y completo.

## Términos buscados para cada `N`

| Columna | Términos buscados | Resultado |
|---|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper | Sin apariciones |
| M03 | image, video, camera, visual, vision | «visual information» (p. 4, diagramas de escalera del PLC convertidos en texto) y escaneo de código QR (pp. 9-10) para obtener datos de la máquina; no se capturan ni procesan imágenes o video del conocimiento |
| M06 | noise, noisy, SNR, acoustic, sound, environment | «environment» solo en sentido genérico (entornos industriales dinámicos, recursos limitados); sin ruido acústico |
| M08 | SME, small, micro, medium, employees, workers, company size | Solo «the company» (p. 7, Huazhong CNC Division); sin tamaño |
| M11 | transfer, training, novice, apprentice, learner, new employee, onboarding | «training set» y «fine-tuning» (entrenamiento de modelos); «non-experts» (p. 2) como motivación; nada sobre transferencia a personas |

## Ítems difíciles (máx. 3)

1. **M03 (N frente a D):** el estudio extrae conocimiento de diagramas de escalera del PLC (descritos como «visual information») y usa escaneo de QR en la app, pero no dice que se procesen imágenes; se eligió `N`.
2. **Q06 y Q07:** la Fig. 8 compara variantes del sistema y puntuaciones de ingenieros, pero no se explica cómo se obtuvieron las puntuaciones de los ingenieros ni los criterios de calificación de las 41 respuestas; Q06 = 1 por las variantes del sistema como base, Q07 = 0 por las medidas no definidas.
3. **M07 (D):** los modelos se eligen por su desempeño en chino y los datos son de una empresa china, pero el estudio no dice en qué idioma está el conocimiento evaluado (los ejemplos se muestran en inglés).

## Archivos abiertos

- <temporal>/r3t1.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v1.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0105.pdf
