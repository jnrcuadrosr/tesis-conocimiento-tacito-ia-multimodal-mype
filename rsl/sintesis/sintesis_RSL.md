# Síntesis de la revisión sistemática (Lab 6, fase 8, pasos 1 y 2)

<!-- Redactado el 04/12/2026 por experto-revisiones-sistematicas (agente de IA), por delegación del tesista (04/12/2026), desde los datos finales de la extracción (03_LITERATURA/05_RSL_PRISMA/extraccion/final/, commit 46057a0) y los cuadros que genera sintesis_tablas.py. Todas las cifras de este texto salen de esos CSV y se pueden recalcular con: .venv/Scripts/python.exe -I -X utf8 03_LITERATURA/05_RSL_PRISMA/sintesis/sintesis_tablas.py (salida: sintesis_tablas.md y .csv). Las marcas «[LECTURA FINAL]» señalan decisiones conservadoras que el tesista debe leer antes de entregar (modificación 14: R1 lee la síntesis y las conclusiones; lectura, no verificación). Para el profesor, las marcas se resuelven o se retiran. -->

## Alcance y método de la síntesis

La síntesis sigue el plan registrado en OSF (https://osf.io/usf8a/; protocolo, sección 8) con sus modificaciones declaradas (PRISMA 2020, ítem 24c). Es narrativa y no hay metaanálisis, porque los estudios no miden el mismo efecto con métricas combinables (Grant y Booth, 2009). Comprende un mapeo descriptivo, la matriz conceptual de Webster y Watson (2002) en los dos grupos de la modificación 4 (2022–2026 y 2016–2021) y la aplicación del criterio de conclusión registrado: una condición es una brecha si ningún estudio incluido la evalúa empíricamente.

La matriz tiene una fila por estudio y doce columnas registradas. La primera, M01, es el tipo de conocimiento capturado. Las otras once, M02 a M12, son condiciones: voz (M02); imagen o video (M03); IA generativa (M04); validación por el experto (M05); ruido industrial (M06); idioma distinto del inglés (M07); micro o pequeña empresa (M08); conectividad limitada (M09); costo medido (M10); transferencia medida (M11), y evaluación en campo (M12). Cada celda de M02 a M12 tiene uno de tres valores (precisión 7a): **E**, si los datos de la evaluación del propio estudio se obtienen en esa condición; **D**, si el estudio la declara, la tiene en cuenta en el diseño o la propone como trabajo futuro, sin datos de su evaluación en ella, y **N**, si no la trata. Un valor dudoso lleva en su evidencia la marca «Límite:».

Los datos proceden de la extracción descrita en las modificaciones 13 y 14. R2 (una instancia de Claude Opus 5.5) extrajo los 20 campos descriptivos (F01–F20), puntuó la calidad y codificó la matriz desde el texto completo. R3 (otra instancia del mismo modelo, en sesiones separadas) codificó la matriz y la calidad a ciegas y verificó después los campos F. Un adjudicador (otra instancia del mismo modelo) resolvió los desacuerdos sin saber de quién era cada valor. Ningún humano verificó los valores finales; R1, el tesista, lee esta síntesis antes de entregarla. El sintetizador no estuvo cegado («Synthesist blinding», como se registró). En la síntesis, R3 solo comprueba las reglas de coherencia del formulario (modificación 14); la última ejecución no dio hallazgos, después de corregir el único que hubo (R0457, F07; `extraccion/final/correcciones_coherencia.csv`). La misma capa recoge una corrección bibliográfica, que no es de coherencia: el año de Kaur et al. [R0180] (F02), de 2026 a 2025 (verificación de referencias G2, 04/12/2026).

Los estudios se citan por su autor y año, con el identificador del registro entre corchetes. El año es el de publicación (F02). Coincide con el de la línea del registro en 19 estudios; en Kaur et al. [R0180] el registro de Scopus daba 2026, mientras que la cabecera del PDF y Crossref dan 2025 (la versión en línea es de 2026), y F02 se corrigió a 2025 en la capa de correcciones (auditoría G2-cap02). El cambio no afecta al grupo de la síntesis. Las referencias completas están en `referencias_estudios_incluidos.md`.

## (a) Mapeo descriptivo

Se incluyeron 20 estudios. Los 20 pertenecen al grupo 2022–2026: 3 son de 2024, 6 de 2025 y 11 de 2026 (Cuadro 1). El grupo 2016–2021 no tiene ningún estudio incluido. El Cuadro 2 sigue a los dos grupos a lo largo del flujo. De los 457 registros únicos cribados por título y resumen, 47 eran de 2016–2021; 9 de ellos pasaron a texto completo, 5 se obtuvieron y se evaluaron, y 4 no se recuperaron. Ninguno de los 5 evaluados cumplió los criterios.

*Cuadro 1*

**Estudios incluidos por año y grupo de la síntesis**

| Año (F02) | Grupo | Estudios | % |
|---|---|---|---|
| 2024 | 2022–2026 | 3 | 15,0 |
| 2025 | 2022–2026 | 6 | 30,0 |
| 2026 | 2022–2026 | 11 | 55,0 |
| Total | — | 20 | 100,0 |

*Nota.* Año de publicación; Kaur et al. [R0180] cuenta en 2025 (corrección G2-cap02). *Fuente.* `extraccion/final/extraccion_final.csv` (F02) y `final/correcciones_coherencia.csv`; `sintesis_tablas.md`, Cuadro B1.

*Cuadro 2*

**Grupos de la síntesis a lo largo del flujo de selección**

| Etapa | 2016–2021 | 2022–2026 | Total |
|---|---|---|---|
| Registros únicos cribados por título y resumen | 47 | 410 | 457 |
| Buscados en texto completo | 9 | 152 | 161 |
| Texto completo obtenido y evaluado | 5 | 75 | 80 |
| No recuperados (modificación 11) | 4 | 77 | 81 |
| Incluidos | 0 | 20 | 20 |

*Fuente.* `exportaciones/RSL_unicos_20261101_revisado.csv` (sin R0456, duplicado confirmado), `texto_completo/manifiesto_TC.csv` y datos finales; `sintesis_tablas.md`, Cuadro A. El año es el del registro.

Por tipo de publicación, 13 estudios son ponencias (65 %) y 7 son artículos de revista (35 %); no hay tesis. Por país de la afiliación del primer autor (F03), predominan Alemania (5), China (3) y Estados Unidos (3), seguidos de Francia (2) y de Austria, Corea del Sur, India, Japón y los Países Bajos (1 cada uno); en 2 estudios el país no consta. Ninguno de los 18 primeros autores con país informado tiene afiliación en América Latina. Por diseño (F05), 18 estudios son de ciencia del diseño, es decir, construyen y evalúan un artefacto. Los otros 2 son la descripción de un proyecto con un prototipo indicativo (Toma y Serles, 2024 [R0192]) y unos talleres con profesionales al inicio de un proyecto de ciencia del diseño, sin evaluación del artefacto (Finkel y Wurster, 2026 [R0457]) (Cuadro 3).

*Cuadro 3*

**Tipo de publicación, país del primer autor y diseño de los 20 estudios**

| Variable | Categoría | Estudios |
|---|---|---|
| Tipo de publicación (F04) | Ponencia | 13 |
| | Artículo | 7 |
| | Tesis | 0 |
| País de la afiliación del primer autor (F03) | Alemania | 5 |
| | China | 3 |
| | Estados Unidos | 3 |
| | Francia | 2 |
| | Austria, Corea del Sur, India, Japón, Países Bajos | 1 cada uno |
| | No informado | 2 |
| Diseño (F05) | Ciencia del diseño | 18 |
| | Otro (descripción de proyecto; talleres sin evaluación) | 2 |

*Fuente.* Datos finales (F03, F04, F05); `sintesis_tablas.md`, Cuadros B2–B4.

En cuanto al tipo de conocimiento (M01, que copia F08), 12 estudios capturan conocimiento experto o de dominio, 11 conocimiento procedimental y 10 conocimiento que los propios autores llaman tácito; un estudio puede declarar varios tipos (Cuadro 4). La entrada dominante es el texto (17 estudios); la voz aparece en 7, el video en 5 y la imagen en 4. Diecinueve estudios usan un modelo de lenguaje y 18 un modelo que genera contenido; 5 usan reconocimiento de voz y 1 un modelo de visión y lenguaje. La evaluación es casi siempre artificial, es decir, en laboratorio, con datos de prueba o con datos reales evaluados fuera de la empresa (16 estudios); 1 es naturalista, 1 combina ambos entornos y 2 no evalúan ningún artefacto. El tamaño de la empresa no aplica en 9 estudios (no hay empresa), no se informa en 7, es grande en 2, es una pequeña o mediana empresa sin distinguir en 1 y, en el restante, son 14 empresas descritas solo por su número de empleados (Finkel y Wurster, 2026 [R0457]). Ningún estudio trata el ruido acústico (F14: 20 «No»).

*Cuadro 4*

**Tipo de conocimiento, modalidades de entrada, técnicas de IA y entorno de evaluación**

| Variable | Categoría | Estudios (de 20) |
|---|---|---|
| Tipo de conocimiento (M01) | Experto o de dominio | 12 |
| | Procedimental | 11 |
| | Tácito | 10 |
| | Otro (declarativo) | 1 |
| Modalidades de entrada (F09) | Texto | 17 |
| | Voz | 7 |
| | Video | 5 |
| | Imagen | 4 |
| | Otras (sensores, gestos, trazas) | 5 |
| Técnicas de IA (F10) | Modelo de lenguaje | 19 |
| | Algún modelo generativo | 18 |
| | Reconocimiento de voz | 5 |
| | Modelo de visión y lenguaje | 1 |
| Entorno de evaluación (F15) | Artificial | 16 |
| | Naturalista | 1 |
| | Ambos | 1 |
| | Sin evaluación | 2 |

*Nota.* Un estudio puede tener varias categorías en las tres primeras variables. *Fuente.* Datos finales; `sintesis_tablas.md`, Cuadros B5–B8.

## (b) Matriz conceptual

El Cuadro 5 es la matriz conceptual del grupo 2022–2026, con los 20 estudios ordenados por año y autor, y con la fila de esta tesis al final. La cruz † indica que la evidencia del valor es un caso límite («Límite:»), y la doble cruz ‡, que R2 y R3 discreparon a ciegas y el valor lo fijó el adjudicador. Las dos marcas sirven para la lectura de robustez del apartado (d).

*Cuadro 5*

**Matriz conceptual de los estudios incluidos (grupo 2022–2026) y ubicación de esta tesis**

| Estudio [ID] | M01 Conocimiento | M02 Voz | M03 Imagen o video | M04 IA generativa | M05 Validación del experto | M06 Ruido industrial | M07 Idioma no inglés | M08 Micro o pequeña empresa | M09 Conectividad limitada | M10 Costo medido | M11 Transferencia medida | M12 Evaluación en campo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fernandez et al. (2024) [R0228] | Procedimental; experto | E† | N | D† | E | N | E | N | N | E† | D‡ | D† |
| Naqvi et al. (2024) [R0217] | Tácito; experto | D†‡ | N | D | E† | N | D† | N | D†‡ | N | D | D |
| Toma y Serles (2024) [R0192] | Procedimental | N | N | D | D | N | N | N | N | N | D†‡ | D |
| Holvoet et al. (2025) [R0134] | Procedimental | D† | D | E† | D | N | N | N | D | D | D† | D |
| Ji et al. (2025) [R0063] | Tácito; procedimental | D† | E | E† | D†‡ | N | N | N | N | N | D† | D |
| Kaur et al. (2025) [R0180] | Procedimental; declarativo | D† | D† | E† | N | N | D | N | D† | N | D | N |
| Morioka et al. (2025) [R0214] | Experto | N | N | E | E | N | E† | N | N | D | N | N |
| Naussedat et al. (2025) [R0183] | Procedimental | D | E† | E | D† | N | D† | D | N | D | D† | D |
| Y. Liu et al. (2025) [R0105] | Experto | N | N | E† | E | N | D† | N | D | D†‡ | N | D† |
| Akbas et al. (2026) [R0152] | Tácito; procedimental | E† | D†‡ | E† | N | N | D† | N | N | N | D | D† |
| Aryal et al. (2026) [R0132] | Tácito; experto | N | N | E | E† | N | N | N | D | D | D† | E |
| Badrinarayanan (2026) [R0458] | Tácito; procedimental | D | D† | D† | D | N | D | D† | N | D | E† | E† |
| Bischoff et al. (2026) [R0009] | Experto | N | N | E† | D† | N | D† | N | D | N | D† | D |
| Chavan y Krüger (2026) [R0231] | Procedimental; experto | E | E | E | E† | N | N | N | D† | D† | D | D† |
| Cho (2026) [R0052] | Tácito; experto | N | N | E | E† | N | E | D | D† | D† | N | D† |
| Finkel y Wurster (2026) [R0457] | Tácito | D | D† | D | D† | N | N | D† | N | D† | D | D |
| Huang et al. (2026) [R0027] | Tácito; experto | N | N | E | E† | N | N | N | N | D | N | N |
| Ren et al. (2026) [R0034] | Experto | N | N | E† | E† | N | E†‡ | N | D | D† | N | D† |
| Sun et al. (2026) [R0358] | Tácito; procedimental; experto | N | E† | E | E | N | N | N | N | D | E† | D |
| Ulan uulu et al. (2026) [R0220] | Tácito; procedimental; experto | D† | N | D† | E | N | N | N | N | D†‡ | E† | D† |
| **Estudios con E (de 20)** | — | **3** | **4** | **14** | **11** | **0** | **4** | **0** | **0** | **1** | **3** | **2** |
| **Esta tesis** (lo que se propone evaluar; sin resultados) | Procedimental (núcleo); tácito y procedimental (campo) | Prevista (núcleo y campo) | Prevista (núcleo y campo) | Prevista (núcleo y campo) | Prevista (campo) | Prevista: núcleo (ruido del taller mezclado) y campo | Prevista: español; español andino solo en el campo | Prevista (campo) | Prevista: núcleo (cortes simulados; verificación) y campo | Prevista (campo) | Prevista (extensión) | Prevista (campo) |

*Nota.* E = evaluada empíricamente; D = declarada o de diseño; N = ausente. † = caso límite; ‡ = valor adjudicado tras un desacuerdo ciego entre R2 y R3. En M01, «experto» abrevia «experto o de dominio». La fila de esta tesis no es una extracción: resume lo que el Capítulo I se propone evaluar. «Núcleo» es la evaluación técnica en condiciones de taller controladas; «campo», la instanciación con el experto del caso, sujeta a su consentimiento; «extensión», la transferencia al personal nuevo, sujeta a que se incorpore personal antes del 31 de octubre de 2027. En la última fila, cada celda dice en qué nivel de alcance (núcleo, campo o extensión) prevé la tesis obtener datos en esa condición, con los mismos criterios de la extracción; las celdas de campo dependen del consentimiento del experto, y las de extensión, de que sus condiciones se cumplan antes del 31 de octubre de 2027. [LECTURA FINAL: la fila de la tesis la escribe el sintetizador por delegación; el formulario v2, §3, prevé que la escriban el orquestador y R1.] *Fuente.* `extraccion/final/matriz_conceptual.csv` y `extraccion_final.csv` (marcas † y ‡); Capítulo I (objetivos e hipótesis) para la última fila; `sintesis_tablas.md`, Cuadro C.

**El grupo 2016–2021 está vacío.** Ningún estudio de ese periodo cumplió los criterios entre los 5 que se pudieron leer completos; otros 4 no se recuperaron (Cuadro 2). Por eso la síntesis no puede describir la trayectoria del problema antes de los modelos generativos, como preveía la modificación 4. El vacío no significa que antes de 2022 no se investigara la captura de conocimiento con reconocimiento de voz o modelos de lenguaje. Significa, más bien, tres cosas que no pueden separarse con estos datos. Primero, la cadena exigía términos de voz, lenguaje o multimodalidad (bloque B3), varios de ellos propios de la era generativa («large language model», «generative AI»), y solo recuperó 47 registros de ese periodo. Segundo, 4 de los 9 textos de ese periodo no se recuperaron. Tercero, el primer estudio incluido es de 2024, de modo que los incluidos describen solo los últimos tres años. Las conclusiones de esta revisión se refieren, por tanto, a la literatura de 2024 a 2026.

## (c) Síntesis narrativa por condición

**Voz (M02).** Tres estudios evalúan con habla real de personas. Chavan y Krüger (2026) [R0231] graban demostraciones de montaje y desmontaje con video en primera y tercera persona y la narración hablada del experto, la transcriben y extraen de ella un grafo de pasos con un modelo de lenguaje, que después guía al trabajador. Akbas et al. (2026) [R0152] evalúan un sistema de recuperación sobre las transcripciones del habla de expertos del soplado de vidrio, sin evaluar el reconocimiento de voz (caso límite). Fernandez et al. (2024) [R0228] evalúan un sistema de diálogo industrial con órdenes de voz, pero no describen la grabación ni el reconocedor (caso límite). En otros ocho estudios la voz es solo de diseño o de interfaz: se usa para dar órdenes o consultar, no para capturar (Ji et al., 2025 [R0063]; Kaur et al., 2025 [R0180]); está en el sistema planificado (Naussedat et al., 2025 [R0183]; Finkel y Wurster, 2026 [R0457]; Badrinarayanan, 2026 [R0458]); se simula con texto escrito (Holvoet et al., 2025 [R0134]); se graba para que los investigadores codifiquen a mano (Ulan uulu et al., 2026 [R0220]), o se menciona de pasada (Naqvi et al., 2024 [R0217]). Ninguno de los tres que evalúan la voz lo hace con ruido de planta.

**Imagen o video (M03).** Cuatro estudios procesan imágenes o video en su evaluación: Chavan y Krüger (2026) [R0231], con el video de las demostraciones; Ji et al. (2025) [R0063], que capturan la forma de la pieza en un torno de alfarero con un sistema de realidad mixta; Sun et al. (2026) [R0358], que comparan imágenes de prendas en el patronaje (caso límite), y Naussedat et al. (2025) [R0183], que generan instrucciones de montaje a partir de fotos del producto, no de la ejecución del experto (caso límite). En otros cinco, la imagen o el video se capturan sin procesarlos en la evaluación o son de diseño.

**Captura conjunta de la demostración y la explicación (M02 y M03).** Un único estudio evalúa a la vez la voz y la imagen o el video: Chavan y Krüger (2026) [R0231], en condiciones artificiales, con grabaciones de laboratorio y sin informar el idioma (Cuadro 7, apartado f).

**IA generativa (M04).** Es la condición más evaluada: en 14 estudios un modelo generativo produce el conocimiento estructurado y se evalúa esa salida, por ejemplo reglas de tolerancias (Huang et al., 2026 [R0027]), grafos de conocimiento de activos o de modos de falla (Morioka et al., 2025 [R0214]), datos estructurados de bitácoras de mantenimiento en coreano (Cho, 2026 [R0052]) o grafos de pasos de desmontaje (Chavan y Krüger, 2026 [R0231]). En 7 de los 14 la evaluación es un caso límite, porque lo evaluado son respuestas generadas a consultas más que un documento de conocimiento. En los otros 6 el modelo generativo es de diseño, se usa para otra tarea o no se evalúa su salida.

**Validación por el experto (M05).** Once estudios informan los resultados de una revisión experta de la salida; en 6 es un caso límite, porque la revisión se informa solo de forma cualitativa, porque los expertos califican respuestas y no la base de conocimiento, o porque no consta que quien revisa sea un experto del dominio. Los casos más claros son la calificación de respuestas por ingenieros con experiencia (Y. Liu et al., 2025 [R0105]), la evaluación de la base de conocimiento por un experto que había elaborado el análisis de modos de falla (Morioka et al., 2025 [R0214]), la evaluación ciega por expertos de los artefactos de patronaje (Sun et al., 2026 [R0358]) y la revisión experta disparada por los turnos que el usuario marca como no válidos (Fernandez et al., 2024 [R0228]). En la mayoría, la validación es un control de la calidad de la salida, no el mecanismo por el que el experto aprueba lo capturado durante su trabajo.

**Ruido industrial (M06).** Ningún estudio lo evalúa, lo considera en el diseño ni lo menciona (20 «N»). Es la única condición sin ningún valor E o D.

**Idioma distinto del inglés (M07).** Cuatro estudios evalúan conocimiento en otro idioma: coreano (Cho, 2026 [R0052]), japonés (Morioka et al., 2025 [R0214], caso límite), alemán junto con inglés (Ren et al., 2026 [R0034], caso límite y valor adjudicado) y español (Fernandez et al., 2024 [R0228]). En este último, el español se declara en los dos escenarios industriales evaluados; la extracción no registra la variedad del español ni el país del caso. Ningún estudio trata una variedad regional del español, la jerga de un oficio en ese idioma ni el habla de expertos en un idioma distinto del inglés con ruido. En siete estudios el idioma es solo una mención o un trabajo futuro.

**Micro o pequeña empresa (M08).** Ningún estudio evalúa en una empresa que declare como micro o pequeña. Badrinarayanan (2026) [R0458] presenta un caso en una pequeña o mediana empresa manufacturera sin distinguir su tamaño (caso límite, que el formulario codifica como D); es el único estudio con un caso en una empresa de ese segmento. Finkel y Wurster (2026) [R0457] incluyen empresas descritas solo por su número de empleados, pero no evalúan ningún artefacto (caso límite). Cho (2026) [R0052] y Naussedat et al. (2025) [R0183] solo mencionan las restricciones de las pequeñas y medianas empresas como motivación del diseño.

**Conectividad limitada (M09).** Ningún estudio afirma haber evaluado sin conexión ni mide el efecto de la conectividad. Nueve la tratan como diseño (D). Varios ejecutan los modelos en un equipo local o en la empresa sin afirmar que la evaluación se hiciera sin conexión; por ejemplo, Ren et al. (2026) [R0034], en un PC estándar; Y. Liu et al. (2025) [R0105], con el modelo desplegado en local, y Aryal et al. (2026) [R0132], con los agentes ejecutados en local mediante Ollama. La extracción registra como caso límite cuatro de los nueve, porque la ejecución local es parcial o ambigua: una estación de trabajo local (Chavan y Krüger, 2026 [R0231]), un despliegue en la empresa con los datos construidos mediante una API remota (Cho, 2026 [R0052]), un «servidor local» que usa modelos comerciales (Kaur et al., 2025 [R0180]) y una nube industrial privada (Naqvi et al., 2024 [R0217]). En el campo F12, 4 estudios indican que el sistema funciona sin conexión, 6 que depende de la nube o de una interfaz de programación remota y 10 no lo dicen.

**Costo medido (M10).** Solo Fernandez et al. (2024) [R0228] miden el esfuerzo de capturar el conocimiento: el tiempo que el experto dedicó a revisar y actualizar el grafo de conocimiento, sin describir el método de medición y con la comparación con otros métodos solo afirmada (caso límite). En otros 13 estudios el costo o el esfuerzo aparece como motivación o como afirmación sin datos, por ejemplo que el sistema reduce las horas de los expertos (Naussedat et al., 2025 [R0183]) o la carga de preparar los datos (Badrinarayanan, 2026 [R0458]). Ningún estudio compara con datos el costo de documentar con IA frente al de documentar a mano.

**Transferencia medida (M11).** Tres estudios miden la transferencia a otras personas, los tres como caso límite. Sun et al. (2026) [R0358] miden el desempeño de novatos con apoyo de trazas de expertos frente a una línea base, no el aprendizaje duradero. Ulan uulu et al. (2026) [R0220] miden la calidad de lo que produce un no experto con el agente. Badrinarayanan (2026) [R0458] informa una reducción del tiempo de incorporación de técnicos nuevos sin describir cómo se midió. En otros 12 estudios la transferencia es una motivación o un trabajo futuro.

**Evaluación en campo (M12).** Dos estudios evalúan con usuarios reales en su lugar de trabajo. Aryal et al. (2026) [R0132] informan que, durante dos meses, 30 prensas plegadoras interactuaron con un agente de preguntas y respuestas, que generó 138 preguntas dirigidas, respondidas por los expertos de la planta (F11). Badrinarayanan (2026) [R0458] presenta indicadores operativos antes y después del despliegue, en un caso que el propio estudio llama ilustrativo y sin método de recogida (caso límite). En otros 15 estudios la evaluación en campo es un trabajo futuro, una integración sin datos o una afirmación sin descripción de usuarios reales.

**Recursos escasos.** La pregunta RQ3 menciona los recursos escasos, que no tienen columna en la matriz registrada (formulario v2, §6). De forma narrativa: ningún estudio mide el costo del sistema para una empresa pequeña; 4 declaran que funcionan sin conexión, varios usan modelos abiertos ejecutados en local (F10, F12) y ninguno evalúa en una microempresa.

## (d) Brecha y robustez

**Regla registrada.** Una condición es una brecha si ningún estudio incluido la evalúa empíricamente (E). La precisión 7b añade una lectura de robustez: la brecha solo se informa como robusta si se mantiene cuando los casos límite se cuentan como E. La modificación 14 amplía esa lectura a los valores en los que R2 y R3 discreparon a ciegas. Si la conclusión cambia entre lecturas, se informan las dos.

*Cuadro 6*

**Brecha por condición y su robustez (n = 20)**

| Condición | Estudios con E | Casos límite no E | Desacuerdos no E | E en lectura 7b | E en lectura mod. 14 | Conclusión |
|---|---|---|---|---|---|---|
| M02 Voz | 3 | 5 | 1 | 8 | 8 | No es brecha |
| M03 Imagen o video | 4 | 4 | 1 | 8 | 8 | No es brecha |
| M04 IA generativa | 14 | 3 | 0 | 17 | 17 | No es brecha |
| M05 Validación por el experto | 11 | 4 | 1 | 15 | 15 | No es brecha |
| **M06 Ruido industrial** | **0** | 0 | 0 | **0** | **0** | **Brecha robusta** |
| M07 Idioma distinto del inglés | 4 | 5 | 0 | 9 | 9 | No es brecha |
| **M08 Micro o pequeña empresa** | **0** | 2 | 0 | 2 | 2 | **Brecha no robusta** |
| **M09 Conectividad limitada** | **0** | 4 | 1 | 4 | 4 | **Brecha no robusta** |
| M10 Costo medido | 1 | 6 | 2 | 7 | 7 | No es brecha |
| M11 Transferencia medida | 3 | 6 | 2 | 9 | 10 | No es brecha |
| M12 Evaluación en campo | 2 | 7 | 0 | 9 | 9 | No es brecha |

*Nota.* Los desacuerdos no E pueden coincidir con casos límite; la lectura de la modificación 14 no los cuenta dos veces. *Fuente.* `extraccion/final/robustez_brecha.csv`, recalculado por `sintesis_tablas.py` (Cuadro D, principal).

Con la regla registrada, tres condiciones son brechas: el ruido industrial (M06), la micro o pequeña empresa (M08) y la conectividad limitada (M09). Solo la primera es robusta: ningún estudio la evalúa en ninguna lectura, porque ninguno la trata.

Las otras dos no son robustas y se informan con sus dos lecturas. **M08:** en la lectura principal, ningún estudio evalúa en una micro o pequeña empresa; en la lectura de robustez, 2 lo harían, que son los dos casos límite descritos en (c): Badrinarayanan (2026) [R0458], con un caso en una pequeña o mediana empresa sin distinguir, y Finkel y Wurster (2026) [R0457], con empresas descritas por su número de empleados. El segundo no evalúa ningún artefacto, de modo que contarlo como E es una cota muy conservadora; la regla es mecánica y se aplica tal como se registró. **M09:** en la lectura principal, ningún estudio evalúa con conectividad limitada; en la de robustez, 4 lo harían, que son esos cuatro casos límite descritos en (c). [LECTURA FINAL: se informa como brecha no robusta, la opción más conservadora.]

## (e) Calidad y análisis de sensibilidad

La calidad se puntuó con los 11 criterios de Dybå y Dingsøyr (2008), con 0 o 1 punto cada uno, sin la regla de parada (precisión 7c); la calidad no excluye estudios. Las puntuaciones van de 3 a 11, con una mediana de 8,5 y una media de 8,0 (Cuadro F2 de `sintesis_tablas.md`). Dos estudios obtienen 11: Naqvi et al. (2024) [R0217] y Ulan uulu et al. (2026) [R0220]. El criterio menos cumplido es Q09, la consideración de la relación entre el investigador y los participantes (5 de 20 estudios); le siguen Q05, la estrategia de reclutamiento (9), y Q08, el rigor del análisis (10). Once estudios tienen una condición de comparación definida (Q06); todos nombran un modelo o sistema base, y uno, Sun et al. (2026) [R0358], compara además con la práctica humana (caso límite) (`extraccion/final/informe_final.md`, «Comparador de Q06»).

**Tercio inferior** (precisión 7d): k = ⌈20/3⌉ = 7 estudios, con 7 puntos el séptimo y sin empatados adicionales. Lo forman Toma y Serles (2024) [R0192], con 3; Holvoet et al. (2025) [R0134] y Badrinarayanan (2026) [R0458], con 4; Kaur et al. (2025) [R0180] y Naussedat et al. (2025) [R0183], con 6, e Y. Liu et al. (2025) [R0105] y Fernandez et al. (2024) [R0228], con 7. La variante sin empatados no se aplica, porque el tercio no supera la mitad.

**Sensibilidad sin el tercio inferior** (n = 13). Las tres brechas se mantienen con la misma robustez: M06 sigue siendo robusta (0 en todas las lecturas); M08 (0 E; 1 en la lectura de robustez) y M09 (0 E; 3) siguen siendo no robustas. Cambia una conclusión: **el costo medido (M10) pasa a ser una brecha no robusta** (0 E; 5 en la lectura de robustez), porque el único estudio que lo mide, Fernandez et al. (2024) [R0228], está en el tercio inferior. Las demás condiciones siguen sin ser brechas, aunque con menos estudios: la voz con 2 y la evaluación en campo con 1 (Aryal et al., 2026 [R0132]), porque Fernandez et al. (2024) [R0228] y Badrinarayanan (2026) [R0458] salen del análisis. La evidencia más próxima a las condiciones del caso (voz en español, costo, transferencia y campo en una pequeña o mediana empresa) se concentra, así, en dos estudios de baja calidad metodológica.

**Sensibilidad sin Badrinarayanan (2026) [R0458]** (n = 19; análisis no registrado, añadido el 04/12/2026). El DOI de su registro (10.5281/zenodo.20583601) es el de un depósito que Zenodo retiró el 24/11/2026 con el motivo «fraud» y la nota «User was blocked» (API de Zenodo, consultada el 04/12/2026). La revista (*International Journal of Intelligent Systems and Applications in Engineering*, 14(1s), 1198–1207, artículo 8332) mantiene el artículo, sin DOI propio y sin aviso de retractación. Con esa información no se puede saber si el motivo se refiere al contenido del artículo o solo a la cuenta que lo depositó. El estudio sigue incluido, porque cumple los criterios registrados y la calidad no excluye; su puntuación (4 de 11) ya lo sitúa en el tercio inferior. Sin él, ninguna conclusión cambia (`sintesis_tablas.md`, Cuadro D, «Sin R0458»): M06 sigue siendo una brecha robusta; M08 (0 E; 1 en la lectura de robustez, Finkel y Wurster, 2026 [R0457], que no evalúan ningún artefacto) y M09 (0 E; 4) siguen sin serlo, y la transferencia medida (M11: 2 estudios con E) y la evaluación en campo (M12: 1, Aryal et al., 2026 [R0132]) dejan de tenerlo como apoyo, pero no pasan a ser brechas. En el Cuadro 7, la lectura amplia de «alguna de ruido, micro o pequeña empresa o conectividad» baja de 6 a 5 estudios. Retirarlo haría más clara la brecha de M08, de modo que mantenerlo es la opción conservadora.

**Sensibilidad sin las tesis sin revisión por pares.** No hay tesis entre los 20 incluidos (13 ponencias y 7 artículos), de modo que este análisis no se puede aplicar y sus resultados son idénticos a los principales (formulario v2, §4).

## (f) La brecha de esta tesis dentro del objeto de la revisión

El 06/11/2026 se fijó de antemano la regla para la brecha de los apartados 1.1 y 1.3.1. La revisión la confirma o la refuta solo dentro de su objeto, los estudios primarios de captura de conocimiento con IA, y no respecto de la formulación de la clase de problema C1 a C5 (conocimiento crítico tácito y concentrado, personal rotativo o en formación, baja madurez documental y digital, recursos restringidos y conectividad limitada). Si un estudio incluido evalúa empíricamente la captura multimodal en condiciones equivalentes, la contribución se reposiciona como réplica o extensión a la microempresa y, en el campo, al español andino, y el cambio se registra.

**La condición que activaría el reposicionamiento tiene dos lecturas.** Se entiende por condiciones equivalentes la voz con imagen o video y al menos una de las condiciones de ruido industrial, micro o pequeña empresa o conectividad limitada (criterio fijado al aplicar la regla; Cuadro 7). En la lectura principal no lo cumple ninguno; si los casos límite se cuentan como evaluados, lo cumplirían Chavan y Krüger (2026) [R0231], por su ejecución local parcial, aunque en laboratorio, sin ruido industrial y sin empresa, y Kaur et al. (2025) [R0180], solo por casos límite (declara la voz, como interfaz de consulta, y la imagen, sin evaluarlas). Por eso la contribución no se presenta como la replicación de un estudio previo, sino que, respecto de Chavan y Krüger (2026), el único que evalúa la captura conjunta, la amplía a las condiciones del caso, que exigen principios de diseño propios. El estudio con más condiciones evaluadas reúne 4 de las 11 en la lectura principal y 7 en la amplia, y ninguno evalúa con ruido industrial, en una micro o pequeña empresa o con conectividad limitada en la lectura principal (Cuadro 7). En la lectura amplia, que cuenta los casos límite y los desacuerdos como E, 6 estudios tocarían alguna de esas tres condiciones, pero ninguno evalúa la voz con ruido, porque M06 está vacía en todas las lecturas. Por tanto, la brecha de la tesis como combinación de condiciones se confirma dentro del objeto de la revisión, y esa confirmación es robusta gracias a la condición de ruido.

*Cuadro 7*

**Conjunciones de condiciones próximas a la brecha de la tesis**

| Conjunción | Lectura principal (solo E) | Lectura amplia (E, límite o desacuerdo) |
|---|---|---|
| Voz e imagen o video (M02 y M03) | 1 (R0231) | 4 (R0063, R0152, R0180, R0231) |
| Alguna de ruido, micro o pequeña empresa o conectividad (M06, M08, M09) | 0 | 6 (R0052, R0180, R0217, R0231, R0457, R0458) |
| Voz con ruido industrial (M02 y M06) | 0 | 0 |
| Voz en un idioma distinto del inglés (M02 y M07) | 1 (R0228) | 3 (R0152, R0217, R0228) |
| Validación del experto en campo (M05 y M12) | 1 (R0132) | 7 |
| Costo medido en campo (M10 y M12) | 0 | 6 |
| Máximo de condiciones M02–M12 con E en un mismo estudio | 4 (R0228, R0231, R0358) | 7 (R0228, R0231) |

*Nota.* Análisis descriptivo no registrado, para situar una brecha que es una combinación de condiciones; no sustituye a la regla registrada, que se aplica columna por columna (Cuadro 6). *Fuente.* `sintesis_tablas.md`, Cuadro E.

Los tres frentes que el apartado 1.1 da como no hallados en la revisión exploratoria quedan así:

1. **Medir el costo de documentar con estas herramientas frente al método manual.** Se confirma en su forma estrecha y con matices. La columna M10 no es una brecha en el análisis principal, porque Fernandez et al. (2024) [R0228] midieron el tiempo de revisión del experto, pero ningún estudio compara con datos ese costo con el de documentar a mano, y sin el tercio inferior M10 pasa a ser una brecha no robusta. [LECTURA FINAL: conviene reformular el frente como «ningún estudio compara con datos el costo de documentar con IA frente al método manual; uno solo mide el tiempo de revisión del experto, sin describir el método».]
2. **Evaluar la captura conjunta de la demostración y la explicación del experto.** **No se confirma en su forma general.** Chavan y Krüger (2026) [R0231] la evalúan con la narración hablada y el video de demostraciones de expertos, en condiciones de laboratorio, sin ruido de planta, sin empresa y sin idioma declarado. El frente se sostiene solo unido a las condiciones del caso. [LECTURA FINAL: el texto de 1.1 debe dejar de afirmar que no se hallaron trabajos que evalúen la captura conjunta; debe citarse este estudio y situar la diferencia en las condiciones (taller ruidoso, microempresa, español, sin conexión). No activa el reposicionamiento, porque no evalúa en condiciones equivalentes.]
3. **Evaluar el enfoque en una microempresa con ruido de taller, español andino, jerga de oficio y conectividad limitada.** Se confirma. El ruido industrial es una brecha robusta; la micro o pequeña empresa y la conectividad limitada son brechas no robustas, ningún estudio evalúa la voz con ruido industrial en ninguna lectura y, en la lectura principal, ninguno evalúa alguna de las tres. El idioma distinto del inglés no es una brecha (4 estudios, uno en español), pero ninguno trata el español andino ni evalúa el reconocimiento de voz de la jerga de oficio; dos tratan la jerga en texto (Akbas et al., 2026 [R0152]; Cho, 2026 [R0052]). Esas dos precisiones no tienen columna en la matriz registrada y se sostienen solo de forma narrativa, con los campos F13 y F14.

La revisión no puede confirmar ni refutar que falte una formulación de la clase C1 a C5, ni la ausencia de un corpus público de español andino transcrito: ninguna de las dos está en su objeto.

Lo que sí añade a la tesis es que las condiciones técnicas por separado (voz, imagen o video, IA generativa y validación por el experto) ya tienen evaluaciones empíricas desde 2024, casi todas en condiciones artificiales; lo que falta es su evaluación conjunta en el entorno de una microempresa. Es coherente con el cuadrante de mejora en que la justificación teórica (apartado 1.3.1) sitúa la contribución.

Dos precisiones para usar estos estudios en el Capítulo I. Primero, el apartado 1.1 dice que el marco de Badrinarayanan (2026) [R0458] se ilustró con cifras de otros estudios; la extracción confirma que sus cifras de recuperación proceden de la literatura, pero codifica como evaluación en campo y transferencia medida (casos límite) los indicadores operativos de su caso, presentado como ilustrativo y sin método de recogida. Además, el depósito de Zenodo que daba su DOI se retiró por «fraud» (apartado e), y conviene citarlo por la URL de la revista y con esa cautela. [LECTURA FINAL: conviene ajustar la frase de 1.1 para que diga las dos cosas y la cautela; texto propuesto en `_HARNESS/H10_cap03/D_badrinarayanan_kaur.md`.] Segundo, Finkel y Wurster (2026) [R0457] no evalúan ningún sistema, lo que coincide con el apartado 1.1.

## (g) Limitaciones de la síntesis

1. **La IA como revisores, con un mismo modelo.** R2, R3 y el adjudicador son instancias de Claude Opus 5.5, y los *prompts* los redactó otro agente del mismo modelo. Ningún humano verificó los valores finales (modificación 14). Esta síntesis la redactó también un agente de IA por delegación del tesista. Sus errores pueden estar correlacionados: en la auditoría de la extracción, dos sesiones independientes repitieron la misma cita no literal. Es una desviación del principio registrado de que el revisor de IA no toma decisiones finales.
2. **Acuerdo optimista.** El acuerdo ciego entre R2 y R3 fue alto: en la matriz de tres categorías, 211 de 220 pares (p₀ = 0,959; κ = 0,936, IC 95 % por *bootstrap* de 0,894 a 0,971); en la calidad, 213 de 220 (κ = 0,921; de 0,845 a 0,975) (`extraccion/acuerdo/acuerdo_ciego_R2_R3.csv`). Con el mismo modelo en los dos lados, es una estimación probablemente optimista de la fiabilidad e indica reproducibilidad dentro del modelo, no exactitud. Se informa solo de forma descriptiva.
3. **La verificación de los campos F no fue ciega.** R3 verificó los campos F viendo los valores de R2 y cambió 4 de 400 filas (1,0 %): 3 «Corregir valor» y 1 «Corregir página o evidencia». La cifra describe cuánto cambió R3, no es una tasa de error y puede infraestimar los errores por anclaje. Los campos F alimentan el mapeo y las reglas de coherencia de la matriz.
4. **Posible sesgo de posición en la adjudicación.** De las 9 adjudicaciones de la matriz, en 8 el adjudicador eligió el valor rotulado «B» (6 a favor de R3 y 3 de R2; `extraccion/final/adjudicaciones_resumen.csv`). El orden A/B fue aleatorio, pero con 9 casos no puede separarse una preferencia por la posición de la corrección del valor. Siete de las 11 condiciones tienen algún valor adjudicado, y la lectura de robustez de la modificación 14 los cuenta.
5. **Grupo 2016–2021 vacío.** La síntesis no describe la trayectoria anterior a 2022 y sus conclusiones valen para la literatura de 2024 a 2026 recuperada con términos de voz, lenguaje o multimodalidad (apartado b).
6. **Informes no recuperados.** No se recuperaron 81 de los 161 textos buscados (el 50,3 %), sin contacto con los autores (modificación 11). Cualquiera de ellos podría tener un valor E en una columna que aquí es brecha. La brecha se refiere a los 80 textos evaluados.
7. **Búsqueda.** No se ejecutaron Web of Science ni ALICIA (modificaciones 1 y 2), ni la búsqueda por citas ni la validación *post hoc* (modificación 12). La validación con estudios conocidos recuperó por la cadena 1 de 3. Además, dos estudios que el apartado 1.1 cita como próximos (Kernan Freire et al., 2024; Schinckus et al., 2026) no figuran entre los registros identificados (búsqueda por apellido en `exportaciones/RSL_unicos_20261101_revisado.csv`), lo que indica que la cadena no cubrió toda la literatura pertinente. [VERIFICAR: si esos dos estudios cumplirían los criterios de elegibilidad; no se evaluaron.]
8. **Idioma.** Los registros se limitaron al inglés, el español y el portugués. La cadena en español no tuvo términos generativos y la cadena en portugués no se ejecutó (precisión 2). Ninguno de los 18 estudios con país informado tiene un primer autor de América Latina, y la ausencia de estudios regionales puede deberse en parte a esa cobertura.
9. **Sesgo de publicación.** No se analizó, porque no hay metaanálisis («Publication bias analyses»). Trece de los 20 estudios son ponencias y la mayoría informa evaluaciones favorables de su propio artefacto, sin comparación con la práctica humana (Q06).
10. **Matriz y regla.** La regla de la brecha es columna por columna, y las condiciones propias de la tesis que no tienen columna (español andino, jerga del oficio, recursos escasos) solo se tratan de forma narrativa. La matriz no codifica el comparador de M10, por lo que el frente «frente al método manual» se apoya en el campo F18, no en la regla.
11. **Versiones de los textos.** En dos estudios el texto completo evaluado no es la versión de registro: un *preprint* en Naqvi et al. (2024) [R0217] y una versión de arXiv en Ulan uulu et al. (2026) [R0220] (F01). La elegibilidad se juzgó sobre el registro (precisión 5).
12. **Integridad de un estudio incluido.** El depósito de Zenodo de Badrinarayanan (2026) [R0458] se retiró por «fraud» el 24/11/2026, después de la búsqueda (01/11/2026) y antes de la síntesis; la revista mantiene el artículo. No se buscaron otras señales de integridad en los demás incluidos (por ejemplo, Retraction Watch), porque el protocolo no lo prevé. La sensibilidad sin él no cambia ninguna conclusión (apartado e).

## Conclusión

Dentro de su objeto, la revisión confirma la brecha de la tesis como combinación de condiciones. Entre 2024 y 2026 se evaluaron por separado la voz, la imagen o el video, la generación con modelos de lenguaje y la revisión por expertos, casi siempre en condiciones artificiales. Ningún estudio incluido evalúa la captura con ruido industrial (brecha robusta), en una micro o pequeña empresa ni con conectividad limitada (brechas no robustas), y ninguno compara con datos el costo de documentar con IA con el del método manual. Un estudio de laboratorio ya evaluó la captura conjunta de la narración y la demostración (Chavan y Krüger, 2026 [R0231]), por lo que ese frente debe reformularse en el apartado 1.1. Las conclusiones dependen de valores que fijó la IA sin verificación humana y de una búsqueda con cobertura incompleta, y se leen con esas limitaciones.

## Referencias del método

Dybå, T. y Dingsøyr, T. (2008). Empirical studies of agile software development: A systematic review. *Information and Software Technology, 50*(9–10), 833–859. https://doi.org/10.1016/j.infsof.2008.01.006

Grant, M. J. y Booth, A. (2009). A typology of reviews: An analysis of 14 review types and associated methodologies. *Health Information & Libraries Journal, 26*(2), 91–108. https://doi.org/10.1111/j.1471-1842.2009.00848.x

Webster, J. y Watson, R. T. (2002). Analyzing the past to prepare for the future: Writing a literature review. *MIS Quarterly, 26*(2), xiii–xxiii. https://doi.org/10.2307/4132319

*Nota.* Referencias tomadas del protocolo registrado (`fuente/lab06/protocolo_RSL.md`, «Referencias»). Las de los 20 estudios incluidos están en `referencias_estudios_incluidos.md`.
