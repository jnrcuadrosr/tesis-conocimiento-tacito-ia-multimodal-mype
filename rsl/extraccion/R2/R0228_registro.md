# Registro de la sesión R2 · R0228

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code (subagente) con la herramienta de lectura de archivos
- **Prompt:** prompt_R2_extraccion_v2.md (v2, SHA-256 091e5d6a6fe881f36c099d740ca226ef334cc8d1d94549f08724686c8fa7505a)
- **Formulario:** formulario_extraccion_v2.md
- **Fecha y hora:** 2026-12-04 06:30 HPS
- **Páginas leídas:** 1-6; 7-11 (11 páginas del archivo; páginas 92-102 de las actas)

## Campos difíciles de codificar

1. **F15 / M12:** los autores dicen que el sistema se evaluó en «two real-world industrial settings», pero no describen a los usuarios ni el lugar de la evaluación (se habla de «experimentation task»). Se codificó `Artificial` y M12 = `D`, ambos con «Límite:».
2. **M02:** el escenario de bin-picking habla de «voice commands» y la NLU recibe órdenes de voz transcritas, pero no se describe la grabación ni el reconocimiento de voz usado en la evaluación. Se codificó `E` con «Límite:».
3. **F18 / M10:** el tiempo de revisión del experto («has not exceeded 5 hours») se informa sin método de medición. Se codificó como medido (`Sí` / `E`) con «Límite:».
