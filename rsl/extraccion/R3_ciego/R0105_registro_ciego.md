# R0105 · Registro de la codificación a ciegas (R3, tarea 1, prompt v2)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:27 HPS
- **Páginas leídas:** 1-12 (todas; pp. 1-10 y 11-12, incluidas tablas, figuras, conclusiones, declaraciones y referencias). El estudio no tiene una sección de limitaciones o amenazas a la validez; la única mención es el trabajo futuro de p. 11.

## Términos buscados para cada `N`

| Columna | Términos buscados (pp. 1-12) |
|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper |
| M03 | image, video, camera, visual, vision (solo aparece el escaneo de un código QR para conectar con la máquina, pp. 9-10) |
| M06 | noise, noisy, SNR, acoustic, sound, environment («environment» solo en sentido de entorno dinámico o de operación) |
| M08 | SME, small, micro, medium, employees, workers, company size |
| M11 | transfer, training, novice, apprentice, learner, new employee, onboarding («training» solo como conjunto de entrenamiento, p. 4; «non-experts», p. 2, solo en la revisión de sistemas expertos) |

## Puntos difíciles de codificar

1. **M07:** el estudio no declara el idioma de los casos, órdenes de trabajo ni del conjunto CNCLU; los ejemplos de las figuras están en inglés, pero los modelos se eligen por su desempeño en chino (p. 5) y los datos vienen de una empresa china. Se codificó `D` con «Límite:».
2. **Q06 y Q07:** la evaluación principal (41 escenarios puntuados por ingenieros, Fig. 8) compara variantes del sistema y puntuaciones de ingenieros de 1 y 2 años de experiencia, pero no describe cómo se puntuó ni quiénes son esos ingenieros. Q06 = 1 por las variantes del sistema (con «Límite:»); Q07 = 0 porque la medida no está definida, aunque los benchmarks de la Tabla 1 sí lo están.
3. **M12:** el sistema se integró en la aplicación de la empresa (p. 9) y las conclusiones hablan de «practical industrial environments», pero no se informan datos de uso real; la evaluación es con un conjunto de prueba. Se codificó `D` con «Límite:».

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0105.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0105.pdf
