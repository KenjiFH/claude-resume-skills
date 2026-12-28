#!/usr/bin/env python3
"""Build an ATS-friendly resume PDF from resume.json in one run.

Usage: python3 build_resume.py resume.json OUT.pdf [--pages N] [--png] [--replace changes.json]

--replace changes.json: [{"old": "exact original text", "new": "approved text"}, ...]
  Swaps each "old" heading, line or bullet for "new" before building, and saves the
  patched resume next to OUT as <OUT>.json. Fails if an "old" text isn't found exactly.

resume.json:
{
  "name": "Jordan Reyes",
  "contact": "email · phone · github · city",
  "pages": 1,                       # optional target page count (default 1)
  "sections": [
    {"title": "Experience",
     "entries": [
       {"heading": "**Software Engineering Intern**, Company · Jun – Aug 2026",
        "lines":   ["optional plain lines under the heading"],
        "bullets": ["Approved bullet text, exactly as approved"]}
     ]}
  ]
}
Markup: **bold** only. Everything else is plain text.

Prints a JSON report: status OK | CHECK | NEEDS_CUT, font size used,
page count, missing text, bullets ending on one orphaned word, PNG preview path.
"""
import io, json, os, re, subprocess, sys
from xml.sax.saxutils import escape

from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate

SIZES = [11, 10.5, 10]          # body sizes to try; never below 10 pt
MARGIN = 0.75 * inch
NBSP = "\u00a0"

# Static TTF candidates (regular, bold). First found wins; built-ins are the fallback.
SANS = [
    ("Carlito", "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf",
     "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"),
    ("LiberationSans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ("DejaVuSans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
]
SERIF = [
    ("CrimsonText", "/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Regular.ttf"),
    ("LiberationSerif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"),
    ("DejaVuSerif", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"),
]


def register_fonts():
    body = bold = None
    for name, reg, bld in SANS:
        if os.path.exists(reg) and os.path.exists(bld):
            pdfmetrics.registerFont(TTFont(name, reg))
            pdfmetrics.registerFont(TTFont(name + "-Bold", bld))
            pdfmetrics.registerFontFamily(name, normal=name, bold=name + "-Bold")
            body, bold = name, name + "-Bold"
            break
    if not body:
        body, bold = "Helvetica", "Helvetica-Bold"
    head = "Times-Roman"
    for name, reg in SERIF:
        if os.path.exists(reg):
            pdfmetrics.registerFont(TTFont(name, reg))
            head = name
            break
    return body, bold, head


def markup(text, bold_font):
    """Escape text, turn **x** into bold, keep non-breaking spaces."""
    t = escape(text)
    return re.sub(r"\*\*(.+?)\*\*", rf"<font name='{bold_font}'>\1</font>", t)


def bind_last_words(text):
    """Join the last two words so a bullet never ends on a single orphaned word."""
    parts = text.rsplit(" ", 1)
    return NBSP.join(parts) if len(parts) == 2 else text


def styles(size, body, head):
    lead = size * 1.4
    return {
        "name": ParagraphStyle("name", fontName=head, fontSize=size * 2.2, leading=size * 2.6, spaceAfter=size * 0.3),
        "contact": ParagraphStyle("contact", fontName=body, fontSize=size, leading=lead),
        "h2": ParagraphStyle("h2", fontName=head, fontSize=size * 1.5, leading=size * 1.8,
                             spaceBefore=size * 1.3, spaceAfter=size * 0.4),
        "role": ParagraphStyle("role", fontName=body, fontSize=size, leading=lead, spaceBefore=size * 0.45,
                               spaceAfter=size * 0.3),
        "line": ParagraphStyle("line", fontName=body, fontSize=size, leading=lead, spaceAfter=size * 0.3, alignment=TA_LEFT),
        "bullet": ParagraphStyle("bullet", fontName=body, fontSize=size, leading=lead, spaceAfter=size * 0.15,
                                 leftIndent=size * 1.5, bulletIndent=size * 0.5, bulletFontName=body),
    }


def story_for(data, size, fonts):
    body, bold, head = fonts
    st = styles(size, body, head)
    out, bullets = [], []
    out.append(Paragraph(markup(data["name"], bold), st["name"]))
    if data.get("contact"):
        out.append(Paragraph(markup(data["contact"], bold), st["contact"]))
    for sec in data["sections"]:
        out.append(Paragraph(markup(sec["title"], bold), st["h2"]))
        for e in sec.get("entries", []):
            if e.get("heading"):
                out.append(Paragraph(markup(e["heading"], bold), st["role"]))
            for ln in e.get("lines", []):
                out.append(Paragraph(markup(ln, bold), st["line"]))
            for b in e.get("bullets", []):
                p = Paragraph(markup(bind_last_words(b), bold), st["bullet"], bulletText="\u2022")
                bullets.append((b, p))
                out.append(p)
    return out, bullets


def short_last_lines(bullets, width):
    """Bullets that wrap and end on a single orphaned word."""
    flagged = []
    for text, p in bullets:
        p.wrap(width, 10000)
        lines = getattr(p, "blPara", None) and p.blPara.lines
        if lines and len(lines) > 1:
            last = lines[-1]
            words = last[1] if isinstance(last, tuple) else [f.text for f in last.words]
            if len("".join(words).split(" ")) < 2 and len(" ".join(words).split()) < 2:
                flagged.append(text)
    return flagged


def build(data, size, fonts):
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=letter, leftMargin=MARGIN, rightMargin=MARGIN,
                            topMargin=MARGIN, bottomMargin=MARGIN * 0.8,
                            title=f"{data['name']} – Resume", author=data["name"])
    story, bullets = story_for(data, size, fonts)
    doc.build(story)
    pages = doc.page
    width = letter[0] - 2 * MARGIN - 12 - size * 1.5   # frame padding 6 pt each side
    _, check = story_for(data, size, fonts)          # fresh copies for measuring
    return buf.getvalue(), pages, short_last_lines(check, width)


def norm(s):
    return re.sub(r"\s+", " ", s.replace(NBSP, " ")).strip()


def verify_text(pdf_path, data):
    try:
        import pdfplumber
        with pdfplumber.open(pdf_path) as pdf:
            text = norm(" ".join((pg.extract_text() or "") for pg in pdf.pages))
    except ImportError:
        from pypdf import PdfReader
        text = norm(" ".join((pg.extract_text() or "") for pg in PdfReader(pdf_path).pages))
    want = []
    for sec in data["sections"]:
        for e in sec.get("entries", []):
            want += e.get("bullets", []) + e.get("lines", [])
    return [w for w in want if norm(w.replace("**", "")) not in text]


def apply_changes(data, changes):
    todo = {c["old"]: c["new"] for c in changes}
    found = set()
    for sec in data["sections"]:
        for e in sec.get("entries", []):
            if e.get("heading") in todo:
                found.add(e["heading"]); e["heading"] = todo[e["heading"]]
            for key in ("lines", "bullets"):
                new = []
                for t in e.get(key, []):
                    if t in todo:
                        found.add(t); t = todo[t]
                    new.append(t)
                if key in e:
                    e[key] = new
    missing = [o for o in todo if o not in found]
    if missing:
        print(json.dumps({"status": "REPLACE_FAILED", "not_found": missing}, indent=2))
        sys.exit(3)
    return data


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    src, out = args[0], args[1]
    data = json.load(open(src))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    if "--replace" in args:
        data = apply_changes(data, json.load(open(args[args.index("--replace") + 1])))
        json.dump(data, open(os.path.splitext(out)[0] + ".json", "w"), indent=1, ensure_ascii=False)
    target = int(args[args.index("--pages") + 1]) if "--pages" in args else int(data.get("pages", 1))
    fonts = register_fonts()

    best = None
    for size in SIZES:
        pdf, pages, shorts = build(data, size, fonts)
        if pages <= target and not shorts:
            best = (size, pdf, pages, shorts)
            break
        if pages <= target and (best is None or len(shorts) < len(best[3])):
            best = (size, pdf, pages, shorts)

    report = {"fonts": {"body": fonts[0], "headings": fonts[2]}, "target_pages": target}
    if best is None:
        lengths = sorted(((len(b), b) for s in data["sections"] for e in s.get("entries", [])
                          for b in e.get("bullets", [])), reverse=True)
        report.update(status="NEEDS_CUT", detail=f"Does not fit {target} page(s) even at {SIZES[-1]} pt.",
                      longest_bullets=list(dict.fromkeys(b for _, b in lengths))[:3])
        print(json.dumps(report, indent=2))
        sys.exit(2)

    size, pdf, pages, shorts = best
    open(out, "wb").write(pdf)
    missing = verify_text(out, data)
    png = None
    if "--png" in args:
        stem = os.path.splitext(out)[0] + "_preview"
        subprocess.run(["pdftoppm", "-png", "-r", "80", "-f", "1", "-l", "1", out, stem], check=False)
        png = next((f"{stem}{suf}" for suf in ("-1.png", "-01.png", "-001.png") if os.path.exists(f"{stem}{suf}")), None)
    report.update(status="OK" if not missing and not shorts else "CHECK", pdf=out, body_pt=size,
                  pages=pages, missing_text=missing, short_last_lines=shorts, preview_png=png)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
