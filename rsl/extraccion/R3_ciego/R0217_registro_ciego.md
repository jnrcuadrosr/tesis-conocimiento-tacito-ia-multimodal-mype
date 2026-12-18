# R0217 · Registro de la sesión ciega (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code (subagente) con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:30 (hora local del sistema)
- **Instrucciones:** Task 1 de `prompt_R3_extraccion_v2.md` (v2), copia literal en el scratchpad
- **Páginas leídas:** 1-32 (todas las del PDF: portada, declaración CRediT, artículo pp. 3-30 = «Page 1-28 of 28», declaración de intereses p. 31, highlights p. 32). Las páginas citadas son las del archivo (página del archivo = página del manuscrito + 2).
- **Comprobación del registro:** el título del PDF coincide con el de la línea del registro; PDF legible y completo.

## Términos buscados para cada `N`

| Columna | Términos buscados | Resultado |
|---|---|---|
| M02 | speech, voice, audio, spoken, ASR, Whisper | Solo «voice recordings» como formato posible del texto industrial (p. 4) y un sistema de voz de otros autores en el estado del arte (p. 6); el estudio no captura ni procesa habla |
| M03 | image, video, camera, visual, vision | Solo «visualization», «visualize» (BERTViz, gráficos) e «image captions» (corpus STS, p. 26); no hay imágenes ni video como entrada |
| M06 | noise, noisy, SNR, acoustic, sound, environment | «noise»/«noisy» se refieren al texto (texto ruidoso; ruido inducido por TSDAE, p. 8); nada acústico |
| M08 | SME, small, micro, medium, employees, workers, company size | «SMALL LEAK» en registros de ejemplo (p. 21); Fives Group descrito como grupo industrial (p. 4); no se declara tamaño de empresa |
| M09 | offline, edge, on-device, local, cloud, API, internet, connectivity | «cloud computing» (p. 3) y la aplicación alojada en «private industrial cloud» (p. 26); entrenamiento también en CPU (p. 17); sin afirmación sobre funcionamiento sin conexión |
| M10 | time, cost, effort, minutes, hours, workload | Tiempo de entrenamiento en minutos (Tablas 5 y 10, pp. 17 y 22: costo de cómputo); columna «Cost» del dataset (costo de mantenimiento, p. 15); afirmaciones sin datos sobre el tiempo de la normalización manual (pp. 3, 5, 16) |

## Ítems difíciles (máx. 3)

1. **M05 (E con «Límite:»):** especialistas de mantenimiento etiquetan como TP/FP los casos recuperados por el sistema y la precisión se informa; es la revisión experta de la salida, pero funciona como etiquetado para la métrica, no como validación del conocimiento capturado. No se dice cuántos especialistas ni quiénes.
2. **Q06 (1 con «Límite:»):** el comparador son variantes del propio pipeline (BERT afinado con TSDAE, SimCSE o CT; mismo modelo base, mismas consultas y datos); no hay una línea base sin afinar ni una búsqueda por palabras clave.
3. **M10 (N):** el estudio afirma que la normalización manual es costosa en tiempo, pero solo mide el tiempo de entrenamiento (cómputo), que el formulario excluye.

## Archivos abiertos

- `<temporal>/r3t1v2.md`
- `<temporal>/blk/R0217.md`
- `<repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md`
- `<repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0217.pdf`
