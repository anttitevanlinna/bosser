#!/usr/bin/env python3
"""Turn a writer's fragment into the paper page.
Usage: page_from_fragment.py drafts/variants/NAME.fragment.html  -> drafts/variants/NAME.html

Fragment vocabulary (inside <article>):
  <h1>title</h1>, first <p> = lede, <h2>section heading</h2>, <p>paragraph</p>,
  <p class="latch">one standalone line the eye can catch</p>, <blockquote>a quote set apart</blockquote>,
  <ul><li>short item</li></ul>,
  figure markers on their own line: <!-- [FIGURE 1] --> the graph, <!-- [SIGNAL] --> the signal figure, <!-- [GRAPH] --> the graph without the checks, <!-- [FEEDBACK] --> the same graph with the checks,
  <!-- [PIC name] --> a small picture from figures/pic-<name>.html (a labelled placeholder if not drawn yet)."""
import os, re, sys
ROOT = "/home/user/bosser"
FIGS = os.path.join(ROOT, "scripts/training-factory/figures")
shell = open(os.path.join(ROOT, "drafts/variants/tf-M.html")).read()
head = shell[:shell.index("            <h1>")].replace(" — ", " | ")
head = head.replace("Can AI be controlled? The training factory |", "This is how a training factory works |").replace("AI can be controlled: the training factory |", "This is how a training factory works |")
STYLE = """    <style>
    .case-story p.latch { font-size: 1.5rem; line-height: 1.3; font-weight: 600; color: #fff; border-left: 3px solid #ff6b35; padding-left: 18px; margin: 30px 0; max-width: 680px; }
    .case-story blockquote { font-size: 1.25rem; line-height: 1.45; font-style: italic; color: #e6e6e6; border-left: 3px solid #555; padding-left: 18px; margin: 26px 0; max-width: 680px; }
    .case-story ul { margin: 0 0 24px 1.3em; padding: 0; max-width: 680px; list-style: disc; }
    .case-story ul li::marker { color: #ff6b35; }
    .case-story ul li { margin: 0 0 8px; line-height: 1.6; color: #b3b3b3; }
    .paper-figure.small { max-width: 700px; margin: 8px auto 36px; }
    .paper-figure.small svg { min-width: 0; }
    .case-close { text-align: left; margin: 48px 0 0; }
    .case-story a.cta-button, .case-story a.cta-button:hover { color: #ffffff; text-decoration: none; }
    </style>
"""
head = head.replace("</head>", STYLE + "</head>", 1)
head = head.replace('I built a training factory to prove that AI can be controlled. How an agent system goes from strategy to correct details, and the work that still goes in. Antti Tevanlinna, Helsinki.', 'My training factory creates quality, insight and amplification. How I control the LLM enough and still have the LLM create with me. Antti Tevanlinna, Helsinki.')
foot = shell[shell.index('    <footer class="cur-footer">'):]


def fig(marker):
    if marker == "FIGURE 1":
        return open(os.path.join(FIGS, "fig1.html")).read().rstrip("\n")
    if marker == "GRAPH":
        return open(os.path.join(FIGS, "graph-plain.html")).read().rstrip("\n")
    if marker == "FEEDBACK":
        return open(os.path.join(FIGS, "proto-l.html")).read().rstrip("\n")
    if marker == "SIGNAL":
        return open(os.path.join(FIGS, "proto-g.html")).read().rstrip("\n")
    name = marker.split(" ", 1)[1].strip() if " " in marker else "s1"
    p = os.path.join(FIGS, f"pic-{name}.html")
    if os.path.exists(p):
        return open(p).read().rstrip("\n")
    return f'        <figure class="paper-figure small"><div style="border:1px dashed #666;padding:28px;color:#888;font-family:monospace">[picture: {name}]</div></figure>'


def typo(text):
    text = text.replace("'", "’")
    text = re.sub(r'(^|[\s(>])"', r'\1“', text)
    return text.replace('"', '”')


src = open(sys.argv[1]).read()
h1 = re.search(r"<h1>(.*?)</h1>", src).group(1)
body = src[src.index("</h1>") + 5:src.index("</article>")]
items = re.findall(r'<(h2|p|blockquote|ul)( class="[a-z]+")?>(.*?)</\1>|<!-- \[(.*?)\] -->', body, re.S)
lede = items[0][2]
out = [f"            <h1>{typo(h1)}</h1>", f'            <p class="case-lede">{typo(lede)}</p>',
       '            <p class="case-byline">Antti Tevanlinna</p>', "        </header>"]
opened = False
for tag, cls, text, marker in items[1:]:
    if marker:
        if opened:
            out.append("        </section>"); opened = False
        out.append(fig(marker))
        continue
    if tag == "h2":
        if opened:
            out.append("        </section>")
        out.append('        <section class="case-story">'); opened = True
        out.append(f"            <h2>{typo(text)}</h2>")
        continue
    if not opened:
        out.append('        <section class="case-story">'); opened = True
    if tag == "ul":
        lis = re.findall(r"<li>(.*?)</li>", text, re.S)
        out.append("            <ul>\n" + "\n".join(f"                <li>{typo(li.strip())}</li>" for li in lis) + "\n            </ul>")
    else:
        out.append(f"            <{tag}{cls}>{typo(text.strip())}</{tag}>")
if opened:
    out.append("        </section>")
out.append('        <section class="case-story case-close">\n            <a class="cta-button" href="../../#contact">Talk to Antti</a>\n        </section>')
out.append('        <aside class="case-source" style="margin-top:56px">\n            <p>The factory is one repository, <a href="https://github.com/anttitevanlinna/agents-102">open to read</a>.</p>\n        </aside>')
path = sys.argv[1].replace(".fragment.html", ".html")
open(path, "w").write(head + "\n".join(out) + "\n" + foot)
print(path)
