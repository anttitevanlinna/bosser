# Strategy: the training factory paper

Status: PROPOSAL by Claude, 2026-12-05, for Antti to correct. Nothing here is decided until he says so.
This file is to the paper what a training's strategy doc is to a training: it reminds the model of the real storyline. Every writer and every check loads it first. Order of work follows `agents-102/curriculum/story-craft.md`: strategy first, then the titles alone until they tell the story read cold, then the bodies, then judges.

Why this file exists (Antti, 2026-12-05): "I think we actually need a 'strategy' for LLM and me for this. ... this is not prose that I'm after. I'm actually more inclined toward almost like lecture. 'This is how a training factory works'. Now you are so much into combining few articles that there is no 'spine'. Not what I call a red yarn. The backbone. Each training has a strategy that reminds the LLM of the real storyline."

## Form

A lecture, not an essay. "This is how a training factory works." Laid out at the level he lays mechanics out for students. The reader walks the factory line once, station by station. The four figures are the lecture's boards.

## The red yarn (one sentence)

A training goes from strategy to correct details, and at every station the model's default is passable, not excellent; the factory is how my choices get encoded and forced at each station, and what is left over is my job.

Carried through the lecture as his own question, asked again at every station: "So where does the control live?" The answer is the same each time, one layer deeper: in what he encoded, and in a check that forces it.

His words it is built from: "how to create a true agent system that can go from strategy to correct details in a trustworthy manner"; "default solution != really excellent solution"; "the core activity is encoding your own taste and your own choices and your own will"; "Passable won't do"; "What I still do that factory cannot: I challenge the model."

## The spine: titles only, read cold

1. AI can be controlled.
2. This is how a training factory works.
3. It starts with a strategy that reminds the model of the real storyline.
4. Then the titles alone have to tell the story.
5. Then the writing: a rule in context is not a rule in the output.
6. So every rule gets a check, and "done" waits for it.
7. Then the checks get checked: results and what looks on the surface have to match.
8. Default solution is not the really excellent solution.
9. Using a factory is an act of training.
10. What I still do that the factory cannot.

Each title is one station of the line (Figure 1 is the map and comes at title 2). Each station gets the same three moves: what the model does by default there, what forces the better result, one dated case.

## Hidden big points (never stated as a list in the paper)

- Control is rules plus checks that force. A prompt is a wish.
- The measurement system itself has to be calibrated before it can be trusted.
- The default is passable. Excellence has to be put in, and it is somebody's own.
- The work does not go away. It moves to encoding, sampling and challenging.

## Who "us" is

Antti, first person, the builder who has been through each station and shows the scar at it. The reader is the hero: a leader or a very smart L&D person who has tried a few times to make agents and is on the verge. A legal department could walk the same line with contracts. The paper is the guide standing beside them. An AI transformation lead reads along and nods.

## Stance on the future (held as a question)

When the model's default is passable for everyone, where does your excellent come from?
His position behind it: the Claude Code class of agents wins business work, and the people who do the encoding work get the control. A position he could lose a customer over: there is no shortcut, you have to do the work.

## Frame, and where it breaks

Frame: default solution is not the excellent solution; every station of the factory is a case of closing that gap.
Where it breaks: the factory forces only what has been expressed. Common sense and the not-yet-said stay with the person. ("A great example where model can find issues. But still: model misses the common sense in that case.")

## Evidence allowed

Dated, first-hand, his words: 24 April 2026 session; the damaged module ("the model figured that out ... I flagged that results and what looks on the surface don't match"); the 2 December card; this paper's own making (5 December: rule in notes, a quarter his text, steering); trained to 200 at his customers; the factory being replicated at another customer. No customer or employer named.

## Rules for the text

- 90% his own text as is; sentences may be sliced and recombined; fillers and small fixes for the rest. Checked by `scripts/training-factory/check_paper.py` before any judge reads.
- Less is more. No pep talk. No consultancy talk. No em-dashes.
- About 6 pages, 15 to 20 minutes, about 2 pages of figures.

## Open, only Antti can settle

- Is the red yarn sentence his?
- Stations 3 and 4 (strategy, titles) have almost no text of his yet. The lecture needs him to tell them.
