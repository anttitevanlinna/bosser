#!/usr/bin/env python3
"""Checks that block a paper variant before any judge sees it.

1. Share of Antti's own text: a word counts as his when it sits inside a run of
   N or more consecutive words that appears in his sources (so sliced and
   recombined sentences count, new prose does not).
2. Banned shapes: lines his own rules and the judges keep flagging.

Usage: check_paper.py [--min 90] [--show] file.html [file.html ...]
Exit code 1 if any file fails.
"""
import glob
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A102 = os.environ.get("AGENTS102", "/home/user/anttitevanlinna/agents-102/curriculum")
N = 5


def page_text(path):
    s = open(path, errors="ignore").read()
    if path.endswith(".html"):
        s = re.sub(r"<svg.*?</svg>|<script.*?</script>|<style.*?</style>|<footer.*?</footer>", " ", s, flags=re.S)
        i = s.find("<h1")
        s = s[i:] if i > 0 else s
        s = re.sub(r"<a class=\"cta-button\".*?</a>", " ", s, flags=re.S)
        s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return s


def words(t):
    t = t.lower().replace("’", "'").replace("‘", "'").replace("!=", " is not ")
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t)


def sources():
    out = {}
    out["spoken and messages"] = [os.path.join(ROOT, "drafts/training-factory.transcript.md")]
    out["articles"] = glob.glob(os.path.join(ROOT, "docs/articles/*.html"))
    out["signed factory text"] = [os.path.join(A102, "lectures/story-of-module-6.md")]
    out["his theory plan"] = [os.path.join(os.path.dirname(A102), "theory-plan.md")]
    out["card quotes"] = [os.path.join(A102, "taste-notes.md"),
                          os.path.join(A102, "self-study-signals/friction/2026-04-21-teacher-fake-demo-caught.md")]
    return out


def grams(ws):
    return {tuple(ws[i:i + N]) for i in range(len(ws) - N + 1)}


def load():
    table = {}
    for name, paths in sources().items():
        g = set()
        for p in paths:
            if not os.path.exists(p):
                continue
            t = page_text(p) if p.endswith(".html") else open(p, errors="ignore").read()
            if name == "card quotes":
                t = " . ".join(re.findall(r"\*\"(.+?)\"\*|\*“(.+?)”\*", t) and
                               [a or b for a, b in re.findall(r"\*\"(.+?)\"\*|\*“(.+?)”\*", t)])
            g |= grams(words(t))
        table[name] = g
    return table


BANNED = [
    (r"thin air", 1, "more than one 'thin air'"),
    (r"There is a piece missing", 0, "drafting note"),
    (r"always knew", 0, "'always knew' takes the change back"),
    (r"put in the hours|You will train your brain|you can do the work", 0, "pep talk"),
    (r"business agents revolution", 0, "prediction with nothing behind it"),
    (r"\bYou know how to \w+\. You know how to \w+\. You know how to", 1, "three-phrase closer (allowed once, as evidence)"),
    (r"—", 0, "em-dash"),
    (r"\bNA\b|telecom|WithSecure", 0, "customer or employer named"),
]


def check(path, table, minimum, show):
    ws = words(page_text(path))
    owner = [None] * len(ws)
    for name, g in table.items():
        for i in range(len(ws) - N + 1):
            if tuple(ws[i:i + N]) in g:
                for j in range(i, i + N):
                    owner[j] = owner[j] or name
    total = len(ws)
    by = {}
    for o in owner:
        by[o] = by.get(o, 0) + 1
    his = total - by.get(None, 0)
    share = round(100 * his / max(total, 1))
    raw = open(path, errors="ignore").read()
    body = page_text(path)
    problems = []
    for pat, allowed, why in BANNED:
        n = len(re.findall(pat, body))
        if n > allowed:
            problems.append(f"{why} ({n}x)")
    ok = share >= minimum and not problems
    parts = ", ".join(f"{k} {round(100 * v / total)}%" for k, v in by.items() if k)
    print(f"{'PASS' if ok else 'FAIL'} {os.path.basename(path)}: {total} words, his text {share}% ({parts})"
          + (f"; shapes: {'; '.join(problems)}" if problems else ""))
    if show:
        run = []
        for w, o in zip(ws, owner):
            if o is None:
                run.append(w)
            elif run:
                if len(run) > 2:
                    print("   not his:", " ".join(run))
                run = []
        if len(run) > 2:
            print("   not his:", " ".join(run))
    return ok


def main():
    args = sys.argv[1:]
    minimum = 90
    show = False
    files = []
    while args:
        a = args.pop(0)
        if a == "--min":
            minimum = int(args.pop(0))
        elif a == "--show":
            show = True
        else:
            files.append(a)
    table = load()
    results = [check(f, table, minimum, show) for f in files]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
