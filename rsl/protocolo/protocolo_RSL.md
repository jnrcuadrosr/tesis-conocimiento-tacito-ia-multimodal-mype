# Protocolo de revisión sistemática (versión registrada en OSF el 01/11/2026; modificaciones y precisiones fechadas en la sección 9)

<!--
Estructura: plantilla OSF del docente (06_PLANTILLAS/03_PROTOCOLO_RSL_PRISMA/OSF_Protocolos_detallados.docx). Las secciones son introducción, objetivo, criterios de elegibilidad y exclusión, identificación y estrategia de búsqueda, selección, extracción, evaluación de calidad, síntesis y apéndice con las cadenas por base.
Libro de búsqueda: réplica de Ejemplo_Estrategia_busqueda_IA_cancer_mama.xlsx.
Reporte: PRISMA 2020 (Page et al., 2021) y PRISMA-S para la búsqueda (Rethlefsen et al., 2021).
Decisiones del tesista (31/10/2026): revisión sistemática con PRISMA 2020; revisor 1 = tesista y revisor 2 = IA declarada; Scopus y WoS ejecutados por el tesista con acceso UNMSM; registro en OSF antes de buscar.
Calibración (no es la búsqueda oficial): B1 ∧ B2 ∧ B3 en OpenAlex, título y resumen, 2016–2026 = 571 registros (31/10/2026).
Una vez aprobado, se traduce al inglés para registrarlo en OSF.
-->

**Título:** Captura del conocimiento tácito y procedimental de expertos con inteligencia artificial de voz, lenguaje y visión en la manufactura y las pequeñas empresas: protocolo de una revisión sistemática.

**Autor:** Jhunior Cuadros Ramos, Maestría en Inteligencia Artificial, Universidad Nacional Mayor de San Marcos (Lima, Perú).

## 1. Introducción

En las microempresas y pequeñas empresas manufactureras, el saber hacer crítico suele concentrarse en pocos expertos y se pierde cuando el personal rota. Los modelos de reconocimiento de voz, de lenguaje y de visión y lenguaje permitirían que el experto narre y muestre su trabajo mientras lo hace, y que un sistema lo transcriba y lo estructure. La literatura reciente es, sin embargo, dispersa. Una exploración previa en 18 portales (31/10/2026) halló solo 9 trabajos que cruzan conocimiento tácito, pequeña empresa e IA generativa o voz, todos de 2025–2026, y ninguna tesis. Esta revisión sistematiza esa evidencia: qué enfoques existen, cómo se han evaluado y qué condiciones del contexto quedan sin estudiar.

## 2. Objetivo y preguntas de revisión

**Objetivo.** Identificar, evaluar y sintetizar los estudios primarios que proponen o evalúan sistemas basados en inteligencia artificial para capturar, elicitar o documentar el conocimiento tácito o procedimental de expertos en la manufactura, el mantenimiento técnico, los oficios y las pequeñas empresas.

**Preguntas (PICOC):**
- **P** (población): expertos, técnicos y operarios de la manufactura, el mantenimiento, los oficios o las pequeñas y microempresas.
- **I** (intervención): captura con IA mediante reconocimiento de voz, modelos de lenguaje, modelos de visión y lenguaje o IA generativa multimodal.
- **C** (comparación): documentación manual, entrevistas o ninguna.
- **O** (resultados): calidad del conocimiento capturado, esfuerzo o costo de documentar, transferencia al personal nuevo y aceptación.
- **C** (contexto): planta, taller o empresa real, o entorno controlado.

| Código | Pregunta |
|---|---|
| RQ1 | ¿Qué enfoques basados en IA se han propuesto para capturar el conocimiento tácito o procedimental de expertos en estos contextos, y con qué modalidades (voz, texto, imagen, video)? |
| RQ2 | ¿Cómo se han evaluado: en qué entorno, con qué métricas y con qué resultados de calidad, costo o transferencia? |
| RQ3 | ¿Qué condiciones están representadas y cuáles faltan? Se consideran la microempresa, el ruido industrial, los idiomas distintos del inglés, la conectividad limitada, los recursos escasos y la validación por el experto. |

## 3. Criterios de elegibilidad

| Código | Criterio de inclusión |
|---|---|
| IC1 | Estudio primario que propone, construye o evalúa un método o sistema basado en IA (reconocimiento de voz, modelos de lenguaje, modelos de visión y lenguaje o IA generativa) para capturar, elicitar, documentar o transferir conocimiento tácito, procedimental o experto |
| IC2 | Contexto de manufactura, producción industrial, mantenimiento o servicio técnico, oficios, o pequeñas y microempresas |
| IC3 | Publicado entre enero de 2016 y la fecha de búsqueda, en inglés, español o portugués |
| IC4 | Artículo de revista o ponencia con revisión por pares; tesis de posgrado de repositorios regionales |
| IC5 | Texto completo accesible |

| Código | Criterio de exclusión |
|---|---|
| EC1 | No trata la captura de conocimiento. Por ejemplo, voz para dar órdenes a máquinas o mantenimiento predictivo solo con sensores |
| EC2 | Fuera de contexto: salud, educación o servicios de oficina, sin componente de manufactura ni de oficio |
| EC3 | Estudio secundario (revisión), editorial o posición sin método ni artefacto. Se usa solo para la búsqueda por citas |
| EC4 | Captura sin IA: entrevistas, wikis o formularios manuales |
| EC5 | Publicación duplicada de un mismo estudio; se conserva la versión más completa |
| EC6 | Solo resumen o texto completo no disponible |

## 4. Identificación y estrategia de búsqueda

**Bases:** Scopus y Web of Science Core Collection (ejecutadas por el tesista con acceso UNMSM), IEEE Xplore y ACM Digital Library.

**Otras vías:**
- búsqueda por citas, hacia atrás y hacia adelante, de los estudios incluidos (una iteración);
- repositorios regionales de tesis: LA Referencia y ALICIA, con cadenas en español.

**Periodo:** del 01/01/2016 a la fecha de la búsqueda. Se elige 2016 porque los modelos de reconocimiento de voz y de lenguaje utilizables en la industria se generalizan a partir de esa época.

**Idiomas:** inglés, español y portugués.

**Tipos de documento:** artículos y ponencias.

**Bloques de conceptos**, unidos por AND (cadenas literales por base en el apéndice):

| Bloque | Concepto | Términos (forma general) |
|---|---|---|
| B1 | Conocimiento (I/O) | "tacit knowledge", "know-how", "procedural knowledge", "expert knowledge", "knowledge capture", "knowledge elicitation", "knowledge externalization", "work instruction*", "standard operating procedure*" |
| B2 | Contexto (P/C) | manufactur*, "shop floor", shopfloor, "machine shop", metalworking, industrial, SME*, "small business*", "micro-enterprise*", microenterprise*, craft*, maintenance, technician* |
| B3 | Tecnología (I) | "speech recognition", ASR, Whisper, "voice assistant*", "large language model*", LLM*, "generative AI", "generative artificial intelligence", "vision-language", multimodal |

La fecha de la última consulta, los filtros aplicados de verdad y los conteos de cada corrida se registran en el libro de búsqueda (hoja «Registro de ejecución»), conforme a PRISMA-S.

## 5. Selección de estudios

- **Herramientas.** Exportación en RIS o CSV, deduplicación por DOI y por título normalizado, y registro de cada decisión en el libro de búsqueda (hoja «Registros recuperados»).
- **Revisores:**
  - **R1:** el tesista. Toma la decisión final.
  - **R2:** un modelo de IA (Claude, Anthropic), declarado como herramienta automatizada conforme al ítem 8 de PRISMA 2020. Aplica los mismos criterios, con un *prompt* fijo y registrado, sin conocer las decisiones de R1.
- **Procedimiento.**
  - Ambos criban de forma independiente todos los registros por título y resumen, y después todos los textos completos.
  - Los desacuerdos se discuten y los resuelve R1, que registra el motivo.
  - Se reporta el acuerdo con el kappa de Cohen, interpretado según McHugh (2012).
  - Cada exclusión en texto completo lleva su código (EC1–EC6).
- **Reporte.** El resultado se informa con el diagrama de flujo de PRISMA 2020.

## 6. Extracción de datos

Se usa un formulario piloteado con 3 estudios. Recoge:
- referencia, año, país y tipo de publicación;
- diseño del estudio (ciencia del diseño, caso, experimento, encuesta);
- sector y tamaño de empresa;
- tipo de conocimiento;
- modalidades capturadas: voz, texto, imagen, video;
- técnicas de IA: modelo de reconocimiento de voz, modelo de lenguaje, modelo de visión y lenguaje;
- validación por el experto;
- funcionamiento sin conexión;
- idiomas y ruido;
- entorno de evaluación (artificial o naturalista), métricas y resultados;
- si se midieron el costo o el esfuerzo y la transferencia;
- limitaciones.

R1 extrae y R2 verifica.

## 7. Evaluación de la calidad

Se aplica la lista de 11 criterios de Dybå y Dingsøyr (2008), puntuada 0/1 y agrupada en filtro, rigor, credibilidad y relevancia. La calidad no excluye estudios: se informa y se usa en un análisis de sensibilidad de la síntesis.

## 8. Síntesis

La síntesis es narrativa, sin metaanálisis, porque los estudios no miden el mismo efecto con métricas combinables (Grant y Booth, 2009). Comprende:
- un mapeo descriptivo por año, tipo de publicación, país y diseño;
- una **matriz conceptual** (Webster y Watson, 2002) con un estudio por fila y estas columnas: tipo de conocimiento; voz; imagen o video; IA generativa; validación por el experto; ruido industrial; idioma distinto del inglés; micro o pequeña empresa; conectividad limitada; costo medido; transferencia medida; evaluación en campo.

La última fila ubica esta tesis y hace visible la brecha.

**Modificación 4 · Plan de síntesis (01/11/2026; sección 9).** Los criterios de elegibilidad no cambian: el periodo sigue siendo 2016–2026. Los resultados se presentan en dos grupos:
- **2022–2026, la era generativa:** foco principal de la síntesis y de los antecedentes de la tesis;
- **2016–2021:** contexto que muestra la trayectoria del problema. Como la cadena exige términos de voz, lenguaje o multimodalidad (bloque B3), este grupo no representa toda la literatura previa a los LLM, sino la que ya usaba esas tecnologías.

Se elige 2022 porque ese año aparecen Whisper y ChatGPT. La división se fijó después de la búsqueda y de conocer la distribución por año, antes del cribado de R1; las decisiones de R2 existían, pero no se consultaron. Decisión del tesista.

## 9. Registro, modificaciones y precisiones

El protocolo se registra en OSF antes de ejecutar las búsquedas (PRISMA 2020, ítems 24a y 24b). Toda modificación posterior se fecha y se justifica en el informe (ítem 24c).

Registro: https://osf.io/usf8a/ (DOI 10.17605/OSF.IO/USF8A), 01/11/2026, aprobado a las 00:24 (UTC−5). La primera exportación, SC-01, se guardó a las 08:27 (UTC−5), según la fecha del archivo.

### Modificaciones (PRISMA 2020, ítem 24c)

Todo cambio respecto de lo registrado es una modificación, aunque no cambie los criterios de elegibilidad.

**Modificación 1 (01/11/2026): Web of Science no ejecutada.**
- **Qué cambia:** la búsqueda WS-01 en Web of Science Core Collection no se ejecuta. Las búsquedas en Scopus, IEEE Xplore, ACM Digital Library y LA Referencia se mantienen sin cambios.
- **Motivo:** la UNMSM no ofrece acceso. Su biblioteca informa que el acceso a WoS «ha sido suspendido temporalmente» (sisbib.unmsm.edu.pe/recursos_electronicos, consultado el 01/11/2026). El tesista lo comprobó en la plataforma y escribió a la biblioteca para confirmar.
- **Efecto esperado:** no evaluado. Se espera que sea limitado, porque en ingeniería y computación se consultaron Scopus, IEEE Xplore y ACM, que cubren revistas y actas de congresos del área. Se declara como limitación.
- **Si el acceso se restablece:** se ejecuta WS-01 con la cadena del Apéndice A, se anota su fecha y sus registros se suman en una actualización de la búsqueda.

**Modificación 2 (01/11/2026): ALICIA no disponible.**
- **Qué cambia:** la búsqueda AL-01 en ALICIA (repositorio nacional peruano) no se ejecuta.
- **Motivo:** el 01/11/2026 la web y la API de ALICIA respondieron con error del servidor. En el reintento del 01/11/2026 a las 13:57 (UTC−5), la página principal respondía (HTTP 200), pero la búsqueda devolvía HTTP 500 y la API, HTTP 400.
- **Efecto esperado:** cobertura parcial de los repositorios peruanos. LA Referencia recoge los registros de ALICIA, que es su nodo peruano: 9 de los registros de LA Referencia son de Perú.
- **Si el servicio se restablece:** AL-01 se ejecuta con la cadena del Apéndice A en la actualización de la búsqueda, y sus registros se deduplican contra los ya cribados, sin renumerar los existentes.

**Modificación 3 (01/11/2026): estudios conocidos añadidos como registros.**
- **Qué cambia:** el protocolo preveía los estudios conocidos solo como comprobación de la búsqueda. Dos de los tres (Finkel y Wurster, 2026; Badrinarayanan, 2026) no están indexados en Scopus (búsqueda por DOI con 0 resultados) ni aparecieron en IEEE, ACM o LA Referencia. Se añaden como registros identificados por otras vías (OT-01).
- **Motivo:** cumplen los tres bloques de la cadena (B1 ∧ B2 ∧ B3) en su título y su resumen, comprobado con `_HARNESS/herramientas/rsl/comprobar_validacion.py`; el fallo es de cobertura de las bases, no de la cadena.
- **Efecto:** +2 registros identificados por otras vías.
- **Plan:** se cuentan como «otras vías» en el diagrama PRISMA y se criban igual que los demás. En la actualización se repite la búsqueda por DOI de los estudios de validación.

**Modificación 4 (01/11/2026): grupos de la síntesis.**
- **Qué cambia:** los resultados se presentan en dos grupos, 2022–2026 y 2016–2021 (sección 8). Lo registrado preveía una sola síntesis del periodo.
- **Motivo:** el foco de la tesis es la era generativa, que empieza en 2022.
- **Efecto:** los criterios de elegibilidad no cambian. La división se fijó después de la búsqueda y de conocer la distribución por año, antes del cribado de R1; las decisiones de R2 existían, pero no se consultaron.
- **Plan:** se informan los dos grupos y el total. Lo que se afirme del grupo 2016–2021 se limita a la literatura que ya usaba voz, lenguaje o multimodalidad (sección 8).

**Modificación 5 (01/11/2026): aclaraciones operativas del cribado.**
- **Qué cambia:** los dos revisores reciben aclaraciones de cómo aplicar los criterios que no están en el texto registrado: qué cuenta como captura de conocimiento, más ejemplos de EC1, los registros con fecha de 2027 cumplen IC3, lo que no cumple IC4, los umbrales de Incluir, Excluir y Dudoso, el uso exclusivo de la información mostrada y EC3 como «revisión o *survey*».
- **Motivo:** aplicar los criterios de la misma manera. R2 las tenía en su *prompt* fijo y R1 debía recibir lo mismo.
- **Efecto:** R1 las recibió por escrito después de sus primeras decisiones y revisó las que ya había tomado; las cifras de decisiones revisadas y cambiadas se informan en el informe de la revisión. Diferencias que quedan: el *prompt* de R2 no dice «de repositorios regionales» en IC4 (sin efecto: todas las tesis recuperadas vienen de LA Referencia) e incluye la pregunta de revisión, que R1 conoce porque es su autor.
- **Plan:** desde el 01/11/2026 las aclaraciones están integradas en las instrucciones de la hoja de R1. Cualquier recribado de R2 usa el mismo *prompt*.

**Modificación 6 (01/11/2026): paso a texto completo.**
- **Qué cambia:** lo registrado decía que los desacuerdos se discuten y los resuelve R1. En título y resumen no se reconcilia: pasa a texto completo todo registro que R1 o R2 marquen Incluir o Dudoso.
- **Motivo:** con un único revisor humano, que además es el autor, la regla liberal reduce el riesgo de perder estudios relevantes.
- **Efecto:** pueden leerse más textos completos. Los desacuerdos en título y resumen solo se cuentan.
- **Plan:** en texto completo, los desacuerdos los resuelve R1, que registra el motivo (sección 5).

**Modificación 7 (01/11/2026; ampliada el 05/11/2026): plan del análisis de acuerdo.**
- **Qué cambia:** lo registrado decía «kappa de Cohen, interpretado según McHugh (2012)». Se preespecifica el plan, el 01/11/2026, antes de que R1 termine y sin que el tesista ni los agentes que lo redactaron consultaran las decisiones de R2; vale la fecha del commit que lo versiona. Primario: kappa de Cohen binario (Incluir + Dudoso frente a Excluir), de R1 frente a la versión vigente de R2. Secundario: kappa en tres categorías, sin ponderar. En ambos se informan n, el acuerdo observado (p₀), el kappa con su IC 95 % por *bootstrap* percentil (B = 2000 remuestras de registros, semilla 20261101), la tabla de contingencia, la prevalencia y el PABAK = (k·p₀ − 1)/(k − 1), con k = número de categorías. En el análisis binario se informan además los índices de prevalencia y de sesgo de Byrt et al. (1993), que están definidos para la tabla 2 × 2; la expresión del PABAK para k categorías es la generalización de la fórmula binaria (2p₀ − 1). McHugh (2012) se usa solo como referencia descriptiva. Un kappa bajo no cambia la regla de paso (modificación 6). Análisis de sensibilidad: sin los 3 registros cuya elegibilidad adelantó un documento que R1 tenía a mano. Estabilidad de R2: test–retest en 50 registros elegidos con la semilla 20261101, recribados en sesiones nuevas con el mismo *prompt*. El duplicado confirmado por R1 (R0456) queda fuera del cálculo.
- **Motivo:** el kappa puede engañar con una prevalencia baja, y R2 no es determinista.
- **Efecto:** ninguno sobre la elegibilidad.
- **Plan:** detalle operativo en `_HARNESS/PROCEDIMIENTO_RSL.md`, fase 5.
- **Ampliación (05/11/2026):** lo registrado («kappa de Cohen, interpretado según McHugh (2012)») vale para las dos etapas, y el plan de arriba cubre solo el título y resumen. **Texto completo:** se informan n, p₀, la tabla de contingencia, el kappa de Cohen binario (Incluir frente a Excluir) y el PABAK, solo descriptivos (sin IC ni nivel de McHugh), porque con pocos textos completos el IC sería muy ancho. **Actualización de la búsqueda:** el plan del título y resumen se aplica por separado a los registros nuevos, con la misma semilla y el mismo B; con menos de 50 registros nuevos, el kappa se calcula y se informa con su IC, pero no se interpreta, junto con n, p₀, la tabla y el PABAK. Si cambia el modelo de R2, el test–retest se repite sobre la misma lista de 50 registros, con el *prompt* original. Los dos planes se fijan antes de que existan los datos a los que se aplican. Se declara que, en el texto completo y en la actualización, R1 ya conoce las decisiones de R2 de la etapa o la búsqueda anterior (posible anclaje).

**Modificación 8 (01/11/2026): palabras clave.**
- **Qué cambia:** lo registrado decía que se criba por título, resumen y palabras clave. El cribado se hace con el título, el resumen, el año, el tipo de documento y la fuente; no se muestran las palabras clave.
- **Motivo:** la hoja de R1 y los lotes de R2 se construyeron sin palabras clave. Añadirlas a mitad del cribado obligaría a regenerar la hoja y a recribar todo.
- **Efecto:** un poco menos de información para decidir, igual para los dos revisores. Los casos dudosos pasan a texto completo.
- **Plan:** se declara como limitación.

**Modificación 9 (15/11/2026): piloto de calibración del texto completo.**
- **Qué cambia:** lo registrado dice que los dos revisores criban todos los textos completos y que R1 resuelve los desacuerdos. Antes de los demás, los dos criban un piloto de 10 textos completos y, si los desacuerdos muestran que un criterio se aplica distinto, se redacta una aclaración operativa igual para los dos.
- **Motivo:** calibrar la aplicación de los criterios al texto completo antes del resto (Cochrane Handbook, §4.6.4), dado el acuerdo bajo en título y resumen.
- **Muestra:** `random.Random(20261101)`, estratificada: 7 registros de bases de datos y 3 de repositorios u otras vías, entre los que tenían su PDF el 15/11/2026; en cada estrato, los primeros cuyo PDF corresponde al registro. Sale de los textos de acceso abierto, no de los 161: se declara.
- **Efecto:** las aclaraciones, si las hay, no añaden ni quitan criterios; se fechan, se declaran y se suben a OSF antes de seguir. Para el acuerdo de texto completo cuentan las primeras decisiones independientes del piloto; se informa también el acuerdo sin el piloto, porque R1 vio las decisiones de R2 en esos 10.
- **Plan:** el piloto se informa aparte (n, p₀ y tabla), sin interpretar.

**Modificación 10 (02/12/2026): texto completo con verificación humana, sin doble cribado independiente.**
- **Qué cambia:** lo registrado dice que R1 y R2 criban por separado todos los textos completos y que R1 resuelve los desacuerdos. En los 151 textos que siguen al piloto, R2 criba cada texto completo con el *prompt* v2 y R1 verifica cada decisión de R2 contra el mismo PDF, viendo la decisión, el código, el motivo y la evidencia de R2; R1 confirma o cambia. La decisión final es la de R1; cuando cambia la de R2, su motivo va en la columna X.
- **Motivo:** restricción de tiempo. El tesista decidió cerrar la revisión el 02/12/2026, con el piloto ya terminado y antes de conocer las decisiones de R2 sobre los 151, sabiendo que el método se debilita.
- **Efecto:** deja sin efecto, de la modificación 9, el acuerdo sin el piloto, y de la ampliación de la modificación 7, el cálculo del acuerdo sobre todos los textos completos: el acuerdo de texto completo se informa solo para los 10 del piloto, cuyas decisiones fueron independientes. En los 151 se informa cuántas decisiones de R2 cambió R1, desglosadas en Incluir→Excluir y Excluir→Incluir, con su código, y las fechas de la verificación. Posible anclaje de R1 en R2 (sesgo de automatización, sobre todo en las exclusiones que R1 confirma): se declara como limitación.

**Modificación 11 (02/12/2026): informes no recuperados sin contacto con los autores.**
- **Qué cambia:** lo registrado prevé escribir a los autores, con un recordatorio a las 2 semanas y 14 días más de espera; la precisión 4 los cuenta en «Reports not retrieved» con el texto fijo «No recuperado tras contacto con autores». En esta versión, los textos que no se consiguen el 02/12/2026 por la suscripción UNMSM ni en acceso abierto van directamente a «Reports not retrieved», sin contacto, con EC6 en la columna W y el texto fijo «No recuperado; sin contacto con autores (modificación 11)» en la columna X. Sustituye a la precisión 4 en esta versión; la fórmula de «Flujo PRISMA» se ajusta a este texto.
- **Motivo:** restricción de tiempo; el contacto exige al menos 4 semanas.
- **Efecto:** se pueden perder estudios elegibles; se informa cuántos y cuáles.

**Modificación 12 (02/12/2026): sin búsqueda por citas ni validación *post hoc*.**
- **Qué cambia:** la búsqueda por citas (BC-01, hacia atrás y hacia adelante de los incluidos) y la validación *post hoc* con 5 a 10 estudios tomados de ella (precisión 2) no se hacen. Pasan a una actualización futura, sin fecha comprometida.
- **Motivo:** restricción de tiempo.
- **Efecto:** el diagrama no tiene registros de búsqueda por citas; menor sensibilidad de una búsqueda cuya validación ya era débil (1 de 3 estudios conocidos recuperado por la cadena). Se declara como limitación.

**Modificación 13 (02/12/2026): extracción, calidad y codificación de la matriz con roles invertidos.**
- **Qué cambia:** lo registrado dice «R1 extrae y R2 verifica» y que R2 verifica la codificación de la matriz. En esta versión, R2 extrae cada campo del formulario, puntúa los 11 criterios de Dybå y Dingsøyr (2008) y codifica la matriz desde el texto completo, con la página que sostiene cada valor, siguiendo un *prompt* fijo de extracción versionado (nombre, SHA-256 y commit) antes de usarlo; R1 verifica cada campo contra el texto completo y corrige. El formulario se pilotea con 3 estudios y su versión final se sube a OSF antes de extraer el resto; si no se puede, se declara.
- **Motivo:** restricción de tiempo.
- **Efecto:** se informa la proporción de campos que R1 corrigió (en lugar de la proporción de discrepancias de lo registrado). Posible anclaje de R1 en R2: se declara como limitación.

**Modificación 14 (04/12/2026): verificación de la extracción por otra instancia de IA, en sesiones separadas, sin verificación humana.**
- **Qué cambia:** la modificación 13 dice que R1 verifica cada campo extraído por R2 contra el texto completo y corrige. En esta versión R1 no verifica. Un tercer revisor, **R3**, y una sesión de **adjudicación** sustituyen a R1. R3 y el adjudicador son otras instancias de Claude Opus 5.5 (`claude-opus-5-5`), el mismo modelo que R2, en sesiones separadas y con *prompts* propios versionados antes de usarlos; reciben el mismo formulario que R2, pero no el *prompt* de R2. Por estudio:
  1. R2 extrae y su salida se versiona.
  2. **R3 ciego:** en una sesión que no recibe la salida de R2 (plantilla vacía, sin acceso a `extraccion/R2/`), R3 codifica M02–M12 y puntúa Q01–Q11 desde el texto completo, con página y evidencia; su salida se versiona.
  3. **R3 verifica F:** en otra sesión, R3 verifica solo las filas F01–F20 de R2 contra el PDF, con la comprobación mecánica de citas y los términos de búsqueda obligatorios para las ausencias, y marca «Confirmar», «Corregir valor» o «Corregir página o evidencia», con el motivo. Las correcciones de página o evidencia las aplica R3.
  4. **Adjudicación:** un script compara M y Q (R2 frente a R3 ciego) y envía al adjudicador los desacuerdos y las filas F con «Corregir valor». El adjudicador recibe el formulario, el PDF y, por fila, los dos valores con sus páginas y evidencias, rotulados «A» y «B» en orden aleatorio (semilla 20261204), sin saber cuál es de R2 o de R3; puede fijar un tercer valor; registra el valor final y el motivo.
  - **Valor final:** el de R2 cuando R3 coincide o confirma; si no, el del adjudicador. Así, **los valores finales de extracción, calidad y matriz los fija la IA y ningún humano los revisa.**
  - **Acuerdo ciego R2–R3** (solo descriptivo): kappa de Cohen sin ponderar en tres categorías (E, D, N) y binario (E frente a D + N) para la matriz, y kappa para Q01–Q11 (0/1), con IC 95 % por *bootstrap* percentil **remuestreando estudios** (B = 2000, semilla 20261204), acuerdo observado y PABAK; por columna o criterio, solo el acuerdo observado (n = 20). Se informa cuántas adjudicaciones dieron la razón a R2, a R3 o a un tercer valor.
  - **Robustez de la brecha (precisión 7b):** cuenta como «Límite» también los valores de la matriz en los que R2 y R3 discreparon.
  - **Síntesis:** la matriz de la síntesis es la de los valores finales; en la síntesis, R3 solo comprueba las reglas de coherencia («Synthesis reliability»).
  - **Regla 8 del formulario (publicaciones múltiples):** R3 consulta la otra publicación solo si está en acceso abierto; si no, «Complemento no recuperado». Se informa cuántos quedaron sin complementar.
  - **Precisión 7e** (codificación ciega del piloto por R1) queda sin efecto; la sustituye el paso 2, que cubre los 20 estudios.
  - **Piloto:** R2 extrae los 3 → R3 ciego → R3 verifica F → adjudicación → los agentes expertos proponen ajustes y el orquestador los aplica y registra → si algo cambia, R2 y R3 rehacen los 3.
  - **Formulario final:** los cambios tras el piloto se listan con su motivo y con quién los decidió (agentes expertos, por delegación). Con el cierre se publican en OSF, con los datos abiertos, todas las versiones del formulario y de los *prompts* (v1 del piloto y final), con su SHA-256 y su commit; no antes de extraer los 17 (desviación de la modificación 13, prevista en ella: «si no se puede, se declara»).
  - **Delegación:** el tesista delegó el 04/12/2026 las decisiones pendientes de la extracción, incluidos los ajustes del formulario tras el piloto, en las recomendaciones de los agentes expertos del proyecto, que también son modelos de IA.
- **Motivo:** restricción de tiempo; el tesista decidió no intervenir en la extracción (04/12/2026).
- **Efecto:** la extracción, la calidad y la matriz no tienen verificación humana, y las decisiones finales las toma la IA, lo que se aparta del principio registrado de que el revisor IA nunca toma decisiones finales. Se informa la proporción de filas F corregidas por R3 (sobre 400 = 20 campos × 20 estudios) y el acuerdo ciego R2–R3 en M y Q, en lugar de la proporción corregida por R1. R2, R3 y el adjudicador son el mismo modelo, y el orquestador que redacta sus *prompts* también: sus errores pueden estar correlacionados y el acuerdo es una cota optimista de la fiabilidad. Se declara como limitación. Mitigaciones: sesiones separadas, *prompts* propios, codificación ciega antes de ver a R2, comprobación mecánica de cada cita contra el texto del PDF, adjudicación sin saber de quién es cada valor y regla de robustez de la brecha. R1 conserva las decisiones de cribado ya tomadas y lee la síntesis y las conclusiones antes de entregarlas (lectura, no verificación).

**Corrección de fecha de la modificación 11 (04/12/2026; 5.ª actualización):** la recuperación se cerró el 03/12/2026 a las 06:41 (UTC−5), no el 02/12/2026; los 7 textos obtenidos el 03/12 (R0006, R0101, R0133, R0192, R0223, R0243 y R0305) se cribaron.

### Precisiones declaradas (completan lo registrado sin cambiarlo)

- **Precisión 1 (01/11/2026): códigos en texto completo.** Si en el texto completo se descubre que un estudio no cumple un criterio de inclusión (p. ej., no tiene revisión por pares), se codifica con ese criterio (IC1–IC5), además de los códigos EC1–EC6.
- **Precisión 2 (01/11/2026): validación adicional de la búsqueda.** Como la validación con estudios conocidos recuperó 1 de los 3 (los otros 2 no están indexados), en la fase de texto completo se hará una validación *post hoc*, declarada, con 5 a 10 estudios con revisión por pares tomados de la búsqueda por citas, un conjunto independiente de la cadena. La cadena en portugués y los términos generativos en la cadena en español se añaden, como modificación, en la actualización de la búsqueda.
- **Precisión 3 (01/11/2026): filtros de ACM.** ACM se buscó en la Basic Edition, que no permite filtrar por tipo de documento. IC4 se aplicó en el cribado (30 registros).
- **Precisión 4 (05/11/2026): informes no recuperados.** Si el texto completo de un estudio elegible no se consigue después de escribir a los autores, mandar el recordatorio a las 2 semanas y esperar 14 días más, se cuenta en la casilla «Reports not retrieved» del diagrama PRISMA 2020, no como exclusión EC6. Un trabajo del que solo existe el resumen sigue siendo una exclusión EC6. La elegibilidad no cambia.
- **Precisión 5 (15/11/2026): guía operativa del texto completo.** Los dos revisores reciben, con el mismo texto, estas aclaraciones de criterios ya registrados: IC4 se juzga sobre la publicación del registro (tipo y fuente), no sobre la versión del PDF, y un preprint sin revisión por pares no lo cumple; EC6 es solo un trabajo del que no hay más que el resumen, sin método ni resultados, y la extensión no decide; un PDF que no corresponde al registro, ilegible o incompleto no es una decisión: se vuelve a conseguir y lo criban los dos; IC5 y EC5 no los aplican los revisores (precisión 4; EC5 lo resuelve R1 entre registros, conservando el informe más completo); el texto completo es binario (Incluir o Excluir), con una lectura mínima común y la página que sostiene la decisión; en cada desacuerdo, R1 anota qué decisión prevalece. No hay criterios nuevos. Los registros que pasaron el cribado por título y resumen no se recriban.
- **Precisión 6 (01/12/2026; efecto de la modificación 9): aclaración del piloto de texto completo.** En el piloto (n = 10) hubo 2 desacuerdos con la misma causa, que afectan a IC1 y EC1. Los dos revisores reciben, con el mismo texto, esta aclaración (*prompt* de R2 v2 e instrucciones de R1 v2, 02/12/2026): la lista de tipos de IA de IC1 es la registrada y se aplica tal como está escrita (los modelos de lenguaje incluyen los anteriores a los grandes modelos de lenguaje); ese tipo de IA debe formar parte del método o sistema con que se captura el conocimiento, no solo ser un comparador; un sistema híbrido cumple IC1 si incluye un tipo de la lista; hay captura (EC1) cuando el saber hacer de expertos u operarios, también el registrado en voz o video, se convierte en una representación reutilizable o en un sistema que lo transfiere, y usar los pasos de una tarea solo como etiquetas para entrenar o evaluar un reconocedor no lo es; el orden de códigos no cambia. No añade ni quita criterios. En la reconciliación, R1 la aplica también a los 8 registros del piloto con acuerdo y se informa cuántos cambian; para el acuerdo cuentan las primeras decisiones.
- **Precisión 7 (04/12/2026; commit f34e68c, antes de la primera extracción): reglas operativas del formulario de extracción.** No añaden ningún dato. (a) Cada columna de la matriz conceptual se codifica E (los datos de la evaluación del propio estudio se obtuvieron en esa condición), D (mencionada, considerada en el diseño o propuesta como trabajo futuro, sin datos de la evaluación del propio estudio) o N (ausente); así se aplica el criterio de conclusión registrado. Los estudios en una PYME sin distinguir o que solo informan el número de trabajadores, y el ruido sintético y no industrial, se codifican D y se marcan como caso límite. (b) Los valores dudosos se codifican con el valor mejor sostenido y se marcan como caso límite, sin resolver las dudas en una dirección fija. Una columna se informa como brecha solo si ningún estudio tiene E, también cuando los valores límite y los desacuerdos entre R2 y R3 se cuentan como E; si la conclusión cambia, se informan las dos lecturas. (c) Los 11 criterios de Dybå y Dingsøyr (2008) se puntúan en todos los estudios, sin la regla de parada de su apéndice, porque la calidad no excluye estudios; las preguntas propias del desarrollo ágil se leen como captura de conocimiento. (d) El tercio inferior del análisis de sensibilidad son los 7 estudios de menor puntuación más los empatados con el séptimo; si así se supera la mitad de los estudios, se informa también la variante sin empatados. El formulario preveía además (e) la codificación a ciegas de la matriz por R1 en los 3 estudios del piloto, que la modificación 14 dejó sin efecto y que no se declaró en OSF. Se declaró en la 5.ª actualización del registro (04/12/2026), con los apartados a–d.

**Corrección de datos (no es una modificación):** R1 confirmó que R0455 y R0456 son la misma tesis (mismo autor y año, resumen idéntico; repositorios TDX y UAB DDD). Se conserva R0455; quedan 457 registros únicos para el cribado y 70 duplicados eliminados.

## Referencias

Byrt, T., Bishop, J. y Carlin, J. B. (1993). Bias, prevalence and kappa. *Journal of Clinical Epidemiology, 46*(5), 423–429. https://doi.org/10.1016/0895-4356(93)90018-V

Dybå, T. y Dingsøyr, T. (2008). Empirical studies of agile software development: A systematic review. *Information and Software Technology, 50*(9–10), 833–859. https://doi.org/10.1016/j.infsof.2008.01.006

Grant, M. J. y Booth, A. (2009). A typology of reviews: An analysis of 14 review types and associated methodologies. *Health Information & Libraries Journal, 26*(2), 91–108. https://doi.org/10.1111/j.1471-1842.2009.00848.x

McHugh, M. L. (2012). Interrater reliability: The kappa statistic. *Biochemia Medica, 22*(3), 276–282. https://doi.org/10.11613/BM.2012.031

Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., Chou, R., Glanville, J., Grimshaw, J. M., Hróbjartsson, A., Lalu, M. M., Li, T., Loder, E. W., Mayo-Wilson, E., McDonald, S., … Moher, D. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ, 372*, n71. https://doi.org/10.1136/bmj.n71

Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S., Ayala, A. P., Moher, D., Page, M. J., Koffel, J. B. y PRISMA-S Group. (2021). PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Systematic Reviews, 10*(1), 39. https://doi.org/10.1186/s13643-020-01542-z

Webster, J. y Watson, R. T. (2002). Analyzing the past to prepare for the future: Writing a literature review. *MIS Quarterly, 26*(2), xiii–xxiii. https://doi.org/10.2307/4132319

## Apéndice A. Cadenas literales por base

**Scopus (búsqueda avanzada; el tesista copia la cadena tal cual):**

```
TITLE-ABS-KEY ( "tacit knowledge" OR "know-how" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "knowledge externalization" OR "work instruction*" OR "standard operating procedure*" ) AND TITLE-ABS-KEY ( manufactur* OR "shop floor" OR shopfloor OR "machine shop" OR metalworking OR industrial OR sme* OR "small business*" OR "micro-enterprise*" OR microenterprise* OR craft* OR maintenance OR technician* ) AND TITLE-ABS-KEY ( "speech recognition" OR asr OR whisper OR "voice assistant*" OR "large language model*" OR llm* OR "generative AI" OR "generative artificial intelligence" OR "vision-language" OR multimodal ) AND PUBYEAR > 2015 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Spanish" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
```

**Web of Science Core Collection (búsqueda avanzada):**

```
TS=("tacit knowledge" OR "know-how" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "knowledge externalization" OR "work instruction*" OR "standard operating procedure*") AND TS=(manufactur* OR "shop floor" OR shopfloor OR "machine shop" OR metalworking OR industrial OR SME* OR "small business*" OR "micro-enterprise*" OR microenterprise* OR craft* OR maintenance OR technician*) AND TS=("speech recognition" OR ASR OR Whisper OR "voice assistant*" OR "large language model*" OR LLM* OR "generative AI" OR "generative artificial intelligence" OR "vision-language" OR multimodal)
```
Filtros: años de publicación 2016–2026; tipos de documento *Article* y *Proceeding Paper*; idiomas *English*, *Spanish* y *Portuguese*.

**IEEE Xplore** (*Command Search*, todos los metadatos):
```
("tacit knowledge" OR "know-how" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "work instruction*") AND (manufactur* OR "shop floor" OR industrial OR SME OR "small business" OR maintenance OR technician*) AND ("speech recognition" OR ASR OR Whisper OR "large language model*" OR LLM OR "generative AI" OR "vision-language" OR multimodal)
```
Filtros: 2016–2026; *Conferences* y *Journals*. La cadena está reducida para respetar el límite de términos de IEEE.

**ACM Digital Library** (búsqueda avanzada en el resumen):
```
Abstract:("tacit knowledge" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "work instruction") AND Abstract:(manufacturing OR "shop floor" OR industrial OR SME OR "small business" OR maintenance OR technician) AND Abstract:("speech recognition" OR ASR OR Whisper OR "large language model" OR LLM OR "generative AI" OR "vision-language" OR multimodal)
```
Filtro: 2016–2026. *Ejecución (01/11/2026):* Basic Edition, sin filtro de tipo de documento (precisión 3); la URL de la consulta está en `AC-01_20261101_csl.json` («query_url»).

**LA Referencia y ALICIA** (en español; otras vías):
```
("conocimiento tácito" OR "gestión del conocimiento" OR "conocimiento experto") AND ("inteligencia artificial" OR "reconocimiento de voz" OR "modelo de lenguaje")
```
