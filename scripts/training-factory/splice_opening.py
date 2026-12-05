#!/usr/bin/env python3
"""Splice a new opening into the current paper text, build the page and run the share check.
Usage: splice_opening.py drafts/variants/r1-NAME.opening.html
The opening file holds everything that goes between the lede and Figure 1 (h2, p, p.latch, blockquote, ul, a PIC marker).
Writes drafts/variants/r1-NAME.fragment.html and drafts/variants/r1-NAME.html, prints word count of the opening and the check."""
import os, re, subprocess, sys
ROOT = "/home/user/bosser"
base = open(os.path.join(ROOT, "drafts/variants/g3-c-tight.fragment.html")).read()
new = open(sys.argv[1]).read().strip()
lede_end = base.index("</p>", base.index("</h1>")) + 4
fig_at = base.index("<!-- [FIGURE 1] -->")
frag = base[:lede_end] + "\n" + new + "\n" + base[fig_at:]
out = sys.argv[1].replace(".opening.html", ".fragment.html")
open(out, "w").write(frag)
n = len(re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->", " ", new)).split())
old = len(re.sub(r"<[^>]+>", " ", base[lede_end:fig_at]).split())
print(f"opening: {n} words (was {old})")
subprocess.run(["python3", os.path.join(ROOT, "scripts/training-factory/page_from_fragment.py"), out])
subprocess.run(["python3", os.path.join(ROOT, "scripts/training-factory/check_paper.py"), "--show", out.replace(".fragment.html", ".html")])
