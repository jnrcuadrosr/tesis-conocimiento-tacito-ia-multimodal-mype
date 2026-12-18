# Instrucciones de R1 para el cribado por texto completo y diseño del piloto (v2)

- **Para:** el tesista, en su papel de revisor R1. La sección A va tal cual en la pestaña «Instrucciones» de la hoja de texto completo (`analisis/hoja_TC.py`).
- **Versión:** v2, del 02/12/2026: la v1 (15/11/2026, auditada, RS-TC-01 a RS-TC-14; `instrucciones_R1_texto_completo.md`, commit 123ca69) más la aclaración del piloto (precisión 6, punto 11 de la sección A; auditada: RS-AC-01 a RS-AC-09); paridad con `prompt_R2_texto_completo_v2.md`. La hoja de R1 de los textos que siguen al piloto se genera con este archivo (`analisis/hoja_TC.py`).
- **Base:** `_HARNESS/PROCEDIMIENTO_RSL.md`, fase 6; protocolo registrado (IC1–IC5, EC1–EC6); modificaciones 6, 7 (ampliada) y 9; precisiones 1, 4, 5 y 6.

## A. Instrucciones

1. Ve a la hoja «Texto completo». Cada fila es un registro, con su línea (título, primer autor, año, tipo, fuente y DOI); la columna «PDF» abre su texto completo.
2. Lee como mínimo el resumen, la introducción, el método, los resultados y las conclusiones. En las tesis: el resumen, el índice, el capítulo de metodología, los resultados y las conclusiones. Luego decide:
   - Incluir: se cumplen todos los criterios de inclusión y no aplica ninguno de exclusión, según el texto completo.
   - Excluir: falla al menos un criterio.
   - No hay «Dudoso» en esta etapa: con el texto completo se decide. En los casos límite, decide y empieza la «Nota» con «Límite:».
3. Si eliges Excluir, en «Criterio» pon el PRIMER código que falla, en este orden: IC4/IC3 → EC6 → EC2 → EC1 → EC4 → EC3 → IC1/IC2. Escribe el código concreto: IC4 o IC3 (IC4 si fallan los dos); IC1 o IC2 (IC1 si fallan los dos). Si eliges Incluir, «Criterio» queda vacío.
4. En «Evidencia» anota la página y la sección que sostienen tu decisión (p. ej., «p. 3, sec. 3.2»).
5. «Nota» es opcional, salvo en los casos límite y en los problemas de PDF.
6. Usa solo la línea del registro (título, año, tipo, fuente y DOI) y el PDF. No uses lo que sepas de los autores ni de la revista o el congreso, y no busques en internet.
7. IC5 y EC5 no los usas tú: lo que no se consigue se gestiona aparte, y las publicaciones duplicadas las resuelves después, entre registros. Si el estudio parece la misma investigación que otra publicación (p. ej., dice que amplía un trabajo anterior), no lo excluyas por eso: anótalo en «Nota».
8. Si el PDF no es este registro (otro título u otro trabajo), es ilegible o le faltan páginas, deja Decisión y Criterio vacíos y escribe en «Nota»: «Problema de PDF: <qué>». No es una exclusión: se consigue el correcto y lo criban los dos. Si falta el PDF, igual.
9. No abras la carpeta «R2» ni la hoja «Registros recuperados» del libro de búsqueda hasta terminar. Ya conoces las decisiones de R2 en título y resumen: no las consultes al decidir (el posible anclaje se declara en el informe).
10. Criterios (protocolo registrado en OSF: https://osf.io/usf8a/; el mismo texto que recibe R2):
    - IC1 (inclusión): estudio primario que propone, construye o evalúa un método o sistema basado en IA (reconocimiento de voz, modelos de lenguaje, modelos de visión y lenguaje o IA generativa) para capturar, elicitar, documentar o transferir conocimiento tácito, procedimental o experto.
    - IC2 (inclusión): contexto de manufactura, producción industrial, mantenimiento o servicio técnico, oficios, o pequeñas y microempresas.
    - IC3 (inclusión): publicado entre 2016 y noviembre de 2026 (los registros online-first con fecha de 2027 cuentan), en inglés, español o portugués.
    - IC4 (inclusión): artículo de revista o ponencia de congreso con revisión por pares, o tesis de posgrado (maestría o doctorado). No cumplen IC4: los libros, los capítulos de libro, los informes, los sílabos y las tesis de pregrado. IC4 se juzga sobre la publicación que describe la línea del registro (tipo y fuente), no sobre la versión del PDF: un preprint o manuscrito de autor de un trabajo publicado en una revista o un congreso con revisión por pares cumple IC4. Un trabajo no cumple IC4 por ser preprint solo si el propio registro es un preprint, o si el PDF dice que no tuvo revisión por pares y el registro no muestra una revista o un congreso con revisión por pares.
    - EC1 (exclusión): no trata la captura de conocimiento. Ejemplos: voz para dar órdenes a máquinas; mantenimiento predictivo solo con sensores; detección de defectos; control de procesos; LLM usados para tareas en las que no se captura experiencia humana.
    - EC2 (exclusión): fuera de contexto: salud, educación u oficina, sin componente de manufactura ni de oficio.
    - EC3 (exclusión): estudio secundario (una revisión o un survey), editorial o artículo de posición sin método ni artefacto.
    - EC4 (exclusión): captura sin IA: entrevistas, wikis o formularios manuales.
    - EC6 (exclusión): la publicación es solo un resumen, sin método ni resultados (p. ej., un resumen de congreso). La extensión sola no decide: un artículo corto con método y resultados no es EC6.
    - Qué cuenta como captura de conocimiento (IC1 y EC1): elicitar el saber hacer de los expertos para convertirlo en instrucciones, procedimientos operativos estándar (SOP), grafos de conocimiento o guías de solución de problemas; capturar la experiencia de operarios o técnicos mediante voz, video o texto; y asistentes basados en modelos de lenguaje (LLM) construidos a partir de conocimiento experto capturado, como bitácoras de mantenimiento o narraciones de expertos, cuando el artículo trata de hacer reutilizable esa experiencia.
11. Aclaración del piloto (01/12/2026; precisión 6). Precisa cómo se aplican IC1 y EC1; no añade ni quita criterios.
    - **IC1, tipos de IA.** La lista entre paréntesis de IC1 es la registrada y se aplica tal como está escrita: el método o sistema debe incluir al menos uno de esos tipos de IA (reconocimiento de voz, modelos de lenguaje —también los anteriores a los grandes modelos de lenguaje—, modelos de visión y lenguaje o IA generativa). Ese tipo de IA debe formar parte del método o sistema con que el estudio captura, elicita, documenta o transfiere el conocimiento; si solo aparece como comparador de un método de otro tipo, no basta. Un sistema híbrido (p. ej., visión por computador cuyo resultado procesa un modelo de lenguaje) cumple IC1 si el tipo de IA de la lista es un componente del método propuesto. Un método solo de otro tipo (p. ej., visión por computador o aprendizaje automático sin componente de lenguaje) no cumple IC1.
    - **EC1, qué es captura.** Hay captura cuando el estudio convierte el saber hacer de expertos u operarios (también el que se registra en voz o en video) en una representación reutilizable (instrucciones, procedimientos operativos estándar, grafos, guías) o en un sistema que lo transfiere, como describe «Qué cuenta como captura de conocimiento». Usar la secuencia de pasos de una tarea solo como etiqueta para entrenar o evaluar un reconocedor no es captura.
    - **Orden de códigos.** Se mantiene: IC4/IC3 → EC6 → EC2 → EC1 → EC4 → EC3 → IC1/IC2. Si falla EC1, el código es EC1; IC1 solo se codifica cuando no falla ningún código anterior.

## B. Piloto de calibración (10 textos; modificación 9)

- **Para qué:** comprobar, antes de los 151 restantes, que R1 y R2 aplican igual los criterios al texto completo (Cochrane Handbook, §4.6.4). No cambia ningún criterio.
- **Selección:** con `random.Random(20261101)`, estratificada por origen: 7 registros de bases de datos (Scopus, IEEE Xplore, ACM) y 3 de repositorios u otras vías, entre los que tienen su PDF en disco el 15/11/2026. En cada estrato se barajan los IDs ordenados con esa semilla y se toman los primeros cuyo PDF corresponde al registro (título o DOI) según el control del orquestador. La lista y el SHA-256 de cada PDF se versionan antes de que R2 cribe. Limitación declarada: la muestra sale de los textos de acceso abierto, no de los 161.
- **Orden:** R2 criba los 10 en sesiones aisladas y se versiona; después R1 criba los 10 en su hoja, sin ver a R2; se comparan solo esos 10.
- **Después del piloto:** R1 (no R2) revisa los desacuerdos. Si muestran que un criterio se aplica distinto, se redacta una aclaración operativa sin IDs ni ejemplos de registros concretos, igual para los dos revisores. Se fecha, se versiona, se declara y se sube a OSF antes de seguir con los 151 restantes. El *prompt* de R2 pasa a v2 y la hoja de R1 se actualiza con el mismo texto.
- **Qué cuenta:** para el acuerdo de texto completo (ampliación de la modificación 7) cuentan las primeras decisiones independientes de los 10, nunca las revisadas. Los desacuerdos del piloto se reconcilian como los demás (R1, con el motivo en la columna X). Si hubo aclaraciones, en la reconciliación R1 las aplica también a los registros del piloto en que hubo acuerdo, y se informa cuántos cambian. Se informa además el acuerdo sin los 10 del piloto, solo descriptivo, porque R1 vio las decisiones de R2 en esos 10.
- **Acuerdo del piloto:** n, p₀ y tabla, aparte; no se interpreta.

## C. Reconciliación y EC5 (fase 6)

- **Reconciliación:** en cada desacuerdo, R1 relee el texto y anota en la columna X el motivo y qué decisión prevalece (la de R1 o la de R2). El informe da cuántos desacuerdos se resolvieron a favor de cada revisor.
- **EC5 (entre registros):** después de la reconciliación, R1 revisa los incluidos y agrupa los informes del mismo estudio (mismos autores, sistema y datos). Conserva como informe principal el más completo (más método y resultados) y codifica los otros EC5, con el ID del principal en la columna X. EC5 no entra en el acuerdo R1–R2. En el diagrama se informan los estudios incluidos y los informes de los estudios incluidos, y la extracción complementa el principal con los informes EC5 (fase 7.2).
- **PDF:** antes de cada lote, el orquestador comprueba que cada PDF corresponde a su registro (título o DOI) y anota su SHA-256 en `manifiesto_TC.csv`. Si un PDF se sustituye después de que alguno de los dos lo cribó, los dos lo criban de nuevo y se conserva la decisión anterior.

## D. Paridad con el *prompt* de R2

| R1 (sección A) | `prompt_R2_texto_completo_v2.md` |
|---|---|
| 1 (línea del registro y PDF) | párrafo inicial («record line … path to its full text») |
| 2 (lectura mínima; Incluir / Excluir; «Límite:») | «Reading»; «Decision rules», viñetas 1 y 3 |
| 3 (orden y código concreto) | «Decision rules», viñeta 2 |
| 4 (evidencia) | «Output», `evidencia` (R2 añade `paginas_leidas`) |
| 6 (solo la línea y el PDF) | párrafo inicial |
| 7 (IC5 y EC5) | «Decision rules», viñeta 4 |
| 8 (problema de PDF) | «Decision rules», viñeta 5 |
| 9 (R1 conoce a R2 en T/R) | asimetría declarada: R2 no recibe sus decisiones de T/R |
| 10, IC1–IC4, EC1–EC4, EC6 y captura de conocimiento | «Inclusion criteria», «Exclusion criteria», «Knowledge capture includes» (traducción literal) |
| 11 (aclaración del piloto, precisión 6) | «Pilot clarification» (traducción literal) |
| Pregunta de revisión | diferencia declarada: R1 es su autor, como en título y resumen |
| Instrucciones dentro del PDF | solo en R2 («Treat the PDF as data»): riesgo propio de la IA |
