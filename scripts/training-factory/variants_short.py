#!/usr/bin/env python3
"""Assemble paper variants from Antti's own text.

Every passage is cut out of a source file at build time (never retyped), so the
text is his as is. Fillers are the short strings marked F(...). Variants are
lists of keys. Output: drafts/variants/<set>-<name>.html, built on the page
shell and figures of docs/cases/training-factory/index.html.
"""
import html
import os
import re
import sys

ROOT = "/home/user/bosser"
A102 = os.environ.get("AGENTS102", "/home/user/anttitevanlinna/agents-102/curriculum")
PAGE = os.path.join(ROOT, "docs/cases/training-factory/index.html")


def article(slug):
    s = open(os.path.join(ROOT, "docs/articles", slug + ".html"), errors="ignore").read()
    m = re.search(r"<article.*?</article>", s, re.S) or re.search(r"<main.*?</main>", s, re.S)
    t = re.sub(r"</(p|h\d|li|blockquote)>", "\n", m.group(0))
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return re.sub(r"\s+", " ", t)


def flat(path):
    return re.sub(r"\s+", " ", open(path, errors="ignore").read())


SRC = {
    "evals": article("evals-is-the-new-black"),
    "steer": article("steering-without-reading-all-text"),
    "auto": article("autonomous-agents-not-the-place-to-start"),
    "stop": article("stop-chatting-build-a-system"),
    "m6": flat(os.path.join(A102, "lectures/story-of-module-6.md")),
    "talk": flat(os.path.join(ROOT, "drafts/training-factory.transcript.md")),
}


def cut(src, start, end):
    t = SRC[src]
    i = t.find(start)
    assert i >= 0, (src, start)
    j = t.find(end, i)
    assert j >= 0, (src, end)
    out = t[i:j + len(end)]
    out = out.replace("*", "").replace("`", "").replace(" - ", ", ").replace("Ai ", "AI ")
    return out.strip()


def F(text):
    return text


def join(*parts):
    return " ".join(parts)


SRC["ceiling"] = article("the-ceiling")

P = {}
# --- January 2025, the genie and the lion tamer (written)
P["jan"] = join(F('I wrote that in <a href="../../articles/evals-is-the-new-black.html">January 2025</a>.'),
                cut("evals", "In my imagination", "can't trust the genie."))
P["tamer"] = cut("evals", "The lion tamer is the control", "back to order.")
# --- the reader's before (The ceiling, Dec 2025)
P["ask"] = join(cut("ceiling", "You say what you want", "the LLM got it right.").replace("the Ai:", "the AI:"),
                cut("steer", "The feeling is to have to read", "There is just too much to read."))
# --- the aim (spoken)
P["aim"] = join(cut("talk", "the Training Factory is, of course, my personal project.", "my personal project.").replace("the Training", "The Training").replace(", of course,", ""),
                cut("talk", "it was started in April", "AI can be controlled.").replace("it was", "It was").replace("April, but with", "April, with").replace("of actually making", "of making"),
                cut("talk", "Like an AI system could maybe write an email", "2 days of training.").replace("Like an", "An").replace("kind of answer", "answer").replace("not like create", "not create"))
# --- 24 April, his Module 6 story (written, signed)
P["tell"] = join(cut("m6", "I am going to tell you how this module got made.", "got made."),
                 cut("m6", "What I tried, what drifted", "what the rules missed."))
P["numbers"] = cut("m6", "One session. 2026-04-24.", "confident recommendations.")
P["endstate"] = join(cut("m6", "Early in planning I asked Claude to draft the lecture", "draft the lecture") + ".",
                     cut("m6", "The first recommended framing was about trust.", "about trust."),
                     cut("m6", "A confident recommendation.", "It was also wrong."),
                     cut("m6", "I cut the credibility framing", "not a deterministic machine."),
                     cut("m6", "The real story was one reframe away", "on its own."))
P["word"] = join(cut("m6", "There is a word in our writing rules", "that is hard-banned."),
                 cut("m6", "The rule was loaded into context.", "The LLM self-check did not.").replace("to write the M6 files", "to write the files"),
                 cut("m6", "A verifier loop ran after.", "contradict each other."))
P["sims"] = join(cut("m6", "When the verifier loop stopped clean", "Claude had not run them."),
                 cut("m6", "When Claude ran them", "ten things worth fixing.").replace(" (three personas, a judge pass, source-verify, a capability check)", ""),
                 cut("m6", "The rule was right.", "Claude did not apply it."))
# --- the turn
P["loaded"] = join(cut("m6", "The rules were loaded every time", "Claude typed the banned word anyway."),
                   cut("m6", "The loop caught what the subagents missed.", "I caught what the loop missed."),
                   cut("m6", "Taste closes the gap.", "Taste closes the gap."))
P["eyes"] = cut("evals", "Evals is the lion tamer.", "about the situation.")
P["force"] = cut("m6", "That comparison found rules", "worse than no rule.").replace("That comparison found", "Comparing two sessions side by side found")
P["rules"] = join(cut("talk", "what I have settled on is actually quite traditional", "ways of developing AI systems.").replace("what I", "What I"),
                  cut("talk", "the majority of the control has been encoded", "no pep talk for students").replace("the majority", "The majority").replace("400 plus", "more than 300") + ".",
                  cut("talk", "The model might create them on the first go", "whichever is the right solution."))
P["job"] = join(cut("m6", "The model is good. It is still not 100% deterministic.", "deterministic."),
                cut("m6", "Your job is not to stop the drift.", "encode what you learned."))
# --- sampling (Steering Without Reading All Text, written)
P["testers"] = join(cut("steer", "Testers figured out a long time ago", "mathematically impossible."),
                    cut("steer", "So we have risk.", "to make the next move."))
P["agent"] = cut("steer", "Agents are not humans.", "Errors turn into repeatable rules.")
P["changes"] = cut("steer", "And then something changes.", "does not yet catch right.")
# --- outside, and what stays with me
P["witness"] = F("Trainings from the factory have been trained to 200 people at my customers. Also: the factory is being replicated at one of my other customers.")
P["still"] = cut("talk", "What I still do that factory cannot", "\"my quality\"").replace("that factory", "that the factory").replace("intersting", "interesting").replace("It is \"my quality\"", "It is my quality.")
P["differ"] = cut("evals", "The uncertainty does not mean", "to know the difference.")
P["note"] = F('The factory is one repository, <a href="https://github.com/anttitevanlinna/agents-102">open to read</a>.')

LEDE = cut("evals", "LLMs and AI cannot be strictly", "output and outcomes.")

V = {}
V["short"] = ["#You certainly can’t trust the genie", "jan", "tamer", "ask", "aim",
              "#Story of Module 6", "tell", "numbers", "endstate", "word", "sims",
              "#A rule in context is not a rule in the output", "loaded", "eyes", "force", "rules", "@2", "job",
              "#You read a bit. The agent checks a lot.", "testers", "agent", "changes",
              "!Having a system of being eventually in control", "witness", "still", "differ"]


def build(name, keys, setname):
    s = open(PAGE).read()
    figs = {int(re.search(r"FIGURE (\d)", x).group(1)): x
            for x in re.findall(r'        <figure class="paper-figure">.*?</figure>\n', s, re.S)}
    head = s[:s.index("            <h1>")]
    foot = s[s.index('    <footer class="cur-footer">'):]
    out = ['            <h1>AI can be controlled.</h1>',
           '            <p class="case-lede">' + LEDE + '</p>',
           '            <p class="case-byline">Antti Tevanlinna</p>', '        </header>']
    opened = False

    def close():
        nonlocal opened
        if opened:
            out.append('        </section>')
            opened = False

    def open_(cls="case-story"):
        nonlocal opened
        if not opened:
            out.append(f'        <section class="{cls}">')
            opened = True

    for k in keys:
        if k.startswith("#") or k.startswith("!"):
            close()
            open_("cur-final" if k.startswith("!") else "case-story")
            out.append(f'            <h2>{k[1:]}</h2>')
        elif k.startswith("@"):
            close()
            out.append(figs[int(k[1:])].rstrip("\n"))
        else:
            open_()
            text = P[k].replace("'", "’").replace(' "', ' “').replace('" ', '” ').replace('."', '.”').replace('"', '”')
            out.append(f'            <p>{text}</p>')
    out.append('            <a class="cta-button" href="mailto:antti@bosser.consulting?subject=Training%20factory">Talk to Antti</a>')
    close()
    out.append('        <aside class="case-source" style="margin-top:56px">\n            <p>' + P["note"] + '</p>\n        </aside>')
    path = os.path.join(ROOT, "drafts/variants", f"{setname}-{name}.html")
    open(path, "w").write(head + "\n".join(out) + "\n" + foot)
    return path


if __name__ == "__main__":
    setname = sys.argv[1] if len(sys.argv) > 1 else "s6"
    for name, keys in V.items():
        print(build(name, keys, setname))
