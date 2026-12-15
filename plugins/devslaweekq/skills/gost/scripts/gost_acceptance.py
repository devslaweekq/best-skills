"""Mechanical DOCX acceptance against GOST layout profiles: mandatory elements, volume, layout.

The script parses the DOCX package and checks what can be checked from the
file rather than by eye. The report is split into the same sections as the
skill's report:

  1. MANDATORY ELEMENTS - structural sections, introduction elements, volume;
  2. LAYOUT - page, text, headings, numbering, captions, table of contents;
  3. FORMULAS - OMML, numbering, formula-row geometry;
  4. BIBLIOGRAPHY AND REFERENCES - source entries, references to figures and tables;
  5. METADATA - package properties.

Layout profiles (`--profile`):

  A - GOST R 7.0.11-2011: margins 25/10/20/20 mm, page number in the top margin;
  B - GOST 7.32-2017: margins 30/15/20/20 mm, page number centred at the bottom.

Profile A values that coincide with profile B (margins 30/15, number at the
bottom) are printed as DEVIATION - a deliberate difference, not a failure; see
`references/layout-core.md`, section 15.

Document types (`--type`) select the set of mandatory structural elements and
introduction elements: dissertation, vkr, nir, generic.

Skill rule, stricter than the GOST: all mathematics are OMML objects
(`m:oMath`, `m:oMathPara` for display formulas).

Every check is GATE (a violation is a rejection), INFO (information for the
author) or DEVIATION (an accepted difference).

Usage:

    python gost_acceptance.py Document.docx --profile B --type vkr
    python gost_acceptance.py Document.docx --min-pages 60 --max-pages 90
    python gost_acceptance.py Document.docx --labels labels.json

Document language and `--labels`
--------------------------------
The script itself is language-neutral. Everything that depends on the language
of the document (names of structural headings such as contents / introduction /
conclusion / references / abstract, the caption words for figures and tables,
the word for "where" in formula explanations, the keywords of introduction
elements, ...) lives in the LABELS table near the top of this file, whose
defaults are English. A document in any other language is checked by giving
`--labels labels.json`: a UTF-8 JSON object, written by the user or agent in the
document's OWN language, that overrides any subset of the LABELS keys. For each
key the value is either a string or a list of alternative strings; matching is
case-insensitive. Example for a document in German:

    {
      "contents": ["Inhaltsverzeichnis", "Inhalt"],
      "introduction": "Einleitung",
      "conclusion": ["Fazit", "Schlussfolgerung"],
      "references": ["Literaturverzeichnis", "Quellenverzeichnis"],
      "figure": "Abbildung",
      "table": "Tabelle",
      "figure_ref": "Abbildung",
      "table_ref": "Tabelle",
      "where": "wobei"
    }

Keys of kind "text" are literal strings (matched literally, case-insensitive).
Keys of kind "regex" (the intro_* keys and city_year_pattern) hold regular
expression fragments; alternatives are joined with "|". Unknown keys are an
error. The full list of keys and their English defaults is in LABELS below.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree

# The Windows console opens stdout in cp1251/cp866 by default: characters such
# as the approximation sign in the report break printing with
# UnicodeEncodeError. The report must always print.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"

TWIP_MM = 25.4 / 1440.0          # twip -> mm
CHARS_PER_PAGE = 1800            # A4 page, 14 pt, line spacing 1.5

GATE, INFO, DEVIATION = "GATE", "INFO", "DEVIATION"

S_MUST, S_LAYOUT, S_MATH, S_BIB, S_META = (
    "MANDATORY ELEMENTS AND VOLUME",
    "LAYOUT",
    "FORMULAS",
    "BIBLIOGRAPHY AND REFERENCES",
    "PACKAGE METADATA",
)
SECTIONS = (S_MUST, S_LAYOUT, S_MATH, S_BIB, S_META)

# ---------------------------------------------------------------------------
# LABELS: everything that depends on the language of the document.
# Defaults are English; override any subset with --labels labels.json.
# A value is a string or a list of alternatives; matching is case-insensitive.
#
# Text keys (matched literally):
#   Structural headings (a Heading 1 paragraph STARTS with one of the values):
#     contents, introduction, conclusion, references, abstract,
#     abbreviations, glossary, illustrations_list, appendix
#   Caption words (caption form: "<figure> N <caption_sep> Title"):
#     figure, table, caption_sep
#   Words used to find references to figures/tables in running text (stems):
#     figure_ref, table_ref
#   Others:
#     where             - word that starts a formula explanation
#     notation          - substring marking a list of symbols placed in a table
#     placeholder_titles- document titles that are placeholders (exact match)
# Regex keys (regular-expression fragments, matched against the lowercased
# text of the introduction):
#     intro_relevance, intro_state_of_art, intro_goal_tasks, intro_novelty,
#     intro_significance, intro_methods, intro_defended, intro_validation,
#     intro_object, intro_subject
# Regex key for the title-page "city - year" line:
#     city_year_pattern (the first character must also be an uppercase letter
#     when the writing system has case)
# ---------------------------------------------------------------------------
LABELS: dict[str, list[str]] = {
    # structural headings
    "contents": ["Contents", "Table of Contents"],
    "introduction": ["Introduction"],
    "conclusion": ["Conclusion"],
    "references": ["References", "Bibliography", "List of References",
                   "List of Sources", "List of Used Sources"],
    "abstract": ["Abstract"],
    "abbreviations": ["List of Abbreviations", "Abbreviations",
                      "Symbols and Abbreviations",
                      "List of Symbols and Abbreviations"],
    "glossary": ["Glossary", "Terms and Definitions"],
    "illustrations_list": ["List of Illustrations"],
    "appendix": ["Appendix", "Appendices"],
    # captions
    "figure": ["Figure", "Fig."],
    "table": ["Table"],
    "caption_sep": ["—"],
    "figure_ref": ["Figure", "Fig"],
    "table_ref": ["Table"],
    # formula explanations, symbol lists, placeholder titles
    "where": ["where"],
    "notation": ["notation", "symbols"],
    "placeholder_titles": ["dissertation", "thesis", "report", "document"],
    # introduction elements (regex fragments)
    "intro_relevance": [r"relevan", r"topical"],
    "intro_state_of_art": [r"degree\s+of\s+(?:development|elaboration|study)",
                           r"extent\s+of\s+(?:research|study)",
                           r"state\s+of\s+(?:the\s+)?(?:art|research)",
                           r"level\s+of\s+study"],
    "intro_goal_tasks": [r"(?:aim|goal|purpose|objective)s?\s+of\s+(?:the\s+)?"
                         r"(?:work|study|research|thesis|paper)",
                         r"(?:tasks|objectives)\s+of\s+(?:the\s+)?"
                         r"(?:work|study|research)",
                         r"research\s+(?:tasks|objectives)"],
    "intro_novelty": [r"novelty"],
    "intro_significance": [r"significance", r"practical\s+(?:value|importance)"],
    "intro_methods": [r"methodolog", r"research\s+methods",
                      r"methods\s+of\s+(?:the\s+)?(?:research|study)"],
    "intro_defended": [r"(?:provisions|propositions|statements|results)"
                       r"\s+(?:to\s+be\s+)?(?:defended|submitted\s+for\s+defen[cs]e"
                       r"|put\s+forward\s+for\s+defen[cs]e)",
                       r"(?:for|to)\s+defen[cs]e"],
    "intro_validation": [r"reliability", r"validity", r"approbation",
                         r"validation"],
    "intro_object": [r"object\s+of\s+(?:the\s+)?(?:research|study)"],
    "intro_subject": [r"subject\s+of\s+(?:the\s+)?(?:research|study)"],
    # title page "city, year" line: generic Unicode-letter pattern
    "city_year_pattern": [r"[^\W\d_](?:[^\W\d_]|[\-\. ]){2,30}"
                          r"[\s,–—-]+(?:19|20)\d\d\.?"],
}

REGEX_KEYS = frozenset(k for k in LABELS
                       if k.startswith("intro_") or k == "city_year_pattern")


def load_labels(path: str | None) -> dict[str, list[str]]:
    """Defaults overridden by an optional UTF-8 JSON file (str or list per key)."""
    labels = {k: list(v) for k, v in LABELS.items()}
    if not path:
        return labels
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise SystemExit(f"--labels: cannot read {path}: {exc}")
    if not isinstance(data, dict):
        raise SystemExit("--labels: the JSON root must be an object")
    for key, val in data.items():
        if key not in LABELS:
            raise SystemExit(f"--labels: unknown key {key!r}; known keys: "
                             + ", ".join(LABELS))
        if isinstance(val, str):
            val = [val]
        if (not isinstance(val, list) or not val
                or not all(isinstance(v, str) and v for v in val)):
            raise SystemExit(f"--labels: key {key!r} must be a non-empty string "
                             "or a list of non-empty strings")
        labels[key] = list(val)
    return labels


def lit(labels: dict[str, list[str]], key: str) -> str:
    """Regex alternation of the literal values of a text key."""
    return "|".join(re.escape(v) for v in labels[key])


def rx(labels: dict[str, list[str]], key: str) -> str:
    """Regex alternation of the regex fragments of a regex key."""
    return "|".join(f"(?:{v})" for v in labels[key])


def starts_with_any(text: str, variants: list[str]) -> bool:
    """Case-insensitive 'text starts with one of the variants'."""
    t = text.casefold()
    return any(t.startswith(v.casefold()) for v in variants)


PROFILES = {
    "A": {
        "name": "GOST R 7.0.11-2011",
        "margins": (25, 10, 20, 20),
        "font_min": 12, "font_max": 14,
        "page_number": "header",
        "caps_headings": False,
    },
    "B": {
        "name": "GOST 7.32-2017",
        "margins": (30, 15, 20, 20),
        "font_min": 12, "font_max": None,
        "page_number": "footer",
        "caps_headings": True,
    },
    "U": {
        "name": "university study work (margins 20/15/15/15 mm, font 12-14 pt)",
        "margins": (20, 15, 15, 15),
        "font_min": 12, "font_max": 14,
        "page_number": "footer",
        "caps_headings": True,
    },
}

# Formula number cell: "(1)", "(1.2)", "(A.1)"
NUM = r"(?:[^\W\d_]|\d+)(?:\.\d+)*"
FORMULA_NO_RE = re.compile(rf"^\(({NUM})\)$")
GENERATOR_RE = re.compile(r"python|docx|generated|script|bot|openai|claude|gpt",
                          re.IGNORECASE)

# Mandatory structural elements per document type: (name, LABELS key)
MUST_HEADINGS = {
    "dissertation": [("contents", "contents"), ("introduction", "introduction"),
                     ("conclusion", "conclusion"), ("references", "references")],
    "vkr": [("contents", "contents"), ("introduction", "introduction"),
            ("conclusion", "conclusion"), ("references", "references")],
    "nir": [("abstract", "abstract"), ("contents", "contents"),
            ("introduction", "introduction"), ("conclusion", "conclusion"),
            ("references", "references")],
    "generic": [("contents", "contents"), ("introduction", "introduction"),
                ("conclusion", "conclusion")],
}

OPTIONAL_HEADINGS = (
    ("list of abbreviations", "abbreviations"),
    ("glossary", "glossary"),
    ("list of illustrative material", "illustrations_list"),
    ("appendices", "appendix"),
)

# Introduction elements: (name, LABELS key with the regex)
INTRO_ELEMENTS = [
    ("relevance", "intro_relevance"),
    ("degree of elaboration", "intro_state_of_art"),
    ("aim and objectives", "intro_goal_tasks"),
    ("scientific novelty", "intro_novelty"),
    ("theoretical and practical significance", "intro_significance"),
    ("methodology and methods", "intro_methods"),
    ("provisions submitted for defence", "intro_defended"),
    ("reliability and approbation", "intro_validation"),
]
INTRO_VKR_EXTRA = [
    ("object of research", "intro_object"),
    ("subject of research", "intro_subject"),
]

results: list[tuple[str, str, str, bool, str]] = []


def check(section: str, kind: str, name: str, ok: bool, detail: str = "") -> None:
    results.append((section, kind, name, ok, detail))


def para_text(p) -> str:
    return "".join(t.text or "" for t in p.iter(f"{{{W}}}t"))


def parse_args(argv: list[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Mechanical DOCX acceptance against GOST layout profiles.")
    ap.add_argument("docx", help="document file")
    ap.add_argument("--profile", choices=("A", "B", "U"), default="B",
                    help="layout profile: A - GOST R 7.0.11, U - university study work 20/15/15/15 mm, B - GOST 7.32 "
                         "(default B)")
    ap.add_argument("--type", dest="doctype", default="generic",
                    choices=tuple(MUST_HEADINGS),
                    help="document type that selects the set of mandatory elements")
    ap.add_argument("--min-pages", type=int, default=None,
                    help="lower bound of the main-text volume in pages")
    ap.add_argument("--max-pages", type=int, default=None,
                    help="upper bound of the main-text volume in pages")
    ap.add_argument("--min-sources", type=int, default=None,
                    help="minimum number of entries in the list of sources")
    ap.add_argument("--font", default="Times New Roman",
                    help="required typeface of the main text")
    ap.add_argument("--author", default=None,
                    help="required value of dc:creator and cp:lastModifiedBy")
    ap.add_argument("--strict-metadata", action="store_true",
                    help="check dates, revision count and TotalTime as GATE")
    ap.add_argument("--labels", default=None, metavar="labels.json",
                    help="UTF-8 JSON file in the document's language that "
                         "overrides any subset of the LABELS keys (string or "
                         "list of alternatives per key); defaults are English")
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    labels = load_labels(args.labels)
    prof = PROFILES[args.profile]
    alt = PROFILES["B" if args.profile == "A" else "A"]
    docx = Path(args.docx).resolve()

    # Patterns built from LABELS
    sep_alt = lit(labels, "caption_sep")
    fig_alt, tbl_alt = lit(labels, "figure"), lit(labels, "table")
    FIGURE_RE = re.compile(rf"^(?:{fig_alt})\s+({NUM})\s+(?:{sep_alt})\s+\S",
                           re.IGNORECASE)
    TABLE_RE = re.compile(rf"^(?:{tbl_alt})\s+({NUM})\s+(?:{sep_alt})\s+\S",
                          re.IGNORECASE)
    FIG_START = re.compile(rf"^(?:{fig_alt})\s", re.IGNORECASE)
    CAPTION_STRICT = re.compile(
        rf"^(?:({tbl_alt})|(?:{fig_alt}))\s+{NUM}\s+(?:{sep_alt})", re.IGNORECASE)
    CITY_YEAR_RE = re.compile(rf"^(?:{rx(labels, 'city_year_pattern')})$",
                              re.IGNORECASE)

    def city_year(t: str) -> bool:
        # The first character must be an uppercase letter (scripts without
        # case are accepted as they are).
        return bool(t) and not t[0].islower() and bool(CITY_YEAR_RE.match(t))

    with zipfile.ZipFile(docx) as z:
        names = set(z.namelist())
        doc = etree.fromstring(z.read("word/document.xml"))
        styles = etree.fromstring(z.read("word/styles.xml"))
        settings = z.read("word/settings.xml") if "word/settings.xml" in names else b""
        core = z.read("docProps/core.xml") if "docProps/core.xml" in names else b""
        app = z.read("docProps/app.xml") if "docProps/app.xml" in names else b""
        footers = {n: etree.fromstring(z.read(n)) for n in names
                   if n.startswith("word/footer")}
        headers = {n: etree.fromstring(z.read(n)) for n in names
                   if n.startswith("word/header")}
        media = [n for n in names if n.startswith("word/media/")]

    body = doc.find(f"{{{W}}}body")
    paras = body.findall(f".//{{{W}}}p")

    def style_of(p) -> str:
        st = p.find(f"{{{W}}}pPr/{{{W}}}pStyle")
        return st.get(f"{{{W}}}val") if st is not None else ""

    heads1 = [p for p in paras if style_of(p) == "Heading1"]
    heads_all = [p for p in paras
                 if style_of(p) in ("Heading1", "Heading2", "Heading3", "Heading4")]
    head_texts = [para_text(p).strip() for p in heads1]
    all_text = "\n".join(para_text(p) for p in paras)

    # =====================================================================
    # 1. MANDATORY ELEMENTS AND VOLUME
    # =====================================================================
    def has_heading(variants: list[str]) -> bool:
        return any(starts_with_any(h, variants) for h in head_texts)

    missing = []
    for name, key in MUST_HEADINGS[args.doctype]:
        variants = labels[key]
        ok = has_heading(variants)
        if not ok:
            missing.append(name)
        check(S_MUST, GATE, f"structural element \"{name}\"", ok,
              "" if ok else "level-1 heading not found: " + " / ".join(variants))

    present_opt = [name for name, key in OPTIONAL_HEADINGS
                   if has_heading(labels[key])]
    check(S_MUST, INFO, "optional elements present in the document", True,
          ", ".join(present_opt) if present_opt else "none")

    # Introduction elements are searched in the text from the introduction
    # heading to the next level-1 heading.
    intro_text = ""
    collecting = False
    for p in paras:
        t = para_text(p).strip()
        if style_of(p) == "Heading1":
            if starts_with_any(t, labels["introduction"]):
                collecting = True
                continue
            if collecting:
                break
        if collecting:
            intro_text += " " + t
    intro_text = intro_text.lower()

    wanted = list(INTRO_ELEMENTS)
    if args.doctype in ("vkr", "nir"):
        wanted += INTRO_VKR_EXTRA
    intro_kind = GATE if args.doctype == "dissertation" else INFO
    if not intro_text:
        check(S_MUST, intro_kind, "introduction found for analysis", False,
              "the introduction section was not found or is empty")
    else:
        for name, key in wanted:
            found = bool(re.search(rx(labels, key), intro_text, re.IGNORECASE))
            check(S_MUST, intro_kind, f"introduction: {name}", found,
                  "" if found else "no mention found")

    # Volume and saturation
    fig_caps = [para_text(p).strip() for p in paras
                if FIGURE_RE.match(para_text(p).strip())]
    tbl_caps = [para_text(p).strip() for p in paras
                if TABLE_RE.match(para_text(p).strip())]
    appendices = sum(1 for h in head_texts if starts_with_any(h, labels["appendix"]))

    src_idx = None
    for i, p in enumerate(paras):
        if style_of(p) == "Heading1" and starts_with_any(
                para_text(p).strip(), labels["references"]):
            src_idx = i
    entries = 0
    if src_idx is not None:
        for p in paras[src_idx + 1:]:
            t = para_text(p).strip()
            if style_of(p) == "Heading1":
                break
            if re.match(r"^\d+[\.\)]?\s+\S", t):
                entries += 1

    chars = len(all_text)
    pages = chars / CHARS_PER_PAGE
    check(S_MUST, INFO, "estimated volume of the main text", True,
          f"{chars} characters ≈ {pages:.0f} pages at {CHARS_PER_PAGE} "
          f"characters per page")
    check(S_MUST, INFO, "richness of the work", True,
          f"figures {len(fig_caps)}, tables {len(tbl_caps)}, "
          f"sources {entries}, appendices {appendices}")
    if args.min_pages or args.max_pages:
        lo = args.min_pages or 0
        hi = args.max_pages or 10 ** 6
        check(S_MUST, GATE, "volume within the required bounds", lo <= pages <= hi,
              f"actual ≈ {pages:.0f} pages against the required "
              f"{args.min_pages or '-'}–{args.max_pages or '-'}")
    else:
        check(S_MUST, INFO, "volume bounds not set", True,
              "take the volume norm from the local regulation and pass "
              "--min-pages/--max-pages; without it the volume is not evaluated")

    if args.min_sources is not None:
        check(S_MUST, GATE, "number of entries in the list of sources",
              entries >= args.min_sources,
              f"entries {entries} against the required at least {args.min_sources}")
    else:
        check(S_MUST, INFO, "entries in the list of sources", entries > 0,
              f"entries {entries}")

    # =====================================================================
    # 2. LAYOUT
    # =====================================================================
    sect = body.findall(f".//{{{W}}}sectPr")
    want = prof["margins"]
    alt_m = alt["margins"]
    ok_page, deviated_margins = bool(sect), False
    detail_page = []
    for sp in sect:
        pgSz = sp.find(f"{{{W}}}pgSz")
        pgMar = sp.find(f"{{{W}}}pgMar")
        if pgSz is None or pgMar is None:
            ok_page = False
            continue
        w_mm = int(pgSz.get(f"{{{W}}}w")) * TWIP_MM
        h_mm = int(pgSz.get(f"{{{W}}}h")) * TWIP_MM
        vals = tuple(int(pgMar.get(f"{{{W}}}{k}")) * TWIP_MM
                     for k in ("left", "right", "top", "bottom"))
        a4 = (abs(w_mm - 210) < 0.6 and abs(h_mm - 297) < 0.6) or \
             (abs(w_mm - 297) < 0.6 and abs(h_mm - 420) < 0.6)  # A4 or A3
        fits = all(abs(v - t) <= 1.0 for v, t in zip(vals, want))
        fits_alt = all(abs(v - t) <= 1.0 for v, t in zip(vals, alt_m))
        if not fits and fits_alt:
            deviated_margins = True
        ok_page = ok_page and a4 and (fits or fits_alt)
        detail_page.append(f"{w_mm:.0f}×{h_mm:.0f} mm; margins "
                           + "/".join(f"{v:.0f}" for v in vals) + " mm")
    detail_page = "; ".join(sorted(set(detail_page)))
    if deviated_margins and ok_page:
        check(S_LAYOUT, DEVIATION,
              f"margins of profile {'B' if args.profile == 'A' else 'A'} instead of "
              f"{'/'.join(str(x) for x in want)} mm", True, detail_page)
    else:
        check(S_LAYOUT, GATE,
              f"A4 sheet and margins {'/'.join(str(x) for x in want)} mm "
              f"(profile {args.profile}, {prof['name']})", ok_page, detail_page)

    normal = None
    for st in styles.findall(f"{{{W}}}style"):
        if st.get(f"{{{W}}}styleId") == "Normal":
            normal = st
    rPr = normal.find(f"{{{W}}}rPr") if normal is not None else None
    rf = rPr.find(f"{{{W}}}rFonts") if rPr is not None else None
    font = rf.get(f"{{{W}}}ascii") if rf is not None else None
    size_half = rPr.find(f"{{{W}}}sz") if rPr is not None else None
    size_pt = int(size_half.get(f"{{{W}}}val")) / 2 if size_half is not None else 0
    check(S_LAYOUT, GATE, f"main text typeface {args.font}",
          font == args.font, str(font))
    size_ok = size_pt >= prof["font_min"] and (
        prof["font_max"] is None or size_pt <= prof["font_max"])
    check(S_LAYOUT, GATE,
          f"main text size {prof['font_min']}"
          + (f"–{prof['font_max']} pt" if prof["font_max"] else " pt or more"),
          size_ok, f"{size_pt:g} pt")

    spacing = normal.find(f"{{{W}}}pPr/{{{W}}}spacing") if normal is not None else None
    line = int(spacing.get(f"{{{W}}}line")) if spacing is not None else 0
    check(S_LAYOUT, GATE, "main text line spacing is 1.5",
          line == 360, f"{line / 240:.2f}")

    ind = normal.find(f"{{{W}}}pPr/{{{W}}}ind") if normal is not None else None
    first = int(ind.get(f"{{{W}}}firstLine")) * TWIP_MM if ind is not None else 0
    check(S_LAYOUT, GATE, "paragraph indent 1.25 cm, uniform across the text",
          abs(first - 12.5) <= 0.6, f"{first:.1f} mm")

    # Page numbering
    def page_field(trees: dict) -> tuple[bool, bool]:
        found = centered = False
        for tree in trees.values():
            raw = etree.tostring(tree, encoding="unicode")
            if "PAGE" not in raw:
                continue
            found = True
            for p in tree.findall(f".//{{{W}}}p"):
                if "PAGE" in etree.tostring(p, encoding="unicode"):
                    jc = p.find(f"{{{W}}}pPr/{{{W}}}jc")
                    centered = centered or (jc is not None
                                            and jc.get(f"{{{W}}}val") == "center")
        return found, centered

    in_footer, foot_centered = page_field(footers)
    in_header, head_centered = page_field(headers)
    want_footer = prof["page_number"] == "footer"
    placed_right = in_footer if want_footer else in_header
    placed_alt = in_header if want_footer else in_footer
    where = "the footer" if want_footer else "the top margin"
    if placed_right:
        check(S_LAYOUT, GATE, f"page number in {where}", True,
              f"headers/footers: headers {len(headers)}, footers {len(footers)}")
    elif placed_alt:
        check(S_LAYOUT, DEVIATION,
              f"page number not in {where} but in the opposite header/footer",
              True, "value of profile " + ("A" if want_footer else "B"))
    else:
        check(S_LAYOUT, GATE, f"page number in {where}", False,
              "PAGE field not found in headers/footers")
    check(S_LAYOUT, GATE, "page number is centred",
          foot_centered or head_centered)
    check(S_LAYOUT, GATE, "page number is not printed on the title page",
          any(sp.find(f"{{{W}}}titlePg") is not None for sp in sect))

    # Headings
    bad_fonts = []
    for st in styles.findall(f"{{{W}}}style"):
        sid = st.get(f"{{{W}}}styleId") or ""
        if sid in ("Heading1", "Heading2", "Heading3", "Heading4"):
            hrf = st.find(f"{{{W}}}rPr/{{{W}}}rFonts")
            if hrf is None:
                bad_fonts.append(f"{sid}: no rFonts")
                continue
            theme = sorted(a.split("}")[1] for a in hrf.attrib if a.endswith("Theme"))
            if theme or hrf.get(f"{{{W}}}ascii") != args.font:
                bad_fonts.append(f"{sid}: {hrf.get(f'{{{W}}}ascii')}, "
                                 f"theme: {','.join(theme) or 'none'}")
    check(S_LAYOUT, GATE,
          f"headings set in {args.font} without theme substitution",
          not bad_fonts, "; ".join(bad_fonts))

    # A Heading style may refer to rFonts, but if it has no entry of its own
    # the real font comes from w:docDefaults - which is also where the Calibri
    # theme that python-docx inserts by default lives.
    doc_defaults_rf = styles.find(
        f"{{{W}}}docDefaults/{{{W}}}rPrDefault/{{{W}}}rPr/{{{W}}}rFonts")
    if doc_defaults_rf is not None:
        dd_theme = sorted(a.split("}")[1] for a in doc_defaults_rf.attrib
                          if a.endswith("Theme"))
        dd_ascii = doc_defaults_rf.get(f"{{{W}}}ascii")
        check(S_LAYOUT, GATE,
              f"package default font (w:docDefaults) is {args.font} without a theme",
              not dd_theme and dd_ascii == args.font,
              f"ascii={dd_ascii}, theme={','.join(dd_theme) or 'none'}")
    else:
        check(S_LAYOUT, INFO, "w:docDefaults does not override the font", True)

    # Direct run formatting always beats the style: if a builder (or a person
    # in Word) set Calibri / a theme font on the heading text itself, the check
    # of the Heading1-4 styles will not see it. Every run of every heading is
    # inspected separately.
    bad_direct = []
    for p in heads_all:
        lvl = style_of(p)
        for r in p.findall(f"{{{W}}}r"):
            rPr = r.find(f"{{{W}}}rPr")
            rf = rPr.find(f"{{{W}}}rFonts") if rPr is not None else None
            if rf is None:
                continue
            theme = sorted(a.split("}")[1] for a in rf.attrib if a.endswith("Theme"))
            ascii_f = rf.get(f"{{{W}}}ascii")
            if theme or (ascii_f and ascii_f != args.font):
                txt = "".join(t.text or "" for t in r.iter(f"{{{W}}}t")).strip()
                bad_direct.append(f"{lvl} \"{txt[:30]}\": ascii={ascii_f}, "
                                  f"theme={','.join(theme) or 'none'}")
    check(S_LAYOUT, GATE,
          "no direct font formatting in heading text other than "
          f"{args.font} (including Calibri via a theme)",
          not bad_direct, "; ".join(bad_direct[:4]))

    h1 = None
    for st in styles.findall(f"{{{W}}}style"):
        if st.get(f"{{{W}}}styleId") == "Heading1":
            h1 = st
    jc1 = h1.find(f"{{{W}}}pPr/{{{W}}}jc") if h1 is not None else None
    caps1 = h1.find(f"{{{W}}}rPr/{{{W}}}caps") if h1 is not None else None
    dotted = [t for t in head_texts if t.endswith(".")]
    hyphened = [t for t in head_texts if "­" in t or "-\n" in t]
    centered1 = jc1 is not None and jc1.get(f"{{{W}}}val") == "center"
    check(S_LAYOUT, GATE,
          "headings of structural elements centred, without a trailing dot or hyphenation",
          centered1 and not dotted and not hyphened,
          f"headings {len(heads1)}; alignment "
          f"{jc1.get(f'{{{W}}}val') if jc1 is not None else 'none'}; "
          f"with a dot {len(dotted)}; hyphenated {len(hyphened)}")
    has_caps = caps1 is not None and caps1.get(f"{{{W}}}val") != "0"
    check(S_LAYOUT, GATE if prof["caps_headings"] else INFO,
          "headings of structural elements in capital letters"
          + ("" if prof["caps_headings"] else " (not required by profile A)"),
          has_caps if prof["caps_headings"] else True,
          f"capitals {has_caps}")

    pbb = h1.find(f"{{{W}}}pPr/{{{W}}}pageBreakBefore") if h1 is not None else None
    style_break = pbb is not None and pbb.get(f"{{{W}}}val") != "0"
    own_break = sum(1 for p in heads1
                    if p.find(f"{{{W}}}pPr/{{{W}}}pageBreakBefore") is not None
                    or p.findall(f".//{{{W}}}br[@{{{W}}}type='page']"))
    check(S_LAYOUT, GATE, "every level-1 heading starts a new page",
          style_break or (heads1 and own_break == len(heads1)),
          f"break in the Heading1 style: {style_break}; own breaks "
          f"{own_break} of {len(heads1)}")

    # A manual page break in an empty paragraph instead of pageBreakBefore in
    # the style is a typical layout defect (layout-core.md, item 14): it creates
    # empty pages and breaks when text above is edited. An empty paragraph with
    # a break is legal only if a level-1 heading follows it immediately.
    stray_breaks = []
    for idx, p in enumerate(paras):
        if not p.findall(f".//{{{W}}}br[@{{{W}}}type='page']"):
            continue
        if style_of(p) == "Heading1":
            continue  # a break inside the heading itself is counted above
        next_head = idx + 1 < len(paras) and style_of(paras[idx + 1]) == "Heading1"
        if para_text(p).strip() or not next_head:
            stray_breaks.append(f"paragraph {idx}: \"{para_text(p).strip()[:40]}\"")
    check(S_LAYOUT, GATE,
          "no manual page breaks outside an empty paragraph before a heading",
          not stray_breaks, "; ".join(stray_breaks[:4]))

    # Figure and table captions
    loose_fig = [para_text(p).strip() for p in paras
                 if FIG_START.match(para_text(p).strip())]
    bad_fig = [t for t in loose_fig if not FIGURE_RE.match(t)]
    check(S_LAYOUT, GATE, "figure captions of the form \"Figure N - Title\"",
          not bad_fig, f"total {len(loose_fig)}, violations {len(bad_fig)}: "
                       + "; ".join(bad_fig[:3]))

    def is_formula_table(tbl) -> bool:
        rows = tbl.findall(f"{{{W}}}tr")
        if not rows:
            return False
        for tr in rows:
            cells = tr.findall(f"{{{W}}}tc")
            if len(cells) != 2:
                return False
            right = "".join(t.text or "" for t in cells[1].iter(f"{{{W}}}t")).strip()
            if not FORMULA_NO_RE.match(right):
                return False
        return True

    # A list laid out as a table does not need a number per the GOST: the list
    # of abbreviations is an independent structural element, and the block of
    # symbols for formulas is a list of conventional signs. Both exceptions
    # are named.
    EXEMPT_HEADINGS = labels["abbreviations"]
    EXEMPT_INTRO = [v.casefold() for v in labels["notation"]]

    children = list(body)
    content_tables = captioned = 0
    bad_tbl, exempt = [], []
    TALL_TABLE_ROWS = 8  # heuristic: from this many rows a table usually runs onto the next page
    no_repeat_header = []
    current_head = ""
    for idx, node in enumerate(children):
        tag = etree.QName(node).localname
        if tag == "p":
            if style_of(node) == "Heading1":
                current_head = para_text(node).strip()
            continue
        if tag != "tbl" or is_formula_table(node):
            continue
        prev = ""
        for back in range(idx - 1, -1, -1):
            if etree.QName(children[back]).localname != "p":
                break
            t = para_text(children[back]).strip()
            if t:
                prev = t
                break
        rows = node.findall(f"{{{W}}}tr")
        columns = len(rows[0].findall(f"{{{W}}}tc")) if rows else 0
        if starts_with_any(current_head, EXEMPT_HEADINGS) or (
                any(k in prev.lower() for k in EXEMPT_INTRO) and columns <= 3
                and not TABLE_RE.match(prev)):
            exempt.append(prev[:60] or current_head[:60])
            continue
        content_tables += 1
        if TABLE_RE.match(prev):
            captioned += 1
        else:
            bad_tbl.append(prev[:70] or "(no text above the table)")
        if len(rows) >= TALL_TABLE_ROWS:
            trPr = rows[0].find(f"{{{W}}}trPr")
            header = trPr.find(f"{{{W}}}tblHeader") if trPr is not None else None
            repeats = header is not None and header.get(f"{{{W}}}val") != "0"
            if not repeats:
                no_repeat_header.append(f"{prev[:60] or '(no caption)'} ({len(rows)} rows)")
    check(S_LAYOUT, GATE, "every table has a caption \"Table N - Title\" above it",
          not bad_tbl, f"tables {content_tables}, captioned {captioned}, "
                       f"without caption {len(bad_tbl)}: " + "; ".join(bad_tbl[:3]))
    check(S_LAYOUT, INFO, "lists laid out as a table that do not need a number",
          True, f"{len(exempt)}: " + "; ".join(exempt))
    check(S_LAYOUT, GATE,
          f"header row repeats on the next page for tables of {TALL_TABLE_ROWS}+ rows "
          "(w:tblHeader on the first row)",
          not no_repeat_header, "; ".join(no_repeat_header[:3]))

    # Alignment inside a table is uniform per column: the same column must have
    # the same w:jc and the same w:vAlign in all rows. Tables with merged cells
    # (gridSpan/vMerge) are skipped - positional column comparison is
    # meaningless there.
    uneven_tables = []
    implicit_mixed = []
    uneven_header = []
    for tbl in body.findall(f"{{{W}}}tbl"):
        rows = tbl.findall(f"{{{W}}}tr")
        if len(rows) < 2:
            continue
        has_merge = any(
            tc.find(f"{{{W}}}tcPr/{{{W}}}gridSpan") is not None
            or tc.find(f"{{{W}}}tcPr/{{{W}}}vMerge") is not None
            for tr in rows for tc in tr.findall(f"{{{W}}}tc"))
        if has_merge:
            continue

        # Disorder INSIDE the header row is a different defect from disorder of
        # one column across rows: adjacent cells of the first row with a
        # different w:vAlign are visible at once, the header "jumps" in height.
        # The first row is always checked, whether or not it is marked
        # w:tblHeader.
        #
        # Inherited (not explicitly set) alignment also counts as a defect
        # here, even when it is None in all cells: on a real table with partly
        # empty header cells (a grouping heading above several columns without
        # a real gridSpan) an identical None still visually "jumps" - text
        # against empty cells does not share a baseline. The only reliable
        # option is an explicit identical vAlign in every header cell.
        header_valigns = set()
        for tc in rows[0].findall(f"{{{W}}}tc"):
            va = tc.find(f"{{{W}}}tcPr/{{{W}}}vAlign")
            header_valigns.add(va.get(f"{{{W}}}val") if va is not None else None)
        if len(header_valigns) > 1 or None in header_valigns:
            header_text = " / ".join(
                para_text(tc.find(f"{{{W}}}p")).strip()[:15]
                for tc in rows[0].findall(f"{{{W}}}tc")[:4])
            uneven_header.append(f"\"{header_text}\": {sorted(header_valigns, key=str)}")

        data_rows = rows
        if rows[0].find(f"{{{W}}}trPr/{{{W}}}tblHeader") is not None:
            data_rows = rows[1:]
        if len(data_rows) < 2:
            continue
        by_col: dict[int, set] = {}
        has_math_col: dict[int, set] = {}
        for tr in data_rows:
            for ci, tc in enumerate(tr.findall(f"{{{W}}}tc")):
                p0 = tc.find(f"{{{W}}}p")
                jc = p0.find(f"{{{W}}}pPr/{{{W}}}jc") if p0 is not None else None
                jc_val = jc.get(f"{{{W}}}val") if jc is not None else None
                va = tc.find(f"{{{W}}}tcPr/{{{W}}}vAlign")
                va_val = va.get(f"{{{W}}}val") if va is not None else None
                by_col.setdefault(ci, set()).add((jc_val, va_val))
                has_math_col.setdefault(ci, set()).add(bool(tc.findall(f".//{{{M}}}oMath")))
        bad_cols = [ci for ci, combos in by_col.items() if len(combos) > 1]
        # A column where some cells are OMML objects and some are plain text,
        # and no cell pins w:vAlign explicitly: Word's default rendering can
        # visibly "wander" row by row because of different content heights even
        # though no formal offending attributes exist - exactly the defect met
        # earlier in the list of conventional symbols.
        risky_cols = [ci for ci, kinds in has_math_col.items()
                     if len(kinds) > 1 and (None in {v for _, v in by_col[ci]})]
        if bad_cols:
            first = para_text(rows[0].findall(f"{{{W}}}tc")[0].find(f"{{{W}}}p")).strip()[:40] \
                if rows[0].findall(f"{{{W}}}tc") else ""
            uneven_tables.append(f"\"{first}...\": columns {bad_cols}")
        elif risky_cols:
            first = para_text(rows[0].findall(f"{{{W}}}tc")[0].find(f"{{{W}}}p")).strip()[:40] \
                if rows[0].findall(f"{{{W}}}tc") else ""
            implicit_mixed.append(f"\"{first}...\": columns {risky_cols}")
    check(S_LAYOUT, GATE,
          "cell alignment (horizontal and vertical) is uniform across the "
          "table within a column",
          not uneven_tables, "; ".join(uneven_tables[:4]))
    check(S_LAYOUT, INFO,
          "columns where text and OMML formulas sit together without an explicit "
          "w:vAlign (risk of visual height disorder - pin "
          "vAlign=\"center\")",
          not implicit_mixed, "; ".join(implicit_mixed[:4]))
    check(S_LAYOUT, GATE,
          "every table header cell has an explicit w:vAlign, identical "
          "across the row",
          not uneven_header, "; ".join(uneven_header[:4]))

    fig_below = fig_above = 0
    seen_drawing = False
    for node in body.iter():
        tag = etree.QName(node).localname
        if tag == "drawing":
            seen_drawing = True
        if tag == "p":
            t = para_text(node).strip()
            if FIG_START.match(t):
                if seen_drawing:
                    fig_below += 1
                else:
                    fig_above += 1
                seen_drawing = False
    check(S_LAYOUT, GATE, "figure caption is placed below the image",
          fig_above == 0,
          f"below the image {fig_below}, above the image {fig_above}")

    bad_caps = []
    for p in paras:
        t = para_text(p).strip()
        m_cap = CAPTION_STRICT.match(t)
        if not m_cap:
            continue
        pPr = p.find(f"{{{W}}}pPr")
        jc = pPr.find(f"{{{W}}}jc") if pPr is not None else None
        pind = pPr.find(f"{{{W}}}ind") if pPr is not None else None
        jc_val = jc.get(f"{{{W}}}val") if jc is not None else "(inherited)"
        fl = pind.get(f"{{{W}}}firstLine") if pind is not None else None
        fl_val = int(fl) if fl not in (None, "0") else 0
        want_jc = "left" if m_cap.group(1) is not None else "center"
        if jc_val != want_jc or fl_val != 0:
            bad_caps.append(f"{t[:28]}: {jc_val}, indent {fl_val}")
    check(S_LAYOUT, GATE,
          "table captions left-aligned and figure captions centred, no paragraph indent",
          not bad_caps, "; ".join(bad_caps[:4]))

    body_tabs = len(list(doc.iter(f"{{{W}}}tab")))
    text_tabs = sum((t.text or "").count("\t") for t in doc.iter(f"{{{W}}}t"))
    check(S_LAYOUT, GATE, "no tab characters in the document",
          body_tabs == 0 and text_tabs == 0,
          f"w:tab {body_tabs}, \\t characters {text_tabs}")

    bad_spacers = 0
    for idx, node in enumerate(body):
        if etree.QName(node).localname != "tbl" or idx + 1 >= len(body):
            continue
        nxt = body[idx + 1]
        if etree.QName(nxt).localname != "p":
            continue
        after = body[idx + 2] if idx + 2 < len(body) else None
        empty = (not para_text(nxt).strip()
                 and not nxt.findall(f".//{{{W}}}drawing")
                 and not nxt.findall(f".//{{{M}}}oMath"))
        if empty and (after is None or etree.QName(after).localname != "tbl"):
            bad_spacers += 1
    check(S_LAYOUT, GATE, "no empty paragraphs after tables except between two tables",
          not bad_spacers, f"spacers: {bad_spacers}")

    # Table of contents and title page
    has_toc = any(starts_with_any(para_text(p).strip(), labels["contents"])
                  for p in paras)
    check(S_LAYOUT, GATE, "the document has a table of contents", has_toc)
    toc_fields = [t.text or "" for t in doc.iter(f"{{{W}}}instrText")
                  if "TOC" in (t.text or "")]
    check(S_LAYOUT, GATE, "table of contents is built with a TOC field, not static text",
          bool(toc_fields), "; ".join(toc_fields[:2]))
    # w:updateFields=true is not needed for "TOC as a field, not text" (see the
    # check above) and makes Word show, on every open, the dialog "This
    # document contains fields that may refer to other files" - it annoys the
    # author for nothing when the document has only intra-document fields
    # (TOC/PAGE/REF). layout-core.md, section 5.
    forced_update = bool(re.search(rb'<w:updateFields\s+[^/]*w:val="(true|1|on)"',
                                    settings))
    check(S_LAYOUT, GATE,
          "w:updateFields is not set to true (does not provoke the Word dialog "
          "\"fields may refer to other files\" on open)",
          not forced_update)

    # TOC 1/TOC 2 styles: a paragraph indent inherited from Normal or
    # justified alignment pushes the wrapped line of an entry to the left and
    # tears the page number away from the heading text.
    bad_toc_style = []
    toc_style_found = False
    for st in styles.findall(f"{{{W}}}style"):
        sid = (st.get(f"{{{W}}}styleId") or "").replace(" ", "").lower()
        if sid not in ("toc1", "toc2"):
            continue
        toc_style_found = True
        pPr = st.find(f"{{{W}}}pPr")
        ind = pPr.find(f"{{{W}}}ind") if pPr is not None else None
        jc = pPr.find(f"{{{W}}}jc") if pPr is not None else None
        fl = int(ind.get(f"{{{W}}}firstLine", "0")) if ind is not None else 0
        jc_val = jc.get(f"{{{W}}}val") if jc is not None else None
        if fl != 0 or jc_val in ("both", "center"):
            bad_toc_style.append(f"{st.get(f'{{{W}}}styleId')}: indent {fl}, "
                                 f"alignment {jc_val or 'inherited'}")
    if toc_style_found:
        check(S_LAYOUT, GATE,
              "TOC 1/TOC 2 styles without a paragraph indent and without justification",
              not bad_toc_style, "; ".join(bad_toc_style))
    else:
        check(S_LAYOUT, INFO, "TOC 1/TOC 2 styles not overridden (standard Word)",
              True)

    def starts_new_page(p) -> bool:
        if p.find(f"{{{W}}}pPr/{{{W}}}pageBreakBefore") is not None:
            return True
        if style_break and style_of(p) == "Heading1":
            return True
        return bool(p.findall(f".//{{{W}}}br[@{{{W}}}type='page']"))

    city_idx = toc_idx = None
    toc_variants = {v.casefold() for v in labels["contents"]}
    for i, p in enumerate(paras):
        t = para_text(p).strip()
        if city_idx is None and city_year(t):
            city_idx = i
        if toc_idx is None and t.casefold() in toc_variants:
            toc_idx = i
    if toc_idx is None:
        check(S_LAYOUT, GATE,
              "the table of contents starts on a separate page after the title page",
              False, "contents heading not found")
    else:
        start = city_idx + 1 if city_idx is not None and city_idx < toc_idx else 0
        separated = any(starts_new_page(paras[k])
                        for k in range(start, toc_idx + 1))
        check(S_LAYOUT, GATE,
              "the table of contents starts on a separate page after the title page",
              separated,
              f"\"city - year\" line paragraph {city_idx}, contents paragraph "
              f"{toc_idx}")

    # =====================================================================
    # 3. FORMULAS
    # =====================================================================
    tables = body.findall(f".//{{{W}}}tbl")
    formula_rows = []
    for tbl in tables:
        for tr in tbl.findall(f"{{{W}}}tr"):
            cells = tr.findall(f"{{{W}}}tc")
            if len(cells) != 2:
                continue
            right = "".join(t.text or "" for t in cells[1].iter(f"{{{W}}}t")).strip()
            if FORMULA_NO_RE.match(right):
                formula_rows.append((tr, cells[0], cells[1], right))
    numbers = [n for *_, n in formula_rows]
    check(S_MATH, INFO, "numbered formula rows found", True, str(len(numbers)))
    check(S_MATH, GATE, "formula numbers are not repeated",
          len(numbers) == len(set(numbers)),
          ", ".join(sorted({n for n in numbers if numbers.count(n) > 1})))

    right_aligned = 0
    for _, _, cell, _ in formula_rows:
        jc = cell.find(f".//{{{W}}}p/{{{W}}}pPr/{{{W}}}jc")
        if jc is not None and jc.get(f"{{{W}}}val") in ("right", "end"):
            right_aligned += 1
    check(S_MATH, GATE, "formula number is flush with the right edge",
          right_aligned == len(formula_rows),
          f"{right_aligned} of {len(formula_rows)}")

    # A numbered formula is laid out as a fixed-width table across the whole
    # text block: otherwise Word fits the columns to the content and the number
    # drifts from the edge. Both cells are vertically centred so that for a
    # tall formula the number stays at its level.
    if sect:
        sp = sect[-1]
        pgSz, pgMar = sp.find(f"{{{W}}}pgSz"), sp.find(f"{{{W}}}pgMar")
        total = (int(pgSz.get(f"{{{W}}}w")) - int(pgMar.get(f"{{{W}}}left"))
                 - int(pgMar.get(f"{{{W}}}right"))) if pgSz is not None \
            and pgMar is not None else 9355
    else:
        total = 9355
    bad_geom = []
    for tbl in tables:
        trows = tbl.findall(f"{{{W}}}tr")
        if len(trows) != 1:
            continue
        tcs = trows[0].findall(f"{{{W}}}tc")
        if len(tcs) != 2:
            continue
        right_text = "".join(t.text or "" for t in tcs[1].iter(f"{{{W}}}t")).strip()
        if not FORMULA_NO_RE.match(right_text):
            continue
        tblPr = tbl.find(f"{{{W}}}tblPr")
        layout = tblPr.find(f"{{{W}}}tblLayout") if tblPr is not None else None
        tblW = tblPr.find(f"{{{W}}}tblW") if tblPr is not None else None
        ok_layout = layout is not None and layout.get(f"{{{W}}}type") == "fixed"
        ok_w = (tblW is not None and tblW.get(f"{{{W}}}type") == "dxa"
                and abs(int(tblW.get(f"{{{W}}}w")) - total) <= 60)
        for ci, tc in enumerate(tcs):
            tcPr = tc.find(f"{{{W}}}tcPr")
            va = tcPr.find(f"{{{W}}}vAlign") if tcPr is not None else None
            if va is None or va.get(f"{{{W}}}val") != "center":
                bad_geom.append(f"{right_text}: cell {ci} without vAlign=center")
        if not (ok_layout and ok_w):
            bad_geom.append(
                f"{right_text}: layout="
                f"{layout.get(f'{{{W}}}type') if layout is not None else None}, "
                f"tblW={tblW.get(f'{{{W}}}w') if tblW is not None else None}, "
                f"text block {total}")
    check(S_MATH, GATE,
          "formula row is a fixed-width strip with vertical centring",
          not bad_geom, "; ".join(bad_geom[:4]))

    empty_left = [n for _, left, _, n in formula_rows
                  if not "".join(t.text or "" for t in left.iter(f"{{{W}}}t")).strip()
                  and not left.findall(f".//{{{W}}}drawing")
                  and not left.findall(f".//{{{M}}}oMath")]
    check(S_MATH, GATE, "left cell of the numbering row is not empty",
          not empty_left, ", ".join(empty_left))

    omath = doc.findall(f".//{{{M}}}oMath")
    omath_para = doc.findall(f".//{{{M}}}oMathPara")
    check(S_MATH, GATE, "number of OMML objects is not less than the number of numbered formulas",
          len(omath) >= len(formula_rows),
          f"m:oMath {len(omath)}, m:oMathPara {len(omath_para)}, "
          f"numbered entries {len(formula_rows)}")

    raster_formula = [n for _, left, _, n in formula_rows
                      if left.findall(f".//{{{W}}}drawing")]
    check(S_MATH, GATE, "formula is not inserted as a raster image", not raster_formula,
          f"written as raster: {', '.join(raster_formula)}" if raster_formula else "")
    check(S_MATH, INFO, "raster images in the document package", True, str(len(media)))

    # A raster is allowed only as a standalone illustration with a "Figure N"
    # caption. A symbol inside a paragraph must not be a raster: it cannot be
    # searched, does not scale and does not open in the equation editor.
    inline_raster = []
    for para in paras:
        if not para.findall(f".//{{{W}}}drawing"):
            continue
        if para_text(para).strip():
            inline_raster.append(para_text(para).strip()[:60])
    check(S_MATH, GATE, "in-text symbols are not stored as raster images",
          not inline_raster,
          f"paragraphs with a raster inside the text: {len(inline_raster)}: "
          + "; ".join(inline_raster[:3]))

    inline_math = [om for om in doc.iter(f"{{{M}}}oMath")
                   if om.getparent() is not None
                   and etree.QName(om.getparent()).localname != "oMathPara"]
    check(S_MATH, INFO, "inline symbols as OMML objects", True,
          str(len(inline_math)))

    where_variants = [v.casefold() for v in labels["where"]]
    gd_missing = []
    for p in paras:
        t = para_text(p).strip()
        if not t.casefold().startswith(tuple(where_variants)):
            continue
        if not p.findall(f".//{{{M}}}oMath"):
            gd_missing.append(t[:50])
    check(S_MATH, GATE, "in \"where\" explanations the symbols are OMML objects",
          not gd_missing, "; ".join(gd_missing[:3]))
    colon_where = [para_text(p).strip()[:40] for p in paras
                   if para_text(p).strip().casefold().startswith(
                       tuple(v + ":" for v in where_variants))]
    check(S_MATH, GATE, "explanations start with the word \"where\" without a colon",
          not colon_where, "; ".join(colon_where[:3]))

    flat_re = re.compile(r"(?<![^\W\d_])(?:[A-Za-z][LR])(?![^\W\d_])")
    flat_hits = []
    for tnode in doc.iter(f"{{{W}}}t"):
        if any(etree.QName(a).localname == "oMath" for a in tnode.iterancestors()):
            continue
        flat_hits.extend(flat_re.findall(tnode.text or ""))
    check(S_MATH, GATE, "indexed objects are not typed as text (tL, qR and the like)",
          not flat_hits, ", ".join(sorted(set(flat_hits))[:8]))

    structures: dict[str, int] = {}
    for om in doc.iter(f"{{{M}}}oMath"):
        for node in om.iter():
            q = etree.QName(node).localname
            if q in ("sSub", "sSup", "sSubSup", "f", "nary", "d", "rad"):
                structures[q] = structures.get(q, 0) + 1
    check(S_MATH, INFO, "structural math elements", True,
          ", ".join(f"{k}: {v}" for k, v in sorted(structures.items())))

    # =====================================================================
    # 4. BIBLIOGRAPHY AND REFERENCES
    # =====================================================================
    def numbers_of(regex, caps: list[str]) -> list[str]:
        out = []
        for t in caps:
            m = regex.match(t)
            if m:
                out.append(m.group(1))
        return out

    def gaps(keys: list[str]) -> list[str]:
        by_group: dict[str, list[int]] = {}
        for k in keys:
            head, _, tail = k.rpartition(".")
            try:
                by_group.setdefault(head or "continuous", []).append(int(tail))
            except ValueError:
                continue
        bad = []
        for group, nums in by_group.items():
            nums.sort()
            if nums != list(range(1, len(nums) + 1)):
                bad.append(f"{group}: {nums}")
        return bad

    fig_nums = numbers_of(FIGURE_RE, fig_caps)
    check(S_BIB, GATE, "figure numbering has no gaps",
          not gaps(fig_nums), "; ".join(gaps(fig_nums)))
    tbl_nums = numbers_of(TABLE_RE, tbl_caps)
    check(S_BIB, GATE, "table numbering has no gaps",
          not gaps(tbl_nums), "; ".join(gaps(tbl_nums)))
    form_nums = [n.strip("()") for n in numbers]
    check(S_BIB, GATE, "formula numbering has no gaps",
          not gaps(form_nums), "; ".join(gaps(form_nums)))

    def unreferenced(keys: list[str], word_forms: list[str]) -> list[str]:
        out = []
        for key in keys:
            if not any(re.search(re.escape(w) + r"\w*\.?\s+" + re.escape(key)
                                 + r"(?!\d)", all_text, re.IGNORECASE)
                       for w in word_forms):
                out.append(key)
        return out

    miss_fig = unreferenced(fig_nums, labels["figure_ref"])
    check(S_BIB, GATE, "every figure is referred to in the text",
          not miss_fig, ", ".join(miss_fig))
    miss_tbl = unreferenced(tbl_nums, labels["table_ref"])
    check(S_BIB, GATE, "every table is referred to in the text",
          not miss_tbl, ", ".join(miss_tbl))
    miss_form = [n for n in numbers if all_text.count(n) < 2]
    check(S_BIB, INFO, "formulas without a separate reference by number in the text", True,
          ", ".join(miss_form) if miss_form else "none")

    cited = set(re.findall(r"\[(\d+)(?:[,;–-]\s*\d+)*\]", all_text))
    if cited and entries:
        over = sorted(int(c) for c in cited if int(c) > entries)
        check(S_BIB, GATE, "in-text citations point to existing entries",
              not over, f"entries {entries}, citations beyond the list: "
                        + ", ".join(str(o) for o in over[:8]))
    check(S_BIB, INFO, "appendices in the document", True, str(appendices))

    # =====================================================================
    # 5. METADATA
    # =====================================================================
    core_s = core.decode("utf-8", errors="replace")
    app_s = app.decode("utf-8", errors="replace")
    creator = re.search(r"<dc:creator>([^<]*)</dc:creator>", core_s)
    modifier = re.search(r"<cp:lastModifiedBy>([^<]*)</cp:lastModifiedBy>", core_s)
    cr = creator.group(1).strip() if creator else ""
    md = modifier.group(1).strip() if modifier else ""
    if args.author:
        check(S_META, GATE, f"author and last editor are {args.author}",
              cr == args.author and md == args.author,
              f"creator={cr!r}, lastModifiedBy={md!r}")
    else:
        check(S_META, GATE, "author and last editor are filled in without a "
                            "generator name",
              bool(cr) and bool(md) and not GENERATOR_RE.search(cr)
              and not GENERATOR_RE.search(md),
              f"creator={cr!r}, lastModifiedBy={md!r}")
    check(S_META, GATE, "no traces of automation in the properties",
          "python-docx" not in core_s and "generated by" not in core_s)

    created = re.search(r"<dcterms:created[^>]*>([^<]+)</dcterms:created>", core_s)
    modified = re.search(r"<dcterms:modified[^>]*>([^<]+)</dcterms:modified>", core_s)
    rev = re.search(r"<cp:revision>(\d+)</cp:revision>", core_s)
    ok_dates = bool(created and modified and created.group(1) <= modified.group(1)
                    and rev and int(rev.group(1)) > 1)
    check(S_META, GATE if args.strict_metadata else INFO,
          "edit dates are consistent, more than one revision", ok_dates,
          f"created={created.group(1) if created else None}, "
          f"modified={modified.group(1) if modified else None}, "
          f"revision={rev.group(1) if rev else None}")
    total_time = re.search(r"<TotalTime>(\d+)</TotalTime>", app_s)
    appl = re.search(r"<Application>([^<]*)</Application>", app_s)
    check(S_META, GATE if args.strict_metadata else INFO,
          "application is Word for Windows, editing time is filled in",
          bool(appl and appl.group(1) == "Microsoft Office Word"
               and total_time and int(total_time.group(1)) > 0),
          f"TotalTime={total_time.group(1) if total_time else None}, "
          f"Application={appl.group(1) if appl else None}")
    check(S_META, GATE, "no template thumbnail in the package",
          "docProps/thumbnail.jpeg" not in names)
    title_m = re.search(r"<dc:title>([^<]*)</dc:title>", core_s)
    title_v = title_m.group(1).strip() if title_m else ""
    placeholders = {v.casefold() for v in labels["placeholder_titles"]}
    check(S_META, GATE, "document title holds the real title of the work",
          len(title_v) >= 20 and title_v.lower() not in placeholders,
          repr(title_v[:60]))
    kw = re.search(r"<cp:keywords>([^<]*)</cp:keywords>", core_s)
    kw_count = len([k for k in kw.group(1).split(";") if k.strip()]) if kw else 0
    check(S_META, GATE, "document tags are filled in (at least three)",
          kw_count >= 3, f"tags: {kw_count}")

    # =====================================================================
    # Output
    # =====================================================================
    gates = [r for r in results if r[1] == GATE]
    failed = [r for r in gates if not r[3]]
    must_failed = [r for r in failed if r[0] == S_MUST]
    print(f"\n=== Acceptance: {docx.name} ===")
    print(f"profile {args.profile} ({prof['name']}), document type {args.doctype}")
    for section in SECTIONS:
        rows = [r for r in results if r[0] == section]
        if not rows:
            continue
        print(f"\n--- {section} ---")
        for _, kind, name, ok, detail in rows:
            if kind == DEVIATION:
                mark = "  DEVIATION "
            elif ok:
                mark = "  OK   "
            elif kind == GATE:
                mark = "  FAIL "
            else:
                mark = "  INFO "
            print(mark + name + (f"  :: {detail}" if detail else ""))
    print(f"\nGates: {len(gates)}, violated: {len(failed)}"
          f" (of which mandatory elements: {len(must_failed)})")
    print("RESULT:", "PASS" if not failed else "FAIL")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
