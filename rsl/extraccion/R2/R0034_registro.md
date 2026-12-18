# Registro de la sesión R2 · R0034

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code (subagente) con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:25 HPS
- **Prompt:** prompt_R2_extraccion_v2.md (v2); formulario_extraccion_v2.md
- **Páginas leídas:** 1-8 (PDF completo, 8 páginas)

## Campos difíciles de codificar

1. **M04 (IA generativa):** el LLM genera respuestas diagnósticas que se evalúan, pero la base de conocimiento estructurada la producen manualmente dos investigadores; se codificó `E` con «Límite:».
2. **M05 / F11 (validación por el experto):** HumanEval es la calificación de dos expertos sobre las respuestas generadas, no sobre el conocimiento capturado; se codificó `E` / `Sí` con «Límite:».
3. **F13 / M07 (idiomas):** solo se mencionan archivos de conocimiento en inglés y alemán; no se informa en qué idioma están las tareas evaluadas, por lo que M07 quedó en `D` con «Límite:».
