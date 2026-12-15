> **Module of the `gost` skill.** GOST R 2.105-2019 "ESKD. General requirements
> for text documents" (ESKD = Unified System for Design Documentation). Module
> version 2026-09-16. Rosstandart card:
> https://protect.gost.ru/gost/details/0dd3cdfa-c15a-47b3-9e3b-4a90a43005c8
> Read for ESKD text documents and technical final qualification works (VKR)
> with an explanatory note. Source of **profile V** in `layout-core.md`, and of
> the caption rules "Table N — Title" and "Figure N — Title", which apply in all
> profiles (the "Table" and "Figure" labels follow the document's language).
>
> **Shared layer.** Layout — `layout-core.md`; mandatory elements and volume —
> `mandatory-core.md`; units of quantities — `units-8.417.md`.
>
> **Skill rule above the module.** All mathematics is OMML objects; raster, EMF
> and plain-text typesetting do not pass. University and department
> requirements override the standard. Until the standard's validity status is
> checked — NEEDS_SOURCE_CHECK.

---

# GOST R 2.105-2019: ESKD text documents

## 1. Scope

The standard applies to text documents in the design documentation system:
running text, text divided into columns and forms, on paper and in electronic
form. For a VKR it applies where the local methodological guide explicitly
refers to ESKD or the work contains an explanatory note or a technical document.

## 2. Structure of a running-text document

Title page; foreword; table of contents; designations and abbreviations; terms
and definitions; main thematic content; appendices; normative references;
referenced documents; bibliography; change registration sheet. The standard
defines the mandatory elements for its class of documents; a university may
set an extended composition.

## 3. Three layers of requirements for a technical VKR

1. Scientific text and report structure — the local methodological guide and
   GOST 7.32-2017 (profile B).
2. Text design documentation — this standard (profile V).
3. Drawings, diagrams, specifications — the specialized standards ESKD, ESPD
   (Unified System for Program Documentation), ESTD (Unified System for
   Technological Documentation), SPDS (System of Design Documentation for
   Construction).

Mixing ESKD and SIBID (System of Standards on Information, Librarianship and
Publishing) rules without defining the scope is a typical defect: first
determine which layer governs the specific element of the document.

## 4. What this standard checks

**Document execution:** sheet format; margins and frames when ESKD requires
them; text legibility; uniform font; correct symbols; stability of the
electronic version; absence of technical conversion artifacts.

**Structure and headings:** the document is built hierarchically, structural
elements and main content have unambiguous navigation; a heading reflects the
content of the section; levels are visually distinguishable; numbering matches
the hierarchy; identical levels are formatted identically; line breaks inside
headings do not create ambiguity; the table of contents uses the same text. The
depth of the hierarchy is limited by the local document.

**Lists:** bulleted, lettered, numbered with Arabic numerals, numbered with
Roman numerals, special methods per the organization's standard. A single
approach is kept throughout one document; nesting is visually and logically
unambiguous.

**Numerical values:** units of quantities; number of significant digits; a
single decimal separator in a document; ranges and intervals;
uniform representation of quantities of the same kind; a number and its unit
are not split across lines.

**Tables and illustrations:** a table has a clear structure and units, and when
carried over keeps column identification and the continuation mark;
illustrations are legible at final scale, captions, designations and
conventional symbols agree with the text; for diagrams and drawings the
specialized ESKD standards apply when they are part of the assignment.

**Formulas:** the document must allow a formula and all its designations to be
read unambiguously; numbering and explanation rules agree with the local
methodological guide and GOST 7.32-2017, if it also applies.

**References, notes, footnotes:** cross-references point to existing sections,
figures, tables, formulas and appendices — in Word as fields updated before
export; a note is tied to a specific object and formatted uniformly; footnotes
are used for brief explanations, bibliographic references — per
GOST R 7.0.5-2008.

**Appendices:** auxiliary materials, large diagrams, tables, calculations,
listings, specifications; each appendix has a designation, a title and a
reference from the main text.

**Normative references:** check validity and scope; mark superseded standards
and use the current successors per local requirements. The bibliographic
apparatus is per SIBID: references GOST R 7.0.5-2008, descriptions
GOST R 7.0.100-2018, network references GOST R 7.0.108-2022.

## 5. Electronic document

Embed fonts when necessary; check formulas; check images; check the table of
contents and bookmarks; rule out loss of symbols; check that links are
accessible; check the final page and margin sizes.

## 6. Edition of the standard

As of 2026-09-16 the Rosstandart card records Amendment No. 1, Amendment No. 2,
the IUS 9-2024 correction and the IUS 8-2025 correction (IUS = Information
Index of Standards). Apply with the current edition in mind, not the original
2019 text from a random PDF.

## 7. Typical defects

Mixing ESKD and SIBID rules without defining the scope; manual section
numbering that breaks on editing; different list styles at the same level;
references to non-existent appendices; a numerical value and its unit split
across lines; formulas as raster screenshots; diagrams with illegible
designations; outdated normative references.

## 8. Machine checklist

- [ ] The ESKD scope is confirmed by the local methodological guide or the
      document type; the three layers of requirements are separated.
- [ ] The current edition of the standard is checked.
- [ ] Structural elements match the assignment.
- [ ] The heading hierarchy is consistent.
- [ ] Lists are formatted uniformly.
- [ ] Tables and figures have captions per the template and references in the
      text.
- [ ] Formulas are legible, explained and typeset as OMML objects.
- [ ] Units are checked against GOST 8.417-2024.
- [ ] Appendices are linked to the main text.
- [ ] Normative references are current.
- [ ] The electronic version is checked per section 5.

## 9. Module sources

- Rosstandart: https://protect.gost.ru/gost/details/0dd3cdfa-c15a-47b3-9e3b-4a90a43005c8
- Full-text working copy: https://normadocs.ru/gost_r_2.105-2019
- GARANT: https://base.garant.ru/72651736/
