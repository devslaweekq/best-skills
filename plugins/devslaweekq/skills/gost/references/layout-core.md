> **Module of the `gost` skill. Shared layout layer.** The only place where the
> visual requirements live: page, text, headings, numbering, captions,
> formulas, lists, appendices. Document-type modules do not repeat these rules;
> they point here and set only their own differences. Version 2026-09-16.
>
> **Skill rule above the module.** All math is OMML objects (`m:oMath` inline,
> `m:oMathPara` for display equations). The requirements of the university,
> department, council, or editorial office outrank the standard; a conflict is
> recorded with both references. Until the standard's validity is verified
> against the "National Standards" index — NEEDS_SOURCE_CHECK.
>
> **Language of fixed words.** Fixed words in the document (caption labels such
> as "Figure" and "Table", the explanation word that opens a formula legend,
> structural headings, appendix designations) follow the DOCUMENT'S language
> (or the language of the user chat if unspecified). English forms are used
> below as canonical labels. The appendix designation letters follow the
> document's alphabet (the letters prescribed by the
> standard for that alphabet).

---

# Shared layout layer: profiles and verifiable values

The disagreements between standards are reduced to three profiles. The profile
is chosen once, by document type; after that all values come from a single
column — columns must not be mixed.

| Profile | Basis              | Documents                                                                                                     |
| ------- | ------------------ | ------------------------------------------------------------------------------------------------------------- |
| **A**   | GOST R 7.0.11-2011 | dissertation, avtoreferat, scientific report                                                                  |
| **B**   | GOST 7.32-2017     | NIR report; default profile for the VKR, diploma thesis, master's dissertation, term paper, internship report |
| **C**   | GOST R 2.105-2019  | ESKD text documents: explanatory note, technical description, specification                                   |

Administrative documents (application, memo, act, minutes) do not fall under
these profiles: GOST R 7.0.97-2025 gives them their own values — font size 12,
13, or 14 pt, paragraph indent 1.25 cm, margins and letterhead zones per the
organization's approved letterhead; see `official-documents-7.0.97.md`.

Profile B is the working default for student work: there is no single GOST for
the VKR, and university guidelines mostly refer to 7.32. A local template
overrides any value in the tables below.

## 1. Page and printing

| Requirement    | Profile A                                                             | Profile B                                                                | DOCX value                                                                                |
| -------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| Sheet format   | A4 210 x 297 mm (5.3.6)                                               | A4 (6.1); large tables and illustrations — A3, counted as one page (6.3) | `w:pgSz w:w="11906" w:h="16838"`; A3 — `w:w="16838" w:h="11906"` + `w:orient="landscape"` |
| Left margin    | 25 mm (5.3.7)                                                         | 30 mm (6.1)                                                              | `w:pgMar w:left` = 1417 / 1701                                                            |
| Right margin   | 10 mm (5.3.7)                                                         | 15 mm (6.1)                                                              | `w:right` = 567 / 850                                                                     |
| Top and bottom | 20 mm (5.3.7)                                                         | 20 mm (6.1)                                                              | `w:top="1134" w:bottom="1134"`                                                            |
| Printing       | one side of the sheet, white paper of one grade, hard binding (5.3.6) | font color black (6.1)                                                   | —                                                                                         |

A twip is 1/1440 inch: mm x 1440 / 25.4. Font size in `w:sz` is stored in
half-points.

## 2. Body text

| Requirement      | Profile A                                                      | Profile B                                                                                 | DOCX value                                                            |
| ---------------- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Font size        | 12–14 pt (5.3.6)                                               | not less than 12 pt; the safe university profile is 14 pt (6.1)                           | `w:sz`/`w:szCs` 24–28                                                 |
| Typeface         | the standard sets none; established practice — Times New Roman | recommended Times New Roman (6.1)                                                         | `w:rFonts w:ascii/w:hAnsi/w:cs="Times New Roman"` in the Normal style |
| Line spacing     | 1.5 (5.3.6)                                                    | one and a half; for a final report of considerable volume single spacing is allowed (6.1) | `w:spacing w:line="360" w:lineRule="auto"`                            |
| Paragraph indent | five characters, identical throughout the text (5.3.7)         | 1.25 cm, identical throughout the text (6.1)                                              | `w:ind w:firstLine="709"`                                             |
| Alignment        | the standard sets none; common practice — justified            | same                                                                                      | `w:jc w:val="both"`                                                   |
| Bold             | the standard sets none                                         | only headings of structural elements, sections and subsections (6.2)                      | `w:b` outside headings — a profile B defect                           |

Profile A allows Greek letters, formulas, and individual conventional signs to
be entered by hand in black ink or India ink (5.3.6); this rule is not used in
electronic submission.

## 3. Page numbering

| Requirement     | Profile A                                                                                        | Profile B                                                        |
| --------------- | ------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| Scope           | all pages, including illustrations and appendices, consecutively without gaps or repeats (5.3.8) | continuous through the whole text, including appendices (6.3)    |
| Title page      | counts as page one, no number printed; the next page is "2" (5.3.8)                              | included in the overall numbering, number not printed (6.3)      |
| Number position | center of the **top** margin (5.3.8)                                                             | center of the **bottom** of the page, no period (6.3)            |
| Multi-volume    | each volume has independent numbering (5.3.8, 5.1.4)                                             | appendices with their own numbering need not be renumbered (6.3) |

DOCX: a `PAGE` field in the header/footer (`word/header*.xml` for profile A,
`word/footer*.xml` for profile B), `w:jc w:val="center"`, `w:titlePg` in
`w:sectPr` removes the number from the title page.

## 4. Headings and text division

Common to both profiles: chapters, paragraphs, sections, and subsections are
numbered with Arabic numerals (A 5.3.2); the hierarchy is of the form `1`,
`1.1`, `1.1.1` with no gaps or duplicates; headings of one level are formatted
identically; word hyphenation in a heading is not allowed; no period at the end
of a heading; a heading in the TOC matches the heading in the text word for
word.

| Requirement                         | Profile A                                                                                                               | Profile B                                                                                                           |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Heading of a structural element     | centered on the page, no period, no hyphenation, separated from the text above and below by three line spacings (5.3.5) | in the middle of the line, uppercase, bold, no period, not underlined (6.2)                                         |
| Heading of a section and subsection | per the rules of 5.3.5                                                                                                  | from the paragraph indent after the ordinal number, capitalized first letter, bold, no period, not underlined (6.2) |
| New page                            | each chapter or section starts on a new page (5.3.4)                                                                    | each structural element and each section of the main part starts on a new page (6.2)                                |

DOCX: the break is set in the style — `w:pageBreakBefore` in `Heading1`, not by
manual empty paragraphs. In Heading styles remove the theme attributes
`w:asciiTheme`, `w:hAnsiTheme`, `w:cstheme`, `w:eastAsiaTheme`: a theme
attribute outranks the explicit `w:ascii` and brings back Calibri Light even
though Times New Roman is written in the file. The three line spacings of
profile A are `w:spacing w:before`/`w:after` in the heading style, not empty
paragraphs.

**The heading font breaks in three different places; check all three**: (1) the
Heading1–4 style — its own `w:rFonts` without theme attributes; (2)
`w:docDefaults` in `styles.xml` — if the style has no `w:rFonts` of its own,
the font is taken from here, and by default it is the Calibri theme; (3) direct
run formatting inside the heading itself (`w:r/w:rPr/w:rFonts`) — it outranks
any style and is not visible when only `styles.xml` is inspected. Document
builders regularly err in exactly the third place: they fix the style while
the heading text has already been typed with direct Calibri. The acceptance
script checks all three places with separate gates.

## 5. Table of contents

The TOC is a list of the main parts with page numbers (A 5.2.1). Headings
repeat the headings of the text word for word; abbreviation and different
wording are not allowed; the last word of a heading is joined by a dot leader
to the page number in the right column (A 5.2.3). The contents reflect the
starting page numbers of all structural elements, sections, and subsections,
including appendices. Each volume of a multi-volume document has its own TOC;
the first volume has the TOC of the whole document (A 5.2.2).

DOCX: a `TOC \o "1-2" \h \z \u` field; statically typed TOC text is a defect.
Define the `TOC 1`, `TOC 2` styles without paragraph indent and without
justification, otherwise wrapped entry lines stick out to the left and the
number glues to the text. The title page is separated from the TOC by a page
break.

**Do not set `w:updateFields w:val="true"` in `settings.xml`.** The `TOC`
field alone already satisfies the "not static text" requirement — that is
enough. `updateFields=true` makes Word show, on every opening of the file, the
dialog "This document contains fields that may refer to other files. Update
the fields?" — even when the document has no external references, there is
only one field (`TOC`) and it is entirely internal to the document. The dialog
is not an error in itself, but it annoys the author on every opening with no
benefit. Leave updating the TOC as a manual action before the final
print/export (Ctrl+A -> F9 or "Update field") — the same as for
cross-references, section 11.

## 6. Illustrations

Illustrative material — figures, photographs, maps, musical scores, graphs,
drawings, schemes, diagrams (A 5.3.9). Placement: below the text where the
first reference is given, or on the next page, if necessary in an appendix.
Numbering with Arabic numerals, continuous through the document or within a
chapter or section; in an appendix — with the appendix designation. Every
illustration has a reference in the text with the "Figure" label (in the
document's language) and its number.

The caption goes **below** the image, centered, with no paragraph indent, of
the form `Figure 3.1 — Title` (the "Figure" label in the document's language;
GOST 2.105, A 5.3.9). The dash is the em-dash sign "—", not a hyphen.
Substantive control: legibility in print, axis labels, legend, units of
quantities, the source for a borrowed illustration, explanation of the result
in the text.

## 7. Tables

Placement: below the text with the first reference, on the next page, or in an
appendix (A 5.3.10). Numbering continuous or within a chapter or section; every
table has a reference in the text with the "Table" label (in the document's
language) and its number. The list of tables is given in the list of
illustrative material, if there is one.

The caption is **above** the table, left-aligned, with no paragraph indent, of
the form `Table 2.4 — Title` (the "Table" label in the document's language;
GOST 2.105). When the table continues onto the next page, the header is
repeated or the continuation is marked. Cell text is set compactly: single
spacing, no paragraph indent, font size no larger than the body. Substantive
control: clear column headings, units of quantities, the same number of
decimals for homogeneous quantities, a conclusion on the table in the text, no
tables that duplicate the text word for word.

DOCX for header repetition: `w:tblHeader` on the `w:trPr` of the first row —
Word itself repeats this row on every page the table spans. For tables of
eight rows or more (the heuristic "most likely will not fit on one page") the
absence of `w:tblHeader` is a defect, not a stylistic matter: without it the
table on the second page is left without column headings.

**Cell alignment inside a table must be uniform across the whole table**, not
row by row by eye: the same column in all rows has the same horizontal
(`w:jc`) and vertical (`w:tcPr/w:vAlign`) alignment. Especially where cells mix
short text and OMML objects of different heights (a list of symbols, a
glossary) — do not leave `vAlign` implicit (unset): with differing content
heights the "default" drifts visually between cells by eye, even though no
explicit attribute is formally violated anywhere. Pin `vAlign="center"`
explicitly on every cell of such a table — the same technique as for the
formula numbering row (section 8).

**The table header (first row) is a separate check**: the inherited (unset)
`w:vAlign` is equally "nothing" for all header cells, but it still drifts
visually if part of the header cells are empty (a grouping heading above
several columns without a real `gridSpan`) or contain text of different length
— an empty and a filled cell do not hold a common baseline on their own. A
rule without exceptions: every header cell has `w:vAlign` set explicitly and
identically across the row, not inherited. This is a defect separate from the
per-column uniformity above — check both.

**Reduce the table height by adjusting column widths, rather than put up with
a page break.** If some columns wrap text onto several lines because of a
narrow `w:tcW`, while neighboring columns have spare room (short content,
empty space) — widen the narrow columns at the expense of the wide ones: the
same content fits into fewer lines per table, and there is a chance the table
stops spilling onto the next page. This is work on the `w:tcW` of every cell in
the column (all cells of a column have the same width), not on the text inside.

## 8. Formulas

Skill rule: every formula is an OMML object. A display equation is
`m:oMathPara`; an inline formula, any symbol in the text, and each letter in
the explanations ("where" legend) is `m:oMath`. Objects with indices are built
with `m:sSub`/`m:sSup` structures, not with glued text like `tL` and not with
italics plus a tail. Raster, EMF, EQ fields, MathType objects, and plain-text
typesetting do not pass. A single variable in the text does not count as a
formula; an expression with an operation or a relation does. The sources are
kept in `FORMULA_SOURCES.json`.

Requirements of the standards: symbols are the designations set by national
standards; explanations of symbols are given in the text or directly under the
formula in order of appearance; the number is in Arabic numerals in
parentheses at the right on the level of the formula; numbering is continuous
or within a chapter or section; appendix formulas get the appendix index —
`(A.1)`, with the appendix letter in the document's alphabet (A 5.3.11;
B 6.8). The formula is set off on a separate line, with free space above and
below; when it wraps, the mathematical sign is repeated at the start of the new
line; the first line of the explanations begins with the word "where" (in the
document's language) without a colon; the reference in the text is `in formula
(3.1)` (in the document's language) (B 6.8).

The full specification of the formula line, the source registry, and the
geometry check is `dissertation/07-formulas.md`; it applies to all profiles.

## 9. Lists, numbers, units

Lists per GOST R 2.105-2019 are bulleted, lettered, numbered with Arabic
numerals, or numbered with Roman numerals; one approach is held throughout the
document, and nesting is unambiguous. Numeric values: a single decimal
separator (in many languages, a comma), the same number of significant digits for
quantities of the same kind, consistency of numbers between text, tables, and
figures, correctness of percentages, the sum of the parts matching the total. A
number and its unit are not split across lines — use a non-breaking space.
Units of quantities — per GOST 8.417-2024, `units-8.417.md`.

## 10. Appendices

Material that supplements the main text: graphics, tables, formulas, maps,
musical scores, figures, photographs, listings, calculations, protocols,
specifications, document forms (A 5.7.1). Appendices are formatted as a
continuation of the document on the following pages or as a separate volume
(A 5.7.2); in the main volume — common continuous page numbering, a separate
volume — its own. All appendices are referred to in the text, and appendices
are arranged in the order of the references (A 5.7.3). The TOC lists the
appendices with numbers, headings, and pages (A 5.7.4). A separate
"Appendices" volume has a title page modeled on the main volume with the word
"Appendices" added (in the document's language) and its own TOC (A 5.7.5).
Each appendix has a designation and a heading; the internal numbering of
figures, tables, and formulas is consistent with the appendix designation.
Appendices of non-standard size, which when folded correspond to A4, are
allowed (A 5.3.9).

## 11. Notes, footnotes, internal references

A note is tied to a specific object and formatted uniformly across the
document; a footnote refers to a fragment and stands on the same page; the main
scientific argument stays in the main text. Cross-references point to existing
sections, figures, tables, formulas, and appendices; in Word — by fields
updated before export. Bibliographic references — `references-7.0.5.md`.

## 12. List of illustrative material

The illustrations of the main text are listed in the list of illustrative
material: for each item, an ordinal number, a title, and a page; the list is
placed after the list of references, and its presence is noted in the TOC
(A 5.7.1). The element is optional.

## 13. Package metadata

`dc:creator` and `cp:lastModifiedBy` do not contain generator names, `dc:title`
is the real title of the work from the title page, `cp:keywords` — at least
three subject tags separated by semicolons, there are no descriptions like
"generated by python-docx" in `core.xml`, `Application` in `app.xml` is
Microsoft Office Word, `docProps/thumbnail.jpeg` is absent from the package.
The `customXml` parts are not removed: without them Word does not open the
file.

## 14. Typical layout defects

Mixed typefaces and font sizes; a floating paragraph indent; different spacing
in paragraphs of the same kind; margins not from the chosen profile; headings
of one level formatted differently; a page number on the title page; page
breaks by empty paragraphs instead of `pageBreakBefore`; a static TOC; a
figure caption above the image; a table caption below the table; captions
inheriting alignment and indent from the body text; tabs in the text as copy
debris (replace with a space); an empty spacer paragraph after a table
(acceptable only at the junction of two tables); formulas as raster or text;
unexplained symbols; the formula number not at the right edge; a reference list
formatted in several styles; a number and its unit split across different
lines.

## 15. Deliberate deviations between profiles A and B

In practice, some works formally following profile A (GOST R 7.0.11) carry
30/15 margins instead of 25/10 (5.3.7) and the page number in the footer
instead of the header (5.3.8) — both values coincide with profile B, because a
local act of the dissertation council or the university requires them. The
acceptance script recognizes this pair of values as `DEVIATION` (a deliberate
deviation), not as a failure, but applies it only on an exact match of both
fields with profile B as a whole — a partial match remains a failure. When
checking a third-party document, always check against its own local act, not
against this list.
