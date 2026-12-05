# Strategy: the training factory paper

This file is to the paper what a training's strategy doc is to a training: it reminds the model of the real storyline. Every writer and every judge brief loads it first. Built the way his red yarn is built (agents-102 `curriculum/evals/teaching/red-yarn/`): one viewpoint, one drawing, and each section saying what the viewpoint means there. Status 5 December 2026, 17:25: the viewpoint sentence, the five section names and the writing standard are Antti's words. He answered the spine below at 17:23: "yes. each section builds on the core spine". So every section is the next step of the one viewpoint and the red yarn; a section that could stand in another paper is off the spine. Still open: what "insight" means in his sentence.

## The viewpoint (one sentence, held in every section)

A training factory is not a conveyor belt. It is a factory to create quality, insight and amplification. From that follows scale only.

Held against: the common picture of AI as a faster belt. More text, sooner. The part a reader can disagree with: you do not build it for scale, you build it for quality.

## The one drawing

Figure 1. Strategy goes in. A graph of small loops works from one shared core, rules and taste. Two loops feed back: LLM self-correction, and the one through me. Everything converges in the module library. Out comes quality, insight and amplification. Only then scale.
The same drawing returns in every section with one part lit. Its geometry never changes.

## The heart (his words, 17:32 and 17:33)

"it takes rounds of wrong for me to know what I really want. I pretty much never spell out the right concept and right quality at start of true creation session"
"So: the generation and quality is bounded by my learning first. Then factory encodes that and makes it into an instrument for quality."

So: my learning sets the ceiling. The factory encodes what I learned and turns it into an instrument for quality. A conveyor belt needs the specification on day one; this factory gets it from rounds of wrong. This is the one doubt aimed at the author, and it is why the loop through me exists. Use each sentence once: the first in section 5, the second where the anatomy is named or as the turn into section 3.

## The red yarn

The LLM holds only what is in its context window. Every part of the factory answers that: put the right things in, then check what comes out, because being in context does not force the output.
His words: "the LLM (you) don't hold what you need in your immediate context window ... this is at the heart of what I'm doing for the LLM with the factory." And from 24 April: the rule was loaded into context and the model broke it anyway. "A rule in memory that does not force is worse than no rule."

## The spine: his five sections, one claim each, what is lit in the drawing

1. **AI can't be controlled.** The way in. One model, one pass, walls of text. More is not the goal. Lit: one node alone. Short, not the thesis.
2. **The anatomy of the factory.** Where quality is made: what goes into the context, and what checks what comes out. The parts are named here; why each exists comes in 4. Lit: all of it, scale still dashed.
3. **Calibration.** Where insight is made: a measure that does not drop when the idea is removed sees nothing. 4.4 against 4.3, then 75% against 4%. Lit: the judges, me, the arrow back into rules and taste. (Open with him: whether "insight" means this, or the insight in the content.)
4. **The genesis story.** Why the anatomy looks like this: 24 April, the day it ran like a belt. A rule in context is not a rule in the output. Each failure built an edge: the text search caught the banned word, the simulation caught the closer, I caught the done summary. Lit: the self-correction loop.
5. **The human-LLM duality.** Where amplification is made: the model finds the issue, its default is not the excellent, my call is written back every session. It is my quality that gets amplified. Close: from that came scale, 200 trained, a second factory, and its mechanism, the module library. Lit: me and the core, then scale drawn solid.

## What changes hands (the thread is one job, met five times)

| Section | The model | Left with me |
|---|---|---|
| 1 | writes everything | reading everything, which cannot be done |
| 2 | writes and checks inside the graph | the strategy and the calls |
| 3 | judges against my rules | calibrating the judges |
| 4 | corrects itself where a check forces it | building the check |
| 5 | finds the issues | the common sense, and what excellent is |

## Phrases that return, in the same words, never explained twice

- "not like a conveyor belt" (2, again in 4)
- "From that follows scale only" (2, and as the close of 5)
- "Default solution is not really excellent solution" (5, prepared in 1 by "passable")
- "It is my quality" (the last line)

## Beliefs the reader leaves with

- A factory built for scale gives me passable at scale.
- The work is encoding my taste and calibrating the checks.
- The model corrects itself against my rules. I correct the rules.
- Scale is what I get after, not what I build for.

## The rule that governs everything

No section promises scale. Each one says what is made there. Scale appears once, at the end, as what followed.

## Mood and undertone

Mood: 1 recognition, 2 clarity, 3 patience, 4 a scar, 5 ownership.
Undertone: passable won't do. ("this here is an example of the hard work to find something really good. Passable won't do.")

## Form and writing standard (his)

A lecture, not prose: "This is how a training factory works." Working title in his words: "This is how a training factory works." Control is the way in, not the thesis ("the 'ai can't be controlled' is clearly not a key point to me").
"The point of view and dimensions really like really being on point. Really tight writing. One really has to make each sentence count."
"Spine, spine spine. Clarity and really taking a viewpoint and holding that."
Red yarn rule: "It is not to add sentences. IT IS TO ALIGN on common theme."

## Rules for the text

- 90% his own text as is; sentences may be sliced and recombined; fillers and small fixes for the rest. `scripts/training-factory/check_paper.py` runs before any judge reads.
- The old storyline is only a quarry ("the old storyline was not going to rise to the height. have no mercy").
- Evidence allowed, dated and first-hand in his words: the 24 April 2026 session; the damaged module ("the model figured that out ... I flagged that results and what looks on the surface don't match"); the 2 December card; trained to 200 at his customers; the factory being replicated at another customer. No customer or employer named.
- Less is more. No pep talk. No consultancy talk. No em-dashes.
- About 6 pages, 15 to 20 minutes, about 2 pages of figures.

## His words this strategy is built from (5 December 2026)

"I will give you the possible spine. 1. intro ai can't be controlled 2. anatony of the factory (as drawn as factory) 3. calibration 4. the genesis story. 5. the human-LLM duality"
"this is the real spine of the article. Now you have something to carry though the 5 sections I named. (the architecture of the training factory. And that factory is not like a conveyer belt. It is a factory to create quality, insight and amplification. From that follows scale only)"
"Maybe 'graph engineering' instead of loop engineering." / "yes. now I digging. but add clearer feedback loop (one could be enough) ... put the two together." / "I would place 'module library' where stuff converges. Below picture: 'LLM self-correction'."
"this is an excellent showcase how the LLM (you) don't hold what you need in your immediate context window ... this is at the heart of what I'm doing for the LLM with the factory."

Earlier versions of this file (the line-of-stations form, the "So where does the control live?" yarn) are in git history and are superseded.

## The layer between strategy and sentences: focal points (2026-12-05 evening)

Antti: "the red yarn is really to develop a concept bit by bit." "I predict the strategy is kind of there. Now the real focal points according to that. Then sentences can fall in."

The concept the yarn develops (confirmed): the factory as an instrument for quality. "Instrument" is a working word; the reader's word is taste. His sentence: "By creating a factory that encodes and guardrails to my taste, I created a training factory in the end."

Focal points, one per section: the thing the eye latches on to, and the bit of the concept it hands over. PROPOSED by Claude from round two, not yet confirmed by him.

| Section | Bit of the concept | Focal point |
|---|---|---|
| 1 Way in | The model does not hold my taste | The conveyor-belt drawing of 5 December, struck out; "You don't really understand how the factory works." |
| 2 Anatomy | Taste is encoded and guarded | Figure 1, the hero picture |
| 3 Calibration | The check has to be able to see good | 4.3 against 4.4 (picture: two measures) |
| 4 Genesis | In context is not in the output | One banned word, four LLM instances; who caught what: the grep, the persona reader, me |
| 5 Duality | I learn my taste through rounds of wrong | 390 to 470 words, "under 120 words", "3-5 short lines"; close on "I created a training factory in the end." |

Order of work from now on (the mini-factory): strategy, then focal points approved by him, then sentences built around each focal point from his text, then the share check, then a latch check (is each section's focal point on its first screen), judges last.
