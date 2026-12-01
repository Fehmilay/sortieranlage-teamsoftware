"""Einfache Markdown -> HTML -> PDF-Umwandlung (nur Standardbibliothek + Chrome headless).
Aufruf: python werkzeuge/md_pdf.py <datei.md> <ziel.pdf>
Unterstützt: Überschriften, Absätze, **fett**, `code`, [Links](url), Listen (- und 1.), Tabellen, ```Code```, ---.
"""
import html, os, re, subprocess, sys, tempfile

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CSS = """
@page { size: A4; margin: 14mm 12mm; }
body { font-family: Segoe UI, Arial, sans-serif; font-size: 10pt; color: #1b2430; line-height: 1.4; }
h1 { font-size: 17pt; color: #14213D; border-bottom: 2px solid #B4540F; padding-bottom: 4px; }
h2 { font-size: 13pt; color: #14213D; margin-top: 18px; border-bottom: 1px solid #ddd; padding-bottom: 2px; }
h3 { font-size: 11pt; color: #14213D; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9c9c9; padding: 3px 5px; vertical-align: top; text-align: left; font-size: 9pt; }
th { background: #ECE8DD; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: #f3f1ec; padding: 0 2px; }
pre { background: #f3f1ec; padding: 6px 8px; white-space: pre-wrap; font-size: 8.8pt; }
pre code { background: none; padding: 0; }
a { color: #0b5cad; }
hr { border: none; border-top: 1px solid #ccc; }
"""

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"(?<![\"'>])(https?://[^\s<)]+)", r'<a href="\1">\1</a>', t)
    return t

def umwandeln(md):
    zeilen = md.splitlines()
    out, i, absatz = [], 0, []
    def absatz_schliessen():
        if absatz:
            out.append("<p>" + "<br>".join(inline(z) for z in absatz) + "</p>")
            absatz.clear()
    while i < len(zeilen):
        z = zeilen[i]
        s = z.strip()
        if s.startswith("```"):
            absatz_schliessen(); i += 1; code = []
            while i < len(zeilen) and not zeilen[i].strip().startswith("```"):
                code.append(zeilen[i]); i += 1
            out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>"); i += 1; continue
        if not s:
            absatz_schliessen(); i += 1; continue
        m = re.match(r"(#{1,6})\s+(.*)", s)
        if m:
            absatz_schliessen(); n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); i += 1; continue
        if s == "---":
            absatz_schliessen(); out.append("<hr>"); i += 1; continue
        if s.startswith("|"):
            absatz_schliessen(); rows = []
            while i < len(zeilen) and zeilen[i].strip().startswith("|"):
                rows.append(zeilen[i].strip()); i += 1
            zellen = lambda r: [c.strip() for c in r.strip("|").split("|")]
            t = ["<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in zellen(rows[0])) + "</tr>"]
            for r in rows[2:]:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in zellen(r)) + "</tr>")
            out.append("".join(t) + "</table>"); continue
        if re.match(r"(-|\d+\.)\s+", s):
            absatz_schliessen(); geordnet = bool(re.match(r"\d+\.", s)); punkte = []
            while i < len(zeilen) and zeilen[i].strip():
                zz = zeilen[i].strip()
                m2 = re.match(r"(-|\d+\.)\s+(.*)", zz)
                if m2: punkte.append(m2.group(2))
                elif punkte: punkte[-1] += " " + zz
                i += 1
            tag = "ol" if geordnet else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(p)}</li>" for p in punkte) + f"</{tag}>"); continue
        absatz.append(s); i += 1
    absatz_schliessen()
    return "\n".join(out)

def main(quelle, ziel):
    with open(quelle, encoding="utf-8") as f:
        body = umwandeln(f.read())
    titel = os.path.splitext(os.path.basename(quelle))[0]
    doc = f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{titel}</title><style>{CSS}</style></head><body>{body}</body></html>'
    tmp = os.path.join(tempfile.gettempdir(), titel + "_druck.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(doc)
    ziel = os.path.abspath(ziel)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={ziel}", "file:///" + tmp.replace("\\", "/")], check=True, timeout=120,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("PDF:", ziel, os.path.getsize(ziel), "Bytes")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
