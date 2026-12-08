# Scores: your own corner when the AI starts to learn everything

Rubric: `drafts/paper-rubric.md`, version 2. Bar: 85 to 90 on every dimension.

## 2026-12-05, the spine (commit of this file's first version)

What was scored: `drafts/your-own-corner.spine.md`, seventeen of Antti's existing sentences in six beats. It is not prose yet. Three independent judges per rubric version, fresh context, each also reading two published articles in the same context.

| Rubric | Judge | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|---|
| v2 | 1 | 77 | 64 | 40 | 56 | 67 |
| v2 | 2 | 68 | 56 | 32 | 53 | 60 |
| v2 | 3 | 70 | 61 | 38 | 63 | 64 |
| **v2** | **median** | **70** | **61** | **38** | **56** | **64** |
| v1 | 1 | 68 | 43 | 32 | 60 | 62 |
| v1 | 2 | 68 | 42 | 32 | 58 | 64 |
| v1 | 3 | 65 | 44 | 30 | 60 | 62 |
| v1 | median | 68 | 43 | 32 | 60 | 62 |

The same judges on two published articles, version 2 medians: "Steering Without Reading All Text" 74 · 68 · 74 · 69 · 67. "The Next Hard Thing" 73 · 57 · 46 · 48 · 52.

## What all three version 2 judges say the reader does not get yet

1. Any sight of what the speaker ran, measured or retired. "A prediction is not a measurement" and "is superseded too" rest on the sentence alone. The only ground on the page is a link to the factory paper.
2. Why encoded local knowledge is not the "built-in human knowledge" that the bitter lesson says loses to the next model. Beat 2 raises it, beat 4 answers with "of course", and the page never closes it.
3. One meaning of "local". It moves between what the run showed, what customers showed, the stack, and "your own taste and your own choices and your own will", without the page saying whether these are one thing.

Also noted by two or more: the turn is reported, since "The answer is of course" arrives before the question has weight; "No document holds it" has no subject on this page; "You have to do the work and you can do the work" fails the removal test as a close; the title image, the corner, never returns in the body.

## What is already working

- Frame is the strongest dimension. Every beat is a case of the lens, and one judge applied it unprompted to a law firm's contract review and found it transfers.
- The order cannot be shuffled, and beat 5 makes the answer of beat 4 unstable. No other text in the run does that.
- "If the answer to 'could a competitor claim this?' is ever yes, the memory is growing but not compounding" reads as a test from practice.

Full judge reports: project files, `your-own-corner/judges/`.

## 2026-12-05, round 1: the first assembly

What was scored: `drafts/your-own-corner.md` at commit 12beec7, about 1,550 words, 69% Antti's own text as is. Three judges on rubric version 2, with "Steering Without Reading All Text" read in the same context as an anchor.

| | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|
| First assembly, median | 71 | 74 | 80 | 75 | 72 |
| Anchor article, median | 74 | 68 | 67 | 65 | 67 |

## 2026-12-05, set 1: five orders of the same material, plus the control

Antti's rule from this point: 90% original text as is, fillers and small fixes for the rest, sentences can be sliced, transcripts and messages count. The five variants are rebuilt from his sentences under that rule and differ in order and length. The control is the first assembly. Three fresh blind judges per text, one text per judge, no anchor. Original share is measured by `scripts/papers/original_share.py`.

| Variant | Original | Words | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|---|---|
| Control (first assembly) | 69% | 1,554 | 75 | 77 | 84 | 78 | 78 |
| Line first (whiteboard opens) | 91% | 1,504 | 76 | 68 | 84 | 70 | 75 |
| Kick first (rubric exchange opens) | 91% | 1,508 | 76 | 68 | 82 | 70 | 74 |
| Passage first | 91% | 1,480 | 73 | 68 | 84 | 70 | 72 |
| Workshop first | 91% | 1,493 | 72 | 67 | 83 | 72 | 72 |
| Short (about 700 words) | 90% | 708 | 70 | 66 | 76 | 66 | 67 |

Noise between runs is about 3 points, so:

- The order does not matter. The four long variants are within noise of each other on every dimension.
- Short loses on every dimension. The paper needs its length.
- The control wins narrative by 9 and stance by 8. Its joins, written by Claude, carried the argument. At 90% as is the pieces are his, and the steps between them are missing.

### What the fifteen judges of the 90% variants agree the reader does not get

1. How the stalled value-stream proposal shows that "the missing evidence is local". The story is about a decision that never came, not about missing evidence. Named by all 12 judges who read it.
2. Why choosing and "my quality" survive the bitter lesson when the 300 rules do not. "Those too" is followed by "Teach your AI to amplify your core", and the step between them is the ageing image alone. Named by all 15, and by all 3 judges of the control.
3. What the 200+ trained people and "Doing the work IS the strategy" have to do with the line. The close carries a second thesis, and it contradicts "strategy has always been choice". Named by 9 of the 12 who read it.

Also: "The answer is of course encoding the local knowledge..." is one long sentence that most judges could not parse, and it arrives before a question. "Yours to define" and "only the customers can judge" read as a contradiction in the short version, where the guess in between was cut.

### Where the material for those three steps already is

- The decision that never came is a case of deciding, not of evidence: "Building got cheap, deciding didn't" (slide `the-outcome-loop`), "Every other step is a decision ... None of those got cheaper."
- The step after "Those too": "Retire what the next model outgrows, add what it needs" (lecture `the-gate-is-a-claim`), and from The Next Hard Thing: "The LLM progression will keep solving the creation and composition. I learn that too, but I don't regard that as the main quest."
- What is local in a company: "the interviews you ran, the tickets your customers filed, your own analytics, the calls you made and why" (slide `generic-becomes-yours`), and the 200+ pattern as a measurement of his own: "Not from an assessment. From people trying to do real things."
- One name for what stays above the line: distinct, precise and creative, the three axes of The Next Hard Thing.

Full judge reports: project files, `your-own-corner/judges/set1/` (the key from label to variant is in `key.json`).

## 2026-12-05, set 2: four ways to fill the missing steps

Base: the line-first order. All four fill the three steps from his own material (slides, the site, The Next Hard Thing, the value-stream lecture). Three fresh blind judges per text.

| Variant | Original | Words | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|---|---|
| Steps filled | 92% | 1,741 | 72 | 70 | 83 | 75 | 73 |
| Steps filled, organised as three axes (distinct, precise, creative) | 92% | 1,967 | 70 | 66 | 82 | 73 | 67 |
| Steps filled, plus "start with customers, before agents" | 92% | 1,859 | 75 | 68 | 82 | 78 | 75 |
| Steps filled, without the rubric exchange | 95% | 1,702 | 74 | 68 | 80 | 75 | 72 |

- Stance rose 5 to 8 points over set 1. The decision story now stands under "deciding didn't get cheap", and "That sells less of my training. It is still where to start." is a position with a cost.
- The three axes hurt. Judges read them as a second paper next to the line.
- The rubric exchange is within noise either way. It stays, as the one instance of "my quality".
- Narrative did not move.

## 2026-12-05, the combined version

`drafts/your-own-corner.variants/c1-combined.md`: the best of both sets, 92% original, 1,674 words. The decision story comes before "strategy has always been choice", the evidence that the fluff automates moves up to where the line is first crossed, the 500-people pattern is the local evidence, and the close retires and adds.

| | Original | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|---|
| Combined version, median of three | 92% | 78 | 72 | 85 | 76 | 76 |
| Best 90% variant of set 1 | 91% | 76 | 68 | 84 | 70 | 75 |
| Control, first assembly | 69% | 75 | 77 | 84 | 78 | 78 |

This is the best version at 90% original, and it is about ten points under the bar on four of five dimensions.

### What 33 judges across the three rounds keep missing, and only Antti can supply

1. **What in the corner lasts through a model release.** The paper says "the answer is of course encoding the local knowledge", then "Those too", then "gets better only when somebody writes it down". Judges cannot tell whether to keep writing things down. Claude's join, "The rules were never the core. The activities are.", did not settle it: all three judges of the combined version read it as one more contradiction.
2. **Why the decision never came.** "The leadership had not done the analysis" and "the human principle" name a cause without showing it. Every judge who read the story asks, in all three rounds.
3. **Who is getting old.** "It is like a person getting old" sits at the turn, and judges cannot tell what ages: the company, the person, or the encoded knowledge.

### What the rounds say about the method

- Order and selection are worth about 4 points of narrative and 6 of stance. Across nine 90% variants and 27 judges, every narrative median sits between 66 and 70.
- The 69% control still leads narrative by 5. Its joins were Claude's sentences. At 90% original the joins have to be his.
- Sentences from the slides are the ones the voice guard flags most ("A prediction is not a measurement", "Agents make the slow step cheap"). His articles, messages and the signed lecture story pass.

Full judge reports: project files, `your-own-corner/judges/set2/` and `your-own-corner/judges/c1/`.

## 2026-12-05, set 3: three fresh writers with little context

Antti: "Remember: you have plenty of material to use. Remember: you will get grounded, subagent may unlock fresh thinking with less context". Three writers got only his words (transcript, 31 published articles, quotes) and the 90% rule. They saw no earlier draft, no scores and no judge reports. One judge read one text, three judges per text.

| Variant | Original | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|---|
| w2, two bets | 93% | 75 | 74 | 84 | 78 | 73 |
| w3, local moves | 98% | 80 | 72 | 78 | 82 | 71 |
| w1, core and disclaimer | 98% | 72 | 62 | 73 | 68 | 66 |

- The fresh writers land on the same plateau as the earlier sets. Less context did not lift the numbers by itself.
- It did find two things the earlier sets missed. All three opened on his own stake without being told ("I'm a consultant so I'm dead as business", "Current best-in-class agentic coding tools easily surpass my peak performance in my career"). And w2 found the turn in his own training: Mollick's two views (define the outcome and let the agent find its path, or map the unwritten work first), which answers "which of the two are my rules?" from his material.

## 2026-12-05, version D, the converged version for his read

Antti: "it is time to really have a read. Converge to what you see as optimal in few passes. I'll sample and give you feedback from actual read." Version D takes the opening of the fresh writers, the turn on Mollick's two views, his signed value-stream story as "I have tried the map", the rubric exchange as the one instance of "my quality", the 500-people pattern as his own run, and his football and bitter-lesson messages as the close. Scored copy: `drafts/your-own-corner.variants/d1-converged.md`.

| | Original | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|---|
| Version D, median of three | 91% | 80 | 77 | 86 | 81 | 82 |
| Judges one by one | | 80, 80, 82 | 77, 75, 78 | 86, 86, 87 | 78, 82, 81 | 80, 84, 82 |
| Combined C1 | 92% | 78 | 72 | 85 | 76 | 76 |
| Control, first assembly | 69% | 75 | 77 | 84 | 78 | 78 |

The best version so far at any share of his text, and the first where the three judges agree within four points on every dimension. Narrative, at 77, is the furthest from the bar.

All three judges named the same three gaps:

1. At "So which of the two are my rules?" the reader cannot tell what has little to defend and what is "something else". "There is actually quite little to defend here." has no referent.
2. "And my quality can be wrong" is followed by a run in which nothing of his was wrong beforehand.
3. The undecided proposal shows urgency fading. The reader has to build the step from there to "the local knowledge is not a map".

Still flagged by the voice guard: "The actionable stance is: strategy has always been choice and knowing your core." and "Teach your AI to amplify your core." (both his own messages, kept), and the slide lines "Choosing the outcome, placing the bet, reading the signal even when it says no." and "The weights hold the written record."

### Pass 4, after the scoring, not scored

`drafts/your-own-corner.md` and the doc. Three small fixes for the three gaps, 90.9% original by the tool:

1. Joins of Claude's at the hinge: "Take the method first.", "They are not a map of how the work flows.", "and every one of them is a choice", and after the story "So the map was the cheap part."
2. His own text from *Rebranding: Agentic Strategy* after the run: "The curiosity was always there before. The practical "how" was the gap." and "Digital, agile, cloud: a leader could govern from above. We just knew better a priori. Of course we did not. We just felt like we did."
3. The close now says "the local knowledge is not the map".

Open for Antti's read: "What would change my mind" and "That sells less of my training" are slide lines moved into his first person. What the run showed him he had wrong is still told with a general line of his, not a specific one.

The share tool is an upper bound. Its corpus held three model-generated drafts (removed), and Claude's bracketed notes inside the transcript count as his. The sentences that are Claude's are listed by hand and set in italics in the doc.

Full judge reports: project files, `your-own-corner/judges/set3/` and `your-own-corner/judges/d1/`.

## 2026-12-05, version E, on the loop, not scored

Antti after reading version D: "Really nicely fluent. Go see how training strategies work. Go see how I do spine/red yarn." He approved the loop ("good") and asked for the next version and a hero picture, then: "skip judging this round. I'll read once you have it." So version E has no scores. What changed and why is in `drafts/your-own-corner.strategy.md`. Version D after pass 4 is kept as `drafts/your-own-corner.variants/d2-converged-pass4.md`.


## 2026-12-08, version F, the two pictures

Antti: "send to scoring like the other thread did". What was scored: `drafts/your-own-corner.md` at 8000b36, frozen as `drafts/your-own-corner.variants/f2-scored.md`, 1,686 words, before scene 3. Three fresh blind judges on rubric version 2, one text per judge, no anchor. The two figures were read as SVG.

| | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|
| Version F, median of three | 72 | 66 | 76 | 70 | 72 |
| Judges one by one | 72, 72, 74 | 66, 66, 66 | 74, 76, 76 | 68, 70, 70 | 70, 72, 73 |
| Version D, for comparison | 80 | 77 | 86 | 81 | 82 |

Version F is 8 to 11 points under version D on every dimension. The judges agree within 2 points on every cell, so this is not noise.

What the judges say the reader does not get yet:

1. **What customers actually judged.** All three: "Only the customers can really judge" rests on assertion. The 500-person pattern shows people finding their own processes, not customers judging his quality, and no customer evidence is shown changing one of the 300 rules.
2. **What choosing would have looked like in the value-stream case.** All three: the story shows a decision that never came, which has a rival reading (a busy company). "What remains is choosing" is told, not lived. Two judges: "choosing" slides from a company's bet to the author's taste in pictures, and the company drops out.
3. **The answer arrives before the question.** Two judges: "It actually is two things" in paragraph four gives the reader both acts up front, so the bitter lesson checks a map they already have instead of taking the first answer away.

Also named by one judge: which of the 300 rules the next model will learn and which are choices it won't. The line has no example.

What D had that F dropped: the Mollick turn, "So which of the two are my rules?", and the rubric exchange as the one instance of "my quality". The scene 3 techniques (`drafts/your-own-corner.a101-techniques.md`) speak to gaps 1 and 2: "Test the switch, not the solution" is a customer judging, and "Fix the output, then fix the rule" is the line between a rule and a choice.

Full judge reports: `drafts/your-own-corner.judges-f2/`.

## 2026-12-08, the squint scored (rows only, read cold), with two placements of the Agents 101 techniques

Same ask ("send to scoring like the other thread did"), done the way the factory thread scored its squint: three blind Opus judges, rows only (no bodies, no bet line, pictures as [picture]), three squints in one context, reading order varied (KMN, NKM, MNK), told the intended shape (first person, one question carried, two acts on two pictures, positive form, open ending, evidence in the bodies, technique rows are hints). Five rubric dimensions as far as rows show them, plus Flow (does each row answer the "then what?" of the row before). Pack: `drafts/your-own-corner.variants/squint-judge-pack.md`.

- K: squint v1 as it stands on the read copy (39 rows with the title rows).
- M: K plus an act three of its own, "There are techniques that really can do this", six rows before "You have to keep moving" (`variants/squint-m-scene3-own.txt`). Claude's proposal of 10:45.
- N: K with the same five technique lines spread into sections 2, 3, 4 and 5 (`variants/squint-n-techniques-spread.txt`). His word: "intermix".

The five lines, all his (Agents 101): "Fix the output, then fix the rule" / "Groundedness protects the floor; steering raises the ceiling" / "You design the loop and own the yardstick" / "Test the switch, not the solution" with "Their answer is the evidence. The plan is still the hypothesis." / "No model release so far has told anyone what good means in your company."

| Squint | Frame | Narrative | Point of view | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| K, as it stands (median) | 70 | 66 | 76 | 71 | 72 | 64 |
| K, judges one by one | 63, 71, 70 | 64, 74, 66 | 76, 80, 74 | 71, 75, 68 | 72, 76, 68 | 65, 64, 62 |
| N, techniques spread (median) | 71 | 66 | 76 | 73 | 76 | 64 |
| N, judges one by one | 66, 75, 71 | 65, 72, 66 | 76, 82, 74 | 73, 78, 70 | 76, 80, 71 | 67, 64, 63 |
| M, scene 3 on its own (median) | 63 | 58 | 71 | 69 | 70 | 53 |
| M, judges one by one | 57, 64, 63 | 56, 61, 58 | 71, 73, 70 | 69, 71, 68 | 70, 72, 67 | 56, 52, 53 |

Reading:

- All three judges would build on N. Spread, each technique stands next to the claim it supports and "what good means" becomes a carried idea. In M the techniques are a list after the turn: they break the two-act shape, the rows are siblings and not a chain, and the open ending tilts toward a course. So his "intermix" holds and Claude's own-scene proposal does not.
- The squint of K scores within two points of the full text of version F on every dimension (text: 72/66/76/70/72). Rows predict the text here, so the next rounds can be run on rows.
- The technique rows do not close the gap to version D (80/77/86/81/82). They add 4 on Depth and 2 on Stance. The gap sits in the joints below.

Chain breaks named by all three judges (the same in K, M and N):

1. 1.5 to 1.6 to 2.1: "the fundamentals of a great business" are never named, and nothing pulls from the fundamentals to teaching the model.
2. 3.2 to 3.3 and 3.6 to 3.7: the value stream case does not answer "the next model learns what I taught", and a decision that never came does not show that the model knew the company or that choosing is what remains.
3. 3.7 to 4.1: "choosing" jumps to a two-sided map the reader has not been given; "the not formed" and "the easy one" are not said.
4. 5.3 to 5.4: "the run", "the same pattern by week 3" (and in N "the switch") are not said, so the customers section asserts.
5. Two of three: 0.4 gives the answer ("Two things remain") before the bitter lesson has taken anything. The text judges said the same of "It actually is two things" in paragraph four.

One judge: between 3.2 and the hinge line the reader does not get which part of the 300 rules the next model learns and which part the model never learns, "so the turn seems both to land and to be withdrawn".

Technique rows, verdict per line:

- "Fix the output, then fix the rule" after 2.2: keep, three of three ("makes the 300 rules the product of a habit").
- "Test the switch, not the solution" after 5.4: keep, three of three, and say what the switch is.
- "No model release so far has told anyone what good means in your company": wanted by all three, place disputed (stay at the end of section 3; between 3.2 and 3.3, where the line mends the break into the case; between 4.4 and 4.5). After 3.7 the line reopens a section that closed on "So".
- Floor and ceiling after 4.2: keep, two of three (guardrailing becomes the floor); one would move the line after "keep kicking".
- "I design the loop and own the yardstick" before 4.12: keep, two of three; one would cut ("restates 4.5 and 4.6").
- The announcing row of act three ("Both acts can be learned"): cut, three of three.

Rows with two claims (one judge): 3.7, 4.2, 4.6, 4.8, 5.1, 6.5. Overclaims (one judge): 1.1, 1.4, 3.2 (against 6.4), 3.7, 5.1, 6.5. Rows that cannot be parsed alone: 4.1, 4.2, 4.8, 4.10, 5.2, 5.3.

The judges returned summaries only (their report files could not be written), so the lines above are the record.

Proposed next gain (sent to him, waiting for his hint): one squint pass, no new material. Hold the answer back (the opening asks; "it actually is two things" arrives at the hinge, after the bitter lesson has taken the rules). At the hinge say which of the rules the next model learns and which stay ("So which of the two are my rules?" from version D returns, with the "no model release" line). Techniques spread, one line where each claim stands. Say the words the rows lean on: the fundamentals, the not formed, the pattern by week 3, the switch. Then score the new squint against K and a squint of version D.

## 2026-12-08, squint round two: the answer held back, against the squint of version D

His "OK." (11:45) to the proposed next gain. Same protocol: three blind Opus judges, rows only, four squints in one context, reading order varied (KPRS, SRPK, RKSP). Pack: `drafts/your-own-corner.variants/squint-judge-pack-round2.md`.

- K: squint v1 as it stood (the answer in row 0.4).
- P: a squint of version D, one row per paragraph (`variants/squint-p-of-version-d.txt`). Sections only, no acts.
- R: two acts; the opening only asks; the two views, "I have tried the map" and "So which of the two are my rules?" return at the turn; "it is two things" closes act one; techniques intermixed; the rubric exchange carries "own the yardstick"; "What would change my mind" back in the close (`variants/squint-r-two-views-at-the-turn.txt`).
- S: as R without the two views: the rules question is answered in act two on the two sides of picture 2 (`variants/squint-s-no-two-views.txt`).

| Squint | Frame | Narrative | Point of view | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| R, two views at the turn (median) | 74 | 74 | 77 | 74 | 76 | 72 |
| R, judges one by one | 72, 80, 74 | 70, 78, 74 | 78, 77, 75 | 74, 81, 73 | 70, 76, 76 | 70, 72, 72 |
| S, no two views (median) | 73 | 70 | 75 | 72 | 70 | 66 |
| S, judges one by one | 66, 76, 73 | 63, 72, 70 | 76, 75, 75 | 71, 80, 72 | 64, 70, 73 | 61, 66, 69 |
| P, squint of version D (median) | 66 | 68 | 70 | 72 | 74 | 58 |
| P, judges one by one | 66, 66, 62 | 72, 68, 65 | 76, 70, 68 | 72, 76, 64 | 74, 74, 68 | 64, 58, 55 |
| K, squint v1 (median) | 63 | 54 | 68 | 58 | 55 | 52 |
| K, judges one by one | 55, 70, 63 | 50, 56, 54 | 68, 68, 66 | 58, 66, 58 | 52, 64, 55 | 48, 60, 52 |

Reading:

- All three judges build on R. R is first on every dimension and is the first skeleton of this paper that beats version D's: +8 Frame, +6 Narrative, +7 Point of view, +2 Stance, +2 Depth, +14 Flow over P.
- K scores lower here than in the first round (70/66/76/71/72/64) because better squints stand beside it. Numbers compare inside a round, not across rounds. Version D's text scored 80/77/86/81/82 while its squint scores 66/68/70/72/74, so a text runs above its squint.
- Where the turn sits (judges' words): K "at 0.4, told"; P "4.5 to 5.3, lived through"; R "3.3 is asked, lived through in section 4, and answered at 5.3", "lived through and then named"; S "the rules question waits ten rows for an answer" across the act border.
- The two acts carry the paper better than sections alone: "P keeps R's turn but loses the second act's development"; P's "7.4 argues a neighbouring thesis about governance" (the "Digital, agile, cloud" paragraph).
- All three: add version D's return, "I am back at the first answer, and the local knowledge is not the map: the local knowledge is my quality and the evidence", before R's close. "The best single return across all four squints."

Smallest moves named for R, and what squint v2 does with them (see `drafts/your-own-corner.squint.md`):

1. Why a rule that says what good is survives the next model when a map does not; how a method a competitor could claim yields a quality a competitor cannot; which side of the choice the rules stand on. v2: rows 5.4 and 6.4.
2. What "the choice" in the first row of act two is a choice between. v2: row 6.1.
3. Why being back at the fundamentals sends a business to teaching the model (1.7 to 2.1). v2: row 2.1 answers the competitor test.
4. Why the two views come up after "My rules too?" (3.3 to 3.4). v2: "two views on what to teach".
5. One judge: the closing line closes the question the row before opened. Left in his own order.

Rows flagged in R: cannot be parsed alone 3.3, 5.5 ("it actually is"), 6.3 ("the easy one"); two claims 6.8, 7.3, 7.4; overclaims 2.1 ("nobody's model"), 5.4 ("anyone", his line, scoped by "so far"). Fixed in v2 except 3.3 (his question) and 5.4.

Squint v2 = R with these fixes, 55 rows. Not scored again as rows; the text written under v2 (version G) is scored against version D next.

## 2026-12-08, version G (the text under squint v2) against version D

`drafts/your-own-corner.md` at this commit: 55 paragraphs, one per row of squint v2; 2,112 words, 304 of them Claude's joins, so 85.6% his by the count of marked joins (`variants/g1-joins-marked.md` shows the joins between ⟦ ⟧). Three blind Opus judges on rubric version 2, both texts in one context, order varied (G first, D first, G first), pictures described in brackets. Pack: `variants/text-judge-pack-g-vs-d.md`.

| | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|
| Version G, median | 76 | 68 | 76 | 76 | 77 |
| Version G, judges one by one | 76, 76, 76 | 68, 64, 72 | 80, 76, 76 | 76, 76, 77 | 77, 72, 77 |
| Version D, median, same judges | 58 | 64 | 76 | 72 | 66 |
| Version D, judges one by one | 58, 58, 60 | 64, 68, 64 | 76, 80, 74 | 70, 74, 72 | 66, 60, 67 |

All three would publish G. G leads D by 18 on Frame, 11 on Depth, 4 on Narrative and Stance, level on Point of view.

The scale moved. On 5 December version D scored 80/77/86/81/82 with other judges in another set. Today's Opus judges, reading D beside G, put D at 58/64/76/72/66. So today's numbers do not compare with the 5 December numbers, and the 85 to 90 bar on today's judges is about ten points above G on every dimension. Version F alone scored 72/66/76/70/72 this morning (one text per judge, no second text beside it).

What the judges say G does (their words): "X has a lens the reader can carry away ('What you teach remains until the next model learns it. What you form remains as long as you keep choosing')"; "Y's central turn ('My more than 300 rules too?') is never fully resolved: its close goes back to 'encoding the local knowledge... to compound on', which the bitter lesson had just undercut. X resolves the same turn"; local knowledge "says something the opening could not have said, and each step needs the one before"; "The trade: X bought frame and depth with an explicit two-part scaffold. The cost is some early disclosure of the answer and a few consultancy-register lines."

What the reader does not get yet, three of three judges on each:

1. One of the 300 rules that is a choice. "Both rules quoted ('never refers to a classroom', 'no pep talk') only protect the floor, so the left/right distinction has no example from the author's own factory." The argument rests on "every one of them is a choice".
2. A customer judgement that changed one of his choices. "The 500-trainee pattern shows learners discovering, not customers judging."
3. What choosing looks like for the leader: "who should have decided in the stalled value-stream case, or what would have made the decision happen"; "what choosing where the model goes looks like at their level, as opposed to inside the author's training factory".

Narrative is the lowest number (68). Named: picture 1 and the act title show the two-part answer early; "That depends on what you teach" answers "My more than 300 rules too?" at once (one judge); the close restates the bitter-lesson doubt after the loop has closed.

Voice guard, the same lines from all three: "You do not disappear from this system. You move one level up: you design the loop and own the yardstick." / "Groundedness protects the floor. Steering raises the ceiling." / "Their answer is the evidence. The plan is still the hypothesis." / "That is the corner. A competitor could not claim it." Also once each: "Precision does not come from more prompting...", "That part is yours to define." These are his own Agents 101 slide lines; inside thinking-aloud text they read as "consultancy aphorisms". "Fix the output, then fix the rule" was not flagged and one judge credits it to Point of view ("described from the inside").

Removal test: the rubric exchange "mostly fails" for two judges ("about challenging a rubric, not the model's output"), is "half earned" for one because the yardstick line follows from it.

What version D has that G lacks (judges): a barer turn with no picture announcing two things; plainer prose without the slide lines; a final section headed with the open question; one judge would keep "Digital, agile, cloud" if it were argued.


## 2026-12-08 evening, three versions side by side (P, Q, R), and version H

His message at 17:02: "Ok. I'm starting to feel it is time to render a full version. I'm just worried with this long squint, it would be very long. maybe too long?" The text was 2,176 words in 57 short paragraphs, six A4 pages with both pictures (11.5 pt serif, margins 24 and 26 mm). So the length was already in range, and the question for the judges became which passages earn their place.

Three blind Opus judges on rubric version 2, three versions in one context, reading order varied (P Q R, R P Q, Q R P), pictures described in brackets. Pack: `variants/text-judge-pack-pqr.md`.

- P = version G as scored in the morning (`variants/g1-scored.md`).
- Q = G plus the three passages added for the morning judges' gaps: the two workshop days, "5 years ago I was wrong" (product thinking), and the rule against magic numbers (`variants/q1-scored.md`, 2,258 words).
- R = Q with Claude's cuts (the rubric exchange with the yardstick line, the two mails with "Groundedness protects the floor", "Precision does not come from more prompting...", "The curiosity was always there before...", "Their answer is the evidence...") and a heading "Does the bitter lesson work all the way?" above the last three paragraphs (`variants/r1-scored.md`, 2,130 words).

| | Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|---|
| P, median | 74 | 70 | 75 | 76 | 71 |
| P, judges one by one | 74, 73, 75 | 68, 70, 71 | 70, 75, 77 | 70, 77, 76 | 72, 71, 71 |
| Q, median | 78 | 75 | 83 | 80 | 76 |
| Q, judges one by one | 78, 80, 78 | 71, 75, 76 | 80, 83, 84 | 76, 83, 80 | 76, 77, 74 |
| R, median | 78 | 74 | 79 | 75 | 73 |
| R, judges one by one | 78, 78, 74 | 72, 76, 74 | 77, 82, 79 | 72, 82, 75 | 73, 75, 70 |

All three would publish Q as the base, with a few cuts and R's heading. Q leads P by 4 on Frame, 5 on Narrative, 8 on Point of view, 4 on Stance and 5 on Depth. Claude's cuts cost points on Point of view, Stance and Depth: several of the cut lines carry an argument (the two mails make floor and ceiling checkable; "Their answer is the evidence" sets up "my quality, and the evidence" in the close). P scored 76/68/76/76/77 in the morning round and 74/70/75/76/71 here, so the scale held within a few points. The bar of 85 to 90 is five to ten points above Q.

Passage by passage (keep or cut, judges J1, J2, J3):

| Passage | J1 | J2 | J3 | In version H |
|---|---|---|---|---|
| The two workshop days | keep | keep | keep | in |
| The rule against magic numbers | keep, "the most important passage" | keep, "the paper's best evidence" | keep, "the paper's central distinction rests on it" | in |
| "5 years ago I was wrong" (product thinking) | keep, "only just" | keep | cut, a forecast error under a claim about quality | in |
| The two mails | keep | keep, without "Groundedness protects the floor" | keep | in, without that sentence |
| The rubric exchange | cut | cut | keep, trim the coda | out |
| "You do not disappear... own the yardstick" | cut | cut or rewrite | trim, "consultancy register" | out |
| "Precision does not come from more prompting..." | keep | keep | cut | in |
| "The curiosity was always there before. The practical 'how' was the gap." | cut | cut | keep | out |
| "Their answer is the evidence. The plan is still the hypothesis." | keep | first sentence only | keep | in |
| Heading "Does the bitter lesson work all the way?" | keep | keep | keep | in |

Version H (`drafts/your-own-corner.md` at this commit, joins marked in `variants/h1-joins-marked.md`) is that mix: 56 paragraphs under squint v3, 2,086 words of running text (2,160 with headings), 325 of them Claude's joins, so 84.4% his by the count of marked joins. Six A4 pages with both pictures. H as such is not scored: it is Q with the majority's cuts and R's heading.

Length, all three: "slightly long for what it says". Named as able to go without loss, all his own sentences and left in for him to decide (about 110 words together): the four "it represents" in a row; "Maybe the core learning is that the core activity..." beside the two "doesn't come out of thin air"; "Default solution != really excellent solution."; "I'm sorry for taking the philosophical stance..."; one of the getting-old and football passages. Named as must stay: the 300 rules, the bitter-lesson turn, the map story, the magic-numbers exchange, "That sells less of my training", "What would change my mind".

What the reader still does not get, three of three:

1. How what customers say reaches back into the rules: a customer judgement that changed one of his choices. The 500 people confirm his quality; the product-thinking miss is a forecast, not a rule.
2. Who owns the decision that never came in the value-stream case, and what they would have needed to say yes or no.
3. How a leader tells a rule that is a choice from a rule the next model learns: why "a length ask serves the student's signal" survives the next model when "in under 120 words" would not.

Voice guard, again: "Groundedness protects the floor. Steering raises the ceiling." (the first sentence is out in H), "Their answer is the evidence. The plan is still the hypothesis.", "Default solution != really excellent solution.", "That is the corner. A competitor could not claim it.", "Test the switch, not the solution.", "Analysis is getting cheap, the way building did." (one judge each for the last three). The customers section "partly argues a neighbouring thesis" (customer discovery before agents) for one judge.

Claude's proposal for the next gain, not confirmed by him: for point 1, the cohort's verdict on AE101 ("as it stands, this doesn't work for us", "too little theory") and the theory plan that followed, in two or three sentences, since that is customers judging his quality wrong and him choosing again. The factory paper tells that story in full, so this paper would only point at it; it is a repo-derived story and needs his yes before it stands in his first person.

## 2026-12-08 18:23, his verdict on version H, and version J (short, not scored)

He read version H and said: "way too long. like twice anybody bothers to read. this is about the 2 pictures. Not about trainings. trainings can be kind of 1 or 2 paragrapsh." Then: "go back to the very original brief that started the session." and "I know I gave ok to write the squint. But that had overreached very badly".

So the judges and he disagree on length and scope. The judges picked the longest of three versions and asked for more (three more "smallest moves"); he wants half the length and the two pictures as the whole frame. His call stands. Lesson: a judge's "the reader does not get X" was answered each time with a new row and a new paragraph, and that is how 17 sentences became 57 rows.

Version J (`drafts/your-own-corner.md` at this commit, joins marked in `variants/j1-joins-marked.md`): 24 paragraphs, 1,128 words of running text, under four A4 pages with both pictures, 82.8% his by the strict count of marked joins. Built from `variants/i2-brief.md` (the short cut on the two pictures, `variants/i1-short.md`, anchored again on his 5 December brief), with one change: the magic-numbers paragraph ends on his own words ("the point is actually to maximize signal for student. Not about the word counts directly.") in place of a join.

What J holds: the brief's full question, with "What is the contribution when the bitter lesson is at work?"; his 5 December answer word for word ("encoding the local knowledge and making that available very efficiently for the model to compound on that and to amplify on that, with evidence that it actually works on the market"), which had dropped out of every version since D; each picture told in his voice-note words (the circle, the red arrow, the green arrow; the two sides and the two arrows of the choice); the module 5 lines ("More of the field than you will read in a career", "The missing evidence is local...", "The optimum is local, and it moves"); training in two paragraphs (the 300 rules; the magic-numbers rule); the value stream in one paragraph; his close.

Out compared with H: Mollick's two views, the 500 people, method against rules, the two steering instruments, the slide lines, "What would change my mind", the fundamentals, "could a competitor claim this line", the workshop days, all section headings under the two pictures.

Open choice told to him: the answer stands at the top (a theory piece that states its thesis and tests it with two pictures); the judges' rounds had favoured holding it back. Not scored. H stays in `variants/h1-joins-marked.md` and at commit 0a71c2a.
