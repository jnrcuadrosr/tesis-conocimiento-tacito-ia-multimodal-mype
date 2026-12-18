# Herramientas de la revisión sistemática (Lab 6)

El procedimiento completo, las definiciones, la convención de nombres y las lecciones aprendidas están en `_HARNESS/PROCEDIMIENTO_RSL.md` (PROC). Este archivo es la referencia de cada script.

Se ejecutan desde la raíz del proyecto, con el entorno `.venv` (`requirements.txt`; versiones exactas en `requirements.lock`). La consola de Windows necesita UTF-8:

```
# Git Bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe _HARNESS/herramientas/rsl/<script> …
# PowerShell
$env:PYTHONIOENCODING = "utf-8"; .venv/Scripts/python.exe _HARNESS/herramientas/rsl/<script> …
```
PROC, «Cómo se ejecutan las herramientas», define las variables `H`, `RSL`, `LABS` y `FECHA` con las que cada fase da su comando literal. Lo que va entre `[ ]` es opcional.

La columna «Fase · paso» usa la misma numeración que PROC.

| Fase · paso | Script | Entrada → salida |
|---|---|---|
| 1 | `buscar_lareferencia.py <exportaciones> <AAAAMMDD>` | API de LA Referencia → `LR-01_<fecha>.ris` + `_api.json`. Hoy escribe sin comprobar si el archivo existe (y `registros_conocidos.py`, igual): nunca con la fecha de una corrida existente (PROC, «Cómo se ejecutan las herramientas»; lote 4 de M1) |
| 1 | `csl_a_ris.py <AC-01_<fecha>_csl.json> <AC-01_<fecha>.ris>` | CSL-JSON de ACM (envoltorio `{"source", "query_url", "retrieved", "results_shown", "items"}`, PROC fase 1) → RIS. Si la entrada es una cadena JSON, hoy la reescribe: correr sobre una copia hasta M1-36 |
| 1 | `registros_conocidos.py <exportaciones> <AAAAMMDD> <DOI> [<DOI> …]` | DOI → `OT-01_<fecha>.ris` y `OT-01_<fecha>_meta.json` (Crossref o DataCite + OpenAlex) |
| 1 | `comprobar_validacion.py <OT-01_<fecha>_meta.json> [--salida <informe.json>]` | ¿Los estudios de validación cumplen B1 ∧ B2 ∧ B3 en título y resumen? (separa «la cadena no lo encuentra» de «la base no lo indexa»; no decide elegibilidad) → `OT-01_<fecha>_validacion.json` |
| 2 | `deduplicar.py <exportaciones> <AAAAMMDD> [libro.xlsx] [--ids-previos <RSL_unicos_anterior.csv>] [--capa <correcciones_metadatos.json>]` | Aborta si algún ID ya numerado cambiaría de registro (compara con el CSV de la misma fecha, si existe, y con `--ids-previos`); las bases nuevas van al final de `BASES` (PROC, fase 9). Salidas: `*-01_<fecha>.ris` → `RSL_unicos_<fecha>.{csv,ris}`, `RSL_dedup_<fecha>.json`; llena el libro de búsqueda. Hoy lee una sola fecha para todas las bases (PROC, fase 9, «Estado de las herramientas») |
| 3 · 1 | `auditar_resumenes.py <unicos.csv> <carpeta_traduccion> <salida.json>` | avisos de resúmenes con problemas → `cribado/auditoria_resumenes.json`. Si la carpeta de traducción no existe o está vacía, omite los avisos de traducción |
| 3 · 4 | `revisar_registros.py <exportaciones> <AAAAMMDD> <correcciones_resumenes.json> [correcciones_metadatos.json]` | `RSL_unicos_<fecha>_revisado.csv` (tipo legible + correcciones de resúmenes + capa de metadatos). Esquemas de las capas, más abajo |
| 4 · 3b | `auditar_resumenes.py <revisado.csv> <carpeta_traduccion> <salida.json>` | la misma auditoría, ya con la traducción → `cribado/auditoria_resumenes_revisado.json`. Lee solo `ES_lote_*.jsonl` (incluido `ES_lote_correccion.jsonl`) y **no aplica `ES_correcciones.jsonl`**, que la hoja sí muestra: no audita exactamente lo que verá R1 (lote 4 de M1). Un registro sin traducción no da aviso |
| 4 · 4 y 6 | `hoja_cribado.py <revisado.csv> <salida.xlsx> [carpeta_traduccion] [--sobrescribir (--trasladar-de <hoja_anterior.xlsx> \| --sin-trasladar)]` | hoja de cribado de R1, bilingüe si se pasa la traducción. En el paso 4 se escribe primero como `cribado/hoja_pre_R1.xlsx`, sin entregar (PROC, fase 4, pasos 4 y 4b). Aborta si la salida ya existe (salvo `--sobrescribir`, que antes respalda a `<nombre>_respaldo_<AAAAMMDD-HHMM>.xlsx`, fuera de git) o si está abierta en Excel (`~$`). `--sobrescribir` exige `--trasladar-de` (copia Decisión, Criterio y Nota por ID, si los IDs coinciden y no hay filas sin ID con datos) o `--sin-trasladar` (columnas de R1 vacías). Comando literal: PROC, fase 4, paso 6 |
| 4 · 4b | `auditar_hoja.py <hoja.xlsx> <revisado.csv> <exportaciones> <AAAAMMDD> <salida.json>` | doble chequeo de todos los campos y filas → `cribado/auditoria_hoja.json`. Lee las celdas: se corre **solo sobre la hoja sin entregar** (`hoja_pre_R1.xlsx`) o sobre otra copia sin decisiones, nunca sobre la hoja de R1 |
| 4 (siempre) | `estructura_hoja.py <hoja.xlsx>` | hojas, cabecera de «Cribado», validaciones y número de filas; **nunca valores de datos**. Es la única forma en que la IA mira la hoja de R1 mientras R1 criba. Aborta si hay `~$` |
| 4–5 | `validar_formato_R1.py <hoja_R1.xlsx> [--resumen]` | solo los ID y celdas con formato inválido (decisión no permitida, Excluir sin criterio, código inexistente; aviso si hay criterio sin excluir), nunca el valor de las celdas. Sus comprobaciones 2 y 4 (el script las imprime como «R2» y «R4»; no tienen que ver con el revisor R2) dejan deducir si ese ID fue o no Excluir: el tesista lo corre cuando quiera; la IA, **solo al terminar R1**. `--resumen`: cuántas filas tienen decisión, sin desglose. Aborta si hay `~$` o con una opción desconocida |

**Archivos de datos** (en `03_LITERATURA/05_RSL_PRISMA/`; patrones completos en PROC, «Convención de nombres»):
- `exportaciones/`: crudos de cada base, que **no se editan**, más los únicos.
- `cribado/`:
  - la hoja de R1;
  - `R2/`, con los lotes, las decisiones v1, v2 y v3 y sus recribados;
  - `traduccion/`, con los lotes y los JSONL;
  - `correcciones_resumenes.json` (resúmenes) y `correcciones_metadatos.json` (metadatos, notas y duplicados), con los esquemas de abajo;
  - las auditorías y `revision_avisos.json` (veredicto de cada aviso, PROC fase 3, paso 2).

## Formatos

**Esquemas de las capas de corrección** (en `cribado/`; las aplica `revisar_registros.py`, y las exportaciones crudas no se tocan):
- `correcciones_resumenes.json`: `{"Rxxxx": {"resumen": "<texto o vacío>", "fuente": "<de dónde sale>", "motivo": "<por qué>"}}`. Reemplaza el resumen y escribe `nota_resumen` = «<motivo> Fuente: <fuente>». La hoja de R1 muestra esa nota tras el resumen como «[Nota de revisión: …]». Con M1-35 (lote 4 de M1) cada entrada llevará también `doi` y `titulo`, y el script abortará si no coinciden con el registro.
- `correcciones_metadatos.json`: `{"Rxxxx": {<campos>}}`. Toda entrada lleva `fuente_dato` y `motivo` (documentación obligatoria). Campos que se **aplican** al `_revisado.csv`:
  - `titulo`, `anio`, `fuente`, `tipo_doc`: reemplazan el valor (los ven R1 y R2; si cambian, R2 recriba por paridad);
  - `nota_resumen`: se añade a la nota del registro (p. ej., «el campo de resumen describe la serie editorial, no la obra.»); la ven R1 en la hoja y R2 en su lote de paridad;
  - `duplicado_de`: «Rxxxx» del registro que se conserva. Añade la columna `duplicado_de` al CSV y la nota «Duplicado de Rxxxx (confirmado por R1); no se criba.». El registro no se borra ni se renumera, y queda fuera de los conteos y del kappa. `deduplicar.py --capa` escribe la marca en la columna N del libro.
  - Campos de **solo documentación**, que no cambian el CSV: `autores`, `version`.
- `traduccion/ES_correcciones.jsonl`: una línea `{"id", "titulo_es", "resumen_es"}` por traducción corregida; se aplica después de los lotes.
- `revision_avisos.json`: `[{"id": "Rxxxx", "aviso": "<problema>", "veredicto": "corregido" | "falso positivo", "motivo": "<por qué>"}]`, una entrada por aviso de `auditoria_*.json`.

**Lotes y salidas de los revisores:**
- **Lote de R2** (`cribado/R2/lotes/lote_NN.md`, CRLF): un bloque por registro, `### Rxxxx` y, debajo, el título; una línea con año · tipo · fuente; y el resumen ya corregido, con la nota de `correcciones_metadatos.json` si la tiene (p. ej., la de la serie editorial). La nota que documenta una corrección del resumen (motivo y fuente, de `correcciones_resumenes.json`) no va en el lote: solo la ve R1 (PROC, fase 4, «Formatos»). `revisar_registros.py` junta las dos en `nota_resumen`; `preparar_lotes.py` (lote 4 de M1) debe separarlas. El lote no lleva palabras clave (modificación 8).
- **Salida de R2** (`cribado/R2/R2_lote_NN.csv`): cabecera `id,decision,criterio,motivo`, una fila por registro, en el orden del lote. `decision` ∈ {Incluir, Excluir, Dudoso}; `criterio` solo al excluir.
- **Lote de traducción** (`cribado/traduccion/lotes/lote_NN.md`): `### Rxxxx`, `Title:` y `Abstract:`. No lleva criterios ni la pregunta.
- **Salida de la traducción** (`cribado/traduccion/ES_lote_NN.jsonl`): una línea `{"id", "titulo_es", "resumen_es"}` por registro.

**Orden en que se aplican las correcciones:**
1. `deduplicar.py`: exportaciones crudas → `RSL_unicos_<fecha>.csv` (y, con `--capa`, la marca de duplicado en la columna N del libro).
2. `revisar_registros.py`, sobre cada fila de `RSL_unicos_<fecha>.csv`: tipo legible → limpieza de `<br />` → `correcciones_resumenes.json` (resumen y nota) → `correcciones_metadatos.json` (`titulo`, `anio`, `fuente`, `tipo_doc`; la nota se añade; `duplicado_de`) → `RSL_unicos_<fecha>_revisado.csv`.
3. `hoja_cribado.py`, para la traducción: `ES_lote_NN.jsonl` en orden alfabético → `ES_lote_correccion.jsonl` (va después de los numerados por su nombre) → `ES_correcciones.jsonl` (al final). Si un ID aparece en varios, gana el último. `auditar_resumenes.py` todavía no aplica el último (lote 4 de M1).

**Libro de búsqueda:** `deduplicar.py` solo escribe «Registros recuperados» A–L (y N con `--capa`), la columna G de «Registro de ejecucion» (localiza cada fila por el ID de corrida de la columna B) y «Flujo PRISMA» C5–C8 y D5–D7. Las celdas amarillas de «Registro de ejecucion» (fecha, filtros, resultados, exportados y observaciones) las llena a mano quien ejecuta la búsqueda (PROC, fase 1). El resto es plantilla y se edita solo con un script documentado y con respaldo (ver PROC).

**Prompts fijos** (se citan en el informe), en `01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/`:
- `prompt_R2_cribado.md`;
- `prompt_traduccion_ES.md`.

## Prueba de regeneración

Comprueba que las salidas versionadas de las fases 1 (las derivadas, sin red) a 4 salen otra vez, iguales, de los insumos versionados. Se corre después de tocar cualquier script de esta carpeta, en el L4 y el L5 del loop M y antes de una actualización (PROC, fase 9). **Responsable:** `ingeniero-reproducibilidad`. Nunca toca el repositorio ni la hoja de R1.

1. **Copia de los insumos** a una carpeta temporal fuera del repositorio (`<copia>`): `exportaciones/` (crudos y únicos), `cribado/correcciones_resumenes.json`, `cribado/correcciones_metadatos.json`, `cribado/traduccion/` y una copia del libro de búsqueda en la raíz de `<copia>`. La hoja de R1 **no** se copia. Después se **mueven** a `<copia>/referencia/` las salidas que la cadena debe volver a escribir: `RSL_unicos_<fecha>.csv`, `RSL_unicos_<fecha>.ris`, `RSL_dedup_<fecha>.json`, `RSL_unicos_<fecha>_revisado.csv`, `AC-01_<fecha>.ris` y `OT-01_<fecha>_validacion.json`. Así, un paso que no escriba nada no pasa por bueno.
2. **Cadena**, desde la raíz, con `RSL` y `LABS` apuntando a `<copia>`. Cada comando debe terminar con código 0: en Git Bash, `set -e` lo garantiza; en PowerShell, se comprueba `$LASTEXITCODE` después de cada línea.
   ```
   # Git Bash
   set -e
   export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1
   H=_HARNESS/herramientas/rsl; RSL=<copia>; LABS=<copia>; FECHA=20261101
   # PowerShell
   $env:PYTHONIOENCODING = "utf-8"; $env:PYTHONDONTWRITEBYTECODE = "1"
   $H = "_HARNESS/herramientas/rsl"; $RSL = "<copia>"; $LABS = "<copia>"; $FECHA = "20261101"
   # Las dos consolas
   .venv/Scripts/python.exe "$H/csl_a_ris.py" "$RSL/exportaciones/AC-01_${FECHA}_csl.json" "$RSL/exportaciones/AC-01_$FECHA.ris"
   .venv/Scripts/python.exe "$H/comprobar_validacion.py" "$RSL/exportaciones/OT-01_${FECHA}_meta.json" --salida "$RSL/exportaciones/OT-01_${FECHA}_validacion.json"
   .venv/Scripts/python.exe "$H/deduplicar.py" "$RSL/exportaciones" $FECHA "$LABS/CUADROS_JHUNIOR_Lab06_Libro_busqueda.xlsx" --ids-previos "$RSL/referencia/RSL_unicos_$FECHA.csv" --capa "$RSL/cribado/correcciones_metadatos.json"
   .venv/Scripts/python.exe "$H/revisar_registros.py" "$RSL/exportaciones" $FECHA "$RSL/cribado/correcciones_resumenes.json" "$RSL/cribado/correcciones_metadatos.json"
   .venv/Scripts/python.exe "$H/auditar_resumenes.py" "$RSL/exportaciones/RSL_unicos_$FECHA.csv" "$RSL/cribado/traduccion" "$RSL/cribado/auditoria_resumenes.json"
   .venv/Scripts/python.exe "$H/hoja_cribado.py" "$RSL/exportaciones/RSL_unicos_${FECHA}_revisado.csv" "$RSL/cribado/hoja_regen.xlsx" "$RSL/cribado/traduccion"
   .venv/Scripts/python.exe "$H/auditar_hoja.py" "$RSL/cribado/hoja_regen.xlsx" "$RSL/exportaciones/RSL_unicos_${FECHA}_revisado.csv" "$RSL/exportaciones" $FECHA "$RSL/cribado/auditoria_hoja.json"
   ```
   La `auditoria_resumenes.json` versionada del Lab 6 se hizo sobre `RSL_unicos_20261101.csv` con la traducción ya hecha; por eso la prueba la repite así. Los comandos de red de la fase 1 (`buscar_lareferencia.py`, `registros_conocidos.py`) no entran: la respuesta de la API puede cambiar de orden.
3. **Comparación** (hasta que exista `comparar_libro.py`, lote 4 de M1, el comparador es un script propio de solo lectura, que se guarda con el informe):
   - **SHA-256** de las 6 salidas **regeneradas** (en `<copia>/exportaciones/`, con los mismos nombres que las que se movieron a `referencia/`) y de `<copia>/cribado/auditoria_resumenes.json` y `auditoria_hoja.json`, contra los del repositorio. `referencia/` solo sirve para `--ids-previos`: compararla consigo misma pasaría siempre. **Forma canónica:** quitar los CR (en Git Bash, `tr -d '\r'`) de cada salida regenerada y compararla con `git show HEAD:<ruta>` (el índice guarda LF), que no depende de la configuración de git. Alternativa: comparar con la copia de trabajo, que solo vale si `core.autocrlf=true` (en este equipo lo fija el `gitconfig` del sistema, no el repositorio; no hay `.gitattributes`).
   - **El libro**, celda a celda: con openpyxl (`load_workbook`, sin `data_only`, para comparar fórmulas), las mismas 9 hojas y, en cada una, el valor de cada celda hasta el mayor `max_row` × `max_column` de los dos libros. Se compara así porque el `.xlsx` guarda fechas internas y su SHA-256 cambia.
   - **La hoja regenerada**, frente a un valor de referencia (nunca frente a la hoja de R1 ni a una copia derivada de ella): SHA-256 de las filas de las columnas A–H de «Cribado», leídas con `load_workbook(…, read_only=True)` e `iter_rows(min_col=1, max_col=8, values_only=True)`, sumando `repr(fila).encode("utf-8")` de cada fila en orden; se toman los 16 primeros caracteres hexadecimales. **Referencia del Lab 6: `d7793661bdd448da`.** La estructura, con `estructura_hoja.py`.
4. **Pasa si** todo es idéntico, salvo los cambios buscados del lote, que se listan uno por uno en el informe. Si un lote cambia a propósito la hoja o un archivo de referencia, el informe da el valor nuevo y este archivo se actualiza.

**Última corrida:** 05/11/2026 (M1, vuelta 2 del L4 del lote 3, sin cambios en los scripts): rc = 0 en los 7 pasos; los 8 SHA-256 iguales a la copia de trabajo; el libro, 0 diferencias en 36 605 celdas; la hoja A–H, `d7793661bdd448da`.
