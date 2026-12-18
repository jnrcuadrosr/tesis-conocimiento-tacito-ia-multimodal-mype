# Registro de sesión R2 · R0052

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:25 HPS
- **Prompt:** `prompt_R2_extraccion_v2.md` (v2); formulario `formulario_extraccion_v2.md`
- **Páginas leídas:** 1-10; 11-20; 21-30 (texto completo, con tablas, figuras, apéndices A y B, limitaciones y referencias)
- **Filas escritas:** 42

## Campos difíciles de codificar

1. **F07 (tamaño):** el estudio no clasifica la empresa con una categoría formal; solo la describe como «a major automotive parts manufacturer». Se codificó `Grande` con «Límite:»; la alternativa era `NI`.
2. **F12 (sin conexión):** la información se contradice. La inferencia con BART se despliega on-premise en CPU, pero los datos se construyen con la API de GPT-4 y el resumen habla de un «cloud-based deployment model». Se codificó `No` con «Límite:», según la regla 10.
3. **M05 (validación por el experto):** los expertos revisan y corrigen la salida de GPT-4, que forma la verdad de referencia, y solo informan el resultado de forma cualitativa («Most … consistent»). Se codificó `E` con «Límite:»; la alternativa era `D`.
