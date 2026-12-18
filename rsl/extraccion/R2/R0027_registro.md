# R0027 · Registro de la sesión de R2

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code (subagente) con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:25 (hora del sistema)
- **Prompt:** `prompt_R2_extraccion_v2.md` (v2); formulario `formulario_extraccion_v2.md`
- **Páginas leídas:** 1-6 (todo el PDF, incluidas Tabla 1, Figs. 1-5, conclusión y referencias)

## Campos difíciles de codificar

1. **F11 / M05:** el Workflow3 (Human-in-the-Loop) incluye selección humana entre candidatos y se informa su exactitud (88.57%), pero no se dice que la persona sea experta del dominio; codificado `Sí` / `E` con «Límite:».
2. **F08:** «tacit knowledge» aparece solo en la conclusión, mientras los datos evaluados son reglas de normas ISO/ASME y literatura; se incluyó `Tácito` con «Límite:».
3. **Q06:** el Workflow1 se declara línea base en el mismo conjunto, pero no se describen sus componentes (p. ej., si incluye RAG); puntuado 1 con «Límite:».
