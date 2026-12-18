# Diccionario de datos de la revisión sistemática

Archivos finales en CSV (UTF-8, coma como separador, comillas dobles cuando el valor lleva comas; fin de línea LF en el repositorio). Los códigos de campo (F01–F20, M01–M12, Q01–Q11) y sus valores admitidos se definen en `materiales/formulario_extraccion_v2.md`; los criterios de elegibilidad (IC1–IC5, EC1–EC6), en `protocolo/protocolo_RSL.md`. La definición operativa de cada columna calculada está en el *docstring* del *script* que la escribe.

## Identificadores
- `id`: `Rxxxx`, número del registro único tras la deduplicación (R0001–R0458). Es el mismo en todos los archivos.

## `exportaciones/RSL_unicos_20261101_metadatos.csv` (458 filas; derivado, ver `README.md`, apartado 5)
| Columna | Tipo | Contenido |
|---|---|---|
| `id` | texto | Identificador del registro |
| `anio` | entero | Año del registro (tras la capa de corrección de metadatos) |
| `autores` | texto | Autores tal como vienen en la exportación (RIS), separados por «; », en su orden |
| `duplicado_de` | texto | `Rxxxx` del registro que se conserva si R1 confirmó un duplicado (solo R0456); vacío en el resto |

## `texto_completo/manifiesto_TC.csv` (161 filas: registros buscados en texto completo)
| Columna | Contenido |
|---|---|
| `id`, `titulo`, `anio`, `tipo`, `doi`, `url` | Metadatos del registro |
| `estado` | `obtenido` (evaluado) o `pendiente UNMSM` (no recuperado al cierre del 03/12/2026, 06:41) |
| `origen_pdf` | De dónde salió el PDF (texto libre) |
| `sha256` | SHA-256 del PDF usado (los PDF no se publican) |

## `extraccion/final/extraccion_final.csv` (20 estudios × 43 filas = 860)
Formato largo: una fila por estudio y campo, en el orden F01–F20, M01–M12, Q01–Q11.
| Columna | Contenido |
|---|---|
| `id` | Estudio |
| `campo` | Código del campo (formulario v2) |
| `valor` | Valor final. F: texto o valor codificado; M: `E` (evaluada empíricamente), `D` (declarada o de diseño), `N` (ausente); Q: `1` o `0` |
| `paginas` | Páginas del PDF que sostienen el valor |
| `evidencia` | Cita literal breve (de hasta 25 palabras; no cubierta por la licencia del repositorio) o marcador (`Ausencia:`, `Remite a:`, `Paráfrasis:`, `Límite:`, `Comparador:`) |
| `origen` | De dónde sale el valor: `R2`, `R2 = R3`, `R2 (página o evidencia de R3)`, `adjudicación: A (R2)`, `adjudicación: B (R3)`… (elección del adjudicador y revisor al que corresponde), `copia de F08` (M01) o `corrección de coherencia (…)` |
| `desacuerdo` | `sí` si la fila se adjudicó; si no, `no` |
| `complemento` | Complemento de otra publicación del mismo estudio (regla 8), si lo hubo |
| `marca_cita` | Resultado de la comprobación mecánica de la cita (`cita no hallada`, `sin comprobar` o vacío) |

## `extraccion/final/matriz_conceptual.csv` (20 filas)
`id`, `grupo_sintesis` (`2016–2021` o `2022–2026`, desde F02) y `M01`–`M12` (M01 = tipo de conocimiento, copia de F08; M02–M12: `E`/`D`/`N`). Nombres de las columnas M en `sintesis/sintesis_tablas.py` (`NOMBRES_M`).

## `extraccion/final/calidad.csv` (20 filas)
`id`, `Q01`–`Q11` (`1`/`0`), `total` (0–11), subtotales `filtro_Q01_Q03`, `rigor_Q04_Q08`, `credibilidad_Q09_Q10`, `relevancia_Q11`, y `tercio_inferior` / `tercio_inferior_sin_empates` (`sí`/`no`/vacío; regla en el *docstring* de `src/rsl/extraccion_final.py`, precisión 7d).

## `extraccion/final/robustez_brecha.csv` (11 filas, una por M02–M12)
`columna`, `condicion`, `n_E`, `n_limite_no_E`, `n_desacuerdo_no_E`, `n_E_lectura_7b`, `n_E_lectura_mod14` (recuentos de estudios) y `conclusion` (`no es brecha`, `brecha robusta` o `brecha no robusta: informar las dos lecturas`).

## `extraccion/final/adjudicaciones_resumen.csv`
Por `bloque` (F, M, Q y total): `a_favor_R2`, `a_favor_R3`, `tercer_valor`, `eleccion_A`, `eleccion_B`, `eleccion_Tercero`, `total` (recuentos de filas adjudicadas).

## `extraccion/final/correcciones_coherencia.csv` (capa de corrección; entrada, no salida)
`id`, `campo`, `valor_anterior`, `valor_nuevo`, `paginas`, `evidencia`, `regla`, `motivo`, `fuente`, `autor`, `fecha`, `auditoria`.

## `extraccion/acuerdo/acuerdo_ciego_R2_R3.csv` (y `acuerdo_sensibilidad_sin_piloto.csv`)
Una fila por análisis (M en 3 categorías, M binaria, Q) y campo (vacío = agregado): `conjunto`, `analisis`, `campo`, `n_estudios`, `n_pares`, `acuerdos`, `p0` con IC, `pe`, `kappa` con IC, `replicas_indefinidas`, `PABAK` con IC, `PI_Byrt`, `BI_Byrt`, `marginales_R2`, `marginales_R3` (JSON). IC = *bootstrap* percentil del 95 % por estudios, B = 2000, semilla 20261204. Solo descriptivo.

## `sintesis/sintesis_tablas.csv`
Formato largo de los cuadros de `sintesis_tablas.md`: `cuadro` (identificador), `fila`, `columna`, `valor` (texto, con coma decimal).

## Decisiones de R2 (`cribado/R2/*.csv`, `cribado/R2_TC/*.csv`)
Título y resumen: `id,decision,criterio,motivo` con `decision` ∈ {Incluir, Excluir, Dudoso} y `criterio` solo al excluir. Texto completo: `id,decision,criterio,motivo,evidencia,paginas_leidas`.
