# R2, texto completo: tanda 1 (lotes 01–06, 18 textos en disco)

- **Fecha:** 02/12/2026 (UTC−5). **Modelo:** Claude Opus 5.5 (`claude-opus-5-5`). **Interfaz:** subagentes de Claude Code, uno por lote, en paralelo y sin contexto compartido; lectura de PDF por rangos de hasta 20 páginas.
- **Prompt:** `fuente/lab06/prompt_R2_texto_completo_v2.md` (precisión 6, en OSF desde el 02/12/2026).
- **Lotes:** `lotes/lote_TC_01.md` … `lote_TC_06.md` (commit 31c4e84, generados con `analisis/lote_TC.py`, que comprueba el SHA-256 de cada PDF contra `manifiesto_TC.csv`): 3 lotes de 5 artículos o ponencias y 3 tesis, una por sesión. R0173 quedó fuera: su PDF no corresponde al registro.
- **Lo que leyó cada sesión:** solo el *prompt*, su lote y sus PDF; sin web, sin hojas de R1, sin decisiones de título y resumen.
- **Unión:** `R2_TC_tanda1.csv`, con `analisis/unir_TC.py`: 18 filas, formato válido, en el orden de los lotes. Problema de PDF: R0196 (el título del PDF no coincide con el registro); se vuelve a conseguir y lo criba R2 de nuevo.
- **Orden:** R2 criba antes de la 4.ª actualización de OSF (modificaciones 10–13), porque su tarea no cambia; R1 no verifica hasta que esté aprobada.
