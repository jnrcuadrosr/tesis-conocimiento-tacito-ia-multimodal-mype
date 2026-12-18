# El estudio de la tesis (sin datos todavía)

Esta carpeta describe el estudio empírico de la tesis y lo que se publicará de él. **Hoy no contiene datos, código del *framework* ni instrumentos congelados**: se añadirán aquí, en versiones nuevas del repositorio, cuando existan y después de registrarlos.

## Qué se evalúa

La tesis diseña, instancia y evalúa empíricamente un *framework* para capturar el conocimiento de oficio de un experto en una microempresa manufacturera con modelos generativos multimodales (voz, imagen, video y texto). La investigación sigue la ciencia del diseño y tiene dos partes:

1. **Núcleo controlado.** Evaluación técnica del *pipeline* de captura de extremo a extremo y sin conexión, en condiciones de taller controladas o simuladas (ruido del taller mezclado a niveles conocidos, español, jerga del oficio, cortes de conexión), con un corpus que produce y controla el investigador. Es reproducible y no depende de terceros; con él solo, la tesis es defendible.
2. **Caso de campo.** Instanciación y evaluación naturalista en una microempresa metalmecánica del Perú, con su experto, en ciclos de construcción, intervención y evaluación (Ciclos CIE). Depende del consentimiento informado de las personas participantes; si no se obtiene, el campo se informa como no contrastado y la tesis se sostiene con el núcleo.

Las hipótesis, los umbrales y las reglas de decisión están en la tesis. Se registrarán en OSF antes de medir, por etapas (antes del piloto del núcleo y antes de cada fase del campo); toda desviación posterior se declarará como modificación. El enlace al registro se añadirá aquí cuando exista.

## Qué se publicará y qué no

| Material | Cuándo | Licencia |
|---|---|---|
| Código del *pipeline* y de los análisis, configuraciones, semillas y huellas (SHA-256) | Al congelar cada versión evaluada | MIT |
| Prerregistro (por etapas) | Antes de medir, en OSF | CC BY 4.0 |
| Fichas de referencia del corpus del núcleo y *scripts* que regeneran cada cuadro y figura de resultados | Con los resultados | CC BY 4.0 (datos) y MIT (código) |
| Ficha del conjunto de datos y del modelo; imagen de contenedor; depósito con DOI | Con los resultados | Datos y documentos, CC BY 4.0; código, MIT. La de los modelos ajustados, si se publican, está por decidir y debe respetar la de su modelo base |
| Grabaciones de voz, video o imagen y cualquier dato personal (del experto, del personal del taller o del investigador) | **Nunca** | — |
| Nombre de la empresa, de las personas, localidad o población del caso | **Nunca** (el caso es anónimo) | — |

Los datos personales se guardan fuera de cualquier repositorio, conforme a la Ley N.º 29733, Ley de Protección de Datos Personales, y su reglamento. Del campo solo se publican resultados agregados que no permitan identificar el caso.
