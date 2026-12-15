> **Module of the `gost` skill.** A working interpretation of the standard with traceability to the source clauses; module version 2026-09-16. When to read: read when referencing network documents: websites, online articles, PDFs, repositories, software and GitHub, datasets, legal acts online. The access date is updated only after a real re-check of the URL.
>
> **DOCX mechanics.** The text of records and the liveness of URLs are checked before submission; there are no mechanical values.
>
> **Skill rule above the module.** All mathematics in the document consists of OMML objects (`m:oMath` inline, `m:oMathPara` for display equations); raster images, EMF and plain-text typesetting do not pass. The requirements of the university, department or editorial office override the standard; a discrepancy is recorded with both references.

---

# SKILL: GOST R 7.0.108-2022 — references to network electronic documents

SKILL version: 2026-09-16
Normative basis: **GOST R 7.0.108-2022 "SIBID. Bibliographic references to electronic documents placed in information and telecommunication networks. General requirements for compilation and formatting"**. The standard has been in force since 01.06.2022.

Official card: https://protect.gost.ru/gost/details/df775619-cc9b-4cea-af6e-83e31a0aab9e


The priority of requirements, the rule statuses MUST/SHOULD/MAY/LOCAL, the general audit
procedure and the report format are in `SKILL.md`. Layout is in `layout-core.md`; mandatory
elements and volume are in `mandatory-core.md`.

> **Note on language of fixed words.** The label `URL:`, the access-date phrase and other descriptive words and abbreviations in a record follow the language of the document and of the cited source. For documents and sources in the state language, the standard's own wording applies (for example, its phrase for "access date" and its date format `DD.MM.YYYY`); take it from GOST R 7.0.108-2022 itself. The examples below use English sample wording only to show the structure and punctuation.

## 1. Purpose

The standard applies to bibliographic references to electronic documents of network distribution: websites, website pages, network articles, electronic journals, PDFs, databases, repositories, official documents, standards on the network and other electronic documents.

It supplements the general GOST R 7.0.5-2008 and uses the basic rules of bibliographic description of GOST R 7.0.100-2018.

## 2. Object of the reference

A reference is compiled to a specific electronic document or its part. For mutable resources it is critical to fix exactly the version that is available at the specified URL.

## 3. Full and short reference

A full reference gives an extended identification of the object. A short reference is used when part of the information is already present in the text or in the after-text list. In both cases the URL must lead to the object that was actually used.

## 4. Heading and bibliographic description

A reference to a network document is built using:
- the heading of the bibliographic record;
- the bibliographic description;
- network details.

For author names and the structure of the record, apply the current bibliographic standards.

## 5. Title

Take the main title from the title page/heading of the electronic document. For a PDF, use the title of the document itself; the file name serves only as a technical guide.

## 6. Statement of responsibility

Give the author, organization, editorial office or other responsible entity if it helps identify the document.

## 7. Network address

For a network reference, give:
- the label `URL:`;
- the full address with the protocol (`https://`, `http://`, `ftp://` for a corresponding resource);
- the access date in the format `DD.MM.YYYY`, when provided for by the standard.

Working form:
`URL: https://example.org/document (access date: 16.09.2026).`

## 8. Access date

The access date records the moment when the author actually saw the resource. It should be updated only after a repeated actual check of the resource.

For an automatically generated bibliography, store the access date as a separate field.

## 9. DOI

For a scientific article with a DOI, the persistent identifier is preferred for retrieval. The DOI should be checked through the official resolver and reproduced without distortion. A local journal may require the form `https://doi.org/...`.

## 10. Publication and update date

If the resource contains a publication date, a version or an update date, include it in the record by the rules of the standard and of the local format. For dynamic pages, the access date remains a separate attribute.

## 11. Access mode

The access mode is indicated when the resource has special conditions of use, for example a subscription, contractual access or a local network.

## 12. Website as a whole

When referring to a website as a whole, identify the organization/project and the official nature of the site if it has such a status.

Typical scheme:
`Name of organization/site : characteristic of the resource. URL: ... (access date: ...).`

## 13. Individual web page

For an individual page, record:
- the author/organization;
- the page title;
- the site;
- the publication/update date, if any;
- the URL;
- the access date.

The reference must lead to the page where the cited information is located.

## 14. PDF on the network

If a PDF is used:
- describe the substantive document;
- give the author/organization and the title;
- record the year/version;
- use a direct URL to the document or a persistent landing card;
- give the access date.

## 15. Online scientific article

With proper journal metadata, the record must preserve the bibliography of the article: authors, title, journal, year, volume, issue, pages/article number and DOI. The URL of the publisher's page serves as an additional means of access.

## 16. Repository

For material in a repository, give:
- the author;
- the title;
- the type of material if necessary;
- the repository;
- the date;
- the persistent identifier/URL;
- the access date.

## 17. Dataset

For a dataset, it is advisable to record:
- the author/organization;
- the exact name;
- the version;
- the year;
- the platform/repository;
- the DOI/URL;
- the access date;
- the license, if its presence is important for the reproducibility of the research.

## 18. Software and GitHub

When the reference leads to a program or a repository:
- project name;
- author/organization;
- version, release or commit/tag for reproducibility;
- platform;
- URL;
- access date.

For a scientific experiment, a fixed release/tag/commit is preferable.

## 19. Electronic standard

When referring to a standard on the network, first identify the standard itself, then its electronic location. Check the status with Rosstandart. For normative statements, use the official card as the primary source of status.

## 20. Normative legal act on the network

Official legal systems and official sites of authorities are preferred. The record must identify the specific act, the edition/date and the network source.

## 21. Page without an author

Use the document title and the organization/site as identifying elements. Do not add authorship based on the domain or on assumption.

## 22. Page without a date

Keep the verifiable elements and the access date. Do not derive a fictitious publication date from the file date, a search snippet or the current date.

## 23. Mutable document

For wikis, documentation, live dashboards and other mutable pages, use the most stable version: a permalink, a release, a commit, an archived copy or a versioned page, if available and corresponding to the material actually used.

## 24. URL check

Before submission:
1. perform an HTTP check;
2. make sure the needed document opens;
3. check redirects;
4. exclude temporary authorization tokens;
5. exclude search URLs;
6. use HTTPS when the official resource supports it.

## 25. University strategy

For a dissertation and a thesis, store network sources in a bibliography manager with separate fields:
- title;
- author/organization;
- publication date;
- website/publisher;
- DOI;
- URL;
- accessed date;
- version;
- notes/access mode.

## 26. Typical defects

- the URL leads to search results;
- the URL leads to the home page instead of the document;
- the access date is omitted for a mutable resource;
- the access date is invented;
- the DOI is formatted as an ordinary URL with extra parameters;
- the reference contains a session-id/token;
- the title is taken from the file name;
- the source organization is missing;
- a repository is given without the version of the code used;
- the same resource is formatted in several ways.

## 27. Machine checklist

- [ ] The URL opens.
- [ ] The URL leads to the needed object.
- [ ] The protocol is given.
- [ ] The access date is present where required.
- [ ] The title matches the document.
- [ ] The author/organization is confirmed by the source.
- [ ] The publication date/version is confirmed.
- [ ] The DOI is checked.
- [ ] The access mode is described under special conditions.
- [ ] For code/data, a reproducible version is given, if any.
- [ ] The record is consistent with GOST R 7.0.100-2018.
- [ ] The in-text cross-reference is consistent with GOST R 7.0.5-2008.

## 28. SKILL sources

- Rosstandart: https://protect.gost.ru/gost/details/df775619-cc9b-4cea-af6e-83e31a0aab9e
- Full-text working copy: https://normadocs.ru/gost_r_7.0.108-2022
- State Library catalogue record: https://search.rsl.ru/ru/record/07000519503
