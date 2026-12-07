# Squint: the training factory paper

His method (2026-12-06 15:14): "It only shows the header of the slide one per row... each section + each paragrap gets one "squint" row. Just one sentence per paragraph." 15:19: "the squint works. I don't agree with 50% how the lines now suggest. 1) persist the squint as part of the artifact. before the actual text. This is the "strategy" for this piece 2) write your best based on what you think I advocate."

A row is the claim the paragraph makes, readable with the body hidden. Order of work: strategy, squint, pictures, bodies, judges. The block between the markers is put on the reading artifact above the text by `scripts/training-factory/artifact_build.py`.

## Squint v3: rows rebuilt to flow (2026-12-07, unconfirmed)

The test for a row: it answers the "then what?" of the row before it, it makes one claim, and it says what is, in positive form. Section heads carry his word changes (creations, applied). Insight is back on the reading he approved on 6 December ("sounds much better"): the factory learning to see what good is. The "one idea" bet of v2 is dropped ("this is your selection").

<!-- squint:start -->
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
<!-- squint:end -->

How each comment was taken (Claude's reading):
- "does not flow with previous and next" (1.3): the context window arrived as a fact about models. Now it is the condition that links taste (1.2) to the factory (1.4): the model creates like me when my taste is in front of it.
- "use a much more descriptive word" (2.2): "needed" became what actually happens: each kind of text loads its own few rules when the model starts to write it.
- "say in positive format" (2.3): from "a rule in context is not a rule in the output" to "a rule is applied when the output is checked against it". The 24 April case sits under it as the evidence.
- "agent is not the point... go in first" (2.4): the point is that every text is checked and corrected before it reaches him; who checks is a detail for the body.
- "then what?" (2.4): what he catches becomes the next rule, which closes the loop back to 2.1.
- "not really a key point. this is your selection" (3.1): the one-idea bet is gone.
- "don't belong together in single paragraph" (3.2): one claim per row; rows no longer join two things.

# Earlier squints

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
