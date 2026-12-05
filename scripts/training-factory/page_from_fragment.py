#!/usr/bin/env python3
"""Turn a writer's fragment (article with h1, lede p, h2, p, figure markers as comments) into the paper page.
Usage: page_from_fragment.py drafts/variants/g3-c.fragment.html  -> drafts/variants/g3-c.html
Markers: <!-- [FIGURE 1] --> = the graph (figures/fig1.html), <!-- [SIGNAL] --> = the signal (figures/proto-g.html)."""
import os, re, sys
ROOT = "/home/user/bosser"
shell = open(os.path.join(ROOT, "drafts/variants/tf-M.html")).read()
head = shell[:shell.index("            <h1>")].replace(" — ", " | ")
head = head.replace("Can AI be controlled? The training factory |", "This is how a training factory works |").replace("AI can be controlled: the training factory |", "This is how a training factory works |")
foot = shell[shell.index('    <footer class="cur-footer">'):]
FIG = {"FIGURE 1": open(os.path.join(ROOT, "scripts/training-factory/figures/fig1.html")).read().rstrip("\n"),
       "SIGNAL": open(os.path.join(ROOT, "scripts/training-factory/figures/proto-g.html")).read().rstrip("\n")}


def typo(text):
    text = text.replace("'", "’")
    text = re.sub(r'(^|[\s(])"', r'\1“', text)
    return text.replace('"', '”')


src = open(sys.argv[1]).read()
h1 = re.search(r"<h1>(.*?)</h1>", src).group(1)
body = src[src.index("</h1>") + 5:src.index("</article>")]
items = re.findall(r"<(h2|p)>(.*?)</\1>|<!-- \[(.*?)\] -->", body, re.S)
lede = items[0][1]
h2s = [i for i, it in enumerate(items) if it[0] == "h2"]
out = [f"            <h1>{typo(h1)}</h1>", f'            <p class="case-lede">{typo(lede)}</p>',
       '            <p class="case-byline">Antti Tevanlinna</p>', "        </header>"]
opened = False
for i, (tag, text, marker) in enumerate(items[1:], 1):
    if marker:
        if opened:
            out.append("        </section>"); opened = False
        out.append(FIG[marker])
    elif tag == "h2":
        if opened:
            out.append("        </section>")
        out.append(f'        <section class="{"cur-final" if i == h2s[-1] else "case-story"}">'); opened = True
        out.append(f"            <h2>{typo(text)}</h2>")
    else:
        if not opened:
            out.append('        <section class="case-story">'); opened = True
        out.append(f"            <p>{typo(text)}</p>")
out.append('            <a class="cta-button" href="mailto:antti@bosser.consulting?subject=Training%20factory">Talk to Antti</a>')
out.append("        </section>")
out.append('        <aside class="case-source" style="margin-top:56px">\n            <p>The factory is one repository, <a href="https://github.com/anttitevanlinna/agents-102">open to read</a>.</p>\n        </aside>')
path = sys.argv[1].replace(".fragment.html", ".html")
open(path, "w").write(head + "\n".join(out) + "\n" + foot)
print(path)
