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

# ---------------------------------------------------------------- free variant
def fx(t, *pairs):
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b)
    return t


P["f_ask"] = fx(cut("ceil", "You say what you want and Ai delivers", "You see the problem."),
                ("the Ai:", "the AI:"), ("LLM got it right.", "LLM got it right?"))
P["f_walls"] = join(cut("steer", "The feeling is to have to read", "the whole is correct."),
                    cut("steer", "There is just too much to read.", "There is just too much to read."))
P["f_tamer"] = join(P["g3"], P["eyes"])
P["f_aim"] = join(F("The Training Factory is my personal project."), P["aim"],
                  F("It"), cut("talk", "can create a full training from training strategy", "ready to publish training."))
P["f_scale"] = join(fx(cut("talk", "Like an AI system could maybe write an email", "2 days of training."),
                       ("Like an", "An"), ("kind of answer", "answer"), ("not like create", "not create")),
                    cut("ceil", "The more you create, the more difficult", "your system works right."))
P["f_rules1"] = fx(cut("talk", "So where does the control live? Well, the majority of the control has been encoded", "looks like mechanically."),
                   ("400 plus", "more than 300"))
P["f_intro"] = join(fx(cut("m6", "I am going to tell you how this module got made.", "got made."), ("this module", "one module")),
                    cut("m6", "The actual session. What I tried", "what the rules missed."))
P["f_numbers"] = join(cut("m6", "One session. 2026-04-24.", "One session. 2026-04-24."),
                      cut("m6", "Twenty-odd planning turns.", "contradict each other."))
P["f_closer"] = join(cut("m6", "The closing lecture ended", "You know how to encode.\""),
                     cut("m6", "Four LLM instances wrote and verified", "had just produced it."))
P["f_sims"] = join(cut("m6", "When the verifier loop stopped clean", "Claude had not run them."),
                   fx(cut("m6", "When Claude ran them", "Claude did not apply it."),
                      (" (three personas, a judge pass, source-verify, a capability check)", "")))
P["f_turn"] = join(cut("m6", "The rules were loaded every time", "before the first turn."),
                   cut("m6", "Claude typed the banned word anyway.", "Claude typed the banned word anyway."))
P["f_force"] = fx(cut("m6", "comparing the two sessions side by side.", "worse than no rule."),
                  ("comparing the two", "Afterwards I compared two"))
P["f_rules2"] = fx(cut("talk", "There are rules like that the material never refers", "whichever is the right solution."),
                   (", which is sounding cheesy", ""), ("So those are just kind of stricken.", "So those are just stricken."))
P["f_trad"] = join(cut("talk", "There is actually quite little to defend here.", "There is actually quite little to defend here."),
                   fx(cut("talk", "what I have settled on is actually quite traditional", "ways of developing AI systems."), ("what I", "What I")))
P["f_layers"] = join(cut("talk", "And there are many layers.", "And there are many layers."),
                     fx(cut("talk", "There's a system that actually drives the full end-to-end training as a student", "the effects that I'm looking for."),
                        ("that actually drives", "that drives"), ("so I can actually measure", "so I can measure")))
P["f_endstate"] = join(F("In the same session,"),
                       fx(cut("m6", "Early in planning I asked Claude to draft the lecture", "draft the lecture"), ("Early", "early"), ("lecture", "lecture.")),
                       cut("m6", "The first recommended framing was about trust.", "It was also wrong."),
                       cut("m6", "I cut the credibility framing", "Struggle is universal."),
                       cut("m6", "Our read: much is caused", "on its own."))
P["f_tastejudge"] = join(P["tastegap"], cut("auto", "\"Is this output any good\" is a taste judgement.", "any real scaling."))
P["f_steer"] = join(P["steering"], P["comment"])
P["f_card"] = join(F("The factory proposed a fix to a prompt: “in under 120 words”. I wrote on the card:"),
                   F("“lines is easier to grasp for students.” Then: “the point is actually to maximize signal for student. Not about the word counts directly.”"),
                   F("That is a rule now."))
P["f_core"] = join(P["core"],
                   fx(cut("talk", "There's an eval system for point of view, framing", "our own way of looking at the world."),
                      ("and actually it's an eval system basically for", "for")))
P["f_read"] = cut("steer", "I read to steer on high level.", "But I don't read all.")
P["f_testers"] = join(cut("steer", "Testers figured out a long time ago", "mathematically impossible."),
                      cut("steer", "But how do testers conclude", "make the next move."))
P["f_agent"] = join(P["thousand"], P["trick"])
P["f_training"] = join(cut("talk", "And using a factory is an act of training.", "And using a factory is an act of training."),
                       fx(cut("talk", "It's very similar to AI post-training in the sense that you have to sample it, you have to sample what it does", "outputs that I really need?"),
                          ("you have to sample it, you have to sample what it does", "you have to sample what it does"),
                          ("you have to judge basically, like, is this", "you have to judge: is this")),
                       fx(cut("talk", "the stronger words you use", "what you really need."), ("the stronger", "The stronger")))
P["f_witness"] = F("Trainings from the factory have been trained to 200 people at my customers. Also: the factory is being replicated at one of my other customers.")
P["f_domain"] = join(F("The same goes for"), cut("talk", "whoever is interested in applying AI to the max", "crunch through everything."),
                     cut("auto", "Nobody's model will work for your domain", "teaching your agent your world."),
                     fx(cut("talk", "the work is not going away.", "the work is not going away."), ("the work", "The work")))
P["f_triage"] = join(cut("auto", "I still haven't seen anybody", "simple email triage."),
                     cut("auto", "Interactive work is how you accumulate the control. How much", "accumulate the control."),
                     cut("auto", "Once you have the control and real steering", "automation is a guess."))
P["f_job"] = join(P["good"], P["job"])
P["f_you"] = cut("m6", "The loop caught what the subagents missed.", "You will catch what I missed.")

NOTE_FULL = False
LEDE = "In 2025 I wrote that you certainly can’t trust the genie. In April 2026 I started on the lion tamer."
V = {}
V["free"] = [
    "#“Did you do it right?”", "f_ask", "f_walls", "jan", "g1", "g2", "f_tamer", "f_aim", "f_scale", "f_rules1",
    "#The rule was loaded into context", "f_intro", "f_numbers", "word", "f_sims", "f_closer", "f_turn",
    "#A rule in context is not a rule in the output", "f_force", "f_rules2", "@2", "f_layers", "f_trad",
    "#Then we need somebody to do something about the situation", "f_endstate", "f_tastejudge", "f_steer", "f_card", "f_core",
    "#I don’t read full documents", "f_read", "f_testers", "f_agent", "changes", "@4", "f_training",
    "#The work is not going away", "f_witness", "f_domain", "still",
    "!Having a system of being eventually in control", "f_triage", "f_job", "f_you",
]


def build(name, keys, setname):
    s = open(PAGE).read()
    figs = {int(re.search(r"FIGURE (\d)", x).group(1)): x
            for x in re.findall(r'        <figure class="paper-figure">.*?</figure>\n', s, re.S)}
    for x in re.findall(r'        <figure class="paper-figure">.*?</figure>\n', open(os.path.join(ROOT, 'drafts/variants/tf-E.html')).read(), re.S):
        figs.setdefault(int(re.search(r'FIGURE (\d)', x).group(1)), x)
    _f1 = os.path.join(ROOT, 'scripts/training-factory/figures/fig1.html')
    if os.path.exists(_f1):
        figs[1] = open(_f1).read()
    _fg = os.path.join(ROOT, 'scripts/training-factory/figures/proto-g.html')
    if os.path.exists(_fg):
        figs[7] = open(_fg).read()  # the signal: placed in a later section (Antti: 'G is also great for later sections')
    head = s[:s.index("            <h1>")].replace(" — ", " | ")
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
            if text.startswith('”'):
                text = '“' + text[1:]
            out.append(f'            <p>{text}</p>')
    out.append('            <a class="cta-button" href="mailto:antti@bosser.consulting?subject=Training%20factory">Talk to Antti</a>')
    close()
    out.append('        <aside class="case-source" style="margin-top:56px">\n            <p>' + (P["z_note"] if NOTE_FULL else P["note"]) + '</p>\n        </aside>')
    path = os.path.join(ROOT, "drafts/variants", f"{setname}-{name}.html")
    open(path, "w").write(head + "\n".join(out) + "\n" + foot)
    return path



# --- free2: fixes from his own Module 6 text for what judges of set 7 flagged
P["x_date"] = cut("m6", "One session. 2026-04-24.", "One session. 2026-04-24.")
P["x_word"] = P["word"].replace(", four separate violations across four independent LLM instances", "")
P["x_closer"] = join(cut("m6", "The closing lecture ended", "You know how to encode.\""),
                     cut("m6", "Exactly the framing I said", "we would cut.").replace(", a few paragraphs above,", ""),
                     cut("m6", "Four LLM instances wrote and verified", "pull the fang from it.\""),
                     cut("m6", "We cut. The contradiction was plain", "had just produced it."))
P["x_endstate"] = join(F("In the same session,"), cut("m6", "The first recommended framing was about trust.", "It was also wrong."),
                       cut("m6", "I cut the credibility framing and said", "Struggle is universal."),
                       cut("m6", "The real story was one reframe away", "on its own."))
P["x_judge"] = cut("auto", "\"Is this output any good\" is a taste judgement.", "any real scaling.")
P["x_precise"] = F("The volume of text is not the problem for me. Agents write a lot. Still the final output can be fully precise.")
V["free2"] = [
    "#“Did you do it right?”", "f_ask", "f_walls", "jan", "g1", "g2", "f_tamer", "f_aim", "f_rules1",
    "#The rule was loaded into context", "f_intro", "x_date", "x_word", "f_sims", "x_closer", "f_turn",
    "#A rule in context is not a rule in the output", "f_force", "f_rules2", "@2", "f_layers",
    "#Then we need somebody to do something about the situation", "x_endstate", "x_judge", "f_steer", "f_card", "f_core",
    "#I don’t read full documents", "f_read", "x_precise", "f_testers", "f_agent", "changes", "@4",
    "#What I still do that the factory cannot", "w_his", "still", "f_job",
    "!Having a system of being eventually in control", "differ", "f_you",
]


# --- set 9: the two cases in his own words (2026-12-05 answers), numbers as filler
P["m_num"] = F("In the autumn simulated students rated each module from 1 to 7. Module 7 was damaged on purpose. The original scored 4.3. The damaged copy scored 4.4.")
P["m_his"] = cut("talk", "the model figured that out.", "really calibrate right").replace("the model figured", "The model figured").replace("remeber", "remember").replace("flagged that results", "flagged that the results").replace("has gone though", "has gone through") + "."
P["m_now"] = F("Now the students get one question: “What is the one idea they should not miss?” In Module 1, 75% state the idea. With the idea taken out, 4%.")
P["c_num"] = F("On 2 December the replies to students ran 390 to 470 words. The factory proposed: “in under 120 words”. It worked.")
P["c_his"] = cut("talk", "The 120 words was so mechanistic.", "common sense in that case").replace("where model can", "where the model can").replace("But still: model misses", "But still: the model misses") + "."
P["c_default"] = cut("talk", "default solution != really excellent solution", "default solution != really excellent solution").replace("default solution != really", "Default solution is not really") + "."
P["c_card"] = F("I wrote on the card: “lines is easier to grasp for students. I would like to avoid those magic numbers. The point is actually to maximize signal for student. Not about the word counts directly.”")
P["x_sims"] = P["f_sims"] if "f_sims" in P else P["sims"]
V["9c"] = [
    "#You certainly can’t trust the genie", "walls", "jan", "g1", "g2", "g3",
    "#A rule in context is not a rule in the output", "x_date", "x_word", "sims", "x_closer", "loaded", "force",
    "#So where does the control live?", "rules", "@2", "eyes",
    "#Results and what looks on the surface don’t match", "m_num", "m_his", "m_now", "@3",
    "#The model misses the common sense", "c_num", "c_his", "c_default", "c_card", "x_endstate", "core", "second", "comment",
    "#You sample to learn what the system does not yet catch", "testers", "thousand", "trick", "changes", "@4",
    "#What I still do that the factory cannot", "w_his", "still",
    "!Having a system of being eventually in control", "resp", "differ", "interactive",
]
V["9d"] = [
    "#“Did you do it right?”", "f_ask", "f_walls", "jan", "g1", "g2", "g3", "aim",
    "#The rule was loaded into context", "f_rules1", "f_intro", "x_date", "x_word", "sims", "x_closer", "loaded",
    "#A rule in context is not a rule in the output", "force", "f_rules2", "@2", "eyes",
    "#Results and what looks on the surface don’t match", "m_num", "m_his", "m_now", "@3",
    "#The model misses the common sense", "c_num", "c_his", "c_default", "c_card", "core",
    "#I don’t read full documents", "f_read", "f_testers", "f_agent", "changes", "@4",
    "#What I still do that the factory cannot", "w_his", "still",
    "!Having a system of being eventually in control", "resp", "differ",
]
V["9e"] = [
    "#You certainly can’t trust the genie", "walls", "g1", "g2", "g3",
    "#A rule in context is not a rule in the output", "x_date", "x_word", "sims", "x_closer", "loaded", "force", "rules", "@2",
    "#Results and what looks on the surface don’t match", "eyes", "m_num", "m_his", "m_now", "@3",
    "#The model misses the common sense", "c_num", "c_his", "c_default", "c_card", "x_endstate", "core", "comment",
    "#What I still do that the factory cannot", "thousand", "trick", "changes", "w_his", "still",
    "!Having a system of being eventually in control", "resp", "differ", "interactive",
]


P["w_his"] = cut("talk", "trainings from factory trained to 200 at my customers.", "one of my other customers.").replace("trainings from factory", "Trainings from the factory").replace("Also: factory", "Also: the factory")


# --- converged version (2026-12-05): Claude's pick after sets 7-9, for Antti's own read
P["z_flag"] = join(F("As I remember it,"), cut("talk", "I flagged that results and what looks on the surface don't match.", "don't match.").replace("flagged that results", "flagged that the results"))
P["z_model"] = join(cut("talk", "the model figured that out.", "the model figured that out.").replace("the model", "The model"),
                    F("Simulated students rated each module from 1 to 7. Module 7 was damaged on purpose. The original scored 4.3. The damaged copy scored 4.4."))
P["z_cal"] = cut("talk", "It is a great example of how the measurement system itself", "really calibrate right").replace("has gone though", "has gone through") + "."
P["z_closer"] = join(cut("m6", "The closing lecture ended", "You know how to encode.\""),
                     cut("m6", "Exactly the framing I said", "we would cut.").replace(", a few paragraphs above,", ""),
                     cut("m6", "Four LLM instances wrote and verified", "they had also read."))
P["z_force"] = join(F("Afterwards I compared two sessions side by side."), cut("m6", "That comparison found rules", "until the check runs."))
P["z_2025"] = F("In 2025 I called it “having a system of being eventually in control”.")
P["z_note"] = join(P["w_his"], P["note"])
P["z_intro"] = join(P["f_intro"], P["x_date"])
P["z_flagmodel"] = cut("talk", "the model figured that out.", "on the surface don't match.").replace("the model figured", "The model figured").replace("remeber", "remember")
P["z_num"] = F("Simulated students rated each module from 1 to 7. Module 7 was damaged on purpose. The original scored 4.3. The damaged copy scored 4.4.")
P["z_note"] = join(cut("talk", "trainings from factory trained to 200 at my customers.", "one of my other customers.").replace("trainings from", "Trainings from"), P["note"])
V["final1"] = [
    "#You certainly can’t trust the genie", "walls", "jan", "g1", "g2", "g3", "resp",
    "#A rule in context is not a rule in the output", "z_intro", "x_word", "z_closer", "sims", "loaded", "z_force",
    "#The eyes of the lion tamer", "rules", "@2", "eyes", "thousand",
    "#I don’t read full documents", "f_read", "testers", "x_judge", "trick", "changes", "@4",
    "#Results and what looks on the surface don’t match", "z_flagmodel", "z_num", "m_now", "z_cal", "@3",
    "#Default solution is not really excellent solution", "c_num", "c_his", "c_card", "core", "steering", "second", "comment",
    "!Then we need somebody to do something about the situation", "good", "z_2025", "still",
]


# --- Antti's spine (2026-12-05): 1 intro, AI can't be controlled; 2 anatomy of the factory;
# --- 3 calibration; 4 the genesis story; 5 the human-LLM duality
P["s_cant"] = join(P["g1"], cut("evals", "The AI is the genie.", "can't trust the genie."))
P["s_made"] = join(cut("talk", "trainings from factory trained to 200 at my customers.", "one of my other customers.").replace("trainings from", "Trainings from"))
P["s_line"] = join(F("The factory can"), cut("talk", "create a full training from training strategy all the way to polished and tested and ready to publish training.", "ready to publish training."),
                   cut("talk", "Each training has a strategy that reminds the LLM of the real storyline.", "real storyline."))
P["s_where"] = join(cut("talk", "So where does the control live?", "So where does the control live?"), P["rules"])
P["s_goals"] = cut("talk", "All of it is spelled out as learning goals", "creating trainings.")
P["s_trad"] = cut("talk", "what I have settled on is actually quite traditional", "that traditionally has been.").replace("what I", "What I").replace("Of course, the scale is just like much larger", "The scale is just much larger")
P["s_training"] = join(cut("talk", "And using a factory is an act of training.", "And using a factory is an act of training.").replace("And using", "Using"),
                       cut("talk", "It's very similar to AI post-training", "AI post-training") + ".",
                       cut("talk", "you have to sample what it does", "you have to sample what it does").replace("you have to sample", "You have to sample") + ".",
                       cut("talk", "you have to judge basically, like, is this", "outputs that I really need?").replace("you have to judge basically, like, is this", "You have to judge: is this"),
                       cut("talk", "the more information you can pack into your feedback", "what you really need.").replace("the more", "The more"))
P["s_measure"] = join(F("In the autumn simulated students rated each module from 1 to 7. Module 7 was damaged on purpose. The original scored 4.3. The damaged copy scored 4.4."),
                      cut("talk", "the model figured that out.", "on the surface don't match.").replace("the model figured", "The model figured").replace("remeber", "remember"))
P["s_cal"] = cut("talk", "It is a great example of how the measurement system itself", "really calibrate right").replace("has gone though", "has gone through") + "."
P["s_scale"] = cut("talk", "Like an AI system could maybe write an email", "2 days of training.").replace("Like an", "An").replace("kind of answer", "answer").replace("not like create", "not create")
P["s_aim"] = join(F("I started in April"), cut("talk", "with the specific aim of actually making", "AI can be controlled.").replace("of actually making", "of making"))
P["s_force"] = join(F("Afterwards I compared two sessions side by side."), cut("m6", "That comparison found rules", "worse than no rule."))
P["s_dual"] = join(cut("evals", "In my imagination", "the duality of AI."), P["g3"])
P["s_common"] = join(cut("talk", "A great example where model can find issues.", "common sense in that case").replace("where model", "where the model").replace("But still: model", "But still: the model") + ".",
                     cut("talk", "default solution != really excellent solution", "default solution != really excellent solution").replace("default solution != really", "Default solution is not really") + ".")
P["s_card"] = join(P["c_num"], cut("talk", "The 120 words was so mechanistic.", "3-5 short sentences."), P["c_card"])
V["spine1"] = [
    "#AI can’t be controlled", "walls", "jan", "s_cant", "resp", "s_aim", "s_scale", "s_made",
    "#The anatomy of the factory", "s_line", "@1", "s_where", "@2", "layers", "s_goals", "s_trad",
    "#Calibration", "core", "s_training", "@4", "s_measure", "m_now", "s_cal", "@3", "trick", "changes",
    "#The genesis story", "z_intro", "x_word", "z_closer", "sims", "loaded", "s_force",
    "!The human-LLM duality", "s_dual", "eyes", "s_card", "s_common", "good", "differ", "still",
]


V["spine2"] = [
    "#AI can’t be controlled", "walls", "jan", "s_cant", "s_aim", "s_scale", "s_made",
    "#The anatomy of the factory", "s_line", "@1", "s_where", "@2", "layers",
    "#Calibration", "core", "s_training", "@4", "s_measure", "m_now", "s_cal", "@3", "changes",
    "#The genesis story", "z_intro", "x_word", "z_closer", "sims", "s_force",
    "!The human-LLM duality", "s_dual", "eyes", "s_card", "s_common", "@7", "still",
]

# --- the real spine, in his words (2026-12-05 16:07) and the context-window line (15:58)
P["s_notbelt"] = cut("talk", "that factory is not like a conveyer belt.", "From that follows scale only").replace("that factory", "That factory").replace("conveyer", "conveyor") + "."
P["s_window"] = join(F("The LLM doesn’t"), cut("talk", "hold what you need in your immediate context window.", "immediate context window.").replace("in your immediate", "in its immediate"),
                     cut("talk", "this is at the heart of what I'm doing for the LLM with the factory.", "with the factory.").replace("this is", "This is"))

V["spine3"] = [
    "#AI can’t be controlled", "walls", "jan", "s_cant", "s_aim", "s_scale",
    "#The anatomy of the factory", "s_line", "s_notbelt", "s_made", "@1", "s_window", "s_where", "@2", "layers",
    "#Calibration", "core", "s_training", "@4", "s_measure", "m_now", "s_cal", "@3", "changes",
    "#The genesis story", "z_intro", "x_word", "z_closer", "sims", "s_force",
    "!The human-LLM duality", "s_dual", "eyes", "s_card", "s_common", "@7", "still",
]

if __name__ == "__main__":
    import sys as _s
    for n in (_s.argv[1:] or ["free"]):
        if n.startswith("9") or n.startswith("final") or n.startswith("spine"):
            LEDE = P["aim"]
            NOTE_FULL = n.startswith("final")
            if n.startswith("spine"):
                LEDE = "This is how a training factory works."
        print(build(n, V[n], "s6" if n == "free" else ("s8" if n == "free2" else "s9")))
