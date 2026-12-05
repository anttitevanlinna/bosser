# Strategy: the training factory paper

This file is to the paper what a training's strategy doc is to a training: it reminds the model of the real storyline. Every writer and every judge brief loads it first. Built the way his red yarn is built (agents-102 `curriculum/evals/teaching/red-yarn/`): one viewpoint, one drawing, and each section saying what the viewpoint means there. Status 5 December 2026, 17:25: the viewpoint sentence, the five section names and the writing standard are Antti's words. The "here it means" lines, the table and the beliefs are Claude's draft for him to correct.

## The viewpoint (one sentence, held in every section)

A training factory is not a conveyor belt. It is a factory to create quality, insight and amplification. From that follows scale only.

Held against: the common picture of AI as a faster belt. More text, sooner.

## The one drawing

Figure 1. Strategy goes in. A graph of small loops works from one shared core, rules and taste. Two loops feed back: LLM self-correction, and the one through me. Everything converges in the module library. Out comes quality, insight and amplification. Only then scale.
The same drawing returns in every section with one part lit. Its geometry never changes.

## The spine: his five sections, what the viewpoint means in each, what is lit

1. **AI can't be controlled.** Here it means: the belt. One model, one pass, walls of text. Nobody can read it all. Lit: one node alone. Short, a way in, not the thesis.
2. **The anatomy of the factory.** Here it means: the other picture. The whole graph, said once, plainly. Lit: all of it, scale still dashed.
3. **Calibration.** Here it means: quality is calibrated, not declared. The measures themselves took many updates. Lit: the judges, me, the arrow back into rules and taste.
4. **The genesis story.** Here it means: the day it ran like a belt. 24 April: the rule was in the window, three writers in parallel, a done summary, and the quality was not there. What forced it became the edges. Lit: the self-correction loop.
5. **The human-LLM duality.** Here it means: insight and amplification come from the pair. The model finds the issues. Its default is not the excellent. I keep kicking, and it is my quality that gets amplified. Then, last, scale: 200 trained, a second factory. Lit: me and the core, then scale drawn solid.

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
