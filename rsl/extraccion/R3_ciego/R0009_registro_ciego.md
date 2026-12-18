# R0009 · Registro de la codificación a ciegas (R3, tarea 1, prompt v2)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:27 (hora local del sistema, HPS)
- **Páginas leídas:** pp. 1-6 del PDF (texto completo: cuerpo, tablas 1-5, figuras 1-2, nota al pie, conclusiones, agradecimientos, declaración de uso de IA y referencias). El PDF corresponde al registro (mismo título, año 2026, Procedia CIRP, DOI 10.1016/j.procir.2026.03.191).

## Términos buscados para cada `N`

| Columna | Términos buscados | Resultado |
|---|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper | Sin apariciones |
| M03 | image, video, camera, visual, vision | Sin apariciones |
| M06 | noise, noisy, SNR, acoustic, sound, environment | Solo «environment» en sentido de entorno de producción, no acústico |
| M08 | SME, small, micro, medium, employees, workers, company size | Solo «skilled workers» (escasez de mano de obra); ningún tamaño de empresa |
| M10 | time, cost, effort, minutes, hours, workload | «effort»/«time» solo para métodos de optimización de LLM y latencia de respuesta (3,33-9,05 s), no para el esfuerzo de documentar |

## Puntos difíciles de codificar

1. **M04 (E con «Límite:»):** el modelo generativo (LLaMA 3.1-8B) produce respuestas evaluadas con Faithfulness (p. 5, Tabla 5), y esas conversaciones son las que se guardan como conocimiento; pero lo evaluado es la respuesta, no una tarjeta de conocimiento estructurada en sí.
2. **M05 (D con «Límite:»):** el diseño prevé que el usuario valide o anule las decisiones del sistema y marque la utilidad; en la evaluación la utilidad se marcó «to simulate real usage» (p. 5) sin decir quién, y no intervienen expertos del dominio con resultados de su revisión.
3. **M07 (D con «Límite:»):** el estudio solo menciona el potencial multilingüe de los LLM en la motivación (p. 1); las consultas de la evaluación (p. 5) están en inglés y no se declara el idioma del conocimiento. Dudoso entre D y N.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0009.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0009.pdf
