# Revisión sistemática: datos abiertos, materiales y scripts

**Revisión:** «Captura del conocimiento tácito y procedimental de expertos con inteligencia artificial en la manufactura y las pequeñas empresas» (*AI-supported capture of experts' tacit and procedural knowledge in manufacturing and small enterprises*).
**Registro:** OSF, https://osf.io/usf8a/ (DOI [10.17605/OSF.IO/USF8A](https://doi.org/10.17605/OSF.IO/USF8A)), 01/11/2026, con cinco actualizaciones aprobadas (09/11, 30/11, 02/12, 02/12 y 04/12/2026).
**Autor:** Kent Jhunior Cuadros Ramos, Maestría en Inteligencia Artificial, Universidad Nacional Mayor de San Marcos (Lima, Perú).
**Fechas:** búsquedas el 01/11/2026; cribado de título y resumen hasta el 15/11/2026; texto completo hasta el 03/12/2026; extracción y síntesis el 04/12/2026.

*English summary.* Open data and materials promised in the registration: search log, screening decisions, extraction sheet, concept matrix and quality scores, every version of the prompts and forms (Amendment 14), and the scripts. Unlike the earlier package, the folders keep the layout of the research repository, so the scripts run as published: `pruebas/prueba_regeneracion.py` (repository root) recomputes the final extraction values, the blind R2–R3 agreement (seeded bootstrap), the coherence checks and the synthesis tables, and checks that they match the versioned files. Data and materials: CC BY 4.0; code: MIT; third-party quotations are not covered (see `../LICENSE`).

## 1. Flujo PRISMA 2020

527 registros identificados (446 en Scopus, IEEE Xplore y ACM DL; 81 por otras vías) → 70 duplicados eliminados → **457 cribados** por título y resumen → 296 excluidos → **161 buscados** en texto completo → 81 no recuperados al cierre del 03/12/2026 → **80 evaluados** → 60 excluidos con su motivo → **20 estudios incluidos**. Diagrama: `materiales/flujo_PRISMA_2020.png` (fuente en draw.io: `flujo_PRISMA_2020.drawio`).

## 2. Qué prometió lo registrado y dónde está

| Lo registrado (campo de OSF) | Dónde |
|---|---|
| «The search log» | `busqueda/` (libro de búsqueda: PICOC, criterios, cadenas literales, registro de ejecución con fechas, filtros y conteos, registros recuperados, solapamiento y flujo); `materiales/registro_busquedas_20261101.md`; `exportaciones/RSL_dedup_20261101.json` (deduplicación) y `OT-01_20261101_validacion.json` (validación con estudios conocidos) |
| «The screening decisions» | Libro de búsqueda, hoja «Registros recuperados» (decisiones de R1 y R2 por registro en título y resumen, y regla de paso); `cribado/R2/` y `cribado/R2_TC/` (decisiones de R2); `cribado/acuerdo/` |
| «The extraction sheet» | `extraccion/final/extraccion_final.csv` y las salidas de cada revisor en `extraccion/` |
| «The concept matrix» | `extraccion/final/matriz_conceptual.csv`; `sintesis/` |
| «The quality scores» | `extraccion/final/calidad.csv` |
| Modificación 14: todas las versiones del formulario y de los *prompts* | `materiales/` (formularios v1 y v2; *prompts* de R2, R3, adjudicación y traducción; instrucciones y aclaraciones para R1) |
| Informe (5.4): *scripts* que recalculan el acuerdo y los cuadros de la síntesis | `../src/rsl/`, `sintesis/sintesis_tablas.py`, `../scripts/analisis_rsl/` |

## 3. Estructura

- `protocolo/`: protocolo vigente en español y en inglés, con las modificaciones 1–14, la corrección de fecha de la modificación 11 y las precisiones 1–7 en su sección final, y el texto de la modificación 14. El protocolo tal como se registró está en OSF.
- `busqueda/`: libro de búsqueda (`.xlsx`).
- `exportaciones/`: resumen de la deduplicación, validación con estudios conocidos y `RSL_unicos_20261101_metadatos.csv` (id, año, autores y duplicado de cada registro único; **derivado**, ver apartado 5). Las exportaciones originales de las bases no se publican.
- `cribado/`: decisiones de R2 en título y resumen (`R2/`, todas las versiones y lotes, y el retest) y en texto completo (`R2_TC/`, por lote, con motivo, evidencia y páginas); capa de corrección de metadatos (`correcciones_metadatos.json`); acuerdo R1–R2 y test–retest de R2 en título y resumen; acuerdo del piloto, reconciliación, verificación de R1, evidencia de EC5 y aporte de R2 en texto completo (`acuerdo/`).
- `texto_completo/`: manifiesto de recuperación (estado, origen y SHA-256 de cada PDF; sin los PDF) y piloto.
- `extraccion/`: salidas de R2, entrada y salidas de R3 (ciego y verificación), adjudicación (paquetes, decisiones y claves de cegamiento A/B), comprobación mecánica de citas, acuerdo, coherencia, datos finales, trazas de cegamiento, mensajes de lanzamiento de cada sesión, sesiones anuladas y piloto con el formulario v1.
- `sintesis/`: síntesis narrativa (`sintesis_RSL.md`), cuadros generados por *script* (`sintesis_tablas.{md,csv}` y `sintesis_tablas.py`) y referencias de los incluidos.
- `materiales/`: *prompts*, formularios, instrucciones, registro de búsquedas y diagrama PRISMA.
- Scripts: `../src/rsl/` (herramientas: búsqueda, deduplicación, hoja de cribado, extracción, acuerdo, coherencia; su referencia está en `../src/rsl/LEEME.md`) y `../scripts/analisis_rsl/` (análisis del cribado: flujo PRISMA, kappa, piloto, aporte de R2).

Diccionario de los archivos finales: `DICCIONARIO_DATOS.md`.

## 4. Qué se regenera desde este repositorio

| Salida | Script | ¿Se regenera aquí? |
|---|---|---|
| `extraccion/final/*` (valores finales, matriz, calidad, robustez, adjudicaciones) | `src/rsl/extraccion_final.py --trabajo --rsl rsl` | Sí, idéntica |
| `extraccion/coherencia/coherencia_final.*` | `src/rsl/extraccion_coherencia.py --final --rsl rsl` | Sí, idéntica |
| `extraccion/acuerdo/*` (acuerdo ciego R2–R3 con IC *bootstrap*, semilla 20261204; sensibilidad sin el piloto; piloto v1; filas corregidas por R3) | `src/rsl/extraccion_acuerdo.py`, `extraccion_correcciones.py` | Sí, idéntica salvo la procedencia de la ejecución (commit y fecha) |
| `sintesis/sintesis_tablas.*` | `rsl/sintesis/sintesis_tablas.py` | Sí, idéntica |
| `extraccion/citas/*` | `src/rsl/extraccion_citas.py` | No: necesita los PDF de los estudios (derechos de autor). Se publica el SHA-256 de cada PDF en el manifiesto |
| Deduplicación, hoja de cribado y auditorías (fases 1–4) | `src/rsl/deduplicar.py`, `revisar_registros.py`, `hoja_cribado.py`… | No: necesitan las exportaciones originales de las bases, con resúmenes de terceros |
| Acuerdos del cribado y flujo PRISMA | `scripts/analisis_rsl/*.py` | No: leen las hojas de cribado de R1, que no se publican, y suponen la estructura del repositorio de la investigación. Se publican para auditar el cálculo |

Todo lo regenerable se comprueba de una vez con `python -I -X utf8 pruebas/prueba_regeneracion.py` desde la raíz (README principal, «Reproducibilidad»).

## 5. Procedencia

- `../procedencia/PROCEDENCIA.csv` da, para cada archivo de `rsl/`, `src/` y `scripts/`, su ruta de origen en el repositorio de la investigación (privado), el commit, el SHA-256 del original y el de la copia, y su tipo:
  - **literal** (409): idéntico al archivo versionado en el commit indicado;
  - **saneada** (230): mensajes de lanzamiento de las sesiones, trazas de cegamiento y registros de sesión de R3 y del adjudicador (también los del piloto y los de las sesiones anuladas). Contenían rutas de la máquina de trabajo; solo se sustituyó el prefijo de cada ruta por `<repo>`, `<temporal>` o `<proyecto>`; nada más cambia;
  - **derivada** (1): `exportaciones/RSL_unicos_20261101_metadatos.csv`, con id, año, autores y duplicado de los 458 registros (457 únicos más R0456, duplicado confirmado por R1), sin títulos ni resúmenes;
  - **modificada** (1): `sintesis/sintesis_tablas.py` lee ese CSV en lugar de las exportaciones con resúmenes. Da los mismos cuadros (lo comprueba la prueba de regeneración).
- `../procedencia/construir_desde_tesis.py` es el *script* que armó estas carpetas desde el repositorio de la investigación; documenta cada paso y solo lo puede ejecutar el autor.
- Las rutas que aparecen dentro de los documentos (p. ej., `03_LITERATURA/…`, `_HARNESS/…`, `fuente/lab06/…`) son las del repositorio de la investigación: `03_LITERATURA/05_RSL_PRISMA/` corresponde aquí a `rsl/`; `_HARNESS/herramientas/rsl/`, a `src/rsl/`; `fuente/lab06/`, a `rsl/protocolo/` y `rsl/materiales/`, y `fuente/lab06/analisis/`, a `scripts/analisis_rsl/`. Lo mismo vale para los documentos de procedimiento que esos textos citan (`PROCEDIMIENTO_RSL.md`, auditorías), que no se publican.

## 6. Uso de IA (declarado según PRISMA 2020, ítem 8)

Todas las tareas de IA usaron el mismo modelo, Claude Opus 5.5 (`claude-opus-5-5`, Anthropic), con *prompts* fijos versionados antes de usarse:
- **R1** es el autor (humano). **R2** es el modelo de IA, declarado como herramienta.
- **Título y resumen:** R1 y R2 cribaron por separado; R2 antes que R1 y sin que R1 viera sus decisiones. Una traducción al español hecha por IA acompañó al original en la hoja de R1.
- **Texto completo:** piloto de 10 con doble cribado independiente; en los 70 restantes evaluados, R2 decidió y R1 verificó cada decisión viendo la de R2 (modificación 10).
- **Extracción, calidad y matriz:** las hicieron R2, R3 y un adjudicador, todos instancias del mismo modelo, **sin verificación humana** (modificación 14). Los valores finales de `extraccion/final/` los fijó la IA.
- La síntesis narrativa (`sintesis/sintesis_RSL.md`) la redactó un agente de IA por delegación del autor, que la leyó; no la verificó campo por campo.
- Los errores de las distintas instancias del mismo modelo pueden estar correlacionados: el acuerdo entre ellas es una cota optimista de la fiabilidad.

## 7. Salvedades

1. **Sin textos completos.** Los PDF de los estudios no se redistribuyen (derechos de autor); el manifiesto da su DOI y el SHA-256 de cada PDF usado.
2. **Sin resúmenes de terceros.** No se incluyen las exportaciones originales de Scopus, IEEE Xplore, ACM y LA Referencia, ni los lotes de entrada de R2, la traducción al español ni la hoja de cribado de R1 en título y resumen, porque reproducen los resúmenes completos de los registros, que no son del autor y que las condiciones de las bases pueden no permitir redistribuir. Las decisiones de R1 y de R2 por registro están en el libro de búsqueda. Las cadenas literales y los conteos permiten repetir la búsqueda.
3. **Hojas de cribado de R1:** no se publican (decisión del autor, 04/12/2026). Las decisiones de R1 constan en el libro de búsqueda, hoja «Registros recuperados» (título y resumen), y en `cribado/acuerdo/` (texto completo: reconciliación del piloto y verificación de R1).
4. La regla de paso de título y resumen es liberal (pasa a texto completo todo registro que R1 o R2 marquen como incluido o dudoso; modificación 6). 81 de los 161 textos buscados no se recuperaron antes del cierre del 03/12/2026, 06:41 (modificación 11); uno de ellos, R0173, tenía un PDF en la carpeta con fecha anterior al cierre, no se cribó y se cuenta como no recuperado (desviación declarada).
5. Las columnas de texto completo del libro de búsqueda (hoja «Registros recuperados», columnas S–X) están vacías; el flujo completo está en el diagrama y en `../scripts/analisis_rsl/flujo_PRISMA.py`.
6. **Fin de línea.** Aquí todos los archivos de texto van con LF (`.gitattributes`). Las huellas de `PROCEDENCIA.csv` son las de esa forma, la misma que guarda git en el repositorio de la investigación; un paquete armado desde una copia de trabajo con CRLF tendría otras huellas para los mismos contenidos.

## 8. Ficha del conjunto de datos (*datasheet*, según Gebru et al., 2021, en breve)

- **Motivación:** documentar y hacer auditable una revisión sistemática registrada sobre la captura de conocimiento tácito y procedimental con IA en la manufactura y las pequeñas empresas, que sustenta el marco teórico de una tesis de maestría. Sin financiamiento externo.
- **Composición:** un registro por documento identificado (`R0001`–`R0458`), sus decisiones de cribado por revisor y, para los 20 incluidos, 43 campos de extracción (F01–F20 descriptivos, M01–M12 de la matriz conceptual, Q01–Q11 de calidad) con valor, páginas, evidencia y origen. Sin datos personales: los únicos nombres son los de los autores de las publicaciones (metadatos bibliográficos).
- **Recolección:** búsquedas del 01/11/2026 con cadenas literales en Scopus, IEEE Xplore, ACM DL y LA Referencia, más estudios conocidos; detalle en el libro de búsqueda y en el protocolo.
- **Preprocesamiento:** deduplicación por DOI y título normalizado; capas de corrección documentadas (`cribado/correcciones_metadatos.json`, `extraccion/final/correcciones_coherencia.csv`); las exportaciones crudas no se tocaron.
- **Usos:** auditar y repetir el cálculo de la revisión; actualizarla. No es un corpus para entrenar modelos.
- **Distribución:** este repositorio (código MIT; datos y documentos CC BY 4.0). Depósito con DOI: pendiente.
- **Mantenimiento:** el autor. Toda corrección será una versión nueva; los registros publicados no se editan en silencio.
