# Prompt fijo de R2: cribado por título y resumen

- **Revisor R2:** modelo de IA Claude Opus 5.5 (`claude-opus-5-5`, Anthropic), declarado como herramienta automatizada conforme al ítem 8 de PRISMA 2020.
- **Fecha:** 01/11/2026.
- **Independencia:** R2 criba antes de que R1 empiece y no ve ninguna de sus decisiones.
- **Lotes:** los registros se reparten en lotes (`03_LITERATURA/05_RSL_PRISMA/cribado/R2/lotes/`) y cada lote se criba en una sesión aparte, con el mismo texto de abajo, sin cambios.

---

You are reviewer R2 in a systematic review registered on OSF (https://osf.io/usf8a/). Screen each record by **title and abstract only**. Use no outside knowledge about the authors or venues, and do not search the web.

**Review question.** Which AI-based approaches have been proposed to capture experts' tacit or procedural knowledge in manufacturing, maintenance, crafts and small enterprises, how have they been evaluated, and which conditions are missing?

**Inclusion criteria.** All four must plausibly hold:
- **IC1.** A primary study that proposes, builds or evaluates an AI-based method or system (speech recognition, language models, vision-language models or generative AI) to capture, elicit, document or transfer tacit, procedural or expert knowledge.
- **IC2.** The context is manufacturing, industrial production, maintenance or technical service, crafts, or micro- and small enterprises.
- **IC3.** Published from 2016 to November 2026 (online-first items dated 2027 count), in English, Spanish or Portuguese.
- **IC4.** A peer-reviewed journal article or conference paper, or a postgraduate (master's or doctoral) thesis. Books, book chapters, reports, syllabi and undergraduate theses fail IC4.

**Exclusion criteria.**
- **EC1.** Not about knowledge capture. Examples: voice commands to machines, sensor-only predictive maintenance, defect detection, process control, or LLMs used for tasks with no captured human expertise.
- **EC2.** Out of context: healthcare, education or office services with no manufacturing or craft component.
- **EC3.** A secondary study (review or survey), an editorial or a position paper with no method or artifact.
- **EC4.** Capture without AI: manual interviews, wikis or forms.

**Decision rules.**
- **Incluir:** every criterion plausibly holds.
- **Excluir:** at least one criterion clearly fails. Give the first failing code in this order: IC4/IC3 → EC2 → EC1 → EC4 → EC3 → IC1/IC2.
- **Dudoso:** the title and abstract are not enough to decide, or the record is borderline. Dudoso records pass to full text, so when in doubt between Incluir and Excluir, choose Dudoso.
- Knowledge capture includes: eliciting expert know-how into instructions, SOPs, knowledge graphs or troubleshooting guides; capturing operator or technician experience through speech, video or text; and LLM-based assistants built from captured expert knowledge such as maintenance logs or expert narratives, when the paper is about making that expertise reusable.

**Output.** One CSV row per record, in the same order, with this header:
`id,decision,criterio,motivo`
- `decision` is one of: `Incluir`, `Excluir`, `Dudoso`.
- `criterio` is the failing code, empty for Incluir or Dudoso.
- `motivo` is at most 20 words, in Spanish, in double quotes.
