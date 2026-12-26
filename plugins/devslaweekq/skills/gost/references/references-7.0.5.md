> **Module of the `gost` skill.** A working interpretation of the standard with traceability to the source clauses; module version 2026-09-16. When to read: read when working with bibliographic references in any document: in-text `[12, p. 47]`, footnote, after-text (end-of-text) references; quotation, secondary sources, archival references.
>
> **DOCX mechanics.** Uniformity of the reference format across the whole document is checked; footnote references live in footnotes `w:footnote`, not in the body text.
>
> **Skill rule above the module.** All mathematics in the document consists of OMML objects (`m:oMath` inline, `m:oMathPara` for display equations); raster images, EMF and plain-text typesetting do not pass. The requirements of the university, department or editorial office override the standard; a discrepancy is recorded with both references.

---

# SKILL: GOST R 7.0.5-2008 — bibliographic references

SKILL version: 2026-09-16
Normative basis: **GOST R 7.0.5-2008 "SIBID. Bibliographic reference. General requirements and rules of compilation"**. The standard is in force.

Official card: https://protect.gost.ru/gost/details/2eef7820-44bc-49a4-bf1f-fe51c54039dc


The priority of requirements, the rule statuses MUST/SHOULD/MAY/LOCAL, the general audit
procedure and the report format are in `SKILL.md`. Layout is in `layout-core.md`; mandatory
elements and volume are in `mandatory-core.md`.

> **Note on language of fixed words.** Fixed words and abbreviations inside references (the page label `p.`, the formula `Cited from:`, and the like) follow the language of the document and of the cited source. For documents and sources in the state language the standard's own wording and abbreviations apply; take them from the standard itself (GOST R 7.0.5-2008, GOST R 7.0.12-2011). The examples below use English sample wording only to show the structure.

## 1. Purpose

The SKILL is used to formalize the links between statements of the text and sources: quotations, paraphrases, borrowed data, tables, figures, normative documents and archival materials.

The standard regulates the **bibliographic reference**. For the full bibliographic description of a record, GOST R 7.0.100-2018 is additionally applied; for network electronic documents, GOST R 7.0.108-2022.

## 2. What a reference must ensure

A reference must contain information sufficient for:
- identifying the source;
- finding the source;
- linking a specific statement with the object of the reference;
- distinguishing sources with similar titles or authors.

## 3. Types of references by completeness

### Full reference

Used when the reference itself must give an extended description of the source.

### Short reference

Used when the task is identification and retrieval, and the full details are already located in another element of the document, for example in the after-text list.

## 4. Types of references by location

The GOST distinguishes:
- in-text;
- footnote (subscript-line);
- after-text.

The format must be uniform within the entire document.

## 5. Primary and repeated references

The first reference to an object may contain extended information. A repeated reference allows a shortened form if the object is identified unambiguously.

Control:
- a repeated reference must unambiguously point to the original object;
- the abbreviation must not create collisions between sources;
- the local guide may require using the number of the after-text record every time.

## 6. Complex references

Several sources may be combined into one complex reference. The order in which they are listed must have a clear principle: chronology, alphabet, the logic of the argument, or the numbering order of the list.

## 7. In-text reference

An in-text reference is placed directly inside the text and enclosed in parentheses. It contains information sufficient for identifying the object in the given context.

Use this option only when it conforms to the local style. For dissertations and technical theses, a numbered after-text system is often more convenient.

## 8. Footnote reference

A footnote reference is formatted as a note at the bottom of the page and is linked to the text by a footnote mark.

Check:
- a uniform numbering order;
- the link to a specific fragment;
- no break between the footnote number and the record itself;
- sufficiency of the information;
- correctness of repeated references.

## 9. After-text reference

The set of after-text references is placed after the text of the document or of its part. Numbers or other identifying cross-references are used to link to the record.

For a numbered university text, the working format is:
- in the text: `[12]`;
- when pointing to a specific fragment: `[12, p. 47]`;
- several sources: the format is set by the local regulation, for example `[3, 7, 12]` or a range.

**MUST:** keep a single format throughout the work.

## 10. Link between the cross-reference and the after-text record

If records are numbered, the record number becomes the main identifier of the cross-reference. The standard allows square brackets for such cross-references.

To refer to a specific page, the record number and the page are given. This is especially important for a direct quotation.

## 11. Author–year

With an unnumbered after-text list, cross-references by author/title with the addition of the year and, if necessary, the page are allowed. Use only when agreed with the local style.

## 12. Quoting through a secondary source

When the original text is available only through another publication, the reference must explicitly show the intermediary. The standard provides formulas of the type `Cited from:`. A research work should refer to the primary source where possible; the use of a secondary source is recorded honestly.

## 13. Reference to a specific fragment

For a direct quotation, a definition, a numerical value or an exact provision, it is recommended to give the page, the page range, the clause, the paragraph, the article of a normative act or another locator.

## 14. References to electronic resources

GOST R 7.0.5 contains basic rules, and for modern network documents GOST R 7.0.108-2022 is applied. A network source must have a URL and an access date in the cases provided for; a DOI is preferred as a persistent identifier for scientific publications.

## 15. References to standards

When referring to a standard, the identifier of the standard must be exact. For a current document, check:
- the designation;
- the year;
- the title;
- the status;
- the date of access to the electronic version when the network is used.

## 16. References to normative legal acts

The set of information is determined by the type of act and the local regulation. The minimum set must allow the document, the date, the number and the source of official publication, or the official network resource, to be determined unambiguously.

## 17. References to archival documents

GOST R 7.0.5 contains special rules for archival documents. Check:
- the name of the archive;
- the fond (collection);
- the inventory (opis);
- the file (delo);
- the sheet/sheets;
- additional identifiers of the archive.

## 18. Abbreviations

Abbreviations in bibliographic information must follow the relevant standards. The main title of the resource is kept in full form. For text in the state language, follow the current GOST R 7.0.12-2011.

## 19. Practical rule for a dissertation/thesis

If the local guide uses numbered after-text references, apply the following procedure:
1. assign a stable number to each record;
2. insert the numbers through an automatic mechanism or a bibliography manager;
3. for exact quotations, add the page;
4. before final submission, check all numbers after sorting/editing;
5. find references without records and records without references;
6. check DOI/URL.

## 20. Typical defects

- a reference points to a missing record;
- the reference number changed after the list was reordered;
- a direct quotation is given without a locator;
- one source has two different records;
- identical sources are recorded with different transliterations of the author;
- a reference to a website leads only to the home page instead of the cited document;
- a network document is formatted by an outdated model although GOST R 7.0.108-2022 exists;
- a reference is used as a substitute for explaining the author's conclusion.

## 21. Machine checklist

- [ ] One main type of references is chosen in the work.
- [ ] All cross-references have corresponding records.
- [ ] Each record included as an after-text reference is actually used in the text.
- [ ] Direct quotations have a locator.
- [ ] Repeated references are unambiguous.
- [ ] Electronic sources are formatted per GOST R 7.0.108-2022.
- [ ] Bibliographic descriptions are checked per GOST R 7.0.100-2018.
- [ ] Abbreviations are uniform.
- [ ] Author names and titles match the sources.
- [ ] DOI and URL are checked.
- [ ] Reference numbering is stable after final assembly.

## 22. SKILL sources

- Rosstandart: https://protect.gost.ru/gost/details/2eef7820-44bc-49a4-bf1f-fe51c54039dc
- Full-text working copy: https://normadocs.ru/gost_r_7.0.5-2008
- State Library catalogue record: https://search.rsl.ru/ru/record/01004115608

Special update rule: references of the 2008 standard to superseded bibliographic standards are to be interpreted with account of the current successors, primarily GOST R 7.0.100-2018 and GOST R 7.0.108-2022.
