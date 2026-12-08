# Squint: the training factory paper

His method (2026-12-06 15:14): "It only shows the header of the slide one per row... each section + each paragrap gets one "squint" row. Just one sentence per paragraph." 15:19: "the squint works. I don't agree with 50% how the lines now suggest. 1) persist the squint as part of the artifact. before the actual text. This is the "strategy" for this piece 2) write your best based on what you think I advocate."

A row is the claim the paragraph makes, readable with the body hidden. Order of work: strategy, squint, pictures, bodies, judges. The block between the markers is put on the reading artifact above the text by `scripts/training-factory/artifact_build.py`.

## Squint v9: section 2 split around two pictures of the graph (2026-12-08, unconfirmed)

His words (17:08): "one more change. I wanted 2 pictures fo the graph factory. one without the ckecks. Second with the checks. maybe section 2 needs to actually split to 2."

What changed from v8: section 2 is two sections, "Quality: my taste, encoded" (rows 2.1 to 2.3, ending on the graph without the checks) and "Quality: my taste, applied" (rows 3.1 to 3.3, the same graph with the checks at 3.2). Row 2.3 is new and reads the first picture; its body uses his lines from edit pass two ("This is the factory as I would draw it. Strategy comes in from the left..."). Insight, amplification and scale are now sections 4, 5 and 6; their rows are unchanged. The two pictures share one geometry: `scripts/training-factory/figure_feedback.py` draws both (`figures/graph-plain.html` is Figure 1, `figures/proto-l.html` is Figure 2; the signal picture is Figure 3). Not rescored.

His words (17:11), on the new drawing without the checks: "the original without was nicer. just give me that". So Figure 1 is the original graph picture again (`figures/fig1.html`, proto K, marker `[FIGURE 1]`), untouched; `figures/graph-plain.html` is kept in the repo and not used. Figure 2 is still the redraw with the checks.

<!-- squint:start -->
BET: My taste is what makes a creation look like me. The model already supplies the general. The factory encodes my taste and applies my taste, finds the one idea each module is for, and makes what I choose to bring forward louder than the average. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to find out if a model can create at my quality: creations that look like me.
1.2 What looks like me is my taste: what good is, what the one idea is, what the student must hear.
1.3 The model creates like me as far as my taste sits in the model's context window. [picture: what the LLM drew without my taste]
1.4 The factory is the system that holds my taste and loads the right part of my taste into the context window.

## 2 Quality: my taste, encoded
2.1 My taste gets encoded into the system one correction at a time: the factory started as a way to turn a correction of mine into a rule.
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write that text.
2.3 The factory is a graph: strategy comes in, rules and taste sit in the middle with an edge to every part, and everything converges in the module library. [picture: the graph as first drawn, Figure 1]

## 3 Quality: my taste, applied
3.1 The rules work twice: the model writes with the rules, and the output is checked with the same rules.
3.2 Each type of failure has its own catch, and each catch goes back to the part that failed. [picture: the same graph, with the checks]
3.3 What all the catches miss, I catch when I sample, and my catch becomes the next rule.

## 4 Insight: the one idea
4.1 The system holds my taste as I knew my taste at the time: co-working with the LLM, my first learnings and my first captured taste are not fully right.
4.2 Co-working takes alignment and calibration: alignment is the factory aiming at what I mean, and calibration is a measure agreeing with my own judgement.
4.3 The first measure of learning missed the point: a module with its key parts taken out was rated 4.4 out of 7, the whole module 4.3. [new picture: the two measures]
4.4 The redefinition that works is one idea per module: asked cold, a student states the one idea in the student's own words.
4.5 The one idea showed where the factory was not aligned: half the modules taught something other than the idea I had set for the module.
4.6 Every other check is now a guard rail around the one idea.

## 5 Amplification: what I choose to bring forward
5.1 The one idea is what I choose to bring forward in one module; amplification is the factory making what I choose to bring forward louder than the average, through a whole training.
5.2 The average is the general, and the model already supplies the general.
5.3 In the summer a cohort said one training had too much material and too little structure.
5.4 The theory, why the techniques work, was already in the training, carried as practice and said aloud by the trainer.
5.5 I chose to bring the theory forward in a theory plan: one map for the whole training, and each module's place on the map.
5.6 The factory carried the theory plan across the training, most of all into Modules 4, 5 and 6.
5.7 With the theory plan, the training went from mediocre to the one the other trainings are measured against.
5.8 What stands out is what I choose, amplified, so my learning sets the ceiling.

## 6 From that follows scale
6.1 I learn in rounds of wrong: the cohort's verdict in the summer was one round.
6.2 Using a factory is an act of training: what I learn in a round, the factory keeps.
6.3 What the factory keeps turns into correct examples, and correct examples make the next creation easier: the next two trainings each got a theory plan of their own.
6.4 Scale follows from the library of correct examples: 200 people trained, a second factory at a customer.
6.5 Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.
6.6 In another domain the model supplies the general too, so a factory there starts where mine did: with the taste of the person the creations should look like, one correction at a time.
<!-- squint:end -->

# Earlier squints

## Squint v8: the judges' open points, worked without a hint (2026-12-08, superseded)

His words (11:13, after the v7 scores): "No hint at this time, I think you might figure it out."

How v8 was found (set-based, two judge rounds, record in `training-factory.scores.md`): three variants against v7, then the merge against the winner. All three judges picked the variant with the opening question, then all three picked the merge.

What changed from v7, and whose wording:
- 1.1 holds a question ("to find out if a model can create at my quality"); 1.3 says "as far as" where v7 said "when". Claude's wording.
- 2.1 says what the compound skill does in place of its name (the name stays for the body).
- 3.1 says "not fully right", his words of 10:39 ("never" was Claude's), and opens with a bridge from 2.5 (Claude's).
- 3.3 names the scale (out of 7). 3.5 says "half the modules" (M2 21%, M3 17%, M5 8%, M8 4% at baseline; four of eight) and "the idea I had set for the module" in place of "the idea in my strategy".
- 4.1 ties amplification to the one idea, one level further out, and says "louder than the average". 4.2 is new: "The average is the general, and the model already supplies the general." Source: theory-plan.md, the general/local frame, "Anything general this training can tell you, the LLM already knows or soon will." This reading of "mediocre" (the average the model already gives) sits beside the cohort story; he has confirmed neither reading.
- 4.4 says what the theory is ("why the techniques work"; the plan's law cards carry "the mechanism (WHY)"). 4.5 keeps the map and each module's place on the map; "at most three laws per module" moves to the body (one judge read it against "one idea per module").
- v7's 4.7 (the summing-up line) is folded into 4.7 and 4.8; "mediocre" stays, his word.
- 5.1 ties "rounds of wrong" to the cohort's verdict. 5.3 chains from 5.2. 5.5 is his closing sentence, unchanged. 5.6 is new and Claude's: the hand-over to the reader's own domain.

Tried and left out of the rows: section 4 told as stance only (the general, the map, "the training refuses to hand over best practice", Modules 4, 5 and 6 as evidence created, interpreted, encoded). It scored highest on Stance and Depth and lowest on Narrative: the answer came before the cohort's question, and "your codebase" loses the L&D reader. Body material for 4.6: "A borrowed piece earns its keep only if the course can show a scar it actually walked"; "M4 creates the evidence · M5 interprets it · M6 encodes it".

Open after v8, per the judges (his to decide, his words are involved): row 5.5 restates the opening and stands between scale and the open ending; row 0 promises "insight" and section 3 never uses the word; 4.2 to 4.3 has no bridge into the cohort case; 4.7 gives the theory plan all the credit and needs the measure named in the body; 3.2 holds two definitions (he asked for that).

BET: My taste is what makes a creation look like me. The model already supplies the general. The factory encodes my taste and applies my taste, finds the one idea each module is for, and makes what I choose to bring forward louder than the average. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to find out if a model can create at my quality: creations that look like me.
1.2 What looks like me is my taste: what good is, what the one idea is, what the student must hear.
1.3 The model creates like me as far as my taste sits in the model's context window. [picture: what the LLM drew without my taste]
1.4 The factory is the system that holds my taste and loads the right part of my taste into the context window.

## 2 Quality: my taste, encoded and applied
2.1 My taste gets encoded into the system one correction at a time: the factory started as a way to turn a correction of mine into a rule.
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write that text.
2.3 The rules work twice: the model writes with the rules, and the output is checked with the same rules.
2.4 Each type of failure has its own catch, and each catch goes back to the part that failed. [picture: the graph, redrawn with the feedback]
2.5 What all the catches miss, I catch when I sample, and my catch becomes the next rule.

## 3 Insight: the one idea
3.1 The system holds my taste as I knew my taste at the time: co-working with the LLM, my first learnings and my first captured taste are not fully right.
3.2 Co-working takes alignment and calibration: alignment is the factory aiming at what I mean, and calibration is a measure agreeing with my own judgement.
3.3 The first measure of learning missed the point: a module with its key parts taken out was rated 4.4 out of 7, the whole module 4.3. [new picture: the two measures]
3.4 The redefinition that works is one idea per module: asked cold, a student states the one idea in the student's own words.
3.5 The one idea showed where the factory was not aligned: half the modules taught something other than the idea I had set for the module.
3.6 Every other check is now a guard rail around the one idea.

## 4 Amplification: what I choose to bring forward
4.1 The one idea is what I choose to bring forward in one module; amplification is the factory making what I choose to bring forward louder than the average, through a whole training.
4.2 The average is the general, and the model already supplies the general.
4.3 In the summer a cohort said one training had too much material and too little structure.
4.4 The theory, why the techniques work, was already in the training, carried as practice and said aloud by the trainer.
4.5 I chose to bring the theory forward in a theory plan: one map for the whole training, and each module's place on the map.
4.6 The factory carried the theory plan across the training, most of all into Modules 4, 5 and 6.
4.7 With the theory plan, the training went from mediocre to the one the other trainings are measured against.
4.8 What stands out is what I choose, amplified, so my learning sets the ceiling.

## 5 From that follows scale
5.1 I learn in rounds of wrong: the cohort's verdict in the summer was one round.
5.2 Using a factory is an act of training: what I learn in a round, the factory keeps.
5.3 What the factory keeps turns into correct examples, and correct examples make the next creation easier: the next two trainings each got a theory plan of their own.
5.4 Scale follows from the library of correct examples: 200 people trained, a second factory at a customer.
5.5 Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.
5.6 In another domain the model supplies the general too, so a factory there starts where mine did: with the taste of the person the creations should look like, one correction at a time.

## Squint v7: amplification told with the theory plan (2026-12-08, superseded)

His words: "amplified. The best story is my work to create the theory plan and intermix that into ae-101 - esp modules 4,5,6 but across. See the git history. It is really the representative story of "mediocre" to stand out for stuff I choose to bring forward."

Facts for the bodies (agents-102 `theory-plan.md` and its history, 59 commits from 2026-07-04; verified):
- Why it exists: "Cohort feedback on AE101 escalated from "too little theory" to "as it stands, this doesn't work for us."" Two stated reasons, one root cause, "cognitive overload with no anchor": an unfamiliar common project plus new techniques at once, and "too much material, too little structure". The diagnosis: "the theory was there, but carried as practice, delivered verbally. Verbal is lossy, un-rewindable... if a student didn't hear the trainer name it, the theory didn't exist for them." Two failures: "no spine" and "no durable body".
- His choices: "Theory = the generating function behind the moves"; "The theory doesn't need to grow; it needs a spine and a body": the Field Map given on day one, and per module "the ≤3 laws this module installs"; star-marked backbone laws out of a tagged inventory. Method (Antti, 2026-07-01): "placement-first. Slot the new lectures as bulletpoint skeletons, research the right theory, edit the bullets until perfect." His eyeball verdict on the skeletons, 2 July: "super-minimal bullets not enough". 9 July: "go very lightly on the bold".
- Carried across: 2 July "M1+M3-M6 slides-only fan-out DONE", a five-module sweep (rework, review, fix) with cross-module bridges; Day 2 = Modules 4, 5, 6 as "the control/quality half"; 26 July the delegation frontier closes Module 5; 13 to 15 August the general/local frame: "M4 creates the evidence, M5 interprets it, M6 encodes it."
- Standing out: the other trainings are scored paired against AE101 (`curriculum/evals/story-depth.md`; 18 November AE101 95/93/93/92/92). The move repeated: "A101 theory plan v0.1" on 22 September (4adeeee4), "APT101 theory plan" on 6 October (e37060af).
- His own law in the plan: "Amplification: AI amplifies the system it enters, doesn't transform it."
- No customer or cohort is named on the page; "a cohort" only.
- The 2 December "under 120 words" case moves into the body of 2.5 (my catch becomes the next rule), where the judges said it already was.

BET: My taste is what makes a creation look like me. The factory encodes my taste and applies my taste, finds the one idea each module is for, and carries what I choose to bring forward through every module. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to build a system whose creations look like me.
1.2 What looks like me is my taste: what good is, what the one idea is, what the student must hear.
1.3 The model creates like me when my taste sits in the model's context window. [picture: what the LLM drew without my taste]
1.4 The factory is the system that holds my taste and loads the right part of my taste into the context window.

## 2 Quality: my taste, encoded and applied
2.1 My taste gets encoded into the system one correction at a time: the factory started with the compound skill.
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write that text.
2.3 The rules work twice: the model writes with the rules, and the output is checked with the same rules.
2.4 Each type of failure has its own catch, and each catch goes back to the part that failed. [picture: the graph, redrawn with the feedback]
2.5 What all the catches miss, I catch when I sample, and my catch becomes the next rule.

## 3 Insight: the one idea
3.1 Co-working with the LLM, my first learnings and my first captured taste are never fully right.
3.2 Co-working takes alignment and calibration: alignment is the factory aiming at what I mean, and calibration is a measure agreeing with my own judgement.
3.3 The first measure of learning missed the point: a module with the key beats taken out scored 4.4 against 4.3. [new picture: the two measures]
3.4 The redefinition that works is one idea per module: asked cold, a student states the one idea in the student's own words.
3.5 The one idea showed where the factory was not aligned: most modules taught something other than the idea in my strategy.
3.6 Every other check is now a guard rail around the one idea.

## 4 Amplification: what I choose to bring forward
4.1 Amplification is the factory carrying what I choose to bring forward through every module.
4.2 In the summer a cohort said one training had too much material and too little structure.
4.3 The theory was already in the training, carried as practice and said aloud by the trainer.
4.4 I chose what to bring forward: a theory plan with one map for the whole training and at most three laws per module.
4.5 The factory carried the theory plan across the training, most of all into Modules 4, 5 and 6.
4.6 The training with the theory plan is now the one the other trainings are measured against.
4.7 From mediocre to standing out takes my choice of what to bring forward, and the factory to carry the choice everywhere.
4.8 So my learning sets the ceiling, and rounds of wrong are how I learn.

## 5 From that follows scale
5.1 Using a factory is an act of training: what I learn in a round, the factory keeps.
5.2 Correct examples make the next creation easier: the next two trainings each started from a theory plan of their own.
5.3 Scale follows from the library of correct examples: 200 people trained, a second factory at a customer.
5.4 Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.

Heading 4 changed from "one call of mine, every later run" to his words "what I choose to bring forward"; flagged to him. "mediocre" is his word and stays.

## Squint v6: the one idea is back, section 3 on his four claims (2026-12-08, superseded)

His four claims for the narrative around the one idea: "1) coworking with LLM, initial learnings and captured taste is not fully right 2) alignment and calibration is what you need (define both in paragraph) 3) story: measuring learning missing the point 4) redefinition that works (feel free to add 5 +6 if needed)".

Facts for the bodies (agents-102, verified): the first student measure (31 October) logged enjoyment 1 to 7 and felt learnings matched against six intended learnings; on Module 7 the damaged copy scored 4.4 against 4.3 and lost under one learning hit (`curriculum/evals/loops/m7/README.md`: "the 1-7 mean is not a signal"). 1 November, commit 645ab4de "Teaching measure: one scalar per Agents 101 module (target stated cold)": "Target stated = the share of students who, asked cold, state the module's one target idea in their own words. It is the outcome; every other instrument ... is a guard rail around it." The target is the Big Idea read verbatim from his strategy file ("Wording changes come from the maintainer, never from this side."). The question: "A colleague missed this module. In one or two sentences, what is the one idea from it they should not miss?" Damaged copies: M1 75% to 4%, M7 50% to 0%, M4 83% to 50%. Baseline on the shipped text: M2 21%, M3 17%, M5 8%, M8 4%, M6 96%; "M1 rose from 17% when its Big Idea moved to the maintainer's wording (context paints the output), because that is what the module teaches"; "M5's page and the strategy file state different Big Ideas." (`curriculum/evals/teaching/README.md`).

Definitions drafted by Claude for row 3.2, his to correct: alignment = the factory aims at what I mean (strategy, page and measure name the same one idea, in my words; his "the better it aligns with what you really need"); calibration = a measure agrees with my own judgement, tested where the answer is known (his "until it starts to really calibrate right").

Rows 5 and 6 added by Claude: 3.5 (what the redefined measure showed about alignment) and 3.6 (every other check is a guard rail around the one idea). Row 1.2 names the three parts of taste again, as in v2, so sections 2, 3 and 4 are announced; flagged to him.

BET: My taste is what makes a creation look like me. The factory encodes my taste and applies my taste, finds the one idea each module is for, and repeats each call of mine in every later run. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to build a system whose creations look like me.
1.2 What looks like me is my taste: what good is, what the one idea is, what the student must hear.
1.3 The model creates like me when my taste sits in the model's context window. [picture: what the LLM drew without my taste]
1.4 The factory is the system that holds my taste and loads the right part of my taste into the context window.

## 2 Quality: my taste, encoded and applied
2.1 My taste gets encoded into the system one correction at a time: the factory started with the compound skill.
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write that text.
2.3 The rules work twice: the model writes with the rules, and the output is checked with the same rules.
2.4 Each type of failure has its own catch, and each catch goes back to the part that failed. [picture: the graph, redrawn with the feedback]
2.5 What all the catches miss, I catch when I sample, and my catch becomes the next rule.

## 3 Insight: the one idea
3.1 Co-working with the LLM, my first learnings and my first captured taste are never fully right.
3.2 Co-working takes alignment and calibration: alignment is the factory aiming at what I mean, and calibration is a measure agreeing with my own judgement.
3.3 The first measure of learning missed the point: a module with the key beats taken out scored 4.4 against 4.3. [new picture: the two measures]
3.4 The redefinition that works is one idea per module: asked cold, a student states the one idea in the student's own words.
3.5 The one idea showed where the factory was not aligned: most modules taught something other than the idea in my strategy.
3.6 Every other check is now a guard rail around the one idea.

## 4 Amplification: one call of mine, every later run
4.1 The quality system finds the issue, and the model reaches for the default solution.
4.2 The excellent solution often takes my call: signal for the student.
4.3 My call becomes a rule, and every later run applies the rule.
4.4 So my learning sets the ceiling, and rounds of wrong are how I learn.

## 5 From that follows scale
5.1 Using a factory is an act of training: every round teaches the factory more of my taste.
5.2 Correct examples make the next creation easier.
5.3 Scale follows from the library of correct examples: 200 trained, a second factory.
5.4 Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.

Not touched in v6, from the judges' read of v5: 1.3 still says taste in the context window is enough and no row takes that back; section 4 restarts and 4.3 repeats 2.5; scale has no setup before section 5; the close circles back.


After v6 (2026-12-08): judges v6 74/68/66/64/68, Flow 66, ahead of v5 and v2; open: the one idea vanishes after 3.6 and no row says what gets amplified. His answer, 11:05: "amplified. The best story is my work to create the theory plan and intermix that into ae-101 - esp modules 4,5,6 but across. See the git history. It is really the representative story of "mediocre" to stand out for stuff I choose to bring forward."



## Squint v5: feedback per type of failure, and feedbacks to find the core (2026-12-08, superseded)

His words: "it is feedback per type of fail mode and feedbacks to find the core. Catch is per type." Claude's split of that sentence over his sections: catch per type is Quality (section 2), the feedbacks to find the core are Insight (section 3). The picture is the graph redrawn (`scripts/training-factory/figure_feedback.py`, `figures/proto-l.html`): five loops, one per type of failure, each back to the part that failed; what all of them miss comes back through him as the next rule; a second feedback in the colour of strategy reads what came out and goes back to strategy and taste.

Mapping, from the repo (unconfirmed by him):
- A wrong word, a wrong register: search and auto-fix on every edit; fix lands in the text.
- A rule broken with the rule in context: the judge for that kind of text; the text.
- A prompt that fails in a real session: a real agent session in tmux through the whole training; the prompt.
- Modules that do not hand over: the judge between modules; both modules.
- A learner who gets lost or checks out: simulated students; the module.
- What all of these miss: him, sampling; rules and taste.
- To find the core: what simulated students say they got in their own words; scores on the story (frame, narrative, point of view, stance, depth); his own picks between two versions. These land in the strategy of the training, in the taste judge and in taste.

BET: My taste is what makes a creation look like me. The factory encodes my taste and applies my taste, catches each type of failure with its own feedback, reads what came out to find the core, and repeats each call of mine in every later run. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to build a system whose creations look like me.
1.2 What looks like me is my taste; the model alone gives the average.
1.3 The model creates like me when my taste sits in the model's context window. [picture: what the LLM drew without my taste]
1.4 The factory is the system that holds my taste and loads the right part of my taste into the context window.

## 2 Quality: my taste, encoded and applied
2.1 My taste gets encoded into the system one correction at a time: the factory started with the compound skill.
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write that text.
2.3 The rules work twice: the model writes with the rules, and the output is checked with the same rules.
2.4 Each type of failure has its own catch, and each catch goes back to the part that failed. [picture: the graph, redrawn with the feedback]
2.5 What all the catches miss, I catch when I sample, and my catch becomes the next rule.

## 3 Insight: the factory learns to see what good is
3.1 Rules see whether a text follows a rule; "is this output any good" is a taste judgement.
3.2 A second feedback reads what came out, to find the core.
3.3 Simulated students say in their own words what they got from a module.
3.4 Scoring shows how well the story of a training holds.
3.5 I teach the taste judge with my own picks. [new picture: my calls in, a judge out]
3.6 What the second feedback finds goes back to the strategy and to my taste.

## 4 Amplification: one call of mine, every later run
4.1 The quality system finds the issue, and the model reaches for the default solution.
4.2 The excellent solution often takes my call: signal for the student.
4.3 My call becomes a rule, and every later run applies the rule.
4.4 So my learning sets the ceiling, and rounds of wrong are how I learn.

## 5 From that follows scale
5.1 Using a factory is an act of training: every round teaches the factory more of my taste.
5.2 Correct examples make the next creation easier.
5.3 Scale follows from the library of correct examples: 200 trained, a second factory.
5.4 Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.


After v5 (2026-12-08): three Opus judges scored the squint (see `training-factory.scores.md`): v5 74/55/58/55/62, Flow 68; the rejected v2 80/62/62/64/70, Flow 70. His answer, 10:39: "ok. let's bring back the one idea. We can build a narrative around it with claims. 1) coworking with LLM, initial learnings and captured taste is not fully right 2) alignment and calibration is what you need (define both in paragraph) 3) story: measuring learning missing the point 4) redefinition that works (feel free to add 5 +6 if needed)"



## Squint v4: his second round of comments, and the full levels of the quality system (2026-12-07, superseded)

Row rules so far (from his comments): a row answers the "then what?" of the row before; one claim per row; positive form; the word for what actually happens; no "it" or "there" whose referent sits in another row; no overclaim; a detail Claude picked is not a main point.

The levels, as the repo has them today (agents-102 `curriculum/evals/README.md`, `mechanical/tmux-runner/README.md`, `mechanical/persona-student/README.md`, `teaching/README.md`, `loops/README.md`, `story-depth.md`): rules loaded while writing and auto-fixes on every edit; deterministic lints and gates; judges per class (writing, story, technical, behaviour, pedagogy, strategy, slides), seams between modules, a six-persona voice panel; the tmux runner that drives a real agent session (Claude Code, Codex or Copilot) through the whole prompt chain of a training on a practice repository and asserts each turn; persona students who work through a module and log, beat by beat, what they got and where they checked out; scoring (target stated from one cold question, the story judge on frame, narrative, point of view, stance and depth, the taste judge on his 74 pairs, word signals; a damaged copy as the blind check); a manual run with a real human before a first cohort; his own sampling.

BET: My taste is what makes a creation look like me. The factory encodes my taste and applies my taste, sees what good is on several levels, and repeats each call of mine in every later run. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to build a system whose creations look like me.
1.2 What looks like me is my taste; the model alone gives the average.
1.3 The model creates like me when my taste sits in the model's context window. [picture: what the LLM drew without my taste]
1.4 The factory is the system that holds my taste and loads the right part of my taste into the context window.

## 2 Quality: my taste, encoded and applied
2.1 My taste gets encoded into the system one correction at a time: the factory started with the compound skill. [picture: the anatomy]
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write that text.
2.3 The rules work twice: the model writes with the rules, and the output is checked with the same rules.
2.4 The factory corrects what the checks find before a text reaches me.
2.5 What I still catch when I sample becomes the next rule.

## 3 Insight: the factory learns to see what good is
3.1 Rules see whether a text follows a rule; "is this output any good" is a taste judgement.
3.2 So the quality system has more levels, and each level sees more of what good is. [new picture: the levels of the quality system]
3.3 A real agent session in tmux runs the whole training the way a student would.
3.4 Simulated students work through each module and say what they got and where they checked out.
3.5 Scoring turns the students' words and the judges' reads into numbers I can steer by.
3.6 I teach the top level myself: the taste judge is calibrated on my own picks. [new picture: my calls in, a judge out]

## 4 Amplification: one call of mine, every later run
4.1 The quality system finds the issue, and the model reaches for the default solution.
4.2 The excellent solution often takes my call: signal for the student.
4.3 My call becomes a rule, and every later run applies the rule.
4.4 So my learning sets the ceiling, and rounds of wrong are how I learn.

## 5 From that follows scale
5.1 Using a factory is an act of training: every round teaches the factory more of my taste.
5.2 Correct examples make the next creation easier.
5.3 Scale follows from the library of correct examples: 200 trained, a second factory.
5.4 Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.

How the comments were taken (Claude's reading):
- Heading 2 now says "encoded and applied" to match "not written down but encoded into the system". He had left "written down" in the heading; check with him.
- 2.3 carries both halves he named: writing with the rules and checking with the rules.
- Section 3 is now the levels above rules: does the training run (tmux), does it land with a student (simulations), how good is it (scoring), and his own taste at the top (the judge calibrated on his picks). The damage test (4.4 against 4.3, 75% against 4%) is evidence inside the scoring paragraph, no longer a row.
- "judge does not learn on it's own": he teaches it. "overclaim": the row about the factory trusting its own eyes is gone.
- "often" added in 4.2; "the same day" dropped in 4.3.
- Open: whether the levels belong in section 3 (as here) or already in section 2; the picture of the levels must carry a concept, not boxes.
- Candidate concept for the levels picture, from his own README ("Testing Pyramid", "catch a risk at the lowest layer that can catch it"): each level up runs more rarely, costs more and sees more of what good is; rules and judges on every edit at the base, the tmux run, simulated students and scoring above, his sampling at the top. Not shown to him yet.


His answer on v4 and on the pyramid as the levels picture, 2026-12-08 08:30: "no. not pyramid. it is feedback per type of fail mode and feedbacks to find the core. Catch is per type. IMHO aligns with factory = graph picture. Could be an overlay or redraw with that aspect captured."



## Squint v3 (superseded; his verdict: "ok. ok. Now getting there.")

The test for a row: it answers the "then what?" of the row before it, it makes one claim, and it says what is, in positive form. Section heads carry his word changes (creations, applied). Insight is back on the reading he approved on 6 December ("sounds much better"): the factory learning to see what good is. The "one idea" bet of v2 is dropped ("this is your selection").

BET: My taste is what makes a creation look like me. The factory writes it down and applies it, learns to see what good is, and repeats each call of mine in every later run. Scale only follows.

# This is how a training factory works.
0 The system is a factory to create quality, insight and amplification. Scale only follows.

## 1 Creations that are looking like me
1.1 I started in April to build a system whose creations look like me.
1.2 What looks like me is my taste; the model alone gives the average.
1.3 The model creates like me when my taste is in front of it as it creates. [picture: what the LLM drew without it]
1.4 The factory is the system that holds my taste and puts it there.

## 2 Quality: my taste, written down and applied
2.1 My taste gets written down one correction at a time: the factory started with the compound skill. [picture: the anatomy]
2.2 Less is more: each kind of text loads its own few rules, right when the model starts to write it.
2.3 A rule is applied when the output is checked against it.
2.4 So the factory checks every text against the rules and corrects it before it reaches me.
2.5 What I still catch when I sample becomes the next rule.

## 3 Insight: the factory learns to see what good is
3.1 "Is this output any good" is a taste judgement, so the checks need my taste too.
3.2 A check proves it can see by catching damage made on purpose.
3.3 The rating missed the damage, 4.4 against 4.3; one question caught it, 75% against 4%. [new picture: two measures, each on its own scale]
3.4 The judge learns my taste from my own calls, and hands back the ones it is unsure of. [new picture: my calls in, a judge out]
3.5 Now the factory knows how far to trust its own eyes: 96% of damage caught, small gaps treated as noise.

## 4 Amplification: one call of mine, every later run
4.1 The model finds the issue and reaches for the default solution.
4.2 The excellent solution takes my call: signal for the student.
4.3 My call becomes a rule the same day, and every later run applies it. [picture: the signal]
4.4 So my learning sets the ceiling, and rounds of wrong are how I learn.

## 5 From that follows scale
5.1 Using a factory is an act of training: every round teaches it more of my taste.
5.2 Correct examples make the next creation easier.
5.3 That is why scale only follows: 200 trained, a second factory.
5.4 It is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.

How each comment was taken (Claude's reading):
- "does not flow with previous and next" (1.3): the context window arrived as a fact about models. Now it is the condition that links taste (1.2) to the factory (1.4): the model creates like me when my taste is in front of it.
- "use a much more descriptive word" (2.2): "needed" became what actually happens: each kind of text loads its own few rules when the model starts to write it.
- "say in positive format" (2.3): from "a rule in context is not a rule in the output" to "a rule is applied when the output is checked against it". The 24 April case sits under it as the evidence.
- "agent is not the point... go in first" (2.4): the point is that every text is checked and corrected before it reaches him; who checks is a detail for the body.
- "then what?" (2.4): what he catches becomes the next rule, which closes the loop back to 2.1.
- "not really a key point. this is your selection" (3.1): the one-idea bet is gone.
- "don't belong together in single paragraph" (3.2): one claim per row; rows no longer join two things.


His comments on v3, on the artifact, 2026-12-07 19:36 to 19:41 (verbatim; the marked words first):
- 1.4 "The factory is the system that holds my taste and puts it there.": "I constantly remind LLM that "it" and "there" are not clear what they refer to."
- 2.1, "written down": "not written down but encoded into the system"
- 2.3 "A rule is applied when the output is checked against it.": "The key is both writing with but also chekcing with rules"
- 3.1, "checks need": "checks don't "need""
- 3.2 "A check proves it can see by catching damage made on purpose.": "not a main point"
- 3.4, "judge learns": "judge does not learn on it's own"
- 3.5 "Now the factory knows how far to trust its own eyes: 96% of damage caught, small gaps treated as noise.": "overclaim"
- 4.2, "solution takes": "solution often takes my ..."
- 4.3, "same day": "not needed"
In the thread, 19:42: "ok. ok. Now getting there. See comments. I would like you to add really the full levels of quality system. now you only seem to mention rules and judges. tmux, scoring, student simulations."



## Squint v2 (superseded): Claude's best guess of what he advocates (2026-12-06 15:30, unconfirmed)

BET: Quality, insight and amplification are what my taste gives a training through the factory. What is wrong gets dampened, the one idea gets found, and it gets made loud. Scale only follows.

# This is how a training factory works.
0 It is a factory to create quality, insight and amplification. Scale only follows.

## 1 Stuff that is looking like me
1.1 I started the factory in April to make quality stuff that looks like me.
1.2 What looks like me is my taste: what good is, what the one idea is, what the student must hear.
1.3 The model holds only what is in its context window. [picture: the factory the LLM drew without it]
1.4 The factory holds my taste for the model, and checks what comes out.

## 2 Quality: my taste, written down and guarded
2.1 The factory started with the compound skill: a correction becomes a rule. [picture: the anatomy]
2.2 Less is more: the right rule at the moment it is needed.
2.3 A rule in context is not a rule in the output.
2.4 So another agent goes in first, and I sample what the loop misses.

## 3 Insight: the one idea
3.1 Every module has one idea the student should not miss.
3.2 The idea is ours: the factory researches, and the strategy takes a stance.
3.3 "Is this output any good" is a taste judgement. A rating could not see the idea. [new picture: two measures, each on its own scale]
3.4 One question sees it: 75% with the idea, 4% without.
3.5 The judge learned to see from my calls, and it knows how sure it is. [new picture: my calls in, a judge out]

## 4 Amplification: the core made loud
4.1 Amplifying is making the core louder and the noise quieter. [picture: the signal]
4.2 The model finds the issue. The default solution is not the excellent solution.
4.3 The point is signal for the student, and that call is mine.
4.4 My call becomes a rule the same day, and the model multiplies it in every later run.

## 5 From that follows scale
5.1 Using a factory is an act of training: rounds of wrong teach me what I want, and the factory keeps each lesson.
5.2 Correct examples make the next one easier: 200 trained, a second factory.
5.3 It is "my quality". By encoding and guardrailing my taste, I created a training factory in the end.

What changed against the squint of the page, and why (Claude's reasoning):
- The bet: insight is the one idea of a training (the Big Idea each module carries, the one question "What is the one idea they should not miss?"), not calibration in general. Amplification is that idea made loud for the student, which is also his call multiplied in every later run. Sources: the signal picture's caption "Dampen what is wrong, find the core, amplify it"; his "Amplify" editing idea; "the point is actually to maximize signal for student".
- Rows are claims he would defend, not reports of events. The 5 December drawing, 24 April and 2 December become the cases under a row.
- Less is more has its own row. Sampling moved beside the loop it belongs to. "Using a factory is an act of training" moved next to the close, where "training factory in the end" lands.
- Open: whether "insight" is the one idea (this bet), the factory learning to see (the page today), or his own learning ("bounded by my learning first").


His comments on v2, on the artifact, 2026-12-07 19:28 to 19:31 (verbatim; the quoted words are what he marked):
- Row 0, "It": "the system"
- Heading 1, "Stuff": "creations"
- 1.3 "The model holds only what is in its context window.": "this does not flow with previous and next"
- Heading 2, "guarded": "applied"
- 2.2, "it is needed.": "use a much more desriptive word"
- 2.3 "A rule in context is not a rule in the output.": "say in positive format"
- 2.4, "So another agent goes in first,": "agent is not the point. Not clear why it need to "go in first""
- 2.4, "I sample what the loop misses.": "then what?"
- 3.1 "Every module has one idea the student should not miss.": "not really a key point. this is your selection"
- 3.2 "The idea is ours: the factory researches, and the strategy takes a stance.": "these just don't belong together in single paragraph"
In the thread, 19:32: "ok. I have added comments to 50%. I think you haven't really got the spine right yet. It does not flow. The main section headers are OK. sub bullets are all over the place."



## The page as it is (edit pass e3)

**This is how a training factory works.**
0. It is a factory to create quality, insight and amplification. Scale only follows.

**1. Stuff that is looking like me**
1.1 The LLM gives you the average; my taste is not in the model.
1.2 Asked to draw the factory, the LLM drew a conveyor belt. (picture: the struck-out drawing)
1.3 The LLM does not hold what it needs in its context window.
1.4 The factory holds my taste for the model.

**2. Quality: my taste, written down and guarded** (Figure 1, the anatomy)
2.1 The factory started with the compound skill: a correction becomes a rule.
2.2 I believed the right context compels the right output. Four LLMs broke one loaded rule.
2.3 A rule in context is not a rule in the output, so another agent goes in first.
2.4 The loop caught what the subagents missed. I caught what the loop missed.

**3. Insight: the factory learns to see what good is**
3.1 Will you believe the LLM when it says it did it right?
3.2 The rating was blind: the damaged module scored 4.4 against 4.3. (picture: the two measures)
3.3 One question saw the idea: 75% against 4%.
3.4 The measurement went through many updates until it calibrates.

**4. Amplification: one call of mine, every later run**
4.1 The factory found a real issue and fixed it with "under 120 words".
4.2 The default solution is not the excellent solution. The point is signal for the student.
4.3 My call became a rule the same day, and every later prompt is checked against it. (picture: the signal)
4.4 It takes rounds of wrong for me to know what I want. My learning sets the ceiling, the factory encodes it.
4.5 Using a factory is an act of training.

**5. From that follows scale**
5.1 Correct examples make the next one easier: 200 trained, a second factory.
5.2 I don't read all. I sample to learn what the system does not yet catch.
5.3 It is "my quality". By encoding and guardrailing my taste, I created a training factory in the end.

## What the squint shows (Claude's reading)

- Section 3 has two rows that claim something. 3.1 is a question and 3.4 points at updates without showing one.
- 2.1 holds three claims in one paragraph (a correction becomes a rule; more than 300 rules; less is more). Less is more has no row of its own.
- 5.2 says what 2.4 says. It belongs beside 2.4 or goes.
- 4.5 is what lets 5.3 land (a factory that trains), and it sits a section too early.

## Section 3 re-sequenced (proposal, unconfirmed; facts from agents-102 git, October and November)

3.1 "Is this output any good" is a taste judgement, so the check needs my taste.
3.2 The first measure was blind: the damaged module scored 4.4 against 4.3.
3.3 One question saw the idea: 75% against 4%.
3.4 Then the judge learned from my calls: 74 of my picks, and the unsure ones come back to me. (picture 1: my calls in, a judge out)
3.5 Tested on damage, it caught 96%, on every module.
3.6 A measure has to know how sure it is: a gap under 20 points is noise. (picture 2: the ruler and its noise band, one scale per measure)
