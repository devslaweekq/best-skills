> **Module of the `gost` skill.** GOST 7.32-2017 "SIBID. Report on research
> work. Structure and formatting rules". The standard is in force; the Rosstandart
> register records amendments of 2019, 2020 and 2022. Card:
> https://protect.gost.ru/gost/details/7d280e43-7036-4a69-8e6e-d15867028343
> Module version 2026-09-16. Read for a research (NIR) report and whenever
> a methodological guide relies on this standard.
>
> **Common layer.** This standard is the source of **profile B** in `layout-core.md`: margins
> 30/15/20/20 mm (6.1), font size at least 12 pt, line spacing 1.5, indent 1.25 cm,
> page number centered at the bottom of the page without a period (6.3). All values and
> DOCX equivalents are there; mandatory elements and volume are in `mandatory-core.md`.
>
> **Skill rule over the module.** All mathematics is OMML objects; raster images, EMF and
> plain-text typesetting do not pass. Requirements of the university, department or customer outrank the
> standard. Until the standard's validity is verified — NEEDS_SOURCE_CHECK.

---

# GOST 7.32-2017: research (NIR) report

## 1. Scope

The standard sets the structure and formatting rules for reports on research work,
design and engineering work, engineering and technological work and
design and technological work. **MUST:** apply within this scope.
**LOCAL:** for a VKR, master's dissertation, term paper and internship report the
university's local regulation takes priority; the standard is used as the technical
basis for formatting scientific text when the methodological guide directly refers to it
or repeats its rules.

## 2. Report structure (section 5)

Title page; list of performers; abstract; table of contents; terms and definitions;
list of abbreviations and designations; introduction; main part; conclusion; list of
references; appendices. The obligatoriness matrix is
`mandatory-core.md`, section 1: verify the distinction between mandatory and
if-applicable elements against the official text of section 5; until verified —
NEEDS_SOURCE_CHECK; take the actual composition from the local regulation. In an audit,
first establish the required composition, then check presence and order.

## 3. Title page

Source of identifying information: organization, topic and type of work,
identifiers, approval and endorsement stamps, supervisor, place and year. For a
university work — the university's approved template. Control: the official
name of the organization; the exact title of the work; document type; full names and status of the
responsible persons; place and year; match of the topic with the approved wording;
absence of unauthorized changes to the template.

## 4. Report abstract

The abstract gives an independent brief presentation of the work. Working model of
the content: information on the volume of the report and the illustrative material, if the
local template requires it; keywords; object of research; goal of the work; methods;
main results; novelty or distinguishing results; field of application;
practical significance; information on implementation and approbation where
confirmed. **MUST:** each fact of the abstract follows from the main text and
the results of the work. Content and volume of the abstract — `abstract-referat-7.0.99.md`.

## 5. Table of contents, terms, abbreviations

The table of contents reflects the structure of the document and the page numbers where the
structural elements, sections and subsections begin. After the final assembly, check the heading
text, hierarchy, numbers, pages and the composition of the appendices;
Word's automatic table of contents is preferred.

Separate lists of terms and abbreviations are used when special terms and
designations are essential for reading. Audit: each abbreviation is expanded at its first
significant use or in the list; one concept — one stable designation;
mathematical symbols match between formulas and explanations; the list contains
elements actually used; common designations may
be left unexplained per the local regulation.

## 6. Introduction, main part, conclusion

The introduction introduces the reader to the task; the university adaptation of its composition is
`mandatory-core.md`, section 3. Each element of the introduction has a continuation in the
main part and in the conclusion.

The main part consistently reflects the problem statement, methods, course of the
research, results and their analysis. For a technical or software work the following are
additionally checked: formalization of the source data, the algorithm or
mathematical model, parameters of the computational experiment, software
implementation, correctness control, comparison with the baseline methods, limitations of the
result, reproducibility.

The conclusion links the results to the goal and tasks: confirmed results,
conclusions, assessment of how completely the task is solved, directions for further work, if they
follow from the research. Control matrix: task → section → experiment or
calculation → result → conclusion; each final conclusion has a source in the text;
quantitative claims match the tables and figures.

## 7. Formatting: what this particular standard sets

- **6.1:** A4; one-and-a-half spacing, for a final report of significant volume
  single spacing is permitted; font color black; font size at least 12 pt; recommended
  typeface Times New Roman; bold only for headings of structural
  elements, sections and subsections; margins 30/15/20/20 mm; paragraph indent 1.25 cm
  uniform throughout the text. **LOCAL:** a university may set 14 pt and other
  parameters within its regulation.
- **6.2:** names of structural elements — centered on the line, in capital
  letters, bold, without a period, not underlined; each structural element and
  each section of the main part starts on a new page; the main part is divided
  into sections, subsections, clauses and subclauses; sections and subsections have
  headings that begin with a paragraph indent after the ordinal number, with a
  capital letter, bold, without a period, not underlined; word hyphenation in
  headings is not allowed.
- **6.3:** continuous numbering in Arabic numerals across the whole text, including
  appendices; the number is centered at the bottom of the page without a period; the title page
  counts in the numbering, the number is not printed on it; illustrations and tables on
  separate sheets are included in the common numbering, an A3 sheet counts as one
  page; appendices with their own numbering need not be renumbered.
- **6.8:** a formula on its own line, with free space above and below; when
  wrapped, the mathematical sign is repeated on the new line; values of symbols and
  coefficients are explained right after the formula in the order of appearance;
  the first line of the explanation begins with the word `where` without a colon; numbering
  in Arabic numerals in parentheses on the right; reference in the text — `in formula (3)`;
  formulas of appendices get the appendix index `(B.1)`; numbering
  within a section `(3.1)` is permitted. Mathematics in DOCX — OMML objects.

Section numbering: a consecutive numeric hierarchy `1`, `1.1`, `1.1.1`.
Gaps, duplicate numbers and a visual hierarchy that diverges from the
structure are defects. Illustrations, tables, lists, notes, footnotes and
appendices — per `layout-core.md`; numbering of illustrations and tables may be
continuous or within sections if the local regulation allows it;
objects of appendices receive the appendix designation.

## 8. References and list of sources

The standard requires a reference apparatus; the rules are set by specialized
standards: GOST R 7.0.5-2008 — bibliographic references; GOST R 7.0.100-2018 —
bibliographic description; GOST R 7.0.108-2022 — references to online electronic
documents. One chosen style for the whole document.

## 9. Appendices

Auxiliary material supporting the main text: large tables,
listings, protocols, additional figures, forms, raw results,
instructions. Control: each appendix is mentioned in the main text; has a
heading; the designation is consecutive; internal numbering of figures, tables and
formulas is consistent with the appendix designation; the appendix is part of the common
pagination.

## 10. University adaptation

Apply 7.32 to a VKR only after reading the department's methodological guidelines. A typical
university configuration often sets 14 pt and its own title page layout,
although the standard allows a font size from 12 pt.

## 11. Machine checklist

- [ ] The document type is determined, the local methodological guide is found and takes priority.
- [ ] Structural elements are present and in the correct order.
- [ ] The table of contents matches the headings and pages.
- [ ] Margins, font size, spacing and paragraph indent match profile B or the
      local regulation.
- [ ] Headings of structural elements and sections are formatted per 6.2.
- [ ] Pages are numbered continuously, the number is centered at the bottom, not
      printed on the title page.
- [ ] Each figure has a caption and a reference in the text.
- [ ] Each table has a title and a reference in the text.
- [ ] Formulas are formatted per 6.8, explained, typeset as OMML objects.
- [ ] All cross-references work.
- [ ] All sources from the text are present in the list.
- [ ] Appendices are mentioned in the text.
- [ ] The conclusion answers the tasks of the introduction.
- [ ] The abstract follows from the main text.
- [ ] The final document has been checked visually.

## 12. Sources of the module

- Rosstandart: https://protect.gost.ru/gost/details/7d280e43-7036-4a69-8e6e-d15867028343
- KonsultantPlyus, structure and text: https://www.consultant.ru/document/cons_doc_LAW_292293/
- SudAct, clauses 6.1, 6.2, 6.3, 6.8 verified against the publication of 2026-09-16:
  https://sudact.ru/law/gost-732-2017-mezhgosudarstvennyi-standart-sistema-standartov-po/

Before each use, check the Rosstandart card for changes and amendments.
