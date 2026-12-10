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

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A102 = os.environ.get("AGENTS102", "/home/user/anttitevanlinna/agents-102/curriculum")
PAGE = os.path.join(ROOT, "drafts/variants/tf-M.html")  # page shell with all four figures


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


P = {}
# --- the reader's before, in his written words (Steering Without Reading All Text)
P["walls"] = join(cut("steer", "The problem many have with", "LLMs just are verbose."),
                  cut("steer", "The feeling is to have to read", "the whole is correct."),
                  cut("steer", "There is just too much to read.", "There is just too much to read."))
# --- January 2025
P["jan"] = F('In January 2025 I <a href="../../articles/evals-is-the-new-black.html">wrote this</a>.')
P["g1"] = cut("evals", "LLMs and AI cannot be strictly", "output and outcomes.")
P["g2"] = cut("evals", "In my imagination", "can't trust the genie.")
P["g3"] = cut("evals", "The lion tamer is the control", "back to order.")
P["eyes"] = cut("evals", "Evals is the lion tamer.", "about the situation.")
P["resp"] = cut("evals", "AI can generate anything", "what is right and wrong.")
P["differ"] = cut("evals", "The uncertainty does not mean", "to know the difference.")
P["effort"] = cut("evals", "Not knowing beforehand is OK.", "is not OK.")
# --- the aim
P["aim"] = join(F("I started in April"), cut("talk", "with the specific aim of actually making", "AI can be controlled.").replace("of actually making", "of making"))
P["scale"] = join(cut("talk", "what I have settled on is actually quite traditional", "ways of developing AI systems.").replace("what I", "What I"),
                  cut("talk", "Like an AI system could maybe write an email", "2 days of training.").replace("Like an", "An").replace("kind of answer", "answer").replace("not like create", "not create"))
P["task"] = F("So how far does the lion tamer get?")
# --- 24 April, his Module 6 story
P["brief"] = cut("auto", "Your agent brief becomes a wishlist", "like a minefield.")
P["numbers"] = join(cut("m6", "One session. 2026-04-24.", "One session. 2026-04-24."),
                    cut("m6", "Twenty-odd planning turns.", "self-checks had missed."))
P["word"] = cut("m6", "There is a word in our writing rules", "The LLM self-check did not.").replace("to write the M6 files", "to write the files")
P["closer"] = join(cut("m6", "The closing lecture ended", "You know how to encode.\""),
                   cut("m6", "Four LLM instances wrote and verified", "named it in one pass"), ".",
                   cut("m6", "The contradiction was plain", "had just produced it.")).replace(" .", ".")
P["sims"] = join(cut("m6", "When the verifier loop stopped clean", "Claude had not run them."),
                 cut("m6", "When Claude ran them", "ten things worth fixing.").replace(" (three personas, a judge pass, source-verify, a capability check)", ""))
P["endstate"] = join(cut("m6", "The first recommended framing was about trust.", "The first recommended framing was about trust."),
                     cut("m6", "A confident recommendation. It was also wrong.", "A confident recommendation. It was also wrong."),
                     cut("m6", "The real story was one reframe away", "on its own."))
P["loaded"] = join(cut("m6", "The rules were loaded every time", "before the first turn."),
                   cut("m6", "Claude typed the banned word anyway.", "Claude typed the banned word anyway."))
P["force"] = join(cut("m6", "That comparison found rules", "worse than no rule.").replace("That comparison found", "Comparing two sessions side by side found"))
P["good"] = cut("m6", "The model is good. It is still not 100% deterministic.", "The model is good. It is still not 100% deterministic.")
P["job"] = cut("m6", "Your job is not to stop the drift.", "encode what you learned.")
P["tastegap"] = cut("m6", "Taste closes the gap.", "Taste closes the gap.")
# --- where the control lives (spoken)
P["rules"] = join(cut("talk", "the majority of the control has been encoded", "what a good training looks like mechanically.").replace("the majority", "The majority").replace("400 plus", "more than 300"),
                  cut("talk", "There are rules like that the material never refers", "whichever is the right solution.").replace(", which is sounding cheesy", "").replace("So those are just kind of stricken.", "So those are just stricken."))
P["layers"] = join(cut("talk", "And there are many layers.", "And there are many layers."),
                   cut("talk", "There's an eval system for rules.", "eval system for learnings."),
                   cut("talk", "There's an eval system for point of view, framing", "our own way of looking at the world.").replace("and actually it's an eval system basically for", "for"),
                   cut("talk", "There's a system that actually drives the full end-to-end training as a student", "the effects that I'm looking for.").replace("that actually drives", "that drives").replace("so I can actually measure", "so I can measure"))
P["thousand"] = cut("steer", "Agents are not humans.", "The agent checks a lot.")
# --- taste
P["core"] = cut("talk", "the core activity is encoding your own taste", "quality controller as well.").replace("the core activity", "The core activity").replace("for actually getting", "for getting")
P["steering"] = cut("auto", "It turns out: you can create", "from your steering.")
P["second"] = cut("stop", "The first order of business for the agent", "whatever is being created.")
P["comment"] = cut("stop", "Each comment is a potential source", "the rules and the taste.")
P["trick"] = cut("steer", "The trick is curating your rules", "Errors turn into repeatable rules.")
P["card"] = join(F("On 2 December the factory proposed a fix to a prompt: “in under 120 words”. I wrote on the card:"),
                 F("“lines is easier to grasp for students. I would like to avoid those magic numbers. The point is actually to maximize signal for student. Not about the word counts directly.”"))
# --- sampling
P["testers"] = join(cut("steer", "Testers figured out a long time ago", "highest value findings."),
                    cut("steer", "Quality management is a sampling approach.", "make the next move."))
P["changes"] = cut("steer", "And then something changes.", "does not yet catch right.")
P["steerend"] = cut("steer", "You can steer throughout without reading and spot-fixing.", "You can steer throughout without reading and spot-fixing.")
P["training"] = join(cut("talk", "Differentiation doesn't come out of thin air.", "Differentiation doesn't come out of thin air."),
                     cut("talk", "And using a factory is an act of training.", "And using a factory is an act of training.").replace("And using", "Using"),
                     cut("talk", "you have to sample what it does", "outputs that I really need?").replace("you have to sample", "You have to sample").replace("you have to judge basically, like, is this", "You have to judge: is this"),
                     cut("talk", "the more information you can pack into your feedback", "what you really need.").replace("the more", "The more"))
# --- outside witness and today
P["witness"] = F("Trainings from the factory have been trained to 200 people at my customers. Also: the factory is being replicated at one of my other customers.")
P["today1"] = F("I made this paper with Claude too. My rule for it was in its notes: build from my sentences. The first version was a quarter my text.")
P["today2"] = join(cut("talk", "this is classic example of how LLM really needs steering.", "this is classic example of how LLM really needs steering.").replace("this is classic", "This is a classic").replace("how LLM", "how an LLM"),
                   cut("talk", "this here is an example of the hard", "Passable won't do.").replace("this here", "This here").replace("the hard to work find to find", "the hard work to find"))
P["still"] = cut("talk", "What I still do that factory cannot", "\"my quality\"").replace("that factory", "that the factory").replace("intersting", "interesting").replace("It is \"my quality\"", "It is my quality.").replace("cannot:", "cannot:")
P["measure"] = F("In the autumn the eyes did not notice. Simulated students rated a module from 1 to 7. Module 7 was damaged on purpose. The original scored 4.3. The damaged copy scored 4.4. So now the page gets damaged first, to see if the eyes notice.")
P["interactive"] = cut("auto", "Interactive work is how you accumulate the control.", "Interactive work is how you accumulate the control.")
P["deming"] = cut("stop", "Highly valid with the probabilistic nature", "Build a system.")
P["note"] = F('The factory is one repository, <a href="https://github.com/anttitevanlinna/agents-102">open to read</a>.')

V = {}
V["1"] = ["#You certainly can’t trust the genie", "walls", "jan", "g1", "g2", "g3", "aim", "scale", "task",
          "#A rule in context is not a rule in the output", "brief", "numbers", "word", "closer", "sims", "loaded", "force",
          "#Where the control lives", "rules", "@2", "eyes", "layers", "thousand",
          "#Taste closes the gap", "endstate", "tastegap", "core", "second", "comment",
          "#You sample to learn what the system does not yet catch", "testers", "trick", "changes", "@4", "witness",
          "#Passable won’t do", "good", "today1", "today2", "still",
          "!It is for you to know the difference", "resp", "differ", "interactive"]
V["2"] = [k for k in V["1"] if k not in ("today1", "today2")]
V["2"] = V["2"][:V["2"].index("comment") + 1] + ["card"] + V["2"][V["2"].index("comment") + 1:]
V["3"] = V["1"][:V["1"].index("thousand") + 1] + ["measure", "@3"] + V["1"][V["1"].index("thousand") + 1:]
V["4"] = ["#Too much to read", "walls", "testers", "jan", "g1", "g2", "g3", "aim", "scale",
          "#A rule in context is not a rule in the output", "brief", "numbers", "word", "closer", "sims", "loaded", "force",
          "#The agent checks a lot", "rules", "@2", "thousand", "eyes", "layers",
          "#Errors turn into repeatable rules", "endstate", "tastegap", "trick", "core", "comment", "card",
          "#Then you sample", "changes", "@4", "witness", "good", "still",
          "!You can steer throughout", "resp", "differ", "steerend"]
V["5"] = ["#One session", "numbers", "word", "closer", "sims", "loaded",
          "#You certainly can’t trust the genie", "jan", "g1", "g2", "g3", "walls", "aim", "scale", "task",
          "#A rule in memory that does not force", "force", "rules", "@2", "eyes", "layers", "thousand",
          "#Taste closes the gap", "endstate", "tastegap", "core", "second", "comment",
          "#You sample to learn what the system does not yet catch", "testers", "trick", "changes", "@4", "witness",
          "#Passable won’t do", "good", "today1", "today2", "still",
          "!It is for you to know the difference", "resp", "differ", "interactive"]
V["6"] = ["#You certainly can’t trust the genie", "walls", "jan", "g1", "g2", "g3", "aim", "task",
          "#A rule in context is not a rule in the output", "numbers", "word", "closer", "sims", "loaded", "force",
          "#Where the control lives", "rules", "@2", "eyes", "thousand",
          "#Taste closes the gap", "endstate", "tastegap", "core", "trick", "changes", "@4", "witness",
          "#Passable won’t do", "good", "today1", "today2", "still",
          "!It is for you to know the difference", "differ", "interactive"]


def build(name, keys, setname):
    s = open(PAGE).read()
    figs = {int(re.search(r"FIGURE (\d)", x).group(1)): x
            for x in re.findall(r'        <figure class="paper-figure">.*?</figure>\n', s, re.S)}
    head = s[:s.index("            <h1>")]
    foot = s[s.index('    <footer class="cur-footer">'):]
    out = ['            <h1>AI can be controlled.</h1>',
           '            <p class="case-lede">In 2025 I wrote that you certainly can’t trust the genie. In April 2026 I started on the lion tamer.</p>',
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
