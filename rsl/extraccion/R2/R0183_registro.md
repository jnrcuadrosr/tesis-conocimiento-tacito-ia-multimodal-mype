# Registro de la sesión R2 · R0183

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:27 HPS
- **Prompt:** prompt_R2_extraccion_v2.md (v2)
- **Páginas leídas:** 1-6 (texto completo, figuras 1 y 2 y referencias)

## Campos difíciles de codificar

1. **F09 / M02-M03:** el sistema planificado captura voz y video, pero las pruebas solo usan documentos PDF y fotos del producto; se listan las cuatro modalidades en F09 y se distingue en la matriz (voz `D`, imagen `E` con «Límite:»).
2. **F11 / M05:** la revisión y liberación por el ingeniero es parte del diseño (fig. 1); en las pruebas no se dice quién puntúa las instrucciones, por eso M05 = `D` con «Límite:».
3. **F03:** la afiliación solo indica la universidad y la ciudad, sin país; se dejó `NI` para no usar conocimiento externo.
