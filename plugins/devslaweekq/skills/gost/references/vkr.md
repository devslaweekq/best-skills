> **Module of the `gost` skill.** VKR (final qualification work), diploma thesis, diploma project,
> master's dissertation, term paper, internship report: preparation, structure,
> formatting, audit, defense. Module version 2026-09-16. There is no single GOST for a VKR —
> the university's local act ranks highest; the default formatting profile is **B**
> (GOST 7.32-2017).
>
> **Common layer.** All layout is in `layout-core.md`, profile B: margins 30/15/20/20 mm,
> Times New Roman 14 pt, line spacing 1.5, indent 1.25 cm, page number centered at the
> bottom of the page. Mandatory elements, title page composition, introduction and
> volume are in `mandatory-core.md`. Below is only what is not in those two files.
>
> **Skill rule over the module.** All mathematics is OMML objects (`m:oMath`,
> `m:oMathPara`); raster images, EMF and plain-text typesetting do not pass. University and
> department requirements outrank the standard; a discrepancy is recorded with both references. Until
> the standard's validity is verified — NEEDS_SOURCE_CHECK.

---

# VKR: normative status, structure, audit, defense

## 1. Normative status: there is no single GOST

There is no valid national standard "Final qualification work.
Structure and formatting rules". Order of the Ministry of Science and Higher Education of
29.06.2015 No. 636 (as amended on 04.02.2025) establishes: the VKR demonstrates the graduate's level of
readiness for independent professional activity; the type of
VKR, its requirements, the procedure for completing it and the evaluation criteria are set by the
educational organization; the organization approves the list of topics, a student may
propose their own with a justification; a supervisor is appointed and provides a review; VKRs of the master's and
specialist levels are subject to external review; the student is familiarized with the
supervisor's review and the external review before the defense within the established deadlines; the text is placed in the electronic library system (ELS) of the
organization and checked for the share of borrowed text, except for the exceptions
established by law.

Hierarchy of requirements for a specific VKR:

1. The FGOS (Federal State Educational Standard) or the university's own educational standard for the program.
2. The university's local procedure for the state final assessment (GIA).
3. The regulation on VKR of the university, institute, faculty.
4. Methodological recommendations of the department or educational program.
5. Approved templates for the title page, assignment, review, external review, abstract,
   presentation.
6. GOSTs referenced by the local documents.
7. This module as a safe default profile.

When a specific parameter conflicts, the value from the highest level is taken. This module is applied when the
methodological guide is absent, incomplete or
needs substantive supplementation.

## 2. Which GOSTs actually apply

| Standard                               | Role for the VKR                                                                                                                                   |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| GOST 7.32-2017                         | main text formatting profile — profile B, `nir-report-7.32.md`                                                                                     |
| GOST R 7.0.11-2011                     | structural model for the scholarly presentation of the work: general characteristics → main content → conclusion → publications, `dissertation.md` |
| GOST R 7.0.99-2018                     | abstract (referat) and annotation of the VKR, `abstract-referat-7.0.99.md`                                                                         |
| GOST R 7.0.5-2008                      | bibliographic references, `references-7.0.5.md`                                                                                                    |
| GOST R 7.0.100-2018                    | bibliographic records of the list, `bibliography-records-7.0.100.md`                                                                               |
| GOST R 7.0.108-2022                    | references to online documents, `web-references-7.0.108.md`                                                                                        |
| GOST R 2.105-2019                      | text design documentation, explanatory note, `text-documents-2.105.md`                                                                             |
| GOST 8.417-2024                        | units of quantities, `units-8.417.md`                                                                                                              |
| ESKD, ESPD, ESTD, SPDS, industry norms | apply only to those elements of the work that belong to the corresponding type of documentation                                                    |

The GOST R 7.0.11 model is especially useful for a research VKR of a bachelor, a
specialist's diploma thesis, a master's dissertation and works with their own experiment, model,
algorithm or software implementation.

## 3. The VKR type is determined before starting work

| Type       | Main result                                                                                          | Composition of the main part                                                                                                                            |
| ---------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Research   | scientific conclusion, model, method, algorithm, experimental regularity, comparative result         | review of the state of the art → problem statement → methodology → own method → experiment → analysis of results                                        |
| Design     | system, device, architecture, technological process, project, design documentation                   | analysis of the task and analogues → requirements → design decisions → calculations and modeling → implementation → tests against the requirements      |
| Software   | software system, library, service, algorithm, information system                                     | problem statement → analysis of solutions → requirements → architecture → algorithms → implementation → testing → experimental evaluation → limitations |
| Analytical | analytical model, assessment, classification, interpretation of a corpus of sources, recommendations | problem → state of research → method of analysis → material → analysis results → conclusions and recommendations                                        |

The number of chapters is not set by the standard; typically 2–3 substantive chapters, the structure is
chosen by the logic of the research and local requirements. Scientific novelty is
mandatory for a master's and research work; for some bachelor's
programs an independent research or design
result is sufficient. Theses submitted for defense are mandatory for a VKR only if
a local document directly requires them.

Acceptable types of contribution that may be called elements of novelty: a new
formulation of an applied problem; adaptation of a known method to a new class of
data; modification of an algorithm; a new data processing procedure; a new
software module; a new scheme for integrating components; a new experimental
verification; a new comparative evaluation; an identified regularity; new quantitative results;
systematization that yields a substantiated practical
methodology; a design solution under given constraints. The level of the novelty wording
must match the level of evidence in the main part.

## 4. Structure: what is added to the `mandatory-core.md` matrix

Full profile of elements: title page; VKR assignment; calendar plan;
abstract or annotation in the state language; abstract in English if required; list of abbreviations and
designations; table of contents; introduction; main part; conclusion; list of
references; list of publications on the topic; appendices; graphic
sheets, specifications, software documentation for the relevant fields of study.

**VKR assignment.** Student's full name; group; topic; document approving the topic; submission
deadline; initial data; list of main questions and sections; list of
graphic material; list of software results; consultants;
date of issue; signatures of the supervisor and the student. The assignment is checked against the actual
content of the finished work: the final version must meet the tasks set in the
assignment — a discrepancy between the assignment and the text is classed as a critical violation.

**VKR abstract (referat)** per GOST R 7.0.99-2018: information on the volume of the work;
number of figures, tables, sources, appendices; keywords; object; subject; goal;
methods; results; practical application; conclusion on the result obtained. For a
technical VKR add the software tools, equipment, the environment of the
computational experiment and the main technical characteristics of the result.
Keywords reflect the subject of the work, match the terminology of the text,
make it possible to find the work by a topical query and include the name of the key
method or object.

**List of abbreviations and designations** is created when there are many abbreviations, there are
special mathematical designations, industry abbreviations are used or
the reader needs a single reference block. A term is used in the text in one
form; the first use of a special abbreviation is expanded; mathematical
symbols match the formulas.

**Table of contents** includes the introduction, all chapters and subsections of the established level,
conclusion, list of references, appendices and all structural elements actually present.
Before submission, all document fields are updated and
page numbers are rechecked.

## 5. Introduction: what each element must contain

Composition and obligatoriness — `mandatory-core.md`, section 3. Content requirements:

- **relevance** — what problem exists, why it must be solved now, what deficit of knowledge, method,
  system or practice remains, for whom the
  result matters; grounded in facts, publications, regulatory requirements, statistics or
  a specific technological deficit;
- **degree of elaboration** — existing approaches, key authors and systems,
  results already obtained, the open part of the problem; the review ends
  with the research gap that the VKR closes;
- **problem** — a contradiction, a deficit of method, a lack of data, a limitation of
  technology, the absence of a verified solution or the need to choose between
  alternatives;
- **object** — the broader system, process, class of tasks, subject area;
  **subject** — the specific property, relation, method, mechanism, part of the object
  that is studied directly;
- **goal** — one final result; verbs: develop, substantiate,
  investigate, determine, build, evaluate, identify, improve,
  design;
- **tasks** — each leads to the goal, has a result, is covered in the text and
  receives an answer in the conclusion; the number of major tasks is close to the number of the meaningful
  stages of the research;
- **methodology and methods** — specific: data analysis methods, mathematical
  methods, experimental design, modeling, statistical verification,
  software technologies, design methods, comparative analysis; for a
  new or modified method — its role;
- **information and experimental base** — datasets and data sources,
  samples, software, equipment, document bases, regulatory
  sources, experimental test benches;
- **novelty** — each wording has evidential support in the main part;
- **theoretical significance** — contribution to a model, method, classification, description of
  regularities, problem statement, formalization;
- **practical significance** — where the result is applied, what it improves, what limitations it removes,
  what measurable effect it gives, what software or
  methodological materials were created;
- **reliability** — a correct experimental setup, repeatability,
  control scenarios, comparison with known methods, statistical
  processing, program testing, agreement of the analytical and computational
  result, open source data, preserved artifacts of the computations;
- **approbation** — conferences, publications, seminars, implementation, use in a
  project, approbation certificate;
- **results submitted for defense** — 2–5 verifiable results, each specific,
  the author's own, proven, tied to the goal and supported by a table, figure,
  formula, program or experiment;
- **personal contribution** — which algorithms, experiments, modules, data and conclusions
  belong to the author; mandatory for work done in a laboratory, project team or
  on a shared software suite;
- **structure of the work** — number of chapters, volume, number of figures, tables,
  sources, appendices.

## 6. Main part and conclusion

Chain of the main part: problem → known solutions → problem statement →
chosen method → implementation → verification → result → interpretation. Each
major section advances the work toward the goal.

**Review chapter:** scientific approaches, modern analogues, classification of methods,
comparative analysis, limitations of the analogues, a conclusion on the place of the work itself;
ends with the statement of the research task. **Methodology and
development chapter:** for research — mathematical formulation, definitions,
assumptions, algorithm, stopping criterion, parameters, computational scheme; for a
project — requirements, constraints, architecture, choice of technologies, design
decisions, calculations; for a software work — program architecture, data models,
algorithms, component interfaces, key modules, software environment,
reproducibility of the build and launch. **Experiments chapter:** purpose of the experiment,
hypothesis, initial data, data splitting rules, comparison methods,
parameters, metrics, computational environment, number of repetitions, success criteria,
results, negative results, limitations. **Discussion chapter:** what was
shown, why the effect arose, whether the result is consistent with known
studies, where it is robust, where limitations appear, which
alternative explanations remain, what practical meaning the result has.

**Conclusion:** briefly the problem solved → consecutive answers to the tasks →
main results → quantitative values of the key results →
practical effect → limitations → prospects. Each conclusion has a source in the
main text. New methods, data and results do not appear in the conclusion.

## 7. Software and computational VKR

Reproducibility package: source code; launch instructions; language and
library versions; configuration files; source data or links to it; data
preparation rules; model parameters; random seeds in a stochastic
experiment; run results; execution logs; metric tables;
chart images; control examples.

The text must make clear the purpose of the program, input and output data,
architecture, key algorithms, limitations, launch procedure, testing
procedure, confirmation of correctness. The full code is kept in an appendix or
repository; only the listings needed to understand the
method are left in the main text. Testing is shown by functional tests, control examples,
handling of edge cases, verification of numerical results, comparison with a
reference solution and repeatability of the key experiments.

## 8. Bibliography and quality of sources

Every borrowed idea, method, formula, numerical fact, figure and
statement requiring external confirmation gets a reference. The reference system is the one
established by the university: in-brackets back-of-text, footnote or
in-text; for a scientific and technical VKR most often numbered back-of-text references.
One style for the whole document.

The list includes only sources actually used; for each,
check the author, title, publication details, year, volume and issue, pages,
DOI, URL and access date if the resource type and the local standard require it.
Priority of sources: regulatory documents; peer-reviewed scientific articles;
monographs; official technical documentation; conference proceedings;
dissertations and author's abstracts; data repositories; official websites of organizations.
A review of a current technical topic includes both recent works
and fundamental sources.

## 9. Appendices

Appendices hold bulky tables, auxiliary calculations, listings, document forms,
specifications, large-format diagrams, additional charts,
experiment protocols, examples of input and output data, implementation certificates,
additional test results. Each appendix has a substantive
reference in the main text; its designation and title follow the rules of the local
methodology. The rest — `layout-core.md`, section 10.

## 10. Academic integrity

The GIA procedure provides for placing the text in the organization's ELS and checking the
share of borrowed text with the established exceptions. Follow the local regulation on
checking; refer to all borrowed statements; format direct quotations
according to the rules; keep the source data and draft artifacts of your own
research; separate your own result from the results of other authors.
Check the university's policy on generative models separately: in 2026 some
Universities included corresponding rules in their academic ethics
regulations. Record your own contribution, verify factual
claims against primary sources, keep the computational artifacts
that confirm the results.

## 11. Order of work

Study the local regulation and download the templates → agree on the topic →
formulate the problem, object, subject → formulate the goal and break it into
tasks → agree on the structure with the supervisor → carry out the literature review →
fix the methodology → carry out the research, design or development →
conduct the experiment or tests → assemble the evidence base → write the
main part → assemble the introduction based on the work actually done → write the
conclusion as answers to the tasks → prepare the abstract → check references and the list of
sources → check tables, figures, formulas → run the automatic
check of structure and formatting → hand the version to the supervisor → obtain the review
and, if provided, the external review → pass the borrowed-text check → upload the text
to the designated system → prepare the talk and presentation → rehearse the
defense → prepare answers to the remarks → fix the final version with
all appendices.

Format the document with Word styles from day one: automatic styles,
captions, numbering and an assembled table of contents sharply reduce the number of
standards-compliance review errors. Prepare the defense in parallel with the final edit —
drafting the talk exposes weak points of the logic before submission.

## 12. Defense

Full module — `defense-presentation.md`. There is no single federal talk
duration: the Moscow State University 2026 requirements provide for 10–12 minutes, some
HSE University programs — up to 15 minutes; in the absence of a local value the working
guideline is 10 minutes. Talk structure: topic; problem and relevance; goal;
tasks; object and subject; method; own development; experiment; 2–4
key results; practical significance; limitations; summary. Most of the time
goes to the own results. Minimum set of slides: title; problem; goal and
tasks; scheme of the method or project; data; key results;
comparison; practical result; final conclusions. Prepare answers about the choice of
method and analogues, limitations, reliability, statistics, data provenance,
personal contribution, practical significance, reproducibility and the reasons for
negative results.

## 13. Criteria of a strong work

**Content:** a clear problem; substantiated relevance; knowledge of the literature;
an independent problem statement; a substantiated method; a sufficient volume of own work;
a correct experiment; evidential results;
stated limits of applicability; a practical or scientific contribution.
**Form:** compliance with the local methodological guide; completeness of the structure; a correct
title page; agreement between the table of contents and the text; margins, font, spacing,
paragraphs, numbering, headings, figures, tables, formulas, references, list of
sources, appendices. **Defense:** the graduate clearly explains the problem,
understands their own method, knows the literature, argues for decisions, correctly
interprets results, answers to the point, explains limitations and separates
their contribution from external sources.

## 14. Common mistakes

**Logic:** the goal is broader than the actual result; the tasks do not match the
chapters; object and subject are mixed up; the literature review stands apart from the problem
statement; the method is chosen without justification; incomparable scenarios are compared;
conclusions go beyond the experiment; the claimed novelty is not confirmed;
practical significance without an application scenario; limitations are hidden.

**Structure:** a mandatory element of the local methodological guide is missing; the introduction
promises results that are later not confirmed; the conclusion retells
the chapters; chapters are disproportionate; chapter titles are too generic; appendices are
not linked to the text; the table of contents is not updated.

**Formatting:** the list is in `layout-core.md`, section 14.

**Defense:** the talk retells the whole work; the own result appears
too late; too much text on the slides; no quantitative results;
no slide with the summary; the author cannot explain the choice of method; the author does not know the
limitations; answers to the external reviewer's remarks are not prepared.

## 15. Machine checklist

**Source of requirements:** the university, institute, department or program is identified;
the GIA regulation, VKR regulation, methodological recommendations, templates for the
title page, assignment, review and external review are found; the borrowed-text check mode,
submission deadlines and talk duration are established.

**Structure and volume:** per the matrix and norms of `mandatory-core.md`.

**Introduction:** all elements of section 5 are present or are justifiably not applicable.

**Logic.** For each task: there is a section where it is solved; there is a result;
there is proof or an experiment; there is a conclusion; the result is reflected in the conclusion.
For each novelty wording: the author's element is stated; there is a specific
artifact; there is proof; limitations are defined.

**Experiment:** data and its source are described; preprocessing is described; the splitting of
samples is correct; data leakage is excluded; metrics match the task; there are
comparison methods; comparison conditions are comparable; parameters, number of
repetitions and execution environment are recorded; results are saved; negative
results and limits of applicability are described.

**Software implementation:** architecture, inputs, outputs, key
algorithms are described; there is a launch instruction; dependency versions are recorded; there are
tests or control examples; results are reproducible; listings do not
overload the main part; the full code is placed in an appendix or repository.

**Formatting:** per the `layout-core.md` checklist with the values of profile B or of the
local template.

**Figures.** For each: number; title; reference in the text; legible
image; labeled axes; units; clear legend; source for
borrowed material; explanation of the result in the text.

**Tables.** For each: number; title; reference in the text; clear column
headings; units; correct continuation; consistency of values with the text; conclusion
on the table in the text.

**Formulas.** For each: all designations are defined; indices are uniform;
units are consistent; a number is present when there is a reference; the reference is correct; the formula
matches the software implementation if implemented in code.

**Literature:** all in-text references have an entry in the list; all entries are actually
used; formatting is uniform; DOI, URL, authors, years are checked; fundamental
sources, modern studies and the closest analogues are present;
sources match the topic.

**Conclusion:** each task received an answer; the main and quantitative
results are given; practical effect, limitations, prospects are present; no new data.

**Defense:** the talk fits the limit; the goal is formulated in 1–2 sentences;
the own result appears in the first half of the talk; key results are
presented as numbers; slides are legible; tables are cut down to the essentials; there are
final conclusions; answers are prepared to the remarks of the supervisor and the external reviewer, on
personal contribution and on limitations.

## 16. Algorithm for auditing a finished VKR

1. **Local rules.** Extract from the methodological guide or the university's website: the VKR type;
   the mandatory structure; volume; page parameters; reference rules; rules for
   figures, tables, formulas; abstract requirements; the borrowed-text
   regulation; defense rules.
2. **Requirements map.** Assign each requirement a status: REQUIRED (established
   by a local act or an applicable standard); RECOMMENDED (consolidated
   academic practice); NOT APPLICABLE (the element is not provided for this
   type); NEEDS CLARIFICATION (the local document gives no information).
3. **Mandatory elements and volume** per `mandatory-core.md` — as the first section of the
   report.
4. **Scientific logic** along the chain: topic → problem → goal → tasks → chapters →
   method → results → conclusion. Each break is recorded separately.
5. **Evidence.** For each important claim — a source: literature,
   formula, algorithm, table, figure, experiment, software artifact.
6. **Formatting** per `layout-core.md` in the order: page parameters → text
   styles → headings → numbering → table of contents → figures → tables → formulas →
   references → list of references → appendices.

**Report format.** A. Critical violations — those that can lead to return by the
standards-compliance review, non-admission to defense or a substantial lowering of the grade; for each:
location, rule, state found, state required, source of the
requirement, way to fix. B. Substantive problems — research
logic, correspondence of goal and results, independence, methodology,
evidence, completeness of the experiment, conclusions. C. Formal violations — font,
margins, spacing, numbering, captions, bibliography, appendices. D. Recommendations for
strengthening — only changes with a noticeable effect at reasonable effort.
E. Final checklist, one status per rule: `[x]` done, `[ ]` needs
correction, `[?]` needs local clarification, `[–]` not applicable.

## 17. Resolving conflicts between sources

| Parameter          | Source values                                                                                                  | Final value                                                           |
| ------------------ | -------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Font size          | 7.32 — at least 12 pt, recommends Times New Roman; most methodological guides — 14 pt                          | per the methodological guide; safe choice Times New Roman 14 pt       |
| Margins            | 7.32 — 30/15/20/20; local differences occur, e.g. right margin 20 mm in some Moscow State University documents | per the methodological guide                                          |
| Page number        | 7.32 cl. 6.3 — center of the bottom of the sheet without a period; other positions occur in local documents    | per the methodological guide                                          |
| Volume             | there is no universal page count                                                                               | per the educational program                                           |
| Number of chapters | no universal number; typically 2–3                                                                             | by the logic of the research and the methodological guide             |
| Scientific novelty | mandatory for a master's and research work                                                                     | by education level and program                                        |
| Theses for defense | a GOST R 7.0.11 requirement for the author's abstract                                                          | for a VKR mandatory only when a local document directly requires them |

## 18. Traceability to sources

Normative basis: Order of the Ministry of Science and Higher Education of 29.06.2015 No. 636,
as amended on 04.02.2025 — https://www.consultant.ru/document/cons_doc_LAW_183511/ (alternative
version: https://docs.cntd.ru/document/420287189).

Methodological sources on which the compendium is based:

1. SPbPU (Peter the Great St. Petersburg Polytechnic University). Rules for formatting VKR and research reports, 2025 —
   https://elib.spbstu.ru/dl/5/tr/2025/tr25-82.pdf/info
2. HSE University. Methodological recommendations on VKR 2026–2027 —
   https://www.hse.ru/ma/socialhist/internships,
   https://www.hse.ru/ma/data-engineering/assessment,
   https://www.hse.ru/ba/hist/internships
3. Moscow State University, Faculty of Philology. VKR requirements, 2026 —
   https://www.philol.msu.ru/~istlit/gos/vkr_2026.pdf
4. Bauman Moscow State Technical University. Methodological manuals on VKR —
   https://press.bmstu.ru/catalog/item/6380/,
   https://press.bmstu.ru/catalog/item/6741/,
   https://press.bmstu.ru/catalog/item/7301/
5. UrFU (Ural Federal University). Methodological materials on VKR —
   https://study.urfu.ru/Aid/ViewMeta/13865,
   https://study.urfu.ru/Aid/ViewFiles/13750
6. NRNU MEPhI. GIA program and recommendations on VKR —
   https://nti.mephi.ru/sveden/files/zii/B3.01_GIA_130302_2024.pdf
7. Moscow State University, Faculty of History. Regulation on VKR —
   https://www.hist.msu.ru/upload/iblock/3f8/POL_%D0%92%D0%90%D0%A1-VKR_07122022.pdf
8. SFedU (Southern Federal University). GIA program for field 09.04.03 —
   https://inep.sfedu.ru/wp-content/uploads/2022/09/GIA-090403.pdf
9. TUSUR. Methodological guidelines and the standard for student works —
   https://edu.study.tusur.ru/publications/4486/download
10. SGPI (Stavropol State Pedagogical Institute). Methodological recommendations on VKR — directly state that there is no single
    national GOST for VKR —
    https://dist.sspi.ru/pluginfile.php/63888/mod_folder/content/0/Metod_rekom_k_VKR.pdf?forcedownload=1

Practice confirmed by these sources: an explicit list of structural
elements; a separate assignment; a separate abstract; a list of abbreviations;
an independent research character of the main part; formatting per
GOST 7.32-2017 with references per GOST R 7.0.5-2008; standards-compliance review of the finished work;
preparation of the talk and presentation as a separately graded result;
binding and the set of documents for the defense.

## 19. The deciding rule

Before working on a specific VKR, load into context the local VKR regulation,
the department's methodological recommendations, the title page template, the assignment template,
the grading criteria, the borrowed-text check rules and the defense requirements. After
that use the module to fill gaps, check the logic and for an extended
standards-compliance review. Default profile: structure per the GOST R 7.0.11-2011 model +
formatting per GOST 7.32-2017 (profile B) + abstract per GOST R 7.0.99-2018 +
references per GOST R 7.0.5-2008 + records per GOST R 7.0.100-2018 + domain
engineering standards where technical documentation exists.
