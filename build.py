"""Build the book: python build.py

Reads book/*.md and data/*.json. Writes dist/ (PDF, EPUB, web page, one Markdown file, plain text,
templates zip, checksums) and refreshes llms.txt. Stops if it finds anything shaped like a secret.

Needs Python 3.9+, `pip install -r requirements.txt`, and Chrome, Edge, or Chromium for the PDF.
Set CHROME to the browser's path if it is not found. `python build.py --check` only runs the checks.
"""
import glob
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET
import zipfile

import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
TITLE, AUTHOR, NAME = "Tactical Tool Belt", "Phil M Spin", "tactical-tool-belt"
VERSION = "2.0.0"
DATE = "2026-12-12"
LICENSE = "CC BY-SA 4.0"
PARTS = {"000": "Start Here", "001": "The Original Tool Belt", "077": "Finishing the First Edition",
         "079": "Working With AI", "900": "Closing", "A": "Appendices"}

SECRETS = re.compile(
    r"sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{50,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}"
    r"|xox[baprs]-[\w-]{10,}|[sr]k_live_\w{10,}|whsec_\w{10,}|eyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{10,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|(?i:password|secret|token|api_?key)\s*[=:]\s*[\"']?(?=[^\s\"']*\d)[A-Za-z0-9_/+-]{16,}")
EMAIL = re.compile(r"[\w.+-]+@([\w-]+\.[a-z]{2,}(?:\.[a-z]{2,})?)\b")
SAFE_DOMAINS = {"example.com", "contoso.com", "company.com", "yourcompany.com", "xyzcompany.com"}  # made-up addresses in the book's own examples
LOCAL = re.compile(r"[A-Z]:\\Users\\(?!you\b|<you>|[Nn]ew[Uu]sers\.csv)\w+|(?<![\w.])/(?:home|Users)/(?!you\b)[a-z]\w+/")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def problems(text):
    found = [m[0][:4] + "[masked]" for m in SECRETS.finditer(text)]
    found += [m[0] for m in EMAIL.finditer(text) if m[1].lower() not in SAFE_DOMAINS]
    return found + [m[0] for m in LOCAL.finditer(text)]


def scan():
    """Every text file that would be shared, outside .git, dist, and the private import folder."""
    bad = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git", "dist", "_import", "__pycache__", ".venv"}]
        for name in files:
            path = os.path.join(base, name)
            if path != os.path.abspath(__file__):
                bad += [f"{os.path.relpath(path, ROOT)}: {p}" for p in problems(read(path))]
    return bad


# ---------------------------------------------------------------- chapters
def slugify(text, _sep="-"):
    return re.sub(r"[^a-z0-9]+", "-", html.unescape(re.sub(r"<[^>]+>", "", text)).lower()).strip("-") or "section"


def cell(text):
    return str(text).replace("|", "\\|").replace("<", "&lt;")


def appendices():
    tools = json.loads(read(os.path.join(ROOT, "data", "tools.json")))
    repos = json.loads(read(os.path.join(ROOT, "data", "repos.json")))
    nt = sum(len(c["tools"]) for c in tools["categories"])
    nr = sum(len(c["repos"]) for c in repos["categories"])
    a = [f"# Appendix A: {nt} Tools by Job",
         f"Kept at <{tools['source']}> and last checked on {tools['checked']}. A star marks a tool Vipelex uses. "
         "Tags show the price type on that date. Check current prices before you commit. No vendor paid to be here."]
    for c in tools["categories"]:
        a += [f"## {c['name']}", "\n".join(
            f"- {'★ ' if t['used_by_vipelex'] else ''}[{t['name']}]({t['url']}) ({', '.join(t['tags'])}). {cell(t['note'])}"
            for t in c["tools"])]
    b = [f"# Appendix B: {nr} Open Source Projects by Job",
         f"Kept at <{repos['source']}> and last checked against GitHub on {repos['checked']}. A star marks a good place to start. "
         "Being listed is not a promise of safety. Run the check in chapter 82 before you install anything."]
    for c in repos["categories"]:
        b += [f"## {c['name']}", "\n".join(
            f"- {'★ ' if r['start_here'] else ''}[{r['repo']}]({r['url']}). {cell(r['note'])}" for r in c["repos"])]
    return [("A-tools", "\n\n".join(a) + "\n"), ("B-repos", "\n\n".join(b) + "\n")]


def sources(chapters):
    """Appendix C: every web address the chapters cite, once, under the first chapter that uses it."""
    out, seen = ["# Appendix C: All Web Sources", "Every web address cited in the chapters, listed under the first chapter that uses it. "
                 "Links in the original chapters were checked in December 2026. Government and bank sites often block automated checks, "
                 "so open those yourself."], set()
    for _, md in chapters:
        plain = re.sub(r"```.*?```", "", md, flags=re.S)
        urls = [u for u in re.findall(r"<(https?://[^>\s]+)>", plain) if u not in seen and not seen.add(u)]
        if urls:
            out += ["## " + re.match(r"# (.*)", md)[1], "\n".join(f"- <{u}>" for u in urls)]
    return "C-sources", "\n\n".join(out) + "\n"


def load():
    chapters = [(os.path.basename(p)[:-3], read(p)) for p in sorted(glob.glob(os.path.join(ROOT, "book", "*.md")))]
    numbers = [int(m[1]) for _, md in chapters if (m := re.match(r"# Chapter (\d+): ", md))]
    assert numbers == list(range(1, len(numbers) + 1)), f"chapter numbers have a gap or repeat: {numbers}"
    return chapters + appendices() + [sources(chapters)]


def topics(md):
    """What a chapter covers, for llms.txt: its first few headings."""
    heads, skip = [], re.compile(r"(?i)(introduction|table of contents|sources|contents|overview|part \w+|chapter .*)$")
    for h in re.findall(r"^##+ (.*)$", md, re.M):
        h = re.sub(r"^(\d+\.|[IVX]+\.|Section \d+:|Part \w+:) *|[*_`]|:$", "", h).strip()
        if h and not skip.match(h) and h.lower() not in (x.lower() for x in heads):
            heads.append(h.capitalize() if h.isupper() else h)
    return "; ".join(heads[:7]) or "one short chapter"


def llms(chapters):
    lines = [f"# {TITLE}", "", f"> A free, open source reference by {AUTHOR}: tools, checklists, and plain facts for starting and running a "
             "business, managing money, working with AI, and everyday life. One Markdown file per chapter.", "",
             "General information, not professional advice. Open only the chapters a question needs, name the chapter you used, "
             "and check prices, laws, and screens against the official source.", "", "## Chapters", ""]
    for name, md in chapters:
        if not name[0].isalpha():
            lines.append(f"- [{re.match(r'# (.*)', md)[1]}](book/{name}.md): {topics(md)}")
    lines += ["", "## Data", "", "- [Tools](data/tools.json): tools by job, with price type and a one-line note",
              "- [Open source projects](data/repos.json): GitHub projects by job, with a one-line note", "", "## Templates", "",
              "- [Templates](templates/README.md): checklists, AI instructions, skills, memory notes, and scheduled routines", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------- formats
CSS = """
body{font-family:Georgia,'Times New Roman',serif;overflow-wrap:break-word;line-height:1.5;color:#1c1c1c}
h1,h2,h3{font-family:'Segoe UI',Arial,Helvetica,sans-serif;line-height:1.25;color:#14263d}
h1{font-size:1.9em;margin:0 0 .8em} h2{font-size:1.25em;margin:1.5em 0 .4em} h3{font-size:1.05em;margin:1.2em 0 .3em}
h2,h3{break-after:avoid;page-break-after:avoid} p{margin:.6em 0} li{margin:.2em 0}
a{color:#1d4f8a} blockquote{margin:1em 0;padding:.5em 1em;border-left:4px solid #b8862b;background:#faf6ec}
table{border-collapse:collapse;width:100%;margin:1em 0;font-size:.9em} th,td{border:1px solid #c9ced6;padding:.35em .5em;text-align:left;vertical-align:top}
th{background:#eef1f5;font-family:'Segoe UI',Arial,sans-serif} tr{break-inside:avoid}
pre{background:#f4f5f7;border:1px solid #dfe3e8;padding:.7em;white-space:pre-wrap;overflow-wrap:anywhere;font-size:.82em}
code{font-family:Consolas,Menlo,monospace;font-size:.92em} pre code{font-size:1em} a,td{overflow-wrap:anywhere}
hr{border:0;border-top:1px solid #c9ced6;margin:1.5em 0}
"""
PRINT_CSS = """
@page{size:7in 10in;margin:.8in .75in .85in;@bottom-center{content:counter(page);font:9pt Georgia,serif;color:#555}}
@page cover{margin:0;@bottom-center{content:none}}
body{font-size:10pt;margin:0} .chapter,.toc,.part{break-before:page}
.cover{page:cover;height:10in;box-sizing:border-box;padding:1.6in .8in;background:#14263d;color:#fff;display:flex;flex-direction:column}
.cover h1{color:#fff;font-size:40pt;margin:0 0 .3in} .cover p{font-size:13pt;margin:0 0 .12in} .cover .rule{width:1.2in;border-top:4px solid #d4a640;margin:0 0 .35in}
.cover .foot{margin-top:auto;font-size:10pt;color:#cfd8e3} .part{height:7in;display:flex;align-items:center} .part p{font:700 24pt 'Segoe UI',Arial,sans-serif;color:#14263d}
.toc ul{list-style:none;padding:0} .toc li{margin:.28em 0} .toc .p{margin-top:1em;font:700 1em 'Segoe UI',Arial,sans-serif} .toc a{color:#1c1c1c;text-decoration:none}
a{text-decoration:none}
/* one table wider than the page would make Chrome shrink the whole book, so wide tables get fixed columns */
table:has(th:nth-child(6)){table-layout:fixed;font-size:.68em} table:has(th:nth-child(6)) :is(th,td){padding:.3em;hyphens:auto;overflow-wrap:anywhere}
"""
WEB_CSS = """
body{margin:0;background:#fff} main{max-width:46rem;margin:0 auto;padding:1.5rem 1.2rem 5rem} .chapter{border-top:1px solid #dfe3e8;padding-top:2.5rem;margin-top:3rem}
.cover .rule{width:5rem;border-top:4px solid #d4a640;margin:0 0 1rem} .toc ul{list-style:none;padding:0} .toc .p{margin-top:1em;font-weight:700} .toc li{margin:.35em 0}
.skip{position:absolute;left:-999px} .skip:focus{left:1rem;top:1rem;background:#fff;padding:.5rem} .top{display:inline-block;margin-top:1.5rem;font-size:.9rem} .part{display:none} table{display:block;overflow-x:auto}
@media(prefers-color-scheme:dark){body{background:#14181e;color:#e4e7eb}h1,h2,h3{color:#f0f3f7}a{color:#8fbcf2}th{background:#232a33}th,td{border-color:#3a434f}
pre{background:#1d232b;border-color:#3a434f}blockquote{background:#26241c}.chapter{border-color:#3a434f}}
"""


def to_html(md, prefix):
    """Chapter HTML with ids that stay unique when all chapters share one page."""
    conv = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"], output_format="xhtml",
                             extension_configs={"toc": {"slugify": lambda v, s: prefix + "-" + slugify(v)}})
    return re.sub(r"&(?!(?:amp|lt|gt|quot|#\d+|#x[0-9a-fA-F]+);)", "&amp;", conv.convert(md))


def part_of(name):
    return PARTS.get("A" if name == "A-tools" else name[:3])


def page(chapters, css, title_tag):
    toc, body, last = [], [], None
    for name, md in chapters:
        part = part_of(name)
        if part and part != last:
            last = part
            toc.append(f'<li class="p">{part}</li>')
            if title_tag == "print":
                body.append(f'<section class="part"><p>{part}</p></section>')
        head = html.escape(re.match(r"# (.*)", md)[1], quote=False)
        toc.append(f'<li><a href="#c-{name}">{head}</a></li>')
        back = "" if title_tag == "print" else '\n<a class="top" href="#contents">Back to contents</a>'
        body.append(f'<section class="chapter" id="c-{name}">\n{to_html(md, name)}{back}\n</section>')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title><meta name="author" content="{AUTHOR}"><meta name="description" content="Free, open source reference: tools, checklists, and plain facts for business, money, AI, and life.">
<style>{CSS}{css}</style></head><body>
{'' if title_tag == 'print' else '<a class="skip" href="#contents">Skip to contents</a>'}
<main><header class="cover"><h1>{TITLE}</h1><div class="rule"></div><p>By {AUTHOR}</p><p>The open source edition</p>
<p class="foot">Version {VERSION}, {DATE}. Text {LICENSE}. Templates and scripts MIT.</p></header>
<nav class="toc" id="contents"><h1>Contents</h1><ul>{''.join(toc)}</ul></nav>
{''.join(body)}</main></body></html>"""


def build_pdf(chapters, out):
    names = [os.environ.get("CHROME"), shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chrome"),
             r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    chrome = next((n for n in names if n and os.path.exists(n)), None)
    if not chrome:
        print("PDF skipped: no Chrome, Edge, or Chromium found. Set CHROME to its path.")
        return
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        src = os.path.join(tmp, "book.html")
        write(src, page(chapters, PRINT_CSS, "print"))
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={os.path.join(tmp, 'p')}",
                        "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={out}",
                        "file:///" + src.replace("\\", "/")], check=True, timeout=900, stderr=subprocess.DEVNULL)
    assert os.path.getsize(out) > 500_000, "PDF looks too small"


def build_epub(chapters, out):
    uid = uuid.uuid5(uuid.NAMESPACE_URL, f"{NAME}-{VERSION}")
    wrap = lambda title, body: (
        '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
        'xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><meta charset="utf-8"/>'
        f'<title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"/></head><body>{body}</body></html>')
    docs = {"title.xhtml": wrap(TITLE, f"<h1>{TITLE}</h1><p>By {AUTHOR}</p><p>The open source edition, version {VERSION}, {DATE}.</p>"
                                       f"<p>Text {LICENSE}. Templates and scripts MIT.</p>")}
    nav, items, last = "", "", None
    for name, md in chapters:
        head = html.escape(re.match(r"# (.*)", md)[1], quote=False)
        docs[f"c-{name}.xhtml"] = wrap(re.match(r"# (.*)", md)[1], to_html(md, "s"))
        if part_of(name) and part_of(name) != last:
            last = part_of(name)
            nav += ("</ol></li>" if nav else "") + f"<li><span>{last}</span><ol>"
        nav += f'<li><a href="c-{name}.xhtml">{head}</a></li>'
    docs["nav.xhtml"] = wrap("Contents", f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>{nav}</ol></li></ol></nav>')
    for name, doc in docs.items():
        ET.fromstring(re.sub(r"<!DOCTYPE html>", "", doc).encode("utf-8"))  # raises if a reader would choke on it
    for i, name in enumerate(docs):
        items += f'<item id="i{i}" href="{name}" media-type="application/xhtml+xml"{" properties=%snav%s" % (chr(34), chr(34)) if name == "nav.xhtml" else ""}/>'
    order = [0, len(docs) - 1, *range(1, len(docs) - 1)]  # title, contents, chapters
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:uuid:{uid}</dc:identifier><dc:title>{TITLE}</dc:title>
<dc:creator>{AUTHOR}</dc:creator><dc:language>en</dc:language><dc:publisher>Vipelex LLC</dc:publisher><dc:date>{DATE}</dc:date>
<dc:rights>Text licensed {LICENSE}</dc:rights><meta property="dcterms:modified">{DATE}T00:00:00Z</meta></metadata>
<manifest><item id="css" href="style.css" media-type="text/css"/>{items}</manifest>
<spine>{''.join(f'<itemref idref="i{i}"/>' for i in order)}</spine></package>"""
    ET.fromstring(opf.encode("utf-8"))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip")  # must be first and uncompressed
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                   '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        z.writestr("OEBPS/content.opf", opf)
        z.writestr("OEBPS/style.css", CSS)
        for name, doc in docs.items():
            z.writestr("OEBPS/" + name, doc)


def plain(md):
    text = re.sub(r"\[([^\]]+)\]\((https?:[^)]+)\)", r"\1 (\2)", md)
    text = re.sub(r"<(https?://[^>]+)>", r"\1", text)
    text = re.sub(r"^#+ (.*)$", lambda m: m[1].upper() if m[0].startswith("# ") else m[1], text, flags=re.M)
    return html.unescape(re.sub(r"\*\*|^```\w*$|^\|[-|]+\|\n", "", text, flags=re.M))


def self_test():
    assert problems("key = sk-" + "a1B2" * 8) and problems("token: " + "ab12" * 6) and problems("x@gmail.com")
    assert problems("C:" + r"\Users\somebody\file") and problems("AKIA" + "A1" * 8)
    assert not problems(r"password: [your password] user@contoso.com C:\Users\you\Work api key in an environment variable")


def main():
    self_test()
    bad = scan()
    if bad:
        sys.exit("Stopped. These look like secrets, private paths, or real email addresses:\n  " + "\n  ".join(bad))
    chapters = load()
    missing = [f"{n}: {t}" for n, md in chapters[:-3] for t in re.findall(r"`((?:templates|data)/[^`\s]*)`", md)
               if not os.path.exists(os.path.join(ROOT, t))]
    assert not missing, f"the book points at files that do not exist: {missing}"
    write(os.path.join(ROOT, "llms.txt"), llms(chapters))
    words = sum(len(md.split()) for _, md in chapters)
    print(f"checks passed: {len(chapters)} sections, {words:,} words")
    if "--check" in sys.argv:
        return
    os.makedirs(DIST, exist_ok=True)
    path = lambda ext: os.path.join(DIST, f"{NAME}.{ext}")
    full = f"# {TITLE}\n\nBy {AUTHOR}. Open source edition {VERSION}, {DATE}. Text {LICENSE}.\n\n" + "\n\n".join(md for _, md in chapters)
    write(path("md"), full)
    write(path("txt"), plain(full))
    write(path("html"), page(chapters, WEB_CSS, "web"))
    build_epub(chapters, path("epub"))
    build_pdf(chapters, path("pdf"))
    with zipfile.ZipFile(os.path.join(DIST, "templates.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(glob.glob(os.path.join(ROOT, "templates", "**", "*"), recursive=True)):
            if os.path.isfile(f):
                z.write(f, os.path.relpath(f, ROOT))
    sums = ""
    for f in sorted(os.listdir(DIST)):
        if f != "SHA256SUMS.txt":
            with open(os.path.join(DIST, f), "rb") as fh:
                sums += f"{hashlib.sha256(fh.read()).hexdigest()}  {f}\n"
            print(f"  {f}  {os.path.getsize(os.path.join(DIST, f)) / 1e6:.2f} MB")
    write(os.path.join(DIST, "SHA256SUMS.txt"), sums)


if __name__ == "__main__":
    main()
