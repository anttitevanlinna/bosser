#!/usr/bin/env python3
"""Build the self-contained reading artifact from the live page.

Usage: python3 scripts/training-factory/artifact_build.py [out.html]

Inlines the site CSS, strips tracking and metadata, and puts the squint
(drafts/training-factory.squint.md, between the squint markers) above the text
as the strategy for the piece. The public page itself never carries the squint.
"""
import html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "docs/cases/training-factory/index.html"
SQUINT = ROOT / "drafts/training-factory.squint.md"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/user/artifact-tf/index.html")

# Pictures shown under the squint for his pick, before they go into the text.
PROTOS = [("proto-l.html", "Redraw of the graph picture for rows 2.4 to 3.6: catch is per type, and a second feedback finds the core. Not in the text yet.")]

STYLE = """
.squint { max-width: 760px; margin: 96px auto 0; padding: 28px 32px 30px; border: 1px solid rgba(255,255,255,0.18); border-radius: 6px; background: rgba(255,255,255,0.03); }
.squint .sq-kicker { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; text-transform: uppercase; color: #ff6b35; margin: 0 0 6px; }
.squint .sq-note { font-size: 14px; line-height: 1.5; opacity: 0.7; margin: 0 0 18px; }
.squint .sq-bet { font-size: 16px; line-height: 1.5; margin: 0 0 20px; padding-left: 14px; border-left: 2px solid #ff6b35; }
.squint .sq-title { font-size: 18px; font-weight: 700; margin: 0 0 4px; }
.squint .sq-h { font-size: 15px; font-weight: 700; margin: 18px 0 4px; }
.squint ol { list-style: none; margin: 0; padding: 0; }
.squint li { display: grid; grid-template-columns: 34px 1fr; gap: 0 8px; font-size: 15px; line-height: 1.45; padding: 3px 0; }
.squint li .n { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; opacity: 0.55; padding-top: 3px; }
.squint li .pic { font-size: 12.5px; opacity: 0.6; white-space: nowrap; }
.proto-note { max-width: 760px; margin: 40px auto 12px; font-size: 14px; line-height: 1.5; opacity: 0.7; padding: 0 32px; }
@media (max-width: 768px) { .squint { margin: 80px 16px 0; padding: 20px; } .squint li .pic { white-space: normal; } }
"""


def squint_html():
    text = SQUINT.read_text()
    body = text[text.index("<!-- squint:start -->") + 21 : text.index("<!-- squint:end -->")]
    out = ['<section class="squint" aria-label="Squint: the strategy for this piece">',
           '<p class="sq-kicker">Squint · the strategy for this piece</p>',
           '<p class="sq-note">One row per paragraph. Rows first, then bodies. The text below is still edit pass three and has not been rewritten to these rows.</p>']
    open_list = False

    def close():
        nonlocal open_list
        if open_list:
            out.append("</ol>")
            open_list = False

    for line in body.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        esc = html.escape(line, quote=False)
        if line.startswith("BET:"):
            out.append('<p class="sq-bet">' + html.escape(line[4:].strip(), quote=False) + "</p>")
        elif line.startswith("## "):
            close()
            out.append('<p class="sq-h">' + esc[3:] + "</p>")
        elif line.startswith("# "):
            close()
            out.append('<p class="sq-title">' + esc[2:] + "</p>")
        else:
            m = re.match(r"([\d.]+)\s+(.*)", esc)
            n, rest = m.group(1), m.group(2)
            rest = re.sub(r"\s*\[(.*?)\]", r' <span class="pic">[\1]</span>', rest)
            if not open_list:
                out.append("<ol>")
                open_list = True
            out.append(f'<li><span class="n">{n}</span><span>{rest}</span></li>')
    close()
    out.append("</section>")
    return "\n".join(out)


def main():
    s = PAGE.read_text()
    css = (ROOT / "docs/training/style.css").read_text() + "\n" + (ROOT / "docs/site.css").read_text() + STYLE
    first = True
    for link in re.findall(r'<link[^>]*rel="stylesheet"[^>]*>', s):
        if "style.css" in link or "site.css" in link:
            s = s.replace(link, "<style>" + css + "</style>" if first else "", 1)
            first = False
    s = re.sub(r'<link[^>]*rel="(icon|canonical|alternate)"[^>]*>\s*', "", s)
    s = re.sub(r'<meta[^>]*(property="og:|name="twitter:|name="geo\.|name="ICBM")[^>]*>\s*', "", s)
    s = re.sub(r"<script[^>]*umami[^>]*>\s*</script>\s*", "", s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", s, flags=re.S)
    s = re.sub(r"<title>.*?</title>", "<title>This is how a training factory works (draft for reading)</title>", s, flags=re.S)
    s = s.replace('href="../../', 'href="https://bosser.consulting/')
    marker = '<header class="case-hero">'
    assert s.count(marker) == 1
    protos = ""
    for name, note in PROTOS:
        f = ROOT / "scripts/training-factory/figures" / name
        if f.exists():
            protos += '<p class="proto-note">' + html.escape(note, quote=False) + "</p>\n" + f.read_text()
    s = s.replace(marker, squint_html() + "\n" + protos + "        " + marker)
    OUT.write_text(s)
    print(OUT, len(s))


if __name__ == "__main__":
    main()
