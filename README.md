# Captura de conocimiento tácito con modelos generativos multimodales en microempresas manufactureras: materiales abiertos y reproducibles

<!-- Insignia del DOI: añadir aquí la que dé Zenodo al archivar el primer release (no hay DOI todavía). -->
[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-green)](LICENSE)
[![Datos y documentos: CC BY 4.0](https://img.shields.io/badge/datos%20y%20documentos-CC%20BY%204.0-lightgrey)](LICENSE-DATA)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue)](requirements.txt)
[![Registro de la revisión: OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FUSF8A-blue)](https://doi.org/10.17605/OSF.IO/USF8A)

Repositorio de materiales abiertos de la tesis de Maestría en Inteligencia Artificial de **Kent Jhunior Cuadros Ramos** (Unidad de Posgrado, Facultad de Ingeniería de Sistemas e Informática, Universidad Nacional Mayor de San Marcos, Lima, Perú), en elaboración. Título provisional de la tesis: «*Framework* con modelos generativos multimodales para capturar conocimiento tácito en microempresas manufactureras».

**Versión 0.1.2 (18/12/2026).** Cambios frente a la 0.1.1: figura del diseño del estudio, sección de ética y gobierno de datos y cita en BibTeX; los datos y el código no cambian. Contiene la revisión sistemática completa, que se puede regenerar, y la descripción del estudio, cuyos datos y código se añadirán en versiones posteriores.

## English summary

Open materials of a master's thesis in artificial intelligence (Universidad Nacional Mayor de San Marcos, Peru). The thesis designs, instantiates and empirically evaluates a framework that uses multimodal generative models (voice, image, video and text) to capture the craft knowledge of an expert in a manufacturing micro-enterprise. It has two parts: a **controlled core**, a reproducible technical evaluation of the offline capture pipeline under simulated workshop conditions with a corpus produced by the researcher, and a **field case** in an anonymous Peruvian metalworking micro-enterprise, subject to informed consent.

This version (0.1.2) publishes what exists without case data: the full **systematic review** registered on OSF (DOI [10.17605/OSF.IO/USF8A](https://doi.org/10.17605/OSF.IO/USF8A)), on AI-supported capture of experts' tacit and procedural knowledge in manufacturing and small enterprises (527 records identified, 457 screened, 80 full texts assessed, 20 studies included), with its protocol and amendments, search log, screening decisions, extraction, quality and concept-matrix data, every prompt and form version, and the scripts. `pruebas/prueba_regeneracion.py` recomputes the final extraction values, the blind inter-coder agreement (seeded bootstrap), the coherence checks and the synthesis tables, and checks that they match the versioned files. **Case data are not and will not be published** (personal data under Peruvian Law 29733 and an anonymous case); see *Disponibilidad de datos / Data availability*. Code: MIT; data and documents: CC BY 4.0.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `rsl/` | Revisión sistemática: protocolo con sus modificaciones, libro de búsqueda, decisiones de cribado, extracción, calidad, matriz conceptual, acuerdo entre codificadores, síntesis, *prompts* y formularios. Su guía, con la ficha del conjunto de datos, está en [`rsl/README.md`](rsl/README.md); el diccionario de datos, en [`rsl/DICCIONARIO_DATOS.md`](rsl/DICCIONARIO_DATOS.md) |
| `src/rsl/` | Herramientas de la revisión (búsqueda, deduplicación, hoja de cribado, extracción, acuerdo, coherencia); referencia de cada una en `src/rsl/LEEME.md` |
| `scripts/analisis_rsl/` | Análisis del cribado (flujo PRISMA, kappa, piloto, aporte del segundo revisor). Se publican para auditar el cálculo: leen archivos que no se publican (ver `rsl/README.md`, apartado 4) |
| `pruebas/` | Prueba de regeneración |
| `estudio/` | Descripción del estudio de la tesis y de lo que se publicará de él (todavía sin datos) |
| `figuras/` | Figura del diseño del estudio (tomada de la tesis) |
| `procedencia/` | Origen, tipo y huella SHA-256 de cada archivo copiado del repositorio de la investigación, y el *script* que los copió |

```
.
├── README.md · LICENSE (MIT) · LICENSE-DATA (CC BY 4.0) · CITATION.cff
├── requirements.txt · .gitattributes · .gitignore
├── rsl/            protocolo/ busqueda/ exportaciones/ cribado/ texto_completo/
│                   extraccion/ sintesis/ materiales/ · README.md · DICCIONARIO_DATOS.md
├── src/rsl/        herramientas de la revisión (*.py)
├── scripts/analisis_rsl/
├── pruebas/prueba_regeneracion.py
├── estudio/README.md
├── figuras/        diseno_estudio.png
└── procedencia/    PROCEDENCIA.csv · construir_desde_tesis.py
```

## El estudio

La tesis sigue la investigación en ciencia del diseño. Su estudio tiene dos partes, descritas en [`estudio/README.md`](estudio/README.md):

1. **Núcleo controlado:** evaluación técnica, reproducible y sin dependencias de terceros, del *pipeline* de captura de extremo a extremo y sin conexión, en condiciones de taller controladas o simuladas (ruido, español, jerga del oficio, cortes de conexión), con un corpus que produce el investigador.
2. **Caso de campo:** instanciación y evaluación naturalista en una microempresa metalmecánica del Perú, con su experto, sujeta a su consentimiento informado.

<p align="center"><img src="figuras/diseno_estudio.png" alt="Diseño del estudio: núcleo controlado con episodios A1 a A4, puerta del campo y Ciclos CIE I a IV con episodios N1 a N3, hasta la formalización de los principios de diseño" width="620"></p>

*Figura 1.* Diseño del estudio y secuencia prevista (Figura 3 de la tesis, versión 0.12). Ningún episodio se ha ejecutado todavía.

- **Núcleo** (hasta marzo de 2027): episodios artificiales A1 a A4 sobre el corpus controlado, dividido en desarrollo (≈ 30 %) y prueba (≈ 70 %), con la configuración congelada antes de grabar la prueba.
- **Campo** (abril a octubre de 2027): episodios naturalistas N1 a N3 en *Ciclos CIE* (construcción, intervención y evaluación), dos obligatorios y hasta dos más.
- **Puertas** (rombos negros): los cuatro registros fechados en OSF, cada uno antes de su etapa.
- **Hipótesis:** HE1a, eficacia técnica del reconocimiento y la extracción en el corpus controlado; HE3, transferencia a un dominio técnico nuevo sin rediseño; HE1b, fichas que el experto valida sin corrección sustancial; HE2, menor costo de documentar que a mano. VD1a a VD3 son sus variables.
- **Siglas:** el *pipeline* tiene cuatro etapas: captura (E0), transcripción (E1), extracción y validación (E2) y consulta (E3). OD es el objetivo de diseño, y PD6 («costo marginal cercano a cero») es uno de los ocho principios de diseño del *framework* (PD1 a PD8).

Las hipótesis y las reglas de decisión están en la tesis y se registrarán en OSF antes de medir. Este repositorio no contiene todavía datos ni código del estudio.

## Instalación

Requiere Python 3.13 (probado con 3.13.9 en Windows 11) y git (solo para las autopruebas de los *scripts*).

```bash
git clone https://github.com/jnrcuadrosr/tesis-conocimiento-tacito-ia-multimodal-mype.git
cd <carpeta del repositorio>
python -m venv .venv
# Windows
.venv\Scripts\python -m pip install -r requirements.txt
# Linux o macOS
.venv/bin/python -m pip install -r requirements.txt
```

`requirements.txt` fija las versiones exactas (openpyxl, et-xmlfile, numpy y pypdf).

## Reproducibilidad

**Prueba de regeneración** (desde la raíz, con el entorno activado; tarda menos de un minuto):

```bash
python -I -X utf8 pruebas/prueba_regeneracion.py
```

Copia `rsl/` y `src/` a una carpeta temporal del sistema, vuelve a calcular en cadena los valores finales de la extracción, las reglas de coherencia, el acuerdo ciego entre los dos codificadores (intervalos *bootstrap* con semilla fija, 20261204, y B = 2000), el acuerdo del piloto, las correcciones del verificador y los cuadros de la síntesis, y compara 22 salidas con las versionadas. Pasa si la última línea dice `PRUEBA DE REGENERACIÓN: PASA` (código de salida 0). Los CSV deben ser idénticos byte a byte; en los `.md` y `.json` solo se admite que cambie la procedencia de la ejecución (commit, fecha y modo de lectura), que el *script* enmascara y cuenta. Luego corre las autopruebas de los cinco *scripts* de extracción con datos sintéticos (`--sin-autopruebas` las omite). Nunca escribe dentro del repositorio.

Lo que no se regenera aquí, y por qué: la búsqueda, la deduplicación y la hoja de cribado necesitan las exportaciones de las bases, que llevan resúmenes de terceros; los acuerdos del cribado y el flujo PRISMA leen las hojas de cribado del primer revisor, que no se publican; la comprobación de citas necesita los PDF de los estudios. Detalle en `rsl/README.md`, apartado 4.

**Procedencia.** Cada archivo de `rsl/`, `src/` y `scripts/` es una copia del repositorio de la investigación, que no es público: literal (409 archivos), saneada (230: solo se sustituyó el prefijo de las rutas locales del equipo), derivada (1) o modificada (1). `procedencia/PROCEDENCIA.csv` da su origen, el commit y las huellas SHA-256. Los archivos de texto van con fin de línea LF en todos los sistemas (`.gitattributes`).

## Ética y gobierno de datos

- **Revisión sistemática:** analiza estudios ya publicados; no tiene participantes ni datos personales.
- **Consentimiento informado:** nadie se graba sin un consentimiento firmado antes de la primera grabación, separado por voz, video e imagen. Reconoce el derecho a retirarse sin consecuencias; los datos de quien se retira salen de los análisis posteriores.
- **Errores sembrados:** se advierte al experto de que algunas fichas llevan errores introducidos a propósito para comprobar su revisión, y se le revelan al cierre.
- **Anonimato:** el caso no se identifica (ni empresa, ni personas, ni localidad o población). Los datos personales se guardan fuera de cualquier repositorio y nunca se publican (Ley N.º 29733 y su reglamento, Decreto Supremo N.º 016-2024-JUS).
- **Cómputo:** los experimentos del núcleo usan GPU en la nube solo con datos del investigador; los datos del experto no salen del equipo local.
- **Alcance:** el *framework* apoya la documentación del oficio; no sustituye el juicio del experto, que valida cada ficha.
- **Retiro de contenido:** si cree que algún archivo permite identificar a una persona o vulnera un derecho, abra un *issue* y se retirará.

## Disponibilidad de datos

- **Revisión sistemática:** todos sus datos, materiales y *scripts* están en este repositorio, salvo los textos completos de los estudios (derechos de autor; se da el DOI y la huella SHA-256 de cada PDF), las exportaciones originales de las bases y la hoja de cribado del primer revisor en título y resumen (reproducen resúmenes de terceros) y las hojas de cribado de ese revisor (decisión del autor; sus decisiones constan en el libro de búsqueda). El registro y el protocolo están en OSF: https://doi.org/10.17605/OSF.IO/USF8A. Depósito con DOI de este repositorio: pendiente.
- **Estudio de la tesis:** aún no hay datos publicables. El código, las configuraciones, las fichas de referencia del corpus controlado, los *scripts* que regeneran cada cuadro y figura de resultados y el prerregistro se publicarán aquí y en un depósito con DOI cuando existan.
- **Datos del caso de campo: no se publican.** Las grabaciones de voz, video e imagen del experto y del taller son datos personales (Ley N.º 29733, Ley de Protección de Datos Personales, y su reglamento) y permitirían identificar a la empresa y a las personas. El caso se mantiene anónimo: no se publican el nombre de la empresa ni de las personas, ni la localidad o la población. Esos datos se guardan fuera de cualquier repositorio, y del campo solo se publicarán resultados agregados que no permitan identificar el caso.

*Data availability.* The systematic-review data, materials and code are openly available in this repository (code MIT, data CC BY 4.0), except full texts, original database exports and the first reviewer's screening sheets; the review is registered at https://doi.org/10.17605/OSF.IO/USF8A. Field-case data (voice, video and images of the expert and the workshop) are personal data under Peruvian Law 29733 and are not shared, to protect the participants and keep the case anonymous; only aggregated results will be reported. Code and non-personal data of the controlled core will be released here with a DOI.

## Uso de inteligencia artificial

En la revisión sistemática, un modelo de IA actuó como segundo revisor en el cribado y como extractor, verificador y adjudicador en la extracción, con *prompts* fijos versionados; el detalle, con lo que no tuvo verificación humana, está en `rsl/README.md`, apartado 6. La organización de este repositorio, su documentación y la prueba de regeneración se prepararon con asistencia de IA generativa, bajo la dirección del autor, que es responsable de su contenido.

## Licencia

- **Código** (todo archivo `*.py`): MIT, en [`LICENSE`](LICENSE).
- **Datos, documentos, formularios, *prompts* y figuras:** CC BY 4.0, en [`LICENSE-DATA`](LICENSE-DATA). Es la licencia registrada en OSF para los datos de la revisión y la que fija la tesis para sus datos y documentos.
- **No cubiertos:** las citas literales de los estudios revisados (de hasta 25 palabras cada una), los metadatos bibliográficos y la plantilla del diagrama PRISMA 2020 (Page et al., 2021), que siguen siendo de sus titulares (`LICENSE-DATA`).

## Cómo citar

Use los metadatos de [`CITATION.cff`](CITATION.cff) (en GitHub, botón «Cite this repository»). Cuando el repositorio tenga DOI, se indicará aquí.

> Cuadros Ramos, K. J. (2026). *Captura de conocimiento tácito con modelos generativos multimodales en microempresas manufactureras: materiales abiertos y reproducibles de una tesis de maestría* (Versión 0.1.2) [Conjunto de datos y software]. Universidad Nacional Mayor de San Marcos. https://github.com/jnrcuadrosr/tesis-conocimiento-tacito-ia-multimodal-mype

```bibtex
@misc{cuadrosramos2026captura,
  author       = {Cuadros Ramos, Kent Jhunior},
  title        = {Captura de conocimiento tácito con modelos generativos multimodales
                  en microempresas manufactureras: materiales abiertos y
                  reproducibles de una tesis de maestría},
  year         = {2026},
  version      = {0.1.2},
  publisher    = {GitHub},
  url          = {https://github.com/jnrcuadrosr/tesis-conocimiento-tacito-ia-multimodal-mype},
  note         = {Conjunto de datos y software. Universidad Nacional Mayor de San Marcos}
}
```

Para la revisión sistemática, cite además su registro en OSF: https://doi.org/10.17605/OSF.IO/USF8A.

## Contacto

Por la página de *issues* del repositorio.
