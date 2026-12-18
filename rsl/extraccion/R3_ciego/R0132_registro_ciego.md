# R0132 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:28 HPS
- **Páginas leídas:** 1-13 (todas; en dos tramos: 1-7 y 8-13), con figuras, tablas, conclusiones y referencias. El PDF corresponde al registro (título, revista y año coinciden).

## Términos buscados para cada `N`

- **M02:** speech, voice, audio, spoken, ASR, Whisper (ninguno aparece; la interacción es por texto en una GUI).
- **M03:** image, video, camera, visual, vision («visual» solo en referencias y en el título de una referencia; las fotos de la Fig. 6 no son datos procesados).
- **M06:** noise, noisy, SNR, acoustic, sound, environment («environment» y «environmental conditions» solo en sentido de entorno industrial o de condiciones de doblado, no de ruido).
- **M07:** language, English, Spanish, German, Chinese, multilingual, idioma del país del caso (Estados Unidos: inglés). «language» solo en «Large Language Models» y «natural language processing»; ningún idioma declarado.
- **M08:** SME, small, micro, medium, employees, workers, company size («SME» solo en el nombre del congreso «SME North American Manufacturing Research Conference»; «small» solo en «small-scale evaluation»).

## Ítems difíciles

1. **Q06:** la única comparación es la puntuación de confianza del LLM agéntico con y sin la GNN (0,84 → 0,86, p. 12); no hay comparador humano ni medida del tiempo de preparación pese a la afirmación del resumen. Se puntuó 1 con «Límite:».
2. **M12:** el GUI se usa con el equipo de ingeniería de CI en planta durante 2 meses (p. 10), pero la GNN se evalúa sobre datos fuera de la planta y el despliegue en producción figura como trabajo futuro (p. 13). Se codificó `E` con «Límite:».
3. **M05:** hay sesiones de revisión con expertos de CI (p. 12) y comparación con el cambio del experto (Fig. 13), pero sus resultados solo se describen de forma cualitativa («consistent agreement»). Se codificó `E` con «Límite:».

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0132.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0132.pdf
