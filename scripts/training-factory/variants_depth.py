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
    "ceil": article("the-ceiling"),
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


P = {}
# --- section 1: the reader's before, then January 2025
P["walls"] = join(cut("steer", "The problem many have with", "LLMs just are verbose."),
                  cut("steer", "The feeling is to have to read", "the whole is correct."),
                  cut("steer", "There is just too much to read.", "There is just too much to read."))
P["ask"] = cut("ceil", "You can make the second prompt", "You see the problem.").replace("Ai:", "AI:")
P["jan"] = F('In January 2025 I <a href="../../articles/evals-is-the-new-black.html">wrote this</a>.')
P["g1"] = cut("evals", "LLMs and AI cannot be strictly", "output and outcomes.")
P["g2"] = cut("evals", "In my imagination", "can't trust the genie.")
P["g3"] = cut("evals", "The lion tamer is the control", "back to order.")
P["scale"] = join(F("The training factory"), cut("talk", "can create a full training from training strategy", "ready to publish training") + ".",
                  cut("talk", "what I have settled on is actually quite traditional", "ways of developing AI systems.").replace("what I", "What I"),
                  cut("talk", "Of course, the scale is just like much larger", "traditionally has been.").replace("just like much", "just much"),
                  cut("talk", "Like an AI system could maybe write an email", "2 days of training.").replace("Like an", "An").replace("kind of answer", "answer").replace("not like create", "not create"),
                  cut("ceil", "The more you create, the more difficult", "your system works right."))
# --- section 2: 24 April
P["rules_a"] = join(cut("talk", "the majority of the control has been encoded", "what a good training looks like mechanically.").replace("the majority", "The majority").replace("400 plus", "more than 300"),
                    cut("talk", "There are rules like that the material never refers", "Pretty much all of the pep talk sounds cheesy.").replace(", which is sounding cheesy", ""))
P["intro"] = cut("m6", "I am going to tell you how this module got made.", "The actual session.").replace("this module", "one module")
P["line"] = F("A rule in context is not a rule in the output.")
P["numbers"] = join(cut("m6", "One session. 2026-04-24.", "One session. 2026-04-24."),
                    cut("m6", "Twenty-odd planning turns.", "self-checks had missed."))
P["word"] = cut("m6", "There is a word in our writing rules", "The LLM self-check did not.").replace("to write the M6 files", "to write the files")
P["closer"] = join(cut("m6", "The closing lecture ended", "You know how to encode.\""),
                   cut("m6", "Four LLM instances wrote and verified", "named it in one pass"), ".",
                   cut("m6", "The contradiction was plain", "had just produced it.")).replace(" .", ".")
P["sims"] = join(cut("m6", "When the verifier loop stopped clean", "Claude had not run them."),
                 cut("m6", "When Claude ran them", "Claude did not apply it.").replace(" (three personas, a judge pass, source-verify, a capability check)", ""))
P["loaded"] = join(cut("m6", "The rules were loaded every time", "before the first turn."),
                   cut("m6", "Claude typed the banned word anyway.", "Claude typed the banned word anyway."))
# --- section 3: the rule that forces, and the eyes
P["force"] = cut("m6", "That comparison found rules", "worse than no rule.").replace("That comparison found", "After the session I found")
P["rules"] = cut("talk", "The model might create them on the first go", "whichever is the right solution.").replace("create them", "create pep talk")
P["thousand"] = cut("steer", "Agents are not humans.", "The agent checks a lot.")
P["layers"] = join(cut("talk", "And there are many layers.", "And there are many layers."),
                   cut("talk", "There's an eval system for rules.", "eval system for learnings."),
                   cut("talk", "There's an eval system for point of view, framing", "our own way of looking at the world.").replace("and actually it's an eval system basically for", "for"),
                   cut("talk", "There's a system that actually drives the full end-to-end training as a student", "the effects that I'm looking for.").replace("that actually drives", "that drives").replace("so I can actually measure", "so I can measure"))
P["eyes"] = cut("evals", "Evals is the lion tamer.", "about the situation.")
# --- section 4: taste
P["endstate"] = join(F("Back to that one session."),
                     cut("m6", "Early in planning I asked Claude to draft the lecture", "draft the lecture").replace("the lecture", "a lecture") + ".",
                     cut("m6", "The first recommended framing was about trust.", "It was also wrong."),
                     cut("m6", "I cut the credibility framing and said", "Struggle is universal."),
                     cut("m6", "Our read: much is caused", "on its own."))
P["gap"] = join(cut("m6", "The loop caught what the subagents missed.", "I caught what the loop missed."),
                cut("m6", "Taste closes the gap.", "Taste closes the gap."))
P["volume"] = cut("auto", "you can't evaluate everything", "any real scaling.").replace("you can't", "You can't")
P["core"] = cut("talk", "the core activity is encoding your own taste", "quality controller as well.").replace("the core activity", "The core activity").replace("for actually getting", "for getting")
# --- section 5: errors turn into rules
P["steering"] = join(cut("auto", "It turns out: you can create", "from your steering."),
                     cut("stop", "Each comment is a potential source", "the rules and the taste."))
P["card"] = join(F("On 2 December the factory proposed a fix to a prompt: “in under 120 words”. I wrote on the card:"),
                 F("“lines is easier to grasp for students. I would like to avoid those magic numbers. The point is actually to maximize signal for student. Not about the word counts directly.”"),
                 F("That comment is a rule now."))
P["trick"] = cut("steer", "The trick is curating your rules", "Errors turn into repeatable rules.")
# --- section 6: sampling
P["changes"] = cut("steer", "And then something changes.", "does not yet catch right.")
P["testers"] = join(cut("steer", "Testers figured out a long time ago", "highest value findings."),
                    cut("steer", "But how do testers conclude", "Quality management is a sampling approach."))
P["training"] = join(cut("talk", "And using a factory is an act of training.", "AI post-training in the sense that").replace("And using", "Using"),
                     cut("talk", "you have to sample what it does", "outputs that I really need?").replace("you have to judge basically, like, is this", "you have to judge: is this"),
                     cut("talk", "the stronger words you use", "what you really need.").replace("the stronger", "The stronger"))
P["witness"] = F("Trainings from the factory have been trained to 200 people at my customers. Also: the factory is being replicated at one of my other customers.")
P["yours"] = cut("auto", "Nobody's model will work for your domain", "your agent your world.")
P["work"] = cut("talk", "And the work is not going away.", "what you really do").replace("And the work", "The work") + "."
# --- section 7: what stays with him
P["still"] = cut("talk", "What I still do that factory cannot", "\"my quality\"").replace("that factory", "that the factory").replace("intersting", "interesting").replace("It is \"my quality\"", "It is my quality.")
P["novel"] = cut("auto", "I run 80% of my work", "thing\" emerges.")
# --- close
P["good"] = cut("m6", "The model is good. It is still not 100% deterministic.", "The model is good. It is still not 100% deterministic.")
P["job"] = cut("m6", "Your job is not to stop the drift.", "encode what you learned.")
P["interactive"] = join(cut("auto", "Interactive work is how you accumulate the control. How much", "Interactive work is how you accumulate the control."),
                        cut("auto", "Once you have the control and real steering", "any automation is a guess."))
P["differ"] = cut("evals", "The uncertainty does not mean", "to know the difference.")
P["note"] = F('The factory is one repository, <a href="https://github.com/anttitevanlinna/agents-102">open to read</a>.')

V = {}
V["depth"] = ["#You certainly can’t trust the genie", "walls", "ask", "jan", "g1", "g2", "g3", "scale",
              "#What the rules caught, what the rules missed", "rules_a", "intro", "numbers", "word", "closer", "sims", "line",
              "#Block “done” until the check runs", "force", "rules", "@2", "thousand", "layers", "eyes",
              "#Taste closes the gap", "endstate", "gap", "volume", "core",
              "#Errors turn into repeatable rules", "steering", "card", "trick",
              "#Then you sample", "changes", "testers", "witness", "yours", "training", "@4",
              "#What I still do that the factory cannot", "work", "still", "novel",
              "!A system of being eventually in control", "good", "job", "interactive", "differ"]


LEDE = join(F("I started in April 2026"), cut("talk", "with the specific aim of actually making", "AI can be controlled.").replace("of actually making", "of making"))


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
