# Registro de búsquedas y deduplicación: 01/11/2026 (PRISMA-S)

Protocolo registrado: https://osf.io/usf8a/ (DOI 10.17605/OSF.IO/USF8A), aprobado el 01/11/2026 a las 00:24; la exportación SC-01 se guardó a las 08:27 (fecha del archivo), después del registro. Los archivos están en `03_LITERATURA/05_RSL_PRISMA/exportaciones/`.

**Quién buscó:** Scopus, el tesista con su acceso UNMSM; IEEE, ACM, LA Referencia, ALICIA y los estudios conocidos, el orquestador (IA, Claude Opus 5.5), supervisado por el tesista. «R2» designa solo al revisor IA del cribado.

## Corridas

| ID | Base | Quién | Filtros aplicados realmente | Resultados | Exportados | Archivo |
|---|---|---|---|---|---|---|
| SC-01 | Scopus | Tesista (acceso UNMSM) | En la cadena: PUBYEAR > 2015; tipos ar y cp; inglés, español y portugués | 273 | 273 (todos con resumen) | `SC-01_20261101.ris` |
| WS-01 | Web of Science CC | — | **No ejecutada** (modificación 1 del protocolo) | — | — | — |
| IE-01 | IEEE Xplore | Orquestador (IA, Claude Opus 5.5), supervisado por el tesista; interfaz pública | Command Search (All Metadata); años 2016–2026; Conferences + Journals | 143 | 143 (todos con resumen) | `IE-01_20261101.ris` |
| AC-01 | ACM Digital Library | Orquestador (IA, Claude Opus 5.5), supervisado por el tesista; Basic Edition | `Abstract:(…)`; E-Publication Date 2016–2026; **sin filtro de tipo de documento** (la Basic Edition no lo permite; IC4 se aplica en el cribado; precisión 3) | 30 | 30 (todos con resumen) | `AC-01_20261101.ris` (+ `_csl.json`) |
| LR-01 | LA Referencia | Orquestador (IA, Claude Opus 5.5), supervisado por el tesista; API VuFind | AllFields; publishDate 2016–2026 | 79 (98 sin filtro de años) | 79 (77 con campo de resumen en la exportación) | `LR-01_20261101.ris` (+ `_api.json`) |
| AL-01 | ALICIA | Orquestador (IA, Claude Opus 5.5), supervisado por el tesista | **No ejecutada** (modificación 2): error del servidor en la web y en la API; en el reintento de las 13:57, la búsqueda da HTTP 500 y la API, HTTP 400 | — | — | entra en la actualización (fase 9) si se restablece |

**Notas de ejecución**
- **Web of Science:** la UNMSM no tiene acceso. Su biblioteca informa que está «suspendido temporalmente». El tesista lo comprobó y escribió a la biblioteca. Queda documentado como modificación 1 en el protocolo, sección 9.
- **IEEE Xplore:** la descarga de «Results» exige iniciar sesión. Se usó la descarga «Citations» (RIS, Citation and Abstract) en dos páginas, de 100 y 43 registros. Se ejecutó la cadena del Apéndice A del protocolo; la URL de la búsqueda no se guardó [VERIFICAR: URL exacta de IE-01].
- **ACM:** la Basic Edition no exporta resultados. Se usaron los metadatos CSL-JSON que entrega el propio ACM (`POST /action/exportCiteProcCitation`, un *endpoint* interno que puede cambiar sin aviso) y se convirtieron a RIS con `_HARNESS/herramientas/rsl/csl_a_ris.py`. La URL exacta de la consulta está en el campo «query_url» de `AC-01_20261101_csl.json`.
- **LA Referencia:** se consultó con `_HARNESS/herramientas/rsl/buscar_lareferencia.py`. De sus registros, 9 son de Perú, y LA Referencia los recoge de ALICIA, que es su nodo peruano. Esto cubre ALICIA en parte (modificación 2 del protocolo).
- **Años:** 6 registros de Scopus tienen año 2027. Son artículos publicados en línea antes de su número impreso. Se mantienen y se deciden en el cribado (IC3).

## Deduplicación (paso 3)

Herramienta: `_HARNESS/herramientas/rsl/deduplicar.py`. Se une un registro con otro cuando comparten el DOI normalizado o el título normalizado. Los títulos casi iguales (similitud ≥ 0,93) no se unen automáticamente: se listan para que R1 decida.

*Estado antes de añadir los estudios conocidos (OT-01); el flujo final está más abajo.*

| Concepto | n |
|---|---|
| Registros exportados (Scopus 273 + IEEE 143 + ACM 30 + LA Referencia 79) | 525 |
| Duplicados internos (Scopus 3, LA Referencia 5) | 8 |
| Registros presentes en más de una base | 61 |
| **Duplicados eliminados** | **69** |
| **Registros únicos** (antes de OT-01) | **456** (452 con resumen) |

**Por base:**
- solo Scopus: 209;
- solo IEEE: 87;
- solo LA Referencia: 74;
- solo ACM: 25;
- Scopus e IEEE: 56;
- Scopus y ACM: 5.

**Posible duplicado revisado:** R0393 y R0394 son dos sílabos del mismo curso en semestres distintos (202101 y 202102). No son el mismo registro, así que se mantienen separados. Lo propuso el orquestador; como el procedimiento asigna esta decisión a R1, R1 la confirmó como suya: separados (lo confirmó R1, 04/12/2026). No es una decisión de elegibilidad.

Salidas:
- `RSL_unicos_20261101.ris` (para importar en Zotero);
- `RSL_unicos_20261101.csv` (para el cribado, con resumen);
- `RSL_dedup_20261101.json` (conteos);
- la hoja «Registros recuperados» del libro Excel.

## Validación de la búsqueda (protocolo: tres estudios conocidos)

| Estudio | ¿Recuperado? | Detalle |
|---|---|---|
| Alsayegh et al. (2026), *Procedia Computer Science* | Sí | R0028, en Scopus |
| Finkel y Wurster (2026), actas de HICSS | No | Sí se recuperó otro trabajo del mismo autor: Finkel (2026), *Computers*, 10.3390/computers15050305 (R0114) |
| Badrinarayanan (2026), *IJISAE* | No | — |

Esta tabla es la **validación** de la búsqueda (¿la cadena recupera los estudios conocidos?). La incorporación de los no indexados como registros es otra cosa: es una **vía adicional** (modificación 3).

**Comprobación (01/11/2026).** El tesista buscó en Scopus `DOI(10.24251/hicss.2026.567) OR DOI(10.5281/zenodo.20583601)` y obtuvo **0 resultados**. Ninguno de los dos estudios está indexado en Scopus, y en IEEE, ACM y LA Referencia tampoco aparecieron. Además, los dos cumplen los tres bloques de la cadena (B1 ∧ B2 ∧ B3) en su título y su resumen: lo comprueba `_HARNESS/herramientas/rsl/comprobar_validacion.py` sobre `OT-01_20261101_meta.json` (resultado en `OT-01_20261101_validacion.json`). Por lo tanto, el fallo es de **cobertura de las bases y no de la cadena**: el único estudio indexado (Alsayegh) sí se recuperó.

**Modificación 3 del protocolo.** Los dos estudios se añaden como **registros identificados por otras vías: estudios conocidos**, porque se hallaron en la exploración del Lab 1 del 31/10/2026.
- Archivo: `OT-01_20261101.ris`, generado con `_HARNESS/herramientas/rsl/registros_conocidos.py`.
- Metadatos: Crossref y DataCite. Resumen: OpenAlex y DataCite.
- El hallazgo se declara como limitación: la literatura de actas de congreso, como HICSS, y la de revistas no indexadas queda fuera de Scopus.

## Flujo PRISMA tras la deduplicación

| Concepto | n |
|---|---|
| Identificados en bases de datos (Scopus 273, IEEE 143, ACM 30) | 446 |
| Identificados por otras vías (LA Referencia 79, estudios conocidos 2) | 81 |
| Duplicados eliminados (69 por `deduplicar.py` + 1 confirmado por R1) | 70 |
| **Registros para el cribado por título y resumen** | **457** (441 con resumen propio) |

**Duplicado confirmado por R1 (01/11/2026).** R0455 y R0456 son la misma tesis doctoral: mismo autor y año, resumen idéntico (3700 caracteres), en dos repositorios (TDX y UAB DDD). `deduplicar.py` no los unió porque el título de R0456 está truncado («AI with care»). R1 confirmó que es un duplicado; es una decisión sobre los datos, no de elegibilidad. Se conserva R0455, con el título completo. R0456 sigue en la hoja con la nota «Duplicado de R0455 (confirmado por R1); no se criba», queda fuera de los conteos y del kappa, y **no se renumera ningún ID**. Capa: `cribado/correcciones_metadatos.json` (`duplicado_de`).

«Con resumen propio» significa, en todo este registro, con un resumen real de la obra tras la capa de correcciones. No cuentan los registros vacíos, los textos que no son un resumen («184 p.», «ilustraciones…») ni los 12 registros de LA Referencia (R0413–R0421 y R0425–R0427) cuyo campo de resumen describe la serie editorial y no la obra: estos llevan la nota «[Nota de revisión: el campo de resumen describe la serie editorial, no la obra.]», que ven igual R1 (en la hoja) y R2 (en su lote). La cifra oficial es **441 de 457** registros cribados (442 de 458 si se cuenta el duplicado R0456), sobre `RSL_unicos_20261101_revisado.csv`. Antes de esta precisión, la cifra era 454 de 458.

**Decisión del tesista (01/11/2026; modificación 4 del protocolo).** Se mantiene el periodo registrado, 2016–2026, y la síntesis separa dos grupos: 2022–2026 (era generativa, foco) y 2016–2021 (contexto). No cambia la elegibilidad, pero sí el plan de síntesis registrado, así que se declara como modificación (sección 8 y sección 9 del protocolo). Se fijó después de la búsqueda y de conocer la distribución por año, antes del cribado de R1; las decisiones de R2 existían, pero no se consultaron. En los 457 registros cribados hay 410 de 2022–2027 (6 de ellos de 2027), 47 de 2016–2021 y ninguno sin año (con el duplicado R0456, de 2023: 411 y 47 en 458).

## Control de calidad de los registros antes del cribado (01/11/2026)

R1 detectó que el resumen de R0001 empezaba a mitad de frase. A raíz de eso se auditaron los 458 registros con `_HARNESS/herramientas/rsl/auditar_resumenes.py`, buscando:
- resúmenes que empiezan a mitad de frase, desordenados, truncados, cortos o vacíos;
- etiquetas HTML y errores de codificación;
- traducciones incompletas o con texto en inglés.

La mayoría de los avisos eran falsos positivos (resúmenes que empiezan con «With…» o «While…», o que terminan con el copyright). Los problemas reales se corrigieron en una **capa documentada**: las exportaciones originales no se modifican.
- Correcciones: `cribado/correcciones_resumenes.json`.
- Registros revisados: `RSL_unicos_20261101_revisado.csv`, generado con `revisar_registros.py`.

| Registro | Problema | Corrección |
|---|---|---|
| R0001 | Scopus entregó las dos partes del resumen en orden invertido | Se reordenaron, sin cambiar el texto |
| R0390 | LA Referencia sin resumen | Resumen de OpenAlex (W7124445446)¹ |
| R0400 | «Resumen basado en el de la publicación.» | Resumen de OpenAlex (W2809139130)¹ |
| R0403 | Solo «Tesis doctoral con mención internacional…» | Resumen del repositorio (hdl 10651/70371) |
| R0388, R0391, R0433, R0435 | Sin resumen, o con un texto que no es resumen («184 p.», «ilustraciones…») | Sin resumen disponible en OpenAlex ni en el repositorio; se deciden solo con el título |
| R0386 | El original es bilingüe y la traducción conservaba la parte en inglés | En español se muestra solo la parte en español |
| R0422 | Etiqueta `<br />` | Eliminada |

La capa `cribado/correcciones_resumenes.json` tiene 8 entradas: 4 resúmenes recuperados o reordenados (R0001, R0390, R0400, R0403) y 4 registros marcados sin resumen (R0388, R0391, R0433, R0435). R0386 se corrigió en la traducción (`traduccion/ES_correcciones.jsonl`) y R0422, en la limpieza de HTML de `revisar_registros.py`.

¹ Criterio de identidad con OpenAlex: título normalizado idéntico y mismo primer autor (comprobado el 01/11/2026 en la API de OpenAlex). El año coincide en R0400 (2018); en R0390 difiere en uno (2025 en LA Referencia, 2026 en OpenAlex).

**Tipo de documento legible.** La hoja mostraba códigos RIS (CONF, JOUR, GEN). Se reemplazaron por el tipo de la base de origen: Ponencia 250, Artículo 147, Tesis de maestría 22, Tesis doctoral 20, Capítulo de libro 11, Libro 5, Informe 3. Así se puede aplicar IC4 sin abrir cada registro.

**Paridad entre revisores.** R2 había cribado con la información anterior. Volvió a cribar, con el mismo *prompt* fijo, los **77 registros** que cambiaron: los de LA Referencia, los de otras vías y los corregidos. Su decisión o código cambió en 5. La versión final de R2 es `R2_cribado_TR_20261101_v2.csv`; la versión 1 se conserva como respaldo. R1 tenía 6 decisiones (R0001–R0006) y se pasaron a la hoja nueva sin cambios.

**Doble chequeo de todos los campos (01/11/2026).** Se revisaron todos los campos de las 458 filas con `_HARNESS/herramientas/rsl/auditar_hoja.py`; el detalle está en `cribado/auditoria_hoja.json`.
- **Integridad:** la hoja y el CSV revisado coinciden en cantidad, orden e ID. No hay IDs repetidos ni filas vacías.
- **Títulos:** 5 están todo en mayúsculas porque así vienen de la fuente; es solo estético. R0114 termina con un símbolo de nota, también de la fuente. R0414 se titula «Preface» y es material preliminar real (no es un error de los datos).
- **Títulos en español:** los 36 avisos se revisaron a mano y todos eran falsos positivos. Son plurales de siglas (LLMs → LLM) y equivalencias correctas (FMEA → AMFE, GDP → PIB, NLP → PLN, WHS → SST). R0407 ya es bilingüe en el original.
- **Resúmenes en español:** 7 avisos, todos revisados: 5 de cifras, que son correctos porque corresponden a la notación española (10,000 → 10 000; 6.7 billion → 6700 millones); 1 de longitud (R0386, el original bilingüe, ver la tabla anterior) y 1 de texto en inglés (R0444), que es un falso positivo: el texto señalado está en español.
- **Año, tipo y fuente:** sin problemas.
- **Deduplicación, uniones:** los 58 avisos de «primer autor distinto» eran diferencias de formato (Scopus «Ye, L.» frente a IEEE «L. Ye»). La comprobación por apellido no encontró ninguna unión errónea. R0120 se unió por DOI aunque una copia de IEEE tiene una errata en el título («a bembly»); se muestra el título correcto de Scopus. R0147 tiene 2025 y 2026 según la base (en línea frente a impresa); se usa el de Scopus.
- **Deduplicación, posibles duplicados:** R0017 y R0158 son trabajos distintos de los mismos autores (2026 y 2025, con títulos distintos). R0393 y R0394 son sílabos de dos semestres. Todos se mantienen separados.

**Resultado:** no quedan errores en los campos.

## Cribado por título y resumen (paso 4)

- **R2:** criba los 458 registros antes que R1, con el *prompt* fijo `prompt_R2_cribado.md`, en 5 lotes (`cribado/R2/`). Por paridad, vuelve a cribar con el mismo *prompt* los registros cuya información visible cambió después: 77 en la v2 y 13 en el lote `lote_paridad_20261101.md` (R0458, por la fuente corregida, y los 12 con la nota de la serie editorial). Este último recribado se hizo en una sesión aislada, con el mismo *prompt*, el 01/11/2026 (13 de 13 con formato válido), y está consolidado en `R2_cribado_TR_20261101_v3.csv`, la versión vigente de R2.
- **Apoyo de traducción para R1:** el título y el resumen se muestran en el original y, al lado, en una traducción al español hecha con IA (Claude Opus 5.5, con el *prompt* fijo `prompt_traduccion_ES.md`; 458 de 458 traducidos). El traductor no recibió los criterios ni las decisiones de R2. R1 decide con el original a la vista. Se declara en el informe (PRISMA 2020, ítem 8). Una muestra de 20 traducciones (semilla 20261101) la verificó `verificador-evidencia`: 19 fieles; en R0378, «respondents (LLM providers)» se había traducido como «encuestados» y se corrigió a «los proveedores que responden» (`traduccion/ES_correcciones.jsonl`). R2 no ve la traducción, así que no hace falta recribar.
- **R1:** criba de forma independiente en `03_LITERATURA/05_RSL_PRISMA/cribado/CUADROS_JHUNIOR_Cribado_TR_R1.xlsx`, sin abrir la carpeta `R2`.
- **Después:** kappa (plan preespecificado en `_HARNESS/PROCEDIMIENTO_RSL.md`, fase 5); en título y resumen no se reconcilia: pasa a texto completo todo registro que R1 o R2 marquen Incluir o Dudoso. Las decisiones se pasan al libro de búsqueda.
