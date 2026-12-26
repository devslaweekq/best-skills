> **Module of the `gost` skill.** Working interpretation of the standard with traceability to the source clauses; module version 2026-09-16. When to read: read when preparing or accepting a journal article or an article in a collection: first page, UDC and DOI, abstract up to 250 words, keywords 3-15, the "List of sources" (the reference list heading in the article's language) and References. The standard does not cover conference abstracts (theses).
>
> **DOCX mechanics.** DOCX values for element volume: abstract up to 250 words, keywords 3-15 separated by commas without a trailing period; the standard does not set the font size.
>
> **Skill rule above the module.** All mathematics in the document is OMML objects (`m:oMath` inline, `m:oMathPara` for display equations); raster, EMF and plain-text typesetting do not pass. Requirements of the university, department or editorial board override the standard; a discrepancy is recorded with both references.

---


# GOST R 7.0.7-2021: articles in journals and collections

Note on language-dependent labels: fixed words of the article (the abstract heading, the keywords label, the heading of the reference list, the acknowledgments label, and so on) follow the language of the article (or of the user's chat if unspecified). Where the standard prescribes labels in the state language for an article in the state language, this file describes them in English; for English-language blocks the English labels are given literally (`Abstract`, `Keywords:`, `References`, ...).

## 0. Purpose of this SKILL

This file turns GOST R 7.0.7-2021 into a working procedure for preparing, checking and editing the publisher's presentation of an article. The material is regrouped by the order of actual manuscript assembly: scope → mandatory elements → first page → authors → abstract and keywords → main text → bibliography → closing information.

When using the SKILL:

1. Check whether the publication falls within the scope of the standard.
2. Determine the language of the article and the required set of parallel language blocks.
3. Check the mandatory elements of the article and their placement.
4. For the abstract, apply the related GOST R 7.0.99-2018.
5. For bibliographic references, apply the corresponding referenced standard specified in GOST R 7.0.7-2021.
6. Keep the original sequence of elements adopted by the publication, provided it is uniform; in an audit, note deviations from the GOST requirements and, separately, the requirements of the specific journal.
7. For referenced standards, check their validity status at the time of application.
8. For a scientific article, use this SKILL as the formal formatting layer; methodological quality, scientific novelty and correctness of the experiment are checked by a separate scientific checklist.

# Part I. Scope and composition of the article

## 1. Scope — original section 1

The standard establishes general requirements for the composition and placement of the elements of the publisher's presentation of articles in:

- printed scientific journals;
- electronic scientific journals;
- popular science journals;
- industrial and practical journals;
- socio-political journals;
- periodic collections;
- continuing collections.

The standard takes into account the requirements for formatting articles for inclusion in domestic and international:

- full-text databases;
- bibliographic databases;
- abstract databases;
- scientometric databases.

The standard is intended primarily for publishers and organizations producing the corresponding publications.

### 1.1 Publications outside the scope

The standard **does not apply** to:

- non-periodic collections;
- conference proceedings collections;
- collections of conference abstracts (theses).

For such materials, a separate regulation/rules of the specific publication are required.

## 2. Mandatory elements of publisher's presentation — 4.1

The standard lists the following elements of an article:

1. information about the publication in which the article is published;
2. the name of the rubric or section of the publication;
3. the type of article;
4. the UDC index;
5. DOI;
6. the article title;
7. subtitle data;
8. information about the author(s);
9. abstract or summary;
10. keywords/key phrases;
11. acknowledgments;
12. the copyright mark;
13. the list of after-text bibliographic references;
14. information about the continuation or end of the article;
15. appendices;
16. notes;
17. the date the manuscript was received by the editorial office;
18. the date of approval after peer review;
19. the date the article was accepted for publication.

### 2.1 Author's draft vs the publication's typographic layout

The standard is addressed "primarily to publishers and organizations" (section 1), that is, it describes the final published form of the article, not what the author is obliged to submit in a manuscript before peer review. Part of the list above is physically unavailable to the author at the manuscript preparation stage and is added by the publisher during typographic layout of the issue:

- information about the publication, rubric name (items 1-2) — the journal has not yet assigned the article to a specific issue;
- DOI (item 5) — assigned upon/after acceptance;
- the dates of receipt/approval/acceptance (items 17-19) — recorded by the editorial office during peer review, the author does not know them in advance.

For a draft/manuscript the absence of these items is neither a failure nor
`NEEDS_SOURCE_CHECK`, but the normal state of the document at this stage;
note them in the report as "added by the publisher", not as a violation.

The article type (item 3) and the copyright mark (item 12) are attributed by the standard to the publication as a whole, but many editorial offices decide them themselves during issue layout (the type as part of the rubric system, the copyright as the publication's general policy) rather than accepting them as is from the author. If the author or the journal's local template explicitly asks not to include these lines in the manuscript, this local requirement overrides the general recommendation of the standard (`SKILL.md`, priority of requirements); record the decision as an accepted deviation with a reference to 4.4/4.13, do not stay silent about it and do not ask again at each new edit of the same manuscript.

Author information (item 8, section 14/4.9) does not fall into this category — full name, organization, city, country, e-mail, ORCID can be supplied only by the author themself, and a manuscript without them is incomplete regardless of the publication stage.

## 3. Additional elements — 4.1.1

The following may additionally be given:

- a bibliographic record of the article for citation;
- information about the contribution of each author;
- information about the absence or presence of a conflict of interest;
- details of the conflict of interest, if there is one.

# Part II. General rules of structure and language versions

## 4. Uniformity of presentation — 4.1.2-4.1.4

Traceability: uniformity — 4.1.2; abbreviations in presentation elements — 4.1.3; new page for an article — 4.1.4.

The form, sequence and placement of the elements of publisher's presentation must be uniform across all issues of one publication.

Words and phrases in the elements of publisher's presentation are in general given in full. Exceptions:

- the author's academic degree and title;
- bibliographic references and lists within the rules of the corresponding standards.

Each article is, as a rule, published starting on a new page.

## 5. Structure of the main text — 4.1.5

The main text may include:

- introduction;
- the main part, including the sections "Materials and methods", "Results", "Discussion" and others;
- conclusion.

A thematic division into rubrics and sub-rubrics is allowed.

Inscriptions and captions to illustrative material are given in the language of the article and, as a rule, repeated in English.

The main text of one article is published in one language. Bilingual mixing of the main text within one version of the article is excluded. For electronic publications, parallel full versions in several languages with identical imprint data are allowed.

## 6. Elements before the main text and language versions — 4.1.6-4.1.8

### 6.1 Article in the state language — 4.1.6

Before the main text, in the language of the article and then in English, repeat:

- information about the publication;
- the name of the rubric/section;
- the article type;
- the title;
- subtitle data;
- the main information about the authors;
- the abstract;
- keywords;
- acknowledgments;
- the bibliographic record for citation.

English names are given in transliterated form under the applicable rule, or in the form established by the author or the editorial office.

### 6.2 Elements after the main text — 4.1.7

After the main text, in the language of the article and then in English, give:

- additional information about the authors;
- the contribution of each author;
- information about conflict of interest;
- the dates of receipt, approval and acceptance of the article.

### 6.3 Article in another language — 4.1.8

If the article is published in a language other than the state language, the elements listed above are given:

1. in the language of the article;
2. in English;
3. in the state language.

If all articles of the publication are published in English, elements in other languages may be omitted.

# Part III. First page of the article

## 7. Information about the publication — 4.2

The information includes:

- the title of the publication;
- the year;
- the volume;
- the issue number;
- the pages of the article.

It is given in the language of the publication and repeated in English.

If there is no parallel English title of the publication, transliteration or a form established by the editorial office is allowed.

Placement: as a rule, at the top of the first page of the article.

The page range may be omitted if it is already in the running head/foot.

Additionally, the ISSN of the print and/or electronic version may be given.

## 8. Rubric or section — 4.3

The name of the rubric/section is given:

- before the first article of the corresponding rubric/section;
- when a running head is used — in the upper running head of each article.

## 9. Article type — 4.4

Often decided by the publication during layout, not by the author in the manuscript — see 2.1.

The article type is given at the start of the article on a separate line, left-aligned.

Examples of acceptable types from the source (in the language of the article):

- scientific article;
- review article;
- editorial article;
- discussion article;
- personalia;
- editor's note;
- book review;
- article review;
- brief communication;
- other types established by the editorial office.

## 10. UDC — 4.5

The UDC index is placed:

- at the start of the article;
- on a separate line;
- left-aligned.

## 11. DOI — 4.6

DOI is placed:

- after the UDC;
- on a separate line;
- left-aligned.

No period is placed after the DOI.

Acceptable forms:

- `doi:10....`
- `https://doi.org/10....`

For a printed article with an identical electronic version, the DOI or the electronic address of the article on the Internet is given.

# Part IV. Title and subtitle data

## 12. Article title — 4.7

Title rules:

- the first word, as a rule, begins with a capital letter;
- the remaining words begin with lowercase letters, except proper names, generally accepted abbreviations and other normative cases;
- no period is placed at the end of the title;
- setting all words in capital letters is allowed.

### 12.1 Review — 4.7.1

The bibliographic record of the reviewed resource may be used as the title of a review.

### 12.2 Article published in parts — 4.7.2

If the article appears in several issues:

- the parts are numbered;
- the common title is kept in all parts;
- the part-specific title, if any, is given after the designation and number of the part.

## 13. Subtitle data — 4.8

Subtitle data explain the title and are placed after it.

For a review with its own title, the bibliographic record of the reviewed resource may be given as subtitle data.

# Part V. Information about the authors

## 14. Mandatory basic information — 4.9

Basic information about an author includes:

- the given name in full;
- the patronymic in full;
- the surname in full;
- the organization/institution and department where the author works or studies;
- city and country;
- e-mail address;
- ORCID, if available.

### 14.1 Name of the organization

The legal form of a legal entity is not given in the organization's name: abbreviations of legal forms (for example the federal state budgetary institution of science, federal state budgetary educational institution of higher education, public joint-stock company, joint-stock company, and similar designations) are omitted.

The organization's address may be given in full form.

### 14.2 E-mail address

- given without the word `e-mail`;
- no period after the e-mail address.

### 14.3 ORCID

- given in URL form;
- no period after the ORCID.

The organization, address, e-mail address and ORCID are separated from each other by commas.

## 15. Several affiliations of one author — 4.9.1

If an author is associated with several organizations:

- each affiliation is given on a separate line;
- the link with the author is indicated by superscript numeric indices.

## 16. Several authors — 4.9.2-4.9.2.2

Traceability: general rules for several authors — 4.9.2; common place of work — 4.9.2.1; more than four authors — 4.9.2.2.

Author names are given in the sequence they have adopted.

Places of work/study, e-mail addresses and ORCIDs are linked to names via superscript numeric designations.

If the authors share one place of work/study, the information about the organization is given once.

### 16.1 More than four authors — 4.9.2.2

If there are more than four authors, it is allowed to give on the first page:

- the initials of the given name and patronymic;
- the surnames.

Full names, e-mail addresses and ORCIDs are in this case placed at the end of the article in the block of additional information about the authors.

The first page names one author responsible for correspondence.

## 17. Corresponding author — 4.9.3-4.9.5

Traceability: mark/designation of the corresponding author — 4.9.3; a separate line "Corresponding author:" (the label in the article's language) — 4.9.4; moving the addresses of the other authors to the end of the article — 4.9.5.

Acceptable methods:

- a conventional envelope symbol next to the name and address;
- a separate line with the label "Author responsible for correspondence:" (in the language of the article);
- the English equivalent `Corresponding author:`.

If the first page gives the e-mail address of only one author for correspondence, the addresses of the other authors are moved to the additional information at the end of the article.

## 18. English-language representation of names — 4.9.6

In the English block:

- the author's given name — in full, in transliterated/established form;
- the surname — in full;
- the patronymic — usually one letter, in some cases two letters.

The organization's name and location are also given in English form.

## 19. Additional information about the authors — 4.9.7

At the end of the article, after the "List of sources", a block may be placed:

**Information about the author / Information about the authors** (the heading in the language of the article)

and the English equivalent:

**Information about the author / Information about the authors**.

It may contain:

- full names and contacts, if an abbreviated form was used on the first page;
- ORCID;
- academic title;
- academic degree;
- other international identifiers;
- at the editorial office's decision — position, organization, address, honorary titles, membership in organizations.

Academic degrees and titles may be given in abbreviated form.

# Part VI. Abstract, keywords, acknowledgments

## 20. Abstract or summary — 4.10

The abstract is prepared per GOST R 7.0.99.

Rules:

- the word "Abstract" (in the language of the article) is placed before the text;
- in the English block — **`Abstract`**;
- the abstract volume is **not more than 250 words**.

A summary (resume) may be given instead of an abstract.

The usual volume of a summary is **not more than 250-300 words**.

To check the content of the abstract, apply the separate SKILL for GOST R 7.0.99-2018.

## 21. Keywords — 4.11

Keywords/key phrases must:

- correspond to the topic of the article;
- reflect the subject area;
- reflect the terminological area.

Do not use:

- overly general words;
- polysemous words;
- phrases with participial constructions.

Number:

- minimum **3**;
- maximum **15** words or phrases.

Formatting:

- the "Keywords:" label in the language of the article;
- English block — `Keywords:`;
- items are separated by commas;
- no period after the list.

## 22. Acknowledgments — 4.12

After the keywords, acknowledgments may be given:

- to organizations;
- to scientific supervisors;
- to persons who provided help;
- to organizations that provided data/materials;
- to grants;
- to projects;
- to research works;
- to sources of funding for the preparation and publication of the article.

Before the state-language block the "Acknowledgments:" label in the language of the article is placed; before the English block — **`Acknowledgments:`**.

### 22.1 Funding

Information about funding may be set apart separately:

- the "Funding:" label in the language of the article;
- `Funding:`;
- `Financial Support:`.

## 23. Copyright mark — 4.13

Often decided by the publication during layout, not by the author in the manuscript — see 2.1.

The copyright mark is placed at the bottom of the first page of the article per the corresponding standard.

Give:

- the surname and initials of the author(s) or other rights holders;
- the year of publication.

# Part VII. Main text, notes and appendices

## 24. Main text

For a scientific article the standard allows the traditional structure:

- Introduction;
- Materials and methods;
- Results;
- Discussion;
- Conclusion.

Other thematic rubrics and sub-rubrics are allowed.

This GOST regulates publisher's presentation and does not itself set a mandatory methodological scheme of scientific research for each discipline.

### 24.1 Formulas

This standard does not regulate formulas separately — formula formatting is set by the shared layer: `layout-core.md`, section 8, and the detailed specification of the formula line in `dissertation/07-formulas.md` (applicable to any document type, not only to a dissertation). The rule has no exceptions for an article either: every formula is an OMML object, the number is in parentheses on the right at the level of the formula, and if a formula introduces a new designation, the paragraph starting with "where" (in the document's language) immediately below it explains each new symbol with an OMML object, not with text. A formula without an explanation of the designation it introduces is a content-check defect, the same as in a dissertation.

## 25. Appendices — 4.17

An appendix to an article:

- has its own title;
- states, in the title or subtitle data, what it relates to in the main article.

If there are two or more appendices, they are numbered.

## 26. Notes — 4.18-4.18.6

Traceability: in-text — 4.18.1; footnotes — 4.18.2; after-text — 4.18.3; link with the text — 4.18.4; bibliographic references in notes — 4.18.5; translation/reprint — 4.18.6.

Allowed:

- in-text notes;
- footnotes (at the foot of the page);
- after-text notes.

### 26.1 In-text

Placed within the main text in parentheses.

### 26.2 Footnotes

Placed at the bottom of the corresponding page.

### 26.3 After-text

Placed after the main text and before the "List of sources", with the heading **"Notes"** (in the language of the article).

### 26.4 Link of notes with the text

Footnotes and after-text notes are linked to the corresponding place with callout or reference marks.

### 26.5 Bibliographic references in notes

Formatted per the applicable standard for bibliographic references.

### 26.6 Translation or reprint of an article

For a translated or reprinted article, the bibliographic record of the original article is given in a footnote on the first page.

# Part VIII. List of sources and additional lists

## 27. List of sources — 4.14-4.14.4

After the main text, the list of after-text bibliographic references is placed with the heading:

**List of sources** (in the language of the article)

The standard does not recommend using instead of this heading the names "Bibliographic list" or "Bibliography" for a list of exactly the cited sources.

### 27.1 Composition

Include only resources that are:

- mentioned in the main text; or
- cited in the main text.

### 27.2 Formatting

Bibliographic records and references are formatted per the applicable standard for bibliographic references.

### 27.3 Order

- records are numbered;
- arranged in the order of citation in the text of the article.

### 27.4 References

Additionally, a list in Latin script is given under the heading **References**.

Acceptable international styles given in the source as examples:

- Harvard;
- Vancouver;
- Chicago;
- ACS;
- AMS;
- APA;
- other accepted foreign styles.

The numbering of `References` must match the numbering of the main "List of sources".

## 28. Article-attached bibliographic list — 4.15-4.15.2

Traceability: composition of the list — 4.15.1; order of records — 4.15.2.

Separately from the "List of sources", a **Bibliographic list** may exist.

It includes:

- resources on the topic of the article that are not referenced in the text;
- works of the persons to whom the article is dedicated.

Placement: after the list of after-text references.

Records:

- are numbered;
- are arranged in alphabetical or chronological order.

This is a separate list by nature; it should not be mixed with the "List of sources".

# Part IX. Continuation of the article and editorial dates

## 29. Publication of an article in parts — 4.16-4.16.2

Traceability: several issues — 4.16.1; break within one issue — 4.16.2.

### 29.1 Several issues

At the end of each part except the last, place:

**"To be continued (concluded)"** (in the language of the article).

At the start of the next part, state that it is a continuation/conclusion and give the numbers of the issues with the previous parts.

### 29.2 Break within one issue

At the end of the first part, place the note:

**"Continuation (conclusion) on p. ..."** (in the language of the article).

On the continuation page:

**"Continuation (conclusion). Beginning on p. ..."** (in the language of the article).

## 30. Editorial cycle dates — 4.19

At the end of the article, after all other information, give:

- the date the manuscript was received by the editorial office;
- the date of approval after peer review;
- the date of acceptance for publication.

This information is repeated in English.

Wording principle (in the language of the article):

`The article was received by the editorial office DD.MM.YYYY; approved after peer review DD.MM.YYYY; accepted for publication DD.MM.YYYY.`

# Part X. Additional elements of the article

## 31. Bibliographic record for citation — 4.20.1

After the keywords in the language of the article, a block may be placed:

**For citation:** (the label in the language of the article)

The bibliographic record is compiled per the applicable standard.

After the English keywords, place:

**For citation:**

The English record is formatted per the selected international style of the reference list.

If the article has identical state-language and English electronic versions, the language indication (for example `(In <language>)`) in the English record may be omitted.

## 32. Authors' contribution — 4.20.2

For an article with several authors, information about individual contribution is placed at the end of the article after the information about the authors.

Headings:

- "Authors' contribution:" in the language of the article;
- `Contribution of the authors:`

After the surname and initials of each author, briefly state their contribution, for example:

- research concept;
- scientific supervision;
- methodology;
- material collection;
- data processing;
- writing the original text;
- editing;
- final conclusions.

## 33. Conflict of interest — 4.20.3

Information about conflict of interest is placed at the end of the article after the information about the authors.

If an authors' contribution block is present, the conflict of interest is placed after it.

For the absence of a conflict, a formula of the following type is acceptable (in the language of the article):

`The authors declare no conflict of interest.`

The English block is also mandatory in the prescribed language order.

# Part XI. Page numbering of the publication

## 34. Pagination — original section 5

### 34.1 General principle — 5.1

The pages of the publication are numbered sequentially with Arabic numerals.

Pagination may be:

- independent within each issue;
- continuous within a calendar year;
- continuous within a volume.

### 34.2 Page number (folio) — 5.2

The page number:

- is placed in the upper or lower part;
- is given on a separate line;
- is put on all pages except the title page, the reverse of the title page and the final title page;
- may be combined on one line with the running head/foot.

# Part XII. Examples, normative references and service information

## 35. Appendix A — informative

The appendix shows the complete layout of the article's pages and is marked as informative.
**First page:** information about the publication in the state language and English; the rubric name;
the article type; UDC; DOI; title; information about the authors and affiliations; abstract;
keywords; the "For citation" block; English equivalents of
section/type/title/authors/Abstract/Keywords/For citation; the copyright mark.
**Last page:** main text; the "List of sources"; `References` with
matching numbering; editorial dates in the state language and in English.

## 36. Normative references — original section 2

GOST 7.11 (ISO 832-1994) — abbreviation of words in foreign European languages;
GOST 7.79 (ISO 9-95) — transliteration of the national script into Latin characters; GOST 7.80 — heading of
a bibliographic record; GOST R 7.0.1 — copyright mark;
GOST R 7.0.3 — main elements of publications; GOST R 7.0.5 — bibliographic
reference; GOST R 7.0.12 — abbreviation of words in the state language; GOST R 7.0.99 (ISO 214)
— abstract and annotation; GOST R 7.0.100 — bibliographic record and description;
GOST R ISO 26324 — digital object identifier system.

Before applying, check the validity status of the referenced documents: for an
undated reference the current version of the replacing standard applies, for a
dated one — a separate rule of the source taking into account amendments and
cancellation. Until the status is checked — NEEDS_SOURCE_CHECK.

## 37. Information about the standard

GOST R 7.0.7-2021 "SIBID. Articles in journals and collections. Publisher's
presentation" (System of standards on information, librarianship and publishing.
Articles in journals and collections. Publisher's presentation). Date of introduction
2021-10-01. Developed by the Book Chamber, a branch of ITAR-TASS, and ANRI,
submitted by TC 191, approved by Rosstandart order of 18 August 2021 No. 728-st
replacing GOST R 7.0.7-2009. UDC 655.535:006.354, OKS 01.120.

Original structure for traceability: 1 scope; 2 normative
references; 3 terms and definitions; 4 publisher's presentation (4.1 composition
of elements, 4.2 information about the publication, 4.3 rubric, 4.4 article type, 4.5 UDC,
4.6 DOI, 4.7 title, 4.8 subtitle data, 4.9 information about the authors,
4.10 abstract, 4.11 keywords, 4.12 acknowledgments and funding,
4.13 copyright mark, 4.14 List of sources and References,
4.15 article-attached bibliographic list, 4.16 continuation of the article,
4.17 appendices, 4.18 notes, 4.19 editorial dates, 4.20 additional
elements); 5 page numbering of the publication; appendix A.

# Part XIV. Machine checklist

## 40. Scope check

Use the statuses `PASS`, `FAIL`, `N/A`, `NEEDS_SOURCE_CHECK`.

- [ ] The publication is an article in a journal, a periodic or a continuing collection. [1]
- [ ] The publication is not conference abstracts or an article in a non-periodic collection. [1]

## 41. First page check

For an author's manuscript before acceptance into an issue, the items on publication/rubric/DOI/dates
(4.2-4.3, 4.6, 4.19) are normally absent — see 2.1; do not mark them as FAIL, only
as "added by the publisher".

- [ ] Information about the publication is given. [4.2]
- [ ] The rubric/section is present, if the publication uses them. [4.3]
- [ ] The article type is given on a separate line, left-aligned, if the author rather than the publication decides it. [4.4]
- [ ] The UDC is given on a separate line, left-aligned. [4.5]
- [ ] The DOI is given after the UDC; no period at the end. [4.6]
- [ ] The title is formatted without a period at the end. [4.7]
- [ ] Subtitle data are placed after the title, if any. [4.8]
- [ ] Authors and affiliations are given. [4.9]
- [ ] An abstract/summary is given. [4.10]
- [ ] Keywords are given. [4.11]
- [ ] Acknowledgments/funding are formatted, if any. [4.12]
- [ ] The copyright mark is placed at the bottom of the first page. [4.13]

## 42. Authors check

- [ ] Full names in the state language are given in full, unless the exception for more than 4 authors applies. [4.9; 4.9.2.2]
- [ ] The organization is given without its legal form. [4.9]
- [ ] City and country are given. [4.9]
- [ ] The e-mail address is given without `e-mail` and without a period at the end. [4.9]
- [ ] ORCID is given as a URL and without a period at the end. [4.9]
- [ ] Several affiliations are linked with superscript indices. [4.9.1-4.9.2]
- [ ] The corresponding author is marked when necessary. [4.9.3-4.9.5]
- [ ] English names are formatted per rule 4.9.6.
- [ ] Additional information about the authors is placed at the end of the article when necessary. [4.9.7]

## 43. Language blocks check

- [ ] Before the main text, the state-language elements are repeated in English. [4.1.6]
- [ ] After the main text, the prescribed elements are repeated in English. [4.1.7]
- [ ] For an article in a third language, the required sequence is present: language of the article → English → the state language. [4.1.8]
- [ ] The main text of one version of the article is written in one language. [4.1.5]
- [ ] Illustration captions are repeated in English when the publication so provides. [4.1.5]

## 44. Abstract check

- [ ] The abstract heading in the article's language, or `Abstract`, stands before the text. [4.10]
- [ ] The abstract volume is ≤ 250 words. [4.10]
- [ ] If a summary is used, its volume is usually ≤ 250-300 words. [4.10]
- [ ] The content is checked against GOST R 7.0.99-2018. [4.10]

## 45. Keywords check

- [ ] The number is from 3 to 15. [4.11]
- [ ] They match the topic and the terminological area. [4.11]
- [ ] No overly general or polysemous words. [4.11]
- [ ] No phrases with participial constructions. [4.11]
- [ ] Items are separated by commas. [4.11]
- [ ] No period after the list. [4.11]

## 46. Bibliography check

- [ ] After the text there is the "List of sources" (heading in the article's language). [4.14]
- [ ] It contains only cited/mentioned sources. [4.14.1]
- [ ] Records are numbered in the order of citation. [4.14.3]
- [ ] References and records are formatted per the applicable GOST. [4.14.1-4.14.2]
- [ ] `References` is given, if full conformity with the standard is required. [4.14.4]
- [ ] The numbering of `References` matches the main list. [4.14.4]
- [ ] A separate "Bibliographic list" (heading in the article's language), if present, contains only thematic non-cited materials and is not mixed with the "List of sources". [4.15]

## 46.1 Formulas check — layout-core.md, section 8

- [ ] Every formula is an OMML object (`m:oMath`/`m:oMathPara`), not raster and not text.
- [ ] The formula number is in parentheses on the right at the level of the formula.
- [ ] A formula that introduces a new designation is explained by a "where" paragraph immediately below it, with symbols as OMML objects.
- [ ] The formula-line inset table has a fixed width equal to the text block width (not `auto`/`0`), not fitted to the content.

## 47. End-of-article check

- [ ] Information about the authors is placed after the list of sources, if used. [4.9.7]
- [ ] The authors' contribution is formatted, if present. [4.20.2]
- [ ] The conflict of interest is formatted after the authors' contribution, if both blocks are used. [4.20.3]
- [ ] The dates of receipt, peer review and acceptance are placed after the other information. [4.19]
- [ ] The editorial dates are duplicated in English. [4.19]

## 48. Additional elements check

- [ ] The "For citation:" block in the article's language is present, if the editorial office uses this element. [4.20.1]
- [ ] `For citation:` corresponds to the English bibliographic record. [4.20.1]
- [ ] Appendices have their own titles and numbering when there are ≥2. [4.17]
- [ ] After-text notes are placed before the "List of sources". [4.18.3]
- [ ] Continuation/conclusion of the article is formatted per 4.16 when published in parts.

## 49. SKILL report format

When auditing an article, produce:

1. **Scope** — confirmation that GOST R 7.0.7-2021 applies.
2. **Critical first-page nonconformities** — missing elements, errors in UDC/DOI, authors, abstract, language blocks.
3. **Bibliographic nonconformities** — "List of sources", References, citation order, a separate bibliographic list.
4. **Closing information** — authors' contributions, conflict of interest, editorial cycle dates.
5. **Technical nonconformities** — punctuation, presence/absence of periods, order of elements, superscript indices, captions.
6. **Requirements of the specific journal** — note separately from the GOST requirements.
7. **Traceability** — tie each remark to a specific clause of GOST R 7.0.7-2021.
8. **Overall status** — `PASS`, `PASS_WITH_REMARKS`, `FAIL`.
