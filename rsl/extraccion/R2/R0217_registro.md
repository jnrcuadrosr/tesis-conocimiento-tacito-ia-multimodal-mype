# Registro de la sesión R2 · R0217

- **Modelo:** claude-opus-5-5
- **Interfaz:** Claude Code, subagente con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:29 HPS
- **Prompt:** `prompt_R2_extraccion_v2.md` (v2, SHA-256 091e5d6a6fe881f36c099d740ca226ef334cc8d1d94549f08724686c8fa7505a); formulario `formulario_extraccion_v2.md`
- **Páginas leídas:** 1-10; 11-20; 21-30; 31-32 (PDF completo, 32 páginas: portada, declaración CRediT, artículo pp. 1-28 del manuscrito = pp. 3-30 del archivo, declaración de intereses y highlights)

## Campos difíciles de codificar

1. **F11 / M05:** los especialistas de mantenimiento etiquetan la relevancia (TP/FP) de los casos recuperados, de donde sale la precisión; se codificó `Sí` / `E` con «Límite:», porque juzgan la salida pero no corrigen el conocimiento capturado.
2. **F13 / M07:** el sistema desplegado se desarrolló para texto industrial en francés, pero los dos conjuntos evaluados no declaran idioma (ejemplos en inglés); F13 = `Francés` y M07 = `D`, ambos con «Límite:».
3. **F12 / M09:** la aplicación desplegada está en una «private industrial cloud», mientras que los modelos se ajustan en GPU o CPU propias; F12 = `No` y M09 = `D`, con «Límite:».
