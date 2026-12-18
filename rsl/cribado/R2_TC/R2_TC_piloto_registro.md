# R2, texto completo: piloto de calibración (modificación 9)

- **Fecha:** 30/11/2026 (UTC−5), después de la aprobación de la 2.ª actualización de OSF (commit 1bef851).
- **Modelo:** Claude Opus 5.5 (`claude-opus-5-5`, Anthropic).
- **Interfaz:** subagentes de Claude Code, uno por sesión, lanzados en paralelo y sin contexto compartido; leen los PDF con la herramienta de lectura de archivos (rangos de hasta 20 páginas).
- **Prompt:** `01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/prompt_R2_texto_completo.md` v1, sin cambios (commit 123ca69).
- **Lote:** `lotes/lote_TC_piloto.md` (commit 123ca69), repartido en 4 sub-lotes con los bloques copiados tal cual (regla del prompt: hasta 5 artículos o 1 tesis por sesión; el libro R0412, de 86 páginas, va aparte por su extensión):
  - s1: R0129, R0134, R0228, R0250, R0301
  - s2: R0324, R0358, R0409
  - s3: R0412
  - s4: R0389 (tesis doctoral)
- **Lo que leyó cada sesión:** solo el *prompt*, su sub-lote y los PDF de ese sub-lote; sin web, sin hojas de R1, sin decisiones T/R de R2 ni el manifiesto.
- **Mismo texto que R1:** antes de lanzar, el SHA-256 de los 10 PDF coincidió con `texto_completo/manifiesto_TC.csv` y con `texto_completo/piloto_TC.md`.
- **Salidas:** `R2_TC_piloto_s1.csv` … `_s4.csv` y la unión `R2_TC_piloto.csv`, en el orden del lote.
- **Validación de la unión:** 10 de 10 registros, en el orden del lote, sin IDs repetidos; decisiones en {Incluir, Excluir, vacía}; código solo al excluir, dentro de IC1–IC4, EC1–EC4 y EC6; `motivo` de 25 palabras o menos; `evidencia` y `paginas_leidas` no vacías; UTF-8 con LF. 0 problemas de PDF.
- **Páginas:** las de `evidencia` y `paginas_leidas` son las impresas cuando el PDF las trae (R0134, R0228) y las del PDF en los demás casos (en R0389, las del PDF, que van 4 por delante de las impresas desde la introducción).
