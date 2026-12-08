# Training factory paper: handover, 2026-12-08 19:10 (Helsinki)

Antti, 19:06: "uuh. this session now is spent. commit work and another session needs to pick up."

## Start here: the point of view

Antti, 19:05: "the point of view is creation with quality. to control the LLM enough but still having the LLM create with you. Training the LLM is just a necessary part of that."

What point of view means to him (19:03): "point of view is to select one (few) ways to really look at the world in my own way. Then describe from that viewpoint. you/we haven't really selected that. (some would call framing)."

Readings he rejected the same evening: point of view as "owning the doing" (first person, dates), and "working with AI is training" (the trainer's eye).

Nothing has been written from this viewpoint yet. The next step is a talk with him, not a draft: show him how the paper would be described from the viewpoint in a handful of lines, get his yes, then write.

## His verdict on the current text

18:59, after his own two passes: "It still does not flow. repetition etc. And I don't really see the depth here. Quite generic stuff."

Claude's read, sent to him, not confirmed: every paragraph opens on a claim, so the text reads as thirty topic sentences; the order is by concept, so the dates jump; one loop (a correction becomes a rule) is told four times; rules, checker, judges, simulated students and sampling are a parts list anyone could write, and the moments only he has get a sentence or two each. Cause: the squint gave every judge finding a row of its own (31 rows). He named the same overreach on the corner paper that evening. Do not answer a judge finding with a new row or paragraph.

Two proposals sent to him, both unanswered:
- Follow one thing through the factory (Module 1 with its 17% to 75%, or this paper) and stop describing the factory.
- Describe each part by two questions: what does it control, and what does it leave the LLM free to create? Too little control gives the average (the banned word written anyway, the rating that scored a gutted module higher). Too much kills the creating (all rules loaded at once, "under 120 words"). The LLM does create with him ("Actually: the model figured that out", the factory found the long replies). Figure 1's subtitle already says "the loop inside a node finds its own way · the control lives on the edges". Open question to him: is the conveyor belt a picture of too little control or of too much?

## Where the text is

- `drafts/training-factory.edit.md`: HIS live editing copy, snapshot of `~/Projects/bosser-paper-scores/run-graph/training-factory-edit.md` on his Mac as of 19:07. A claim (squint row) above every paragraph. Sections 0 to 2 are his own edit; sections 3 to 6 are his second pass over an edit-forward made in his manner. He cut the cohort paragraphs and left several claims without bodies. His note at claim 3.2: "NOTE to claude: missing the scoring here." (the scores on depth, point of view, stance and story as one of the catches). The Mac file is the original; if he keeps editing there, read it again.
- `drafts/variants/e4.fragment.html`, `e4.html`, `e4.edit.md`: edit pass four, the longer text that is on the reading artifact and in `docs/cases/training-factory/index.html` (draft PR 6). Scored 74/66/78/68/64, Voice 70, against e3 63/56/72/58/48. It is NOT the working text any more.
- `drafts/training-factory.squint.md`: squint v9 between the markers, earlier squints below with his comments. Treat it as a record, not as the plan: the rows are what made the text generic.
- `drafts/training-factory.scores.md`, `drafts/training-factory.transcript.md` (every message of his, verbatim).
- Reading artifact: https://claude.ai/artifact/LXBkf4L9GYfoZKATUdbwsB (slug 9e149300-35df-4e01-9b08-735ca94ab366, version 1796742761-167c): squint v9, then e4, Figure 1 the original graph, Figure 2 the graph with the checks, Figure 3 the signal. Build: `python3 scripts/training-factory/page_from_fragment.py <fragment>`, copy to the docs page, `python3 scripts/training-factory/artifact_build.py`, publish `/home/user/artifact-tf/index.html`.
- Other drafts exist only on his Mac in `run-graph/`: w1.md (first full text there, its own judge run 70/63/76/60/62) and w2.md.

## Pictures

He asked for two pictures of the graph: "one without the ckecks. Second with the checks", then "the original without was nicer. just give me that". So Figure 1 is the original graph (`figures/fig1.html`, untouched) and Figure 2 the redraw with one catch per type of failure (`figures/proto-l.html`). His verdict on Figure 2 and on the failure-type mapping is still open. The scoring is missing from the catches there too.

## How he edits (read `antti-language-edits` in project memory)

"I think a lot of missing score is actually just better language." "we will own frew thinkgs." From his diff: "my", name who acts, the verb for what happened ("prompted"), say it flat ("can certainly"), no neat antithesis or slogan, his raw spoken words stay ("yucky linear factory"), the full noun, the fresh fact ("Now: 400+"). Do not polish his grammar.

## Standing rules

Positive frame. Every sentence moves the story. Should read as 90% his sentences. No customer or employer named; "a cohort", "a customer". He names the training "Agentic Engineering 101". Never write "I damaged Module 7". Sparring: answer and wait. PR 6 stays draft.

## Facts

- Verified in agents-102: compound skill 22 April (983bd83a); session start about 572 to 93 lines on 25 April (844e3be3); rating 4.4 against 4.3 on Module 7; one idea stated cold: Module 1 75% against 4%, Module 7 50% against 0%, baseline Module 2 21%, Module 3 17%, Module 5 8%, Module 8 4%, Module 1 from 17% when its idea moved to his wording (`curriculum/evals/teaching/README.md`); theory plan (`theory-plan.md`); retest of his own picks 5 of 6 (e74c68da).
- His own numbers in the edit: 55 rules two days after 22 April, 300 by the end of May, "Now: 400+".
- Only he has: what the next cohort said after the theory plan; what the next two trainings reused and how much faster they were built; what the factory costs him.
