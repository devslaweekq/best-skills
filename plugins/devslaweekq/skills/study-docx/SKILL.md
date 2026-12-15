---
name: study-docx
description: Use when a study work (control work, essay, notes, report, letter, term paper) must be produced or checked as a .docx that follows GOST standards - GOST 7.32-2017 layout, automatic table of contents, real document metadata. Use together with the source-integrity skill.
---

# Study Work in DOCX

Works with `source-integrity` (facts) and `gost` (full norms, per-document-type modules and the acceptance script). Layout follows GOST 7.32-2017 (profile B), the usual base for university control works,
essays and term papers.

## Language

Write the work and every fixed word in it (title page, contents heading, structural headings, captions, placeholders) in the language of the
task or document. If that is not stated, use the language the user chats in. The scripts hold English defaults only; for any other language
write a small `labels.json` in that language (keys are listed in `LABELS` at the top of `scripts/build_docx.py`) and pass it with
`--labels`, plus the matching `--lang` tag (for example `en-EN`). Do not hard-code another language into the scripts or the skill.

## Priority of requirements

1. The university's or department's guideline or template, if the user gave one. It beats everything below.
2. The study-work profile below (GOST 7.32-2017 structure, margins 20/15/15/15 mm set by the user).
3. For a letter or other official document, GOST R 7.0.97-2025 unless the task has its own rules.

Look the value up in the `gost` skill references (`gost/references/layout-core.md` first) if it is not listed here. A value with no source is flagged and asked about, never invented.

## Study-work profile values

A4; margins 20 mm left, 15 right, 15 top, 15 bottom (the user's study-work profile, `--profile U` of the gost acceptance script; the GOST 7.32 values 30/15/20/20 are profile B); Times New Roman, black, 12-14 pt for the body text (14 pt by default); line spacing 1.5; first-line
indent 1.25 cm; justified; bold only in headings; page number bottom centre, none on the title page (the page still counts); structural
elements (contents, introduction, conclusion, references) centred, upper case, no full stop, each on a new page; sections `1 Title`,
subsections `1.1 Title`, sections start on a new page; table of contents as a real `TOC` field; figure caption below the figure, table
caption above the table, both with a numbered label and an em dash; sources per GOST R 7.0.100 and 7.0.108.

## Workflow

1. Write the work as Markdown: front-matter with `title:` and `keywords:` (three or more real topical tags, semicolon-separated), then `##`
   for structural elements and numbered sections, `###` for subsections.
2. Build only with the script, never by hand in Word:
   `python -I scripts/build_docx.py work.md --out out/ --author "Real Name" [--lang en-US --labels labels.json]`
   (needs `python-docx` and `lxml`, for example in a `uv` venv). To change the result, change the Markdown or the script and rebuild.
3. Check: `python -I scripts/check_docx.py out/work.docx` (quick layout and metadata check; every line must PASS), then, for a formal audit,
   `python -I ../gost/scripts/gost_acceptance.py out/work.docx --profile U --type generic [--labels labels.json]`. Explain any FAIL to the user.
4. Title page: anything unknown (ministry, university, faculty, department, subject, student, group, teacher, city) stays as a visible
   `[placeholder]`.
5. The table of contents field is marked dirty; Word fills page numbers on open (Ctrl+A, F9 if needed). Do not set `updateFields`.

## Real metadata

The script fills `docProps` with true data:

- `title` is the real topic; `subject`, `category`, `keywords` and the language tag are set;
- `created` is the start of work (mtime of the source on the first build), `modified` is the build time, `revision` counts builds
  (kept in `*.build.json` next to the output);
- `TotalTime` is the calendar minutes between the two; `Words` and `Characters` are real counts;
- `creator` and `lastModifiedBy` are the author's real name, given by the user; until then they stay empty and the user is told (never a
  generator name, never an invented person);
- the application is not passed off as Word: `Application` and `AppVersion` are removed and the template thumbnail is deleted.
