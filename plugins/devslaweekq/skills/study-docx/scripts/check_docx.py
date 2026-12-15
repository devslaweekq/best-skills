"""Check a .docx against GOST 7.32-2017 layout (study-work profile) and basic metadata hygiene. Read-only.

Usage: python -I check_docx.py file.docx [--min-pt 12]
Needs: python-docx, lxml. Exit code 1 if any check fails. Language-independent: it reads styles, fields and properties only.
"""
import argparse, re, sys, zipfile
from docx import Document
from docx.shared import Mm
from docx.oxml.ns import qn

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
GENERATORS = re.compile(r"python-docx|claude|openai|gpt|chatgpt|anthropic|generated", re.I)


def main(path, min_pt):
    doc = Document(path); res = []
    ok = lambda name, cond, info="": res.append((bool(cond), name, info))
    s = doc.sections[0]
    mm = lambda v: round(v / 36000, 1)
    ok("A4 page", (mm(s.page_width), mm(s.page_height)) == (210.0, 297.0), f"{mm(s.page_width)}x{mm(s.page_height)} mm")
    m = tuple(mm(x) for x in (s.left_margin, s.right_margin, s.top_margin, s.bottom_margin))
    ok("margins 20/15/15/15 mm", all(abs(a - b) < 0.6 for a, b in zip(m, (20, 15, 15, 15))), str(m))
    n = doc.styles["Normal"]; pf = n.paragraph_format
    ok("body font Times New Roman", n.font.name == "Times New Roman", str(n.font.name))
    ok(f"body size {min_pt}-14 pt", n.font.size and min_pt <= n.font.size.pt <= 14, str(n.font.size and n.font.size.pt))
    ok("line spacing 1.5", pf.line_spacing == 1.5, str(pf.line_spacing))
    ok("first-line indent 1.25 cm", pf.first_line_indent and abs(pf.first_line_indent.cm - 1.25) < 0.02, str(pf.first_line_indent and pf.first_line_indent.cm))
    ok("body justified", pf.alignment is not None and int(pf.alignment) == 3)
    theme = [r.getparent().get(qn("w:styleId")) for r in doc.styles.element.iter(qn("w:rFonts")) if any(a.endswith("Theme") for a in r.attrib)]
    ok("no theme fonts in any style (they override Times New Roman)", not theme, ",".join(map(str, theme[:5])))
    dd = doc.styles.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr")).find(qn("w:rFonts"))
    ok("docDefaults font is Times New Roman", dd is not None and dd.get(qn("w:ascii")) == "Times New Roman")
    h1 = doc.styles["Heading 1"]
    ok("Heading 1: centred, upper case, new page", h1.paragraph_format.alignment == 1 and h1.font.all_caps and h1.paragraph_format.page_break_before)
    ok("Heading 2 starts a new page", doc.styles["Heading 2"].paragraph_format.page_break_before)
    used = {p.style.name for p in doc.paragraphs}
    black = all(doc.styles[n].font.color is None or doc.styles[n].font.color.rgb is None or str(doc.styles[n].font.color.rgb) == "000000" for n in used)
    ok("all text black", black)
    x = doc.element.xml
    ok("title page has no page number (titlePg)", s.different_first_page_header_footer)
    fx = s.footer._element.xml
    ok("PAGE field in the footer, centred", "PAGE" in fx and 'w:val="center"' in fx.replace("'", '"') or s.footer.paragraphs[0].alignment == 1)
    ok("table of contents is a TOC field", re.search(r"<w:instrText[^>]*>\s*TOC ", x) is not None)
    zf = zipfile.ZipFile(path)
    ok("updateFields not forced", b"updateFields" not in zf.read("word/settings.xml"))
    ok("no tab characters in text", "<w:tab/>" not in x)
    heads = {"Heading 1", "Heading 2", "Heading 3", "TitlePage"}
    stray = [p.text[:30] for p in doc.paragraphs if p.style.name not in heads and any(r.bold for r in p.runs)]
    ok("no bold outside headings", not stray, "; ".join(stray[:3]))
    cp = doc.core_properties
    ok("title set", bool(cp.title))
    ok("3+ keywords", len([k for k in re.split(r"[;,]", cp.keywords or "") if k.strip()]) >= 3, cp.keywords or "")
    ok("author set and not a generator name", bool(cp.author) and not GENERATORS.search(cp.author + cp.last_modified_by), repr(cp.author))
    ok("last modified by set", bool(cp.last_modified_by))
    ok("created <= modified", cp.created and cp.modified and cp.created <= cp.modified, f"{cp.created} / {cp.modified}")
    ok("language set", bool(cp.language), str(cp.language))
    ok("no template thumbnail", "docProps/thumbnail.jpeg" not in zf.namelist())
    ok("editing time recorded", re.search(rb"<TotalTime>\d+</TotalTime>", zf.read("docProps/app.xml")) is not None)
    bad = 0
    for good, name, info in res:
        print(("PASS " if good else "FAIL ") + name + (f"  [{info}]" if info and not good else "")); bad += not good
    print(f"\n{len(res) - bad}/{len(res)} passed"); return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("docx"); ap.add_argument("--min-pt", type=float, default=12)
    a = ap.parse_args(); sys.exit(main(a.docx, a.min_pt))
