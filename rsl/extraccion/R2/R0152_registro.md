# Registro de la sesión R2 · R0152

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Prompt:** prompt_R2_extraccion_v2.md (v2, SHA-256 091e5d6a6fe881f36c099d740ca226ef334cc8d1d94549f08724686c8fa7505a)
- **Formulario:** formulario_extraccion_v2.md
- **Fecha y hora:** 2026-12-04 06:28 HPS
- **Páginas leídas:** 1-5 (el PDF tiene 5 páginas; incluye tablas, figuras, discusión y limitaciones)
- **Filas escritas:** 42

## Campos difíciles de codificar

1. **F07 / M08:** los datos se capturan en un centro de investigación y formación (CERFAV), no en una empresa; se eligió `No aplica` con «Límite:» (alternativa: `NI`).
2. **M02 / M03:** la evaluación opera sobre transcripciones de habla real de expertos (M02 = `E` con «Límite:»), mientras que el video se captura pero no se procesa en la evaluación (M03 = `D` con «Límite:»).
3. **F10:** el modelo Llama 3.1 70B Instruct se nombra en la nota asociada al diseño inicial (HyDE); el texto no confirma que sea el LLM del pipeline de producción.
