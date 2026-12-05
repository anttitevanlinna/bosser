#!/usr/bin/env python3
"""Share of a paper's words that are Antti's own text, as is.

A word counts as original when it sits inside a run of N consecutive words
(default 4) that appears in the corpus of his own material: articles,
transcripts, and the student-visible text of his trainings. Sliced and
recombined sentences still count; new joining words do not.

Usage: original_share.py PAPER.md [--n 4] [--show] --corpus FILE_OR_DIR ...
"""
import argparse, json, os, re, sys

def norm(text):
    text = text.lower().replace("’", "'").replace("‘", "'")
    text = re.sub(r"[“”\"*_`>#\[\]()]", " ", text)
    text = re.sub(r"[^a-z0-9'+%]+", " ", text)
    return text.split()

def student_visible(text):
    i = text.find("<!-- maintainer -->")
    return text if i < 0 else text[:i]

def load(path):
    if path.endswith(".json"):
        try:
            d = json.load(open(path))
        except Exception:
            return ""
        return str(d.get("content_markdown") or d.get("content") or "")
    text = open(path, errors="ignore").read()
    if "/curriculum/" in path:
        text = student_visible(text)
    return text

def corpus_grams(paths, n):
    grams = set()
    for p in paths:
        files = []
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                files += [os.path.join(root, f) for f in names if f.endswith((".md", ".json", ".txt"))]
        else:
            files = [p]
        for f in files:
            toks = norm(load(f))
            for i in range(len(toks) - n + 1):
                grams.add(tuple(toks[i:i + n]))
    return grams

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paper")
    ap.add_argument("--n", type=int, default=4)
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--corpus", nargs="+", required=True)
    a = ap.parse_args()
    grams = corpus_grams(a.corpus, a.n)
    # One token stream for the whole paper, so runs can cross sentence ends.
    sents = []
    for para in open(a.paper).read().split("\n"):
        for sent in re.split(r"(?<=[.?!:])\s+", para.strip()):
            toks = norm(sent)
            if toks:
                sents.append((sent, toks))
    stream = [t for _, toks in sents for t in toks]
    mark = [False] * len(stream)
    for i in range(len(stream) - a.n + 1):
        if tuple(stream[i:i + a.n]) in grams:
            for k in range(i, i + a.n):
                mark[k] = True
    total = len(stream); covered = sum(mark)
    new_sentences = []
    pos = 0
    for sent, toks in sents:
        c = sum(mark[pos:pos + len(toks)])
        if c < len(toks):
            new_sentences.append((len(toks) - c, len(toks), sent))
        pos += len(toks)
    print(f"{os.path.basename(a.paper)}: {covered}/{total} words original = {100*covered/total:.1f}%")
    if a.show:
        for miss, n_, s in sorted(new_sentences, reverse=True):
            print(f"  new {miss:2d}/{n_:2d}  {s[:150]}")

if __name__ == "__main__":
    main()
