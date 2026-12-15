"""Build a study work from Markdown into .docx per GOST 7.32-2017 layout (profile B).

Usage:  python -I build_docx.py work.md [--out DIR] [--year YYYY] [--author "Name"] [--lang en-US] [--labels labels.json]
Needs: python-docx, lxml.

Input front-matter: `title:` (required), `keywords:` (semicolon-separated, 3+ real topical tags), `subject:` (optional).
Body: `##` = structural element (names listed in labels "structural") or numbered section, `###` = subsection, `*text*` = italic.
Language: all fixed words (title page, contents heading, structural names, placeholders) come from LABELS below, in English by default.
For a document in another language pass --labels with a JSON file that overrides any of those keys, written in the document's language,
and --lang with the matching tag (for example en-US). Nothing language-specific is hard-coded here.
All layout values are constants; never hand-edit the docx, rebuild instead.
Title page: details that are unknown (university, student, teacher...) stay as visible [placeholders].
Metadata is real: created = mtime of the source, modified = build time, revision = number of builds,
TotalTime = calendar minutes between them. creator/lastModifiedBy = --author (empty if not given, never a generator name).
"""
import json, re, sys, zipfile, shutil, os, datetime as dt
from pathlib import Path
from docx import Document
from docx.shared import Pt, Mm, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

FONT, SIZE = "Times New Roman", 14
MARGINS_MM = dict(left=20, right=15, top=15, bottom=15)  # user profile; body font 12-14 pt, default 14
INDENT_CM = 1.25
YEAR = dt.date.today().year
LABELS = dict(
    contents="CONTENTS", kind="CONTROL WORK", subject_line="Subject: {}", topic="Topic: ", done_by="Done by: ", checked_by="Checked by: ",
    category="Study work", subject_default="Study work",
    structural=["Introduction", "Conclusion", "References"],
    ministry="[Ministry / founder]", univ="[University full name]", faculty="[Faculty / institute]", dept="[Department]",
    discipline="[Subject]", student="[Full name], group [number]", teacher="[Position, degree, teacher's full name]", city="[City]",
)


def set_fonts(rpr_parent, size=None, bold=None):
    rpr = rpr_parent.get_or_add_rPr()
    for old in rpr.findall(qn("w:rFonts")):
        rpr.remove(old)
    rf = OxmlElement("w:rFonts")
    for a in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(qn("w:" + a), FONT)
    rpr.insert(0, rf)


def style_base(st, size=SIZE, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=True, keep=False):
    set_fonts(st.element)
    st.font.size = Pt(size); st.font.bold = bold; st.font.italic = False
    st.font.color.rgb = RGBColor(0, 0, 0)
    pf = st.paragraph_format
    pf.alignment = align
    pf.first_line_indent = Cm(INDENT_CM) if indent else Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(0); pf.space_after = Pt(0)
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.keep_with_next = keep


def add_field(par, instr, cached="", dirty=False):
    def fc(t):
        r = par.add_run(); e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t)
        if dirty and t == "begin": e.set(qn("w:dirty"), "true")
        r._r.append(e); return r
    fc("begin")
    r = par.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; r._r.append(it)
    fc("separate")
    par.add_run(cached)
    fc("end")


def runs(par, text):
    for i, chunk in enumerate(re.split(r"\*([^*]+)\*", text)):
        if chunk:
            r = par.add_run(chunk)
            if i % 2: r.italic = True


def parse(md):
    fm, body = {}, md
    if md.startswith("---\n"):
        _, h, body = md.split("---\n", 2)
        for ln in h.splitlines():
            m = re.match(r"(\w+):\s*(.*)", ln)
            if m: fm[m[1]] = m[2].strip().strip('"')
    return fm, body


def main(src, outdir=".", year=YEAR, author="", lang="en-US", labels=None):
    global YEAR
    YEAR = year
    L = {**LABELS, **(labels or {})}
    src = Path(src); outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / (src.stem + ".docx")
    fm, body = parse(src.read_text(encoding="utf-8"))
    title = fm["title"]

    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin, sec.right_margin = Mm(MARGINS_MM["left"]), Mm(MARGINS_MM["right"])
    sec.top_margin, sec.bottom_margin = Mm(MARGINS_MM["top"]), Mm(MARGINS_MM["bottom"])
    sec.header_distance = sec.footer_distance = Mm(12.5)
    sec.different_first_page_header_footer = True

    S = doc.styles
    # docDefaults: font and language
    dd = S.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    for old in dd.findall(qn("w:rFonts")): dd.remove(old)
    rf = OxmlElement("w:rFonts")
    for a in ("ascii", "hAnsi", "cs", "eastAsia"): rf.set(qn("w:" + a), FONT)
    dd.insert(0, rf)
    for old in dd.findall(qn("w:lang")): dd.remove(old)
    le = OxmlElement("w:lang"); le.set(qn("w:val"), lang); le.set(qn("w:eastAsia"), lang); le.set(qn("w:bidi"), "ar-SA"); dd.append(le)

    style_base(S["Normal"])
    # Heading 1: structural elements (contents, introduction, conclusion, references): centred, upper case, bold, new page
    h1 = S["Heading 1"]; style_base(h1, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, keep=True)
    h1.font.all_caps = True; h1.paragraph_format.page_break_before = True; h1.paragraph_format.space_after = Pt(21)
    # Heading 2: sections "1 Title"; Heading 3: subsections "1.1 Title"
    h2 = S["Heading 2"]; style_base(h2, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, keep=True)
    h2.paragraph_format.page_break_before = True; h2.paragraph_format.space_after = Pt(21)
    h3 = S["Heading 3"]; style_base(h3, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, keep=True)
    h3.paragraph_format.space_before = Pt(21); h3.paragraph_format.space_after = Pt(21)
    for n in ("TOC 1", "TOC 2", "TOC 3"):
        try: t = S[n]
        except KeyError: t = S.add_style(n, WD_STYLE_TYPE.PARAGRAPH); t.base_style = S["Normal"]
        style_base(t, align=WD_ALIGN_PARAGRAPH.LEFT, indent=False)
        t.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        t.paragraph_format.space_after = Pt(6)
        t.paragraph_format.left_indent = Cm({"TOC 1": 0, "TOC 2": 0, "TOC 3": 0.5}[n])
        pPr = t.element.get_or_add_pPr(); tabs = OxmlElement("w:tabs"); tb = OxmlElement("w:tab")
        tb.set(qn("w:val"), "right"); tb.set(qn("w:leader"), "dot"); tb.set(qn("w:pos"), str(int((210 - 30 - 15) / 25.4 * 1440))); tabs.append(tb); pPr.append(tabs)
    # theme font attributes beat the explicit font: strip them from every style
    for rf_ in S.element.iter(qn("w:rFonts")):
        for att in list(rf_.attrib):
            if att.endswith("Theme"): del rf_.attrib[att]
        for a_ in ("ascii", "hAnsi", "cs", "eastAsia"): rf_.set(qn("w:" + a_), FONT)
    for n in ("Footer", "Header"):
        style_base(S[n], align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
        S[n].paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    cap = S.add_style("TitlePage", WD_STYLE_TYPE.PARAGRAPH); cap.base_style = S["Normal"]
    style_base(cap, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    # page number: bottom centre, not on the title page
    fp = sec.footer.paragraphs[0]; fp.style = S["Footer"]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; add_field(fp, "PAGE", "2")
    sec.first_page_footer.paragraphs[0].style = S["Footer"]

    def P(text="", style="Normal", align=None, after=0):
        p = doc.add_paragraph(style=style)
        if text: runs(p, text)
        if align is not None: p.alignment = align
        if after: p.paragraph_format.space_after = Pt(after)
        return p

    # ---- title page
    for t, a in [(L["ministry"], 0), (L["univ"], 12), (L["faculty"], 0), (L["dept"], 120)]:
        P(t, "TitlePage", after=a)
    P(L["kind"], "TitlePage", after=12).runs[0].bold = True
    P(L["subject_line"].format(L["discipline"]), "TitlePage", after=12)
    P(L["topic"] + title, "TitlePage", after=120)
    for t in (L["done_by"] + L["student"], L["checked_by"] + L["teacher"]):
        P(t, "TitlePage", align=WD_ALIGN_PARAGRAPH.LEFT, after=12).paragraph_format.left_indent = Cm(8)
    P("", "TitlePage", after=90)
    P(f'{L["city"]} {YEAR}', "TitlePage")

    # ---- contents (TOC field)
    blocks = []
    for ln in body.split("\n"):
        if ln.startswith("## "): blocks.append(("h1", ln[3:].strip()))
        elif ln.startswith("### "): blocks.append(("h2", ln[4:].strip()))
        elif ln.strip(): blocks.append(("p", ln.strip()))
    STRUCT = set(L["structural"])
    P(L["contents"], "Heading 1")
    n1 = n2 = 0; entries = []
    for k, t in blocks:
        if k == "h1" and t not in STRUCT: n1 += 1; n2 = 0; entries.append(("TOC 2", f"{n1} {t}"))
        elif k == "h2": n2 += 1; entries.append(("TOC 3", f"{n1}.{n2} {t}"))
        elif k == "h1": entries.append(("TOC 1", t.upper()))
    # the TOC field spans all entries: begin in the first paragraph, end in the last
    def fc(par, t, dirty=False):
        r = par.add_run(); e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t)
        if dirty: e.set(qn("w:dirty"), "true")
        r._r.append(e)
    for i, (sty, t) in enumerate(entries):
        par = doc.add_paragraph(style=sty)
        if i == 0:
            fc(par, "begin", dirty=True)
            r = par.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = 'TOC \\o "1-3" \\h \\z \\u'; r._r.append(it)
            fc(par, "separate")
        par.add_run(t)
        if i == len(entries) - 1:
            fc(par, "end")

    # ---- body
    n1 = n2 = 0
    for k, t in blocks:
        if k == "h1" and t in STRUCT:
            P(t.upper(), "Heading 1")
        elif k == "h1":
            n1 += 1; n2 = 0; P(f"{n1} {t}", "Heading 2")
        elif k == "h2":
            n2 += 1; P(f"{n1}.{n2} {t}", "Heading 3")
        else:
            P(t)

    # ---- real metadata
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0, tzinfo=None)
    state = outdir / (src.stem + ".build.json")
    st_ = json.loads(state.read_text()) if state.exists() else {}
    created = dt.datetime.fromisoformat(st_["created"]) if "created" in st_ else dt.datetime.fromtimestamp(
        src.stat().st_mtime, dt.timezone.utc).replace(tzinfo=None)
    rev = st_.get("revision", 0) + 1
    cp = doc.core_properties
    cp.title, cp.subject, cp.keywords, cp.category = title, fm.get("subject", L["subject_default"]), fm["keywords"], L["category"]
    cp.language = lang; cp.author = author; cp.last_modified_by = author; cp.comments = ""
    cp.created, cp.modified, cp.revision = created, now, rev
    state.write_text(json.dumps({"created": created.isoformat(), "revision": rev}), encoding="utf-8")
    words = len(re.findall(r"\w+", body)); chars = len(body.replace("\n", ""))
    minutes = max(1, int((now - created).total_seconds() // 60))
    tmp = out.with_suffix(".tmp"); doc.save(tmp)
    # app.xml: real counters and working time
    with zipfile.ZipFile(tmp) as zi, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            if it.filename == "docProps/thumbnail.jpeg": continue
            data = zi.read(it.filename)
            if it.filename == "_rels/.rels":
                data = re.sub(rb"<Relationship [^>]*thumbnail[^>]*/>", b"", data)
            if it.filename == "docProps/app.xml":
                x = data.decode("utf-8")
                def setv(x, tag, val):
                    return re.sub(rf"<{tag}>.*?</{tag}>|<{tag}/>", f"<{tag}>{val}</{tag}>", x) if re.search(rf"<{tag}[ >/]", x) else x.replace("</Properties>", f"<{tag}>{val}</{tag}></Properties>")
                for tag, val in (("TotalTime", minutes), ("Words", words), ("Characters", chars), ("Company", "")):
                    x = setv(x, tag, val)
                # do not claim counters we do not know (pages, lines) or the template's application name
                for tag in ("Pages", "Lines", "Paragraphs", "CharactersWithSpaces", "Application", "AppVersion"):
                    x = re.sub(rf"\s*<{tag}>.*?</{tag}>|\s*<{tag}/>", "", x)
                data = x.encode("utf-8")
            zo.writestr(it, data)
    tmp.unlink()
    print(out, "revision", rev, "TotalTime(min)", minutes)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("md"); ap.add_argument("--out", default="."); ap.add_argument("--year", type=int, default=YEAR)
    ap.add_argument("--author", default=""); ap.add_argument("--lang", default="en-US"); ap.add_argument("--labels")
    a = ap.parse_args()
    main(a.md, a.out, a.year, a.author, a.lang, json.loads(Path(a.labels).read_text(encoding="utf-8")) if a.labels else None)
