# R0052 · Registro de la codificación a ciegas (R3, tarea 1, prompt v2)

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:28 HPS
- **Páginas leídas:** 1-30 (PDF completo: texto, tablas 1-7 y A1, figuras 1-10, apéndices A y B, limitaciones 7.2, declaraciones y referencias)
- **PDF:** corresponde al registro (título, Applied Sciences 2026, 16, 1969, DOI 10.3390/app16041969); legible y completo.

## Términos buscados para cada `N`

- **M02:** speech, voice, audio, spoken, ASR, Whisper (solo «voice interfaces» en la revisión de literatura, p. 4, y «spoken» en el título de la ref. 10).
- **M03:** image, video, camera, visual, vision (solo «image data» y «vision data» como usos de otros trabajos, p. 2; «visualization» del panel, pp. 12 y 23).
- **M06:** noise, noisy, SNR, acoustic, sound, environment («noise occurrence/generation» es un tipo de falla, pp. 9, 12, 17, 21; «noisy» califica los textos, p. 24).
- **M11:** transfer, training, novice, apprentice, learner, new employee, onboarding («transfer learning», «cross-domain transfer» y entrenamiento de modelos; ninguna transferencia a personas).

## Ítems difíciles

1. **M05 (E con «Límite:»):** dos expertos revisan y corrigen las anotaciones generadas por GPT-4 y se informa el resultado solo de forma cualitativa («most… were consistent», correcciones en casos ambiguos); la revisión sirve para la verdad de referencia, no revisa la salida de BART, T5 o Qwen. Alternativa: D.
2. **Q09 (0):** la validación experta se justifica contra los errores de GPT-4, no contra el sesgo del investigador; no hay examen del papel del autor (autor único que evalúa su propio sistema).
3. **M09 y M12 (D):** el sistema se despliega en las instalaciones y en CPU y se dice que funciona «smoothly», pero no se afirma funcionamiento sin conexión (el resumen habla de un modelo de despliegue en la nube) ni hay datos de usuarios reales en su puesto.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0052.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0052.pdf
