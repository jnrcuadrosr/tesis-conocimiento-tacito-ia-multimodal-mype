# Instrucciones de R1: verificación de la extracción (v1, para el piloto)

> **SUSTITUIDO (04/12/2026) por la modificación 14** (`modificacion_14_20261204.md`): R1 no verifica. Este archivo es la base de `prompt_R3_extraccion_v1.md` y `prompt_adjudicacion_extraccion_v1.md`, que se redactan según la auditoría RS-M14 (apartado «Qué cambia en `instrucciones_R1_extraccion_v1.md`»). Se conserva como rastro de la versión auditada.

- **Versión:** v1, del 04/12/2026 (auditoría RS-EX, `analisis/auditoria_extraccion_RS-EX_20261203.md`; decisiones de R1 del 03 y el 04/12/2026). Lleva la misma versión que el formulario. **R2 no recibe este documento.**
- **Para qué:** modificación 13. R2 extrae; R1 verifica cada valor contra el PDF y corrige. Las definiciones de los campos están solo en `formulario_extraccion_v1.md` (paridad: R1 y R2 usan el mismo formulario).
- **Orden:** la salida de R2 de cada estudio se versiona en git antes de que se genere la hoja de R1. R1 no verifica ningún campo antes de que el formulario y el *prompt* estén congelados (nombre, SHA-256 y commit).

## 1. Antes de la hoja: comprobación mecánica de las citas

Un script busca cada `evidencia` literal de R2 en el texto de la página indicada del PDF (texto extraído del PDF) y marca las que no aparecen; el resultado se guarda en `03_LITERATURA/05_RSL_PRISMA/extraccion/citas/<ID>_citas.csv`. Las filas con «Ausencia:», «Remite a:» o «Paráfrasis:» no pasan por esta búsqueda. La hoja de R1 muestra primero las filas no halladas, con la marca «Cita no hallada». Una cita no hallada no es un error por sí misma (p. ej., texto de una figura o un PDF escaneado), pero R1 la revisa siempre.

## 2. Cómo se verifica cada fila

**Hoja:** `03_LITERATURA/05_RSL_PRISMA/extraccion/CUADROS_JHUNIOR_Verificacion_extraccion_R1_<piloto|resto>.xlsx`, generada por script a partir de la salida de R2 ya versionada. Como las demás hojas `_R1`, la IA no la abre mientras R1 trabaja.

Para cada fila, R1 abre el PDF en la página indicada y marca una opción:
- **`Confirmar`:** el valor es correcto y la página y la evidencia lo sostienen.
- **`Corregir valor`:** el valor es incorrecto o le falta algo sustancial. R1 escribe el valor correcto, su página y un motivo breve. En los campos de texto libre (F01, F06, F16, F17, F20), solo cuenta un error o una omisión de sustancia; el estilo no cuenta.
- **`Corregir página o evidencia`:** el valor es correcto, pero la página o la cita no lo sostienen. R1 escribe la página correcta.

**Ausencias (`NI`, `No`, `N`).** Confirmar una ausencia exige buscarla. Para cada una, R1 busca en el PDF (Ctrl+F) los términos fijos del cuadro y marca en la hoja que los buscó. Si el PDF no está en inglés, usa los equivalentes en su idioma y los anota:

| Campo | Términos de búsqueda (en el idioma del PDF) |
|---|---|
| F03 | affiliation, university, country |
| F07, M08 | SME, small, micro, medium, employees, workers, company size |
| F11, M05 | expert, validation, review, feedback, approve, correct |
| F12, M09 | offline, edge, on-device, local, cloud, API, internet, connectivity |
| F13, M07 | language, English, Spanish, German, Chinese, multilingual, el idioma del país del caso |
| F14, M06 | noise, noisy, SNR, acoustic, sound, environment |
| F18, M10 | time, cost, effort, minutes, hours, workload |
| F19, M11 | transfer, training, novice, apprentice, learner, new employee, onboarding |
| F20 | limitation, threat, validity, future work |
| M02 | speech, voice, audio, spoken, ASR, Whisper |
| M03 | image, video, camera, visual, vision |
| M12 | field, shop floor, factory, plant, workshop, deployment, real-world |

**Publicaciones múltiples (formulario, regla 8).** Si la evidencia de R2 empieza con «Remite a:», R1 consulta esa publicación si la consigue por la suscripción UNMSM o en acceso abierto, y registra en la columna «Complemento» de la hoja el valor, su página y la referencia («Complemento: <referencia>»). En la fila de R2 marca `Confirmar`: R2 no podía leer esa publicación, así que los complementos no cuentan en la medida principal y se informan aparte. Si no la consigue, anota «Complemento no recuperado».

**Tiempos.** La hoja registra el inicio y el fin de la verificación de cada estudio.

## 3. Lo que se informa

- **Medida principal:** proporción de filas con `Corregir valor` sobre 840 (42 campos × 20 estudios; M01 la copia el script de F08 y no cuenta) y sobre 714 (42 × 17, sin el piloto). Se informa por bloque (F, M, Q) y por campo.
- **Medida secundaria:** proporción de filas con `Corregir página o evidencia`.
- Las filas `PROBLEMA` (PDF con problemas) se cuentan aparte.
- Campos complementados con otras publicaciones (regla 8); citas no halladas por el script y cuántas de ellas R1 corrigió; fechas y duración de cada verificación (posible anclaje, limitación declarada en la modificación 13).

## 4. Piloto (3 estudios)

- **Selección (decisión de R1, 03/12/2026):** al azar con semilla, como en la fase 5: `sorted(random.Random(20261203).sample(sorted(ids_incluidos), 3))` = **R0027, R0063 y R0105**, sobre los 20 IDs de `cribado/acuerdo/EC5_evidencia_20261203.md`. Se fijó el 03/12/2026, sin haber extraído nada y antes de aprobar el formulario.
- **Codificación a ciegas de la matriz (precisión 7e; decisión de R1, 04/12/2026):** en los 3 estudios, **antes** de ver la salida de R2, R1 codifica M02–M12 (33 valores) en una hoja propia, con el formulario y el PDF. Esa hoja se versiona en git antes de generar la hoja de verificación. Se informa el acuerdo de forma descriptiva (acuerdo observado por columna y en total, con n = 33), sin kappa que interpretar. Es la única medida independiente de la extracción. Garantías:
  - la hoja ciega la genera un script vacía (IDs y columnas M02–M12, sin ningún valor de R2): `03_LITERATURA/05_RSL_PRISMA/extraccion/CUADROS_JHUNIOR_Extraccion_R1_ciego_piloto.xlsx`;
  - R1 no abre `extraccion/R2/` ni los mensajes de commit de esas salidas hasta versionar su hoja ciega;
  - el acuerdo lo calcula un script después de versionar la hoja ciega, con la primera salida de R2 (v1), aunque después haya reextracción.
- **Orden:**
  1. R2 extrae los 3 estudios (una sesión por estudio) y su salida se versiona en git.
  2. R1 codifica a ciegas M02–M12 de los 3 y se versiona.
  3. R1 verifica los 3 con la hoja de verificación.
  4. Se ajustan el formulario y el *prompt* con lo aprendido; cada cambio se lista con su motivo y su efecto.
  5. Versión final a OSF (apartado 5).
  6. R2 extrae los 17 restantes y R1 los verifica.
- **Reextracción (decisión de R1, 04/12/2026):** si cambia **cualquier** definición, valor admitido, regla o «1 punto cuando…» del formulario, o el *prompt*, R2 vuelve a extraer los 3 del piloto en sesiones nuevas con la versión final y R1 los verifica de nuevo. La proporción de campos corregidos se informa para los 17 y para los 20, con la nota de que la verificación de los 3 del piloto no es la primera.

## 5. Publicación en OSF (decisión de R1, 04/12/2026)

- El proyecto de OSF es privado y una actualización del registro no admite archivos. Antes de extraer los 17: (1) el formulario, el *prompt* y estas instrucciones, en su versión final, se suben a un **componente público** del proyecto; (2) una **5.ª actualización del registro** lleva en *Justification* la precisión 7, la URL de ese componente y el SHA-256 de cada archivo. La fecha y la URL se anotan aquí y en `declaraciones_informe_PRISMA.md`.

## 6. Datos abiertos

Al compartir la hoja de extracción y la matriz (CC BY 4.0, como lo registrado), el archivo lleva esta nota (decisión de R1, 04/12/2026): «Las citas de la columna `evidencia` pertenecen a sus autores y editoriales; se reproducen como cita y no están bajo CC BY 4.0.»
