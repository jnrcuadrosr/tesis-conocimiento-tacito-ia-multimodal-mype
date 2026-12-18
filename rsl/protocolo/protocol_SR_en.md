# AI-supported capture of experts' tacit and procedural knowledge in manufacturing and small enterprises: protocol for a systematic review

Jhunior Cuadros Ramos — Master's Programme in Artificial Intelligence, Universidad Nacional Mayor de San Marcos, Lima, Peru.

## Introduction

In manufacturing micro- and small enterprises, critical know-how is often concentrated in a few experts and is lost when staff turn over. Speech recognition, language and vision-language models could let experts narrate and demonstrate their work while they perform it, and let a system transcribe and structure what they record. The recent literature is, however, scattered. A preliminary exploration of 18 portals (31 October 2026) found only nine works that combine tacit knowledge, small enterprises and generative AI or speech, all from 2025–2026, and no theses. This review will systematize that evidence: which approaches exist, how they have been evaluated, and which contextual conditions remain unstudied.

## Aim

To identify, appraise and synthesize primary studies that propose or evaluate AI-based systems for capturing, eliciting or documenting the tacit or procedural knowledge of experts in manufacturing, technical maintenance, crafts and small enterprises.

**Review questions (PICOC).**
- **P (population):** experts, technicians and operators in manufacturing, maintenance, crafts, or micro- and small enterprises.
- **I (intervention):** AI-based capture using speech recognition, language models, vision-language models or multimodal generative AI.
- **C (comparison):** manual documentation, interviews, or none.
- **O (outcomes):** quality of the captured knowledge, documentation effort or cost, transfer to new staff, and acceptance.
- **C (context):** a real plant, workshop or firm, or a controlled setting.

- **RQ1.** Which AI-based approaches have been proposed to capture experts' tacit or procedural knowledge in these contexts, and with which modalities (voice, text, image, video)?
- **RQ2.** How have they been evaluated: in which setting, with which metrics, and with which results on quality, cost or transfer?
- **RQ3.** Which conditions are represented and which are missing? The conditions considered are micro-enterprises, industrial noise, languages other than English, limited connectivity, scarce resources and validation by the expert.

## Eligibility criteria

The following are considered inclusion criteria:
- **IC1.** A primary study that proposes, builds or evaluates an AI-based method or system (speech recognition, language models, vision-language models or generative AI) to capture, elicit, document or transfer tacit, procedural or expert knowledge.
- **IC2.** Context of manufacturing, industrial production, maintenance or technical service, crafts, or micro- and small enterprises.
- **IC3.** Published from January 2016 to the search date, in English, Spanish or Portuguese.
- **IC4.** A peer-reviewed journal article or conference paper, or a postgraduate thesis from a regional repository.
- **IC5.** Full text accessible.

The following are considered exclusion criteria:
- **EC1.** Not about knowledge capture. Examples: voice commands to machines, or sensor-only predictive maintenance.
- **EC2.** Out of context: healthcare, education or office services without a manufacturing or craft component.
- **EC3.** Secondary studies (reviews), editorials or position papers without a method or artifact. These are used only for citation searching.
- **EC4.** Capture without AI: manual interviews, wikis or forms.
- **EC5.** Duplicate publication of the same study; the most complete version is kept.
- **EC6.** Abstract only, or full text not available.

## Study identification and search strategy

We will search Scopus, Web of Science Core Collection, IEEE Xplore and ACM Digital Library. Scopus and Web of Science will be accessed through the institutional subscription of Universidad Nacional Mayor de San Marcos.

Other methods:
- backward and forward citation searching of the included studies, one iteration;
- the regional thesis repositories LA Referencia and ALICIA, searched with Spanish strings.

We will limit the search to publications from January 2016 to the search date, in English, Spanish or Portuguese, and to articles and conference papers.

Three concept blocks are combined with AND:
- **B1, knowledge:** "tacit knowledge", "know-how", "procedural knowledge", "expert knowledge", "knowledge capture", "knowledge elicitation", "knowledge externalization", "work instruction*", "standard operating procedure*".
- **B2, context:** manufactur*, "shop floor", shopfloor, "machine shop", metalworking, industrial, SME*, "small business*", "micro-enterprise*", microenterprise*, craft*, maintenance, technician*.
- **B3, technology:** "speech recognition", ASR, Whisper, "voice assistant*", "large language model*", LLM*, "generative AI", "generative artificial intelligence", "vision-language", multimodal.

The exact strings for each database are given in Appendix 1. Following PRISMA-S (Rethlefsen et al., 2021), the following will be recorded in the search log: the date of each run, the filters actually applied, the number of records retrieved, and the number exported.

## Study selection

Records will be exported in RIS or CSV and deduplicated by DOI and by normalized title. Two reviewers will screen independently:
- **R1:** the author, who makes the final decisions.
- **R2:** an AI model (Claude, Anthropic), declared as an automation tool under PRISMA 2020 item 8. R2 applies the same criteria with a fixed, recorded prompt and is blind to R1's decisions.

Both reviewers will screen all titles and abstracts, and then all full texts. Disagreements will be discussed and resolved by R1, who will record the reason. Inter-rater agreement will be reported with Cohen's kappa, interpreted following McHugh (2012). Every full-text exclusion will carry its code (EC1–EC6). We will use the PRISMA 2020 flow diagram for the results of study selection (Page et al., 2021).

## Data extraction

R1 will extract data with a form piloted on three studies, and R2 will verify the extraction. The form records:
- reference, year, country and publication type;
- study design (design science, case study, experiment, survey);
- sector and firm size;
- type of knowledge;
- modalities captured: voice, text, image, video;
- AI techniques: speech recognition, language and vision-language models;
- validation by the expert;
- offline operation;
- languages and noise conditions;
- evaluation setting (artificial or naturalistic), metrics and results;
- whether cost or effort and transfer were measured;
- limitations.

## Quality assessment

Study quality will be appraised with the 11-criterion checklist of Dybå and Dingsøyr (2008), scored 0/1 and grouped into screening, rigour, credibility and relevance. Quality will not be used to exclude studies. It will be reported and used in a sensitivity analysis of the synthesis.

## Data synthesis

The synthesis will be narrative, with no meta-analysis, because the studies are not expected to measure the same effect with poolable metrics (Grant & Booth, 2009). It comprises:
- a descriptive mapping by year, publication type, country and design;
- a concept matrix (Webster & Watson, 2002) with one study per row and these columns: type of knowledge; voice; image or video; generative AI; validation by the expert; industrial noise; non-English language; micro- or small enterprise; limited connectivity; cost measured; transfer measured; field evaluation.

The final row will position the author's thesis and make the gap visible.

**Amendment 4 · Synthesis plan (1 November 2026; see Registration).** The eligibility criteria are unchanged: the period is still 2016–2026. Results are presented in two groups:
- **2022–2026, the generative era:** the main focus of the synthesis and of the thesis background;
- **2016–2021:** context that shows how the problem developed. Because the search string requires speech, language or multimodal terms (block B3), this group does not represent all pre-LLM literature, only the part that already used those technologies.

The 2022 cut-off is the year Whisper and ChatGPT were released. The split was fixed after the search and after the distribution by year was known, before R1's screening; R2's decisions existed but were not consulted. Decision of the author.

## Registration, amendments and clarifications

This protocol is registered on OSF before the searches are run (PRISMA 2020 items 24a–24b). Any later amendment will be dated and justified in the report (item 24c).

Registration: https://osf.io/usf8a/ (DOI 10.17605/OSF.IO/USF8A), 1 November 2026, approved at 00:24 (UTC−5). The first export, SC-01, was saved at 08:27 (UTC−5), per the file timestamp.

### Amendments (PRISMA 2020 item 24c)

Every change with respect to the registered protocol is an amendment, even when the eligibility criteria do not change.

**Amendment 1 (1 November 2026): Web of Science not searched.**
- **Change:** the WS-01 search in Web of Science Core Collection is not run. The searches in Scopus, IEEE Xplore, ACM Digital Library and LA Referencia are unchanged.
- **Reason:** UNMSM provides no access. Its library states that access to Web of Science "has been temporarily suspended" (sisbib.unmsm.edu.pe/recursos_electronicos, accessed 1 November 2026). The author confirmed this on the platform and asked the library for confirmation.
- **Expected impact:** not assessed; expected to be limited because Scopus, IEEE Xplore and ACM, which cover journals and conference proceedings in the field, were searched. It is reported as a limitation.
- **If access is restored:** WS-01 will be run with the string in Appendix 1, its date recorded, and its records added in a search update.

**Amendment 2 (1 November 2026): ALICIA unavailable.**
- **Change:** the AL-01 search in ALICIA (the Peruvian national repository) is not run.
- **Reason:** on 1 November 2026 the ALICIA website and API returned server errors. On the retry of 1 November 2026 at 13:57 (UTC−5), the home page responded (HTTP 200), but the search returned HTTP 500 and the API returned HTTP 400.
- **Expected impact:** partial coverage of Peruvian repositories. LA Referencia harvests ALICIA, its Peruvian node: 9 of the LA Referencia records are from Peru.
- **If the service is restored:** AL-01 will be run with the string in Appendix 1 in the search update, and its records will be deduplicated against those already screened, without renumbering existing records.

**Amendment 3 (1 November 2026): known studies added as records.**
- **Change:** the protocol planned the known studies only as a check of the search. Two of the three (Finkel & Wurster, 2026; Badrinarayanan, 2026) are not indexed in Scopus (DOI search with 0 results) and did not appear in IEEE, ACM or LA Referencia. They are added as records identified through other methods (OT-01).
- **Reason:** both meet the three concept blocks (B1 ∧ B2 ∧ B3) in their title and abstract, as checked with `_HARNESS/herramientas/rsl/comprobar_validacion.py`; the miss is a database coverage problem, not a search-string problem.
- **Effect:** +2 records identified through other methods.
- **Plan:** they are counted under other methods in the PRISMA flow diagram and screened like all other records. The DOI search for the validation studies is repeated in the search update.

**Amendment 4 (1 November 2026): synthesis groups.**
- **Change:** results are presented in two groups, 2022–2026 and 2016–2021 (Data synthesis). The registered protocol planned a single synthesis of the period.
- **Reason:** the thesis focuses on the generative era, which starts in 2022.
- **Effect:** the eligibility criteria are unchanged. The split was fixed after the search and after the distribution by year was known, before R1's screening; R2's decisions existed but were not consulted.
- **Plan:** both groups and the total are reported. Claims about the 2016–2021 group are limited to the literature that already used speech, language or multimodal technologies (Data synthesis).

**Amendment 5 (1 November 2026): operational screening guidance.**
- **Change:** both reviewers receive guidance on how to apply the criteria that is not in the registered text: what counts as knowledge capture, further EC1 examples, records dated 2027 meet IC3, what fails IC4, thresholds for Include, Exclude and Unclear, use of the displayed information only, and EC3 as "review or survey".
- **Reason:** to apply the criteria in the same way. R2 had this guidance in its fixed prompt, and R1 had to receive the same.
- **Effect:** R1 received it in writing after the first decisions and reviewed the decisions already made; the numbers of decisions reviewed and changed are reported in the review report. Remaining differences: R2's prompt does not say "from a regional repository" under IC4 (no effect: every thesis retrieved comes from LA Referencia), and it includes the review question, which R1 knows as its author.
- **Plan:** since 1 November 2026 the guidance is part of the instructions in R1's screening sheet. Any rescreening by R2 uses the same prompt.

**Amendment 6 (1 November 2026): progression to full text.**
- **Change:** the registered protocol said that disagreements are discussed and resolved by R1. At title and abstract there is no reconciliation: every record that R1 or R2 marks Include or Unclear goes to full text.
- **Reason:** with a single human reviewer, who is also the author, the liberal rule reduces the risk of losing relevant studies.
- **Effect:** more full texts may be read. Disagreements at title and abstract are only counted.
- **Plan:** at full text, disagreements are resolved by R1, who records the reason (Study selection).

**Amendment 7 (1 November 2026; extended 5 November 2026): agreement analysis plan.**
- **Change:** the registered protocol said "Cohen's kappa, interpreted following McHugh (2012)". The plan is pre-specified on 1 November 2026, before R1 finished screening and without the author or the agents who drafted it consulting R2's decisions; the date of the commit that records it applies. Primary: binary Cohen's kappa (Include + Unclear vs Exclude), R1 vs the current version of R2. Secondary: three categories, unweighted. Both report n, observed agreement (p₀), kappa with a percentile bootstrap 95% CI (B = 2000 resamples of records, seed 20261101), the contingency table, prevalence, and PABAK = (k·p₀ − 1)/(k − 1), where k is the number of categories. The binary analysis also reports the prevalence and bias indices of Byrt et al. (1993), which are defined for the 2 × 2 table; the k-category PABAK is the generalization of the binary formula (2p₀ − 1). McHugh (2012) is used only as a descriptive reference. A low kappa does not change the progression rule (Amendment 6). Sensitivity analysis: without 3 records whose eligibility was anticipated in a document available to R1. Stability of R2: test–retest on 50 records drawn with seed 20261101, rescreened in new sessions with the same prompt. The duplicate confirmed by R1 (R0456) is excluded from the calculation.
- **Reason:** kappa can mislead at low prevalence, and R2 is not deterministic.
- **Effect:** none on eligibility.
- **Plan:** operational details in `_HARNESS/PROCEDIMIENTO_RSL.md`, phase 5.
- **Extension (5 November 2026):** the registered text ("Cohen's kappa, interpreted following McHugh (2012)") applies to both stages, and the plan above covers title and abstract only. **Full text:** n, p₀, the contingency table, binary Cohen's kappa (Include vs Exclude) and PABAK are reported descriptively only (no CI and no McHugh label), because with few full texts the CI would be very wide. **Search update:** the title and abstract plan is applied separately to the new records, with the same seed and B; with fewer than 50 new records, kappa is computed and reported with its CI but not interpreted, together with n, p₀, the table and PABAK. If R2's model changes, the test–retest is repeated on the same 50 records with the original prompt. Both plans are fixed before the data they apply to exist. At full text and in the update, R1 already knows R2's decisions from the previous stage or search; this possible anchoring is declared.

**Amendment 8 (1 November 2026): keywords.**
- **Change:** the registered protocol said that titles, abstracts and keywords are screened. Screening uses the title, abstract, year, document type and source; keywords are not displayed.
- **Reason:** R1's sheet and R2's batches were built without keywords. Adding them mid-screening would require regenerating the sheet and rescreening everything.
- **Effect:** slightly less information to decide, the same for both reviewers. Unclear cases go to full text.
- **Plan:** reported as a limitation.

**Amendment 9 (15 November 2026): full-text calibration pilot.**
- **Change:** the registered protocol says that both reviewers screen all full texts and that R1 resolves disagreements. Before the rest, both screen a pilot of 10 full texts and, if the disagreements show that a criterion is applied differently, an operational clarification is written, the same for both reviewers.
- **Reason:** to calibrate how the criteria are applied to full texts before the rest (Cochrane Handbook, section 4.6.4), given the low agreement at title and abstract.
- **Sample:** random.Random(20261101), stratified: 7 records from databases and 3 from repositories or other methods, among those whose PDF was available on 15 November 2026; in each stratum, the first ones whose PDF matches the record. It is drawn from open-access full texts, not from all 161: this is declared.
- **Effect:** clarifications, if any, add or remove no criterion; they are dated, declared and uploaded to OSF before continuing. Full-text agreement uses the first independent decisions of the pilot; agreement without the pilot is also reported, because R1 saw R2's decisions on those 10.
- **Plan:** the pilot is reported separately (n, p0 and table), without interpretation.

- Reason for Amendments 10 to 13: time constraint. On 2 December 2026, with the full-text pilot complete and before R2's decisions on the remaining 151 full texts were known, the author decided to close the review that day, knowing that the registered method is weakened. R1 verifies nothing on the 151 full texts, and no extraction field, before this update is approved; R2's outputs are versioned before R1 starts.

**Amendment 10 (2 December 2026): full-text screening with human verification instead of independent double screening.**
- Change: the registered protocol says that R1 and R2 screen all full texts separately and that R1 resolves disagreements. For the 151 full texts after the pilot, R2 screens each full text with its fixed prompt (version 2) and R1 verifies each R2 decision against the same PDF, seeing R2's decision, code, reason and evidence; R1 confirms or changes it. R1's decision is final; when it changes R2's, R1's reason is recorded.
- Effect: it cancels, from Amendment 9, the agreement reported without the pilot, and from the extension of Amendment 7, agreement on all full texts: full-text agreement is reported only for the 10 pilot records, whose decisions were independent. For the 151, the number of R2 decisions changed by R1 is reported, split into Include to Exclude and Exclude to Include, with their codes, and the verification dates. Possible anchoring of R1 on R2 (automation bias, mainly in exclusions R1 confirms) is declared as a limitation.

**Amendment 11 (2 December 2026): reports not retrieved without contacting authors.**
- Change: the registered protocol plans to contact authors, with a reminder after 2 weeks and 14 more days of waiting (Clarification 4). In this version, full texts not obtained on 2 December 2026 through the university subscription or open access go directly to Reports not retrieved, without contact. It replaces Clarification 4 in this version.
- Effect: eligible studies may be missed; how many and which are reported.

**Amendment 12 (2 December 2026): no citation searching and no post hoc validation.**
- Change: backward and forward citation searching of the included studies and the post hoc validation with 5 to 10 studies taken from it (Clarification 2) are not done. They move to a future update, with no committed date.
- Effect: the flow diagram has no records from citation searching; lower sensitivity of a search whose validation was already weak (1 of 3 known studies retrieved by the search string). Declared as a limitation.

**Amendment 13 (2 December 2026): extraction, quality assessment and matrix coding with reversed roles.**
- Change: the registered protocol says that R1 extracts and R2 verifies, and that R2 verifies the coding of the concept matrix. In this version, R2 extracts each form field, scores the 11 criteria of Dyba and Dingsoyr (2008) and codes the matrix from the full text, giving the page that supports each value, following a fixed extraction prompt versioned before use; R1 verifies each field against the full text and corrects it. The form is piloted on 3 studies and its final version is shared on OSF before the rest are extracted; if that is not possible, it is declared.
- Effect: the proportion of fields corrected by R1 is reported instead of the registered proportion of discrepancies. Possible anchoring of R1 on R2 is declared as a limitation.

**Amendment 14 (4 December 2026): verification of extraction by a separate AI reviewer, without human verification.**
- Change: Amendment 13 says that R1 verifies every field extracted by R2. In this version R1 does not verify. A third reviewer, R3, and a separate adjudication session replace R1. R3 and the adjudicator are other instances of Claude Opus 5.5 (claude-opus-5-5), the same model as R2, in separate sessions with their own fixed prompts versioned before use; they receive the same extraction form as R2 but not R2's prompt. For each study: (1) R2 extracts and its output is versioned; (2) in a session without access to R2's output, R3 codes the concept matrix and scores the 11 quality criteria blind, and its output is versioned; (3) in another session, R3 verifies R2's descriptive fields against the full text, with an automatic check of each quote against the PDF text; (4) matrix and quality disagreements between R2 and blind R3, and every descriptive field that R3 marks as needing a different value, go to the adjudicator, who re-reads the full text, sees the two values labelled A and B in random order without knowing which reviewer gave each, may set a third value, and records the reason. The final value is R2's when R3 agrees or confirms, and the adjudicator's otherwise. Final extraction, quality and matrix values are therefore set by AI, with no human review. Blind R2-R3 agreement is reported descriptively: unweighted Cohen's kappa for the matrix (E, D, N, and E versus not E) and for quality items, with 95% percentile bootstrap intervals resampling studies (B = 2000, seed 20261204), observed agreement and PABAK; per column, observed agreement only. When the full text refers to another publication of the same study, R3 consults it only if it is open access. The final form and prompts, with all versions, their SHA-256 hashes and commits and the list of changes after the pilot, are shared on OSF with the open data at closure, not before the remaining 17 studies are extracted. On 4 December 2026 the author delegated the pending extraction decisions, including form changes after the pilot, to the recommendations of the project's AI expert agents.
- Reason: time constraint; the author decided on 4 December 2026 not to take part in the extraction.
- Effect: extraction, quality scores and the concept matrix have no human verification, and final decisions are made by AI. This departs from the registered principle that the AI reviewer never makes final decisions. The proportion of descriptive fields corrected by R3 and the blind R2-R3 agreement are reported instead of the proportion corrected by R1. R2, R3, the adjudicator and the agent that drafts their prompts are the same model, so their errors may be correlated and agreement is an optimistic bound on reliability; this is declared as a limitation. Mitigations: separate sessions, separate prompts, blind coding before seeing R2's output, an automatic check of every quote against the PDF text, blinded adjudication, and the gap robustness rule. R1 keeps the screening decisions already made and reads the synthesis and conclusions before reporting.

**Date correction to Amendment 11 (4 December 2026; fifth update):** retrieval was closed on 3 December 2026 at 06:41 (UTC-5) instead of 2 December; seven reports obtained on 3 December were screened.

### Declared clarifications (they complete the registered protocol without changing it)

- **Clarification 1 (1 November 2026): codes at full text.** If the full text shows that a study fails an inclusion criterion (e.g., it is not peer reviewed), it is coded with that criterion (IC1–IC5), in addition to EC1–EC6.
- **Clarification 2 (1 November 2026): additional search validation.** Because the known-study validation retrieved 1 of 3 (the other 2 are not indexed), a declared post hoc validation with 5 to 10 peer-reviewed studies from citation searching, a set independent of the search string, will be done at full text. The Portuguese string and generative terms in the Spanish string will be added, as an amendment, in the search update.
- **Clarification 3 (1 November 2026): ACM filters.** ACM was searched in the Basic Edition, which cannot filter by document type. IC4 was applied at screening (30 records).
- **Clarification 4 (5 November 2026): reports not retrieved.** If the full text of an eligible study cannot be obtained after writing to the authors, sending the reminder after two weeks and waiting 14 more days, it is counted under "Reports not retrieved" in the PRISMA 2020 flow diagram, not as an EC6 exclusion. A work that exists only as an abstract is still an EC6 exclusion. Eligibility does not change.
- **Clarification 5 (15 November 2026): operational full-text guidance.** Both reviewers receive, with the same text, these clarifications of registered criteria: IC4 is judged on the publication in the record (type and source), not on the version of the PDF, and a non-peer-reviewed preprint fails it; EC6 is only a work that exists as an abstract, with no method and no results, and length does not decide; a PDF that does not match the record, is unreadable or incomplete is not a decision: it is retrieved again and screened by both; IC5 and EC5 are not applied by reviewers (Clarification 4; EC5 is resolved by R1 across records, keeping the most complete report); full-text decisions are binary (Include or Exclude), with a common minimum reading and the page that supports the decision; for each disagreement, R1 records which decision prevails. No criteria are added. Records that passed title and abstract screening are not rescreened.
- **Clarification 6 (1 December 2026; effect of Amendment 9): full-text pilot clarification.** The pilot (n = 10) had 2 disagreements with the same cause, affecting IC1 and EC1. Both reviewers receive, with the same text, this clarification (R2 prompt v2 and R1 instructions v2, 2 December 2026): the list of AI types in IC1 is the registered one and is applied as written (language models include those that predate large language models); that AI type must be part of the method or system by which the knowledge is captured, not only a comparator; a hybrid system meets IC1 if it includes a listed type; capture (EC1) exists when the know-how of experts or operators, including know-how recorded in speech or video, is turned into a reusable representation or into a system that transfers it, and using the steps of a task only as labels to train or evaluate a recognizer is not capture; the code order does not change. No criteria are added or removed. In reconciliation, R1 also applies it to the 8 pilot records with agreement and the number that change is reported; agreement uses the first decisions.
- **Clarification 7 (4 December 2026; commit f34e68c, before any study was extracted): operational rules of the extraction form.** They add no data item. (a) Each concept matrix column is coded E (the data of the study's own evaluation were obtained under that condition), D (mentioned, designed for or proposed as future work, without data from the study's own evaluation) or N (absent); this applies the registered conclusion criterion. Studies in an unspecified SME or reporting only a head count, and noise that is synthetic rather than industrial, are coded D and marked as borderline. (b) Doubtful values are coded with the better-supported value and marked as borderline, without resolving doubts in a fixed direction. A column is reported as a gap only if no study has E, also when borderline values and R2-R3 disagreements are counted as E; if the conclusion changes, both readings are reported. (c) The 11 criteria of Dyba and Dingsoyr (2008) are scored in every study, without the stopping rule of their appendix, because quality does not exclude studies; agile-specific prompts are read as knowledge capture. (d) The lowest third for the sensitivity analysis is the 7 lowest-scoring studies plus those tied with the seventh; if this exceeds half of the studies, the variant without ties is also reported. Item (e) of the form, blind matrix coding by R1 in the pilot, was superseded by Amendment 14 and was not registered. Declared in the fifth update of the registration (4 December 2026).

**Data correction (not an amendment):** R1 confirmed that R0455 and R0456 are the same thesis (same author and year, identical abstract; TDX and UAB DDD repositories). R0455 is kept; 457 unique records remain for screening and 70 duplicates are removed.

## References

1. Byrt, T.; Bishop, J.; Carlin, J.B. Bias, prevalence and kappa. *J. Clin. Epidemiol.* **1993**, *46*, 423–429. https://doi.org/10.1016/0895-4356(93)90018-V
2. Dybå, T.; Dingsøyr, T. Empirical studies of agile software development: A systematic review. *Inf. Softw. Technol.* **2008**, *50*, 833–859. https://doi.org/10.1016/j.infsof.2008.01.006
3. Grant, M.J.; Booth, A. A typology of reviews: An analysis of 14 review types and associated methodologies. *Health Inf. Libr. J.* **2009**, *26*, 91–108. https://doi.org/10.1111/j.1471-1842.2009.00848.x
4. McHugh, M.L. Interrater reliability: The kappa statistic. *Biochem. Med.* **2012**, *22*, 276–282. https://doi.org/10.11613/BM.2012.031
5. Page, M.J.; McKenzie, J.E.; Bossuyt, P.M.; Boutron, I.; Hoffmann, T.C.; Mulrow, C.D.; et al. The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ* **2021**, *372*, n71. https://doi.org/10.1136/bmj.n71
6. Rethlefsen, M.L.; Kirtley, S.; Waffenschmidt, S.; Ayala, A.P.; Moher, D.; Page, M.J.; Koffel, J.B.; PRISMA-S Group. PRISMA-S: An extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. *Syst. Rev.* **2021**, *10*, 39. https://doi.org/10.1186/s13643-020-01542-z
7. Webster, J.; Watson, R.T. Analyzing the past to prepare for the future: Writing a literature review. *MIS Q.* **2002**, *26*, xiii–xxiii. https://doi.org/10.2307/4132319

## Appendix 1. Search strategies

**Scopus (Advanced search):**

TITLE-ABS-KEY ( "tacit knowledge" OR "know-how" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "knowledge externalization" OR "work instruction*" OR "standard operating procedure*" ) AND TITLE-ABS-KEY ( manufactur* OR "shop floor" OR shopfloor OR "machine shop" OR metalworking OR industrial OR sme* OR "small business*" OR "micro-enterprise*" OR microenterprise* OR craft* OR maintenance OR technician* ) AND TITLE-ABS-KEY ( "speech recognition" OR asr OR whisper OR "voice assistant*" OR "large language model*" OR llm* OR "generative AI" OR "generative artificial intelligence" OR "vision-language" OR multimodal ) AND PUBYEAR > 2015 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Spanish" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )

**Web of Science Core Collection (Advanced search).** Filters: publication years 2016–2026; document types Article and Proceeding Paper; languages English, Spanish and Portuguese.

TS=("tacit knowledge" OR "know-how" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "knowledge externalization" OR "work instruction*" OR "standard operating procedure*") AND TS=(manufactur* OR "shop floor" OR shopfloor OR "machine shop" OR metalworking OR industrial OR SME* OR "small business*" OR "micro-enterprise*" OR microenterprise* OR craft* OR maintenance OR technician*) AND TS=("speech recognition" OR ASR OR Whisper OR "voice assistant*" OR "large language model*" OR LLM* OR "generative AI" OR "generative artificial intelligence" OR "vision-language" OR multimodal)

**IEEE Xplore (Command Search, All Metadata).** Filters: 2016–2026; Conferences and Journals. The string is shortened to respect IEEE's term limit.

("tacit knowledge" OR "know-how" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "work instruction*") AND (manufactur* OR "shop floor" OR industrial OR SME OR "small business" OR maintenance OR technician*) AND ("speech recognition" OR ASR OR Whisper OR "large language model*" OR LLM OR "generative AI" OR "vision-language" OR multimodal)

**ACM Digital Library (Advanced search, abstract).** Filter: 2016–2026. *As run (1 November 2026):* Basic Edition, no document-type filter (Clarification 3); the query URL is stored in `AC-01_20261101_csl.json` ("query_url").

Abstract:("tacit knowledge" OR "procedural knowledge" OR "expert knowledge" OR "knowledge capture" OR "knowledge elicitation" OR "work instruction") AND Abstract:(manufacturing OR "shop floor" OR industrial OR SME OR "small business" OR maintenance OR technician) AND Abstract:("speech recognition" OR ASR OR Whisper OR "large language model" OR LLM OR "generative AI" OR "vision-language" OR multimodal)

**LA Referencia and ALICIA (Spanish; other methods).**

("conocimiento tácito" OR "gestión del conocimiento" OR "conocimiento experto") AND ("inteligencia artificial" OR "reconocimiento de voz" OR "modelo de lenguaje")
