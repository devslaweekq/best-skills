> **Module of the `gost` skill.** A working interpretation of GOST R 7.0.11-2011
> with tracing to the source clauses; module version 2026-09-16. Read it for a
> dissertation for the degree of candidate or doctor of sciences, an
> avtoreferat (author's abstract) and a scientific report. The standard sets the
> structure and layout; the skill carries two tasks: assemble a document to the
> standard, and accept a finished one with a report where every remark has a
> clause reference.
>
> **Common layer.** This standard is the source of **profile A** in
> `layout-core.md`: margins 25/10/20/20 mm (5.3.7), font size 12-14 pt, line
> spacing 1.5, paragraph indent of five characters, page number in the middle of
> the top margin (5.3.8). All values and their DOCX equivalents are there; the
> mandatory elements, the composition of the title page, the eight elements of
> the introduction and the volume are in `mandatory-core.md`.
>
> **Skill rule above the module.** All mathematics is OMML objects (`m:oMath`
> inline, `m:oMathPara` for display notation); raster, EMF and plain-text
> typesetting do not pass. The requirements of the dissertation council, the
> university or the department override the standard; a divergence is recorded
> with both references. Until the standard's validity is checked against the
> "National Standards" index, mark it NEEDS_SOURCE_CHECK.

---

# Dissertation and avtoreferat under GOST R 7.0.11-2011

A dissertation is submitted as a manuscript, a scientific report or a published
monograph. A manuscript is allowed for both the candidate and the doctoral
degree; a scientific report only for the doctoral degree, based on a body of
published works. The standard does not regulate a monograph. The avtoreferat
accompanies a dissertation submitted as a manuscript or a monograph.

## Workflow

1. Determine the document form: manuscript, scientific report or avtoreferat.
2. Read the corresponding reference file, `mandatory-core.md` and
   `layout-core.md`.
3. Check the mandatory elements and the volume; this is the first section of the
   report.
4. Run the mechanical check of what can be checked from the document file.
5. Run the substantive check of the structure and the text.
6. Issue the report in the format of section 21 of `dissertation/06-checklist.md`.

## Step 1. Document form and what to read

| Form or task                                                     | What to read                            |
| ---------------------------------------------------------------- | --------------------------------------- |
| Dissertation as a manuscript                                     | `dissertation/01-manuscript.md`         |
| Dissertation as a scientific report                              | `dissertation/02-scientific-report.md`  |
| Avtoreferat                                                      | `dissertation/03-avtoreferat.md`        |
| Bibliographic references and reference-list entries              | `dissertation/04-bibliography.md`       |
| Scope, definitions, status of the referenced standards, tracing  | `dissertation/05-standard-reference.md` |
| Formulas: numbering lines, OMML, source registry, geometry check | `dissertation/07-formulas.md`           |
| Machine checklist and report format                              | `dissertation/06-checklist.md`          |

The reference files keep the content of the loaded edition of GOST R 7.0.11-2011
and the numbers of the source clauses. The checklist is built for a manuscript;
for a report and an avtoreferat, take the statuses and the report format from
it, and verify the requirements against file 02 or 03.

## Step 2. Mechanical DOCX check

The check reads the document file and does not change it. For an assembled
document, run the acceptance script:

```
python scripts/gost_acceptance.py Document.docx --profile A --type dissertation
```

The script checks, from `document.xml` and `styles.xml`: the mandatory structural
elements and the volume, the sheet format and margins, the typeface and font
size, the line spacing, the footer/header with the page number, the headings of
structural elements, the heading fonts without theme substitution, chapters
starting on a new page, the captions of figures and tables, the caption layout
under GOST 2.105, the absence of tabs and empty spacer paragraphs after tables,
the numbering and the right-aligned position of formula numbers, OMML objects,
an auto-assembled table of contents, a separate contents page, the explanation
symbols after the word meaning "where" and index notations as OMML objects, the
geometry of the formula line, the package metadata. Each item is marked GATE or
INFO; a violation of any GATE means rejection of acceptance.

For an arbitrary DOCX, use the `docx` skill, unpack the package and compare the
values with the profile A tables in `layout-core.md`. A twip is 1/1440 inch; the
font size in `w:sz` is stored in half-points.

What is specific to profile A and absent from other document types: the page
number in the middle of the **top** margin (5.3.8); the heading is separated from
the text above and below by three line intervals (5.3.5); white paper of one
grade and a hard binding (5.3.6); the title page as a separate page laid out
centered and right-aligned after the sample, not as continuous left-aligned text
(5.1.1). The deliberate divergences of the verified build are in
`layout-core.md`, section 15.

## Step 3. Substantive check

Check by reading the document and comparing with the reference file:

- title page: the eight mandatory data items, clause 5.1.2;
- table of contents: headings repeat the headings of the text verbatim, a
  dot leader up to the page number, clause 5.2.3;
- introduction: eight structural elements from relevance to approbation, clause
  5.3.1;
- division of the text and headings: numbering in Arabic numerals, a chapter
  starting on a new page, a centered heading without a period and without
  hyphenation, three intervals above and below, clauses 5.3.2, 5.3.4, 5.3.5;
- abbreviations and terms: the list after the main text, the expansion at first
  mention is kept when the list exists, clauses 5.4, 5.5;
- reference list: one grouping out of three permissible ones, the foreign-language
  series after the state-language one, clauses 5.6.3-5.6.7;
- illustrations, tables, formulas: a reference in the text to each item,
  placement after the first reference, clauses 5.3.9-5.3.11;
- appendices: references to all appendices, order by references, reflection in
  the table of contents, clauses 5.7.3, 5.7.4.

Optional elements (list of abbreviations, glossary of terms, list of
illustrative material, appendices) are marked separately in the report and their
absence is not counted as a violation.

## Step 4. Report

Statuses, the scale of the answer and the order of sections are in `SKILL.md`,
steps 3-4; the full checklist with tracing is in
`dissertation/06-checklist.md`. An example entry:

```
Mandatory elements
- FAIL The introduction does not contain the provisions submitted for defense — 1 of 8 elements
  [5.3.1]

Technical
- PASS Line spacing 1.5 (w:line="360") [5.3.6]
- FAIL The heading of chapter 2 ends with a period [5.3.5]

Bibliographic
- NEEDS_SOURCE_CHECK The reference-list entries follow GOST 7.1-2003; check the status of
  the standard against the "National Standards" index [5.6.7; section 2 of the GOST]

Optional
- N/A The list of illustrative material is absent; the element is optional
  [4; 5.7.1]
```

## Referenced standards

Bibliographic references follow GOST R 7.0.5, reference-list entries follow
GOST 7.1 and GOST 7.80, abbreviations follow GOST 7.11 and GOST 7.12, text
documents follow GOST 2.105, imprint data follow GOST R 7.0.4, the list of terms
follows GOST R 1.5. Before recording a status, check the validity of the
referenced standard against the "National Standards" index for the current year;
if the standard has been replaced, apply the replacing one. Until the status is
checked, put NEEDS_SOURCE_CHECK and do not declare the requirement in force. The
full list with the data about each standard is in
`dissertation/05-standard-reference.md`.

## Boundaries

The requirements of a specific dissertation council, when they diverge from the
standard, override GOST; record such divergences in the report with both
references. The layout of a dissertation as a published monograph is not covered
by the standard. The record examples from appendices A and B reproduce the 2011
edition and serve as samples of form, not as a check of the current status of the
standardized formats themselves.
