# Part VI. Machine checklist and report format

The checklist is built for a dissertation as a manuscript. For a scientific report
and an avtoreferat, take the statuses and the report format from it, and verify
the requirements against `02-scientific-report.md` or `03-avtoreferat.md`.

When auditing, produce a result for each item: PASS, FAIL, N/A or
NEEDS_SOURCE_CHECK. In parentheses after the item are the source clauses of GOST
R 7.0.11-2011.

## 20.1 Structure

- The title page is present. [4; 5.1]
- The table of contents is present. [4; 5.2]
- The introduction is present. [4; 5.3.1]
- The main part is present. [4; 5.3.2]
- The conclusion is present. [4; 5.3.3]
- The reference list is present. [4; 5.6]
- The list of abbreviations/symbols is present when needed. [4; 5.4]
- The glossary of terms is present when specific terminology is used.
  [4; 5.5]
- The list of illustrative material is present when it is used.
  [4; 5.7.1]
- The appendices are reflected in the table of contents when they exist. [5.7.4]

## 20.2 Title page

- Organization.
- The status phrase "on the rights of a manuscript" (in the document's language).
- Full name of the dissertation author.
- Title of the dissertation.
- Code and name of the specialty.
- Degree sought and branch of science.
- Full name, degree and title of the scientific supervisor/consultant.
- Place and year.

## 20.3 Introduction

- Relevance.
- Degree of elaboration.
- Aims and objectives.
- Scientific novelty.
- Theoretical and practical significance.
- Methodology and methods.
- Provisions submitted for defense.
- Reliability and approbation.

## 20.4 Formatting

- A4, 210 x 297 mm.
- Printing on one side of the sheet.
- White paper of one grade.
- Line spacing 1.5.
- Font 12-14 pt.
- Left margin 25 mm.
- Right margin 10 mm.
- Top margin 20 mm.
- Bottom margin 20 mm.
- The paragraph indent equals five characters and is the same throughout the text.
- Each chapter/section starts on a new page through the style (`pageBreakBefore`),
  not by a manual break in an empty paragraph.
- Headings are centered, without a period at the end, without word hyphenation.
- Headings are separated from the text above and below by three line intervals.
- Headings are not set in Calibri/the theme font: neither in the Heading style,
  nor in `w:docDefaults`, nor by direct run formatting inside the heading text.
- Hard binding.

## 20.5 Numbering

- All pages are included in the consecutive numbering.
- The title page counts as page 1, the number is not printed on it.
- The next page has the number 2.
- The page number is placed in the middle of the top margin.
- Each volume uses its own numbering.

## 20.6 Illustrations, tables, formulas

- Each illustration has a reference in the text.
- The reference is laid out as the word for "Figure" (in the document's language)
  followed by N.
- Illustrations have continuous or per-chapter/per-section Arabic numbering.
- Each table has a reference in the text.
- The reference is laid out as the word for "Table" (in the document's language)
  followed by N.
- Tables have continuous or per-chapter/per-section Arabic numbering.
- Formulas use the established designations.
- The formula symbols are explained.
- Formula numbers are enclosed in parentheses and stand on the right at the level
  of the formula.
- The table of contents is assembled by a `TOC` field, not typed by hand;
  `w:updateFields` in `settings.xml` is NOT set to `true` (otherwise Word on
  every opening shows the dialog "fields may refer to other files" to no
  purpose).
- Tables of eight rows or more repeat the header on the next page (`w:tblHeader`).
- The cell alignment, horizontal and vertical, is the same throughout a table
  within a column; in lists and glossaries where the cells mix text and OMML
  formulas, `w:vAlign="center"` is set explicitly on every cell.

## 20.7 Bibliography and appendices

- Bibliographic references are checked against the current applicable standard,
  the source reference is GOST R 7.0.5. [5.3.8]
- The bibliographic records of the reference list are checked against the current
  applicable standard, the source reference is GOST 7.1. [5.6.7]
- One of the provided grouping methods of the reference list is chosen.
  [5.6.3]
- Literature in other languages is placed in an additional alphabetical series
  after the publications in the state language, when alphabetical organization is used
  under the source rule. [5.6.7]
- All appendices have references in the text. [5.7.3]
- The order of the appendices corresponds to the order of references. [5.7.3]
- The numbers, headings and pages of the appendices are given in the table of
  contents. [5.7.4]

## 21. Report format

When checking a document, issue:

- **Critical nonconformities**: requirements affecting the structure or the formal
  conformity.
- **Technical nonconformities**: margins, spacing, numbering, headings,
  references, tables, figures, formulas.
- **Bibliographic issues**: with the source referenced GOST and a note on the need
  to check its current status.
- **Optional elements**: mark them separately so as not to count them as
  mandatory without grounds.
- **Tracing**: for each remark, give the clause of GOST R 7.0.11-2011.
