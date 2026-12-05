# Strategy: the training factory paper

Status: the spine and the writing standard are Antti's (2026-12-05). The red yarn sentence, hidden points, stance and frame below are still Claude's PROPOSAL for him to correct.
This file is to the paper what a training's strategy doc is to a training: it reminds the model of the real storyline. Every writer and every check loads it first. Order of work follows `agents-102/curriculum/story-craft.md`: strategy first, then the titles alone until they tell the story read cold, then the bodies, then judges.

Why this file exists (Antti, 2026-12-05): "I think we actually need a 'strategy' for LLM and me for this. ... this is not prose that I'm after. I'm actually more inclined toward almost like lecture. 'This is how a training factory works'. Now you are so much into combining few articles that there is no 'spine'. Not what I call a red yarn. The backbone. Each training has a strategy that reminds the LLM of the real storyline."

## The real spine (Antti, 5 December 2026, 16:07)

"this is the real spine of the article. Now you have something to carry though the 5 sections I named. (the architecture of the training factory. And that factory is not like a conveyer belt. It is a factory to create quality, insight and amplification. From that follows scale only)"

So: the architecture of the factory is what is carried through all five sections. Not a conveyor belt. It creates quality, insight and amplification. Scale only follows. This replaces Claude's earlier red yarn proposal below wherever the two differ. The conveyor drawing is withdrawn; three prototypes for Figure 1 are in `scripts/training-factory/figure_protos.py` (A the context window, B three halls on one floor, C the loop around rules and taste), waiting for his comments.

Confirmed by him the same afternoon (16:32 to 16:38): the architecture is a graph, not a loop ("Maybe 'graph engineering' instead of loop engineering"; to Claude's reading, a graph of loops with the control on the edges and scale from the shared nodes: "yes. now I digging"). Figure 1 is now: strategy in, a graph of loops with one shared node (rules and taste) and one feedback loop through him, quality, insight and amplification out, only then scale ("add clearer feedback loop (one could be enough) ... put the two together"). The signal figure (thin strategy signal, sieve, lens, amplifier) is for the later sections ("G is also great for later sections").

How the architecture is carried through his five sections (Claude's proposal, his to correct):
1. AI can't be controlled: the loop inside a node. The genie.
2. The anatomy: the graph. Not a conveyor belt; quality, insight, amplification; scale only follows. Figure 1.
3. Calibration: the one feedback loop. What was found is written back; the measures themselves calibrated.
4. The genesis story: 24 April, a rule in a node with no edge that forces it.
5. The human-LLM duality: his node on the loop. Default is not excellent; the signal figure.

Thesis settled (Antti, 5 December 2026, 17:16): "the 'ai can't be controlled' is clearly not a key point to me." Control is the way in, not the thesis. The thesis is the real spine above: the architecture; not a conveyor belt; quality, insight and amplification; scale only follows. Working title from his words: "This is how a training factory works." "AI can be controlled." is no longer the title to defend.

## Form

A lecture, not an essay. "This is how a training factory works." Laid out at the level he lays mechanics out for students. The reader walks the factory line once, station by station. The four figures are the lecture's boards.

## The red yarn (one sentence)

A training goes from strategy to correct details, and at every station the model's default is passable, not excellent; the factory is how my choices get encoded and forced at each station, and what is left over is my job.

Carried through the lecture as his own question, asked again at every station: "So where does the control live?" The answer is the same each time, one layer deeper: in what he encoded, and in a check that forces it.

His words it is built from: "how to create a true agent system that can go from strategy to correct details in a trustworthy manner"; "default solution != really excellent solution"; "the core activity is encoding your own taste and your own choices and your own will"; "Passable won't do"; "What I still do that factory cannot: I challenge the model."

## The spine (Antti, 2026-12-05, his own)

"I will give you the possible spine. 1. intro ai can't be controlled 2. anatony of the factory (as drawn as factory) 3. calibration 4. the genesis story. 5. the human-LLM duality"

1. Intro: AI can't be controlled. (His January 2025 line and the genie; then the April aim against it.)
2. The anatomy of the factory, drawn as a factory. (From strategy to a tested training; where the control lives; the layers.)
3. Calibration. (Encoding taste; using a factory is an act of training; the measurement system calibrated over many updates.)
4. The genesis story. (24 April 2026, the session where a loaded rule did not hold.)
5. The human-LLM duality. (Genie and lion tamer; the model finds issues and misses the common sense; what he still does.)

## Writing standard (Antti, 2026-12-05)

"The point of view and dimensions really like really being on point. Really tight writing. One really has to make each sentence count."

- Every sentence: what does the reader lose without it? If nothing, cut it.
- He is on the page where the argument turns: a date, a number, or his own quoted words.
- One job per part. No restatement unless the meaning has changed.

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

Live case, 5 December 2026 (candidate for part 2 or 5): Claude drew the factory as a conveyor from the paper's own sentences, without loading how the factory runs. His words: "this is an excellent showcase how the LLM (you) don't hold what you need in your immediate context window ... this is at the heart of what I'm doing for the LLM with the factory."

## Rules for the text

- 90% his own text as is; sentences may be sliced and recombined; fillers and small fixes for the rest. Checked by `scripts/training-factory/check_paper.py` before any judge reads.
- Less is more. No pep talk. No consultancy talk. No em-dashes.
- About 6 pages, 15 to 20 minutes, about 2 pages of figures.

## Open, only Antti can settle

- The anatomy (part 2) and Figure 1: he says the conveyor drawing is wrong. Do not redraw until he has corrected Claude's guess.

- Is the red yarn sentence his?
- Stations 3 and 4 (strategy, titles) have almost no text of his yet. The lecture needs him to tell them.
