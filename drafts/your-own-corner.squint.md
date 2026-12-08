# Squint: your own corner when the AI starts to learn everything

The method is his, from the training factory paper (2026-12-06): "each section + each paragrap gets one "squint" row. Just one sentence per paragraph." "persist the squint as part of the artifact. before the actual text. This is the "strategy" for this piece".

A row is the claim the paragraph makes, readable with the body hidden. Row rules, from his comments on the factory squint: a row answers the "then what?" of the row before; one claim per row; positive form; the word for what actually happens; no "it" or "there" whose referent sits in another row; no overclaim; a detail Claude picked is not a main point.

Order of work: spine (his "go", 2026-12-08 08:37), squint, his marks, one edit pass under the rows that hold, judges. The block between the markers is what sits on the read copy above the text.

## RETIRED 2026-12-08 18:25: squints v2 and v3 overreached

His words after reading version H (the text written row by row under squint v3): "way too long. like twice anybody bothers to read. this is about the 2 pictures. Not about trainings. trainings can be kind of 1 or 2 paragrapsh." "go back to the very original brief that started the session." "I know I gave ok to write the squint. But that had overreached very badly".

What went wrong (Claude's reading): the squint grew from the five-line spine to 57 rows because every "the reader does not get X" from a judge became a new row and then a new paragraph. The judges were being fed, not his brief. The live text is no longer written under these rows; it is the short version J (`drafts/your-own-corner.md`, about 1,150 words), built on his 5 December brief and his own telling of the two pictures. Everything below is kept as a record only. No squint stands on the read copy.

Fence from now on (Claude's proposal, not yet confirmed by him): the 5 December brief and the two pictures decide what belongs. A judge's point gets in only by replacing a sentence, never by adding one. Length stays around 1,000 words.

## Squint v3: the rule that is a choice in, the rubric exchange out (2026-12-08 evening, UNCONFIRMED by him)

The block between the markers is now squint v3: 56 rows, one per paragraph of version H of the text (`drafts/your-own-corner.md`). On the read copy the text stands alone in the first tab and the squint stands above the marked text in the second tab. v3 is squint v2 with these changes, all from the round where three judges read three versions of the text side by side (see `your-own-corner.scores.md`):

- New row 5.4, the rule against magic numbers (his words of 2026-12-02, agents-102 `curriculum/taste-notes.md`): the rule that is a choice. His "Ok." of 17:02 is read as yes to using it. The row is Claude's summing up of his exchange.
- Rows 6.10 (the rubric exchange) and 6.11 (design the loop and own the yardstick) are out. Two of three judges cut the exchange, and all three hear the yardstick line as consultancy talk.
- Rows 8.5 to 8.7 stand under a heading of their own as section 9, "Does the bitter lesson work all the way?" (his words, from the paragraph under the heading). All three judges keep that heading.
- Rows 4.3 and 7.2, added after version G was scored, were scored in that round inside versions Q and R.

Squint v2 as it stood when version G was scored is in git at commit e8122a4.

## Squint v2: the answer held back, the two views at the turn (2026-12-08, scored; the base of v3)

His "OK." (11:45) to Claude's proposal after the first scoring: hold "it is two things" back until the bitter lesson has taken the rules, bring "which of the two are my rules?" back at that turn, put the technique lines where each claim stands, say the missing words. 57 rows (55 when scored; two rows added after the text scoring, see below). The spine he said "go" to and the two pictures stay; what version D had at the turn (the two views, "I have tried the map", "So which of the two are my rules?", the rubric exchange, "What would change my mind", "back at the first answer") is back inside the two acts.

Built from variant R (`variants/squint-r-two-views-at-the-turn.txt`), which three blind judges put first of four, with the judges' row fixes: the fundamentals named (his own, *The Next Hard Thing*: "differentiation, choosing your battles and being yourself"); 2.1 answers the competitor test; 3.4 says the two views are views on what to teach; 5.4 says which part the next model learns; "it actually is" became "what remains is"; 6.1 says what the choice is; 6.4 puts the method and the rules on the two sides (Claude's join, to check with him); "the easy one" became his "veers to the common and the conventional"; the yardstick and the rubric exchange are two rows; the 500 people row says what the customers showed; 8.1 is version D's return to the first answer with "the evidence" said as "what the customers show".

Rows that are Claude's joins and not his sentences: 1.7 "Differentiation has a quick test", 2.1 "The first thing a competitor cannot claim", 3.4 "on what to teach", 5.4 first half, 6.1, 6.4, 7.4, 8.1 and 8.2 (both closes were Claude's in D and F).

The text under the squint is rewritten to these rows as version G.

<!-- squint:start -->
BET: When the model learns every field, the first answer is the local knowledge, and the bitter lesson takes that answer back. What the next model cannot be told is what good means in your company. So two acts remain: let the model in, then choose with the model where it goes. Only the customers judge what was formed, and then you choose again.

# Your own corner when the AI starts to learn everything
0.1 A prompt already gives what a consultant holding information would have said.
0.2 Agentic coding tools already surpass my peak as a programmer.
0.3 So the question is mine too: what remains company specific when the model knows every field?

## ACT ONE: Let the model in [picture 1]

### 1 Model learning the industry best practice
1.1 The model keeps growing in capability and is creeping inside every company.
1.2 Asked for best practice, the model answers with a well-read average of what the industry has published.
1.3 Every competitor asks the same model and gets much the same answer.
1.4 A plausible solution to any claimed problem is one prompt away for everyone.
1.5 When problem solving is easy for everyone, a business is back at the fundamentals of a great business.
1.6 The fundamentals are differentiation, choosing your battles and being yourself.
1.7 Differentiation has a quick test: could a competitor claim this line?

### 2 Teach the model about your company
2.1 The first thing a competitor cannot claim is the local knowledge: what your company knows about its own domain.
2.2 So you teach the model enough about your company to reason right and to be correct according to your rules.
2.3 The effective way to teach the model today is to curate the right context.
2.4 The technique is small: fix the output, then fix the rule, so that every correction stays in the context the model reads.
2.5 I have done my hours: my training factory holds more than 300 rules on what a good training looks like.

### 3 Then the bitter lesson arrives to spoil the party
3.1 Built-in human knowledge wins today and loses to the next model.
3.2 Encoded local knowledge is built-in human knowledge: what I teach, the next model learns.
3.3 My more than 300 rules too?
3.4 Two views stand side by side on what to teach: the outcome, with examples and feedback, so that the agent finds the path; or the map of the unwritten habits a company really works by.

### 4 I have tried the map
4.1 At the start of 2026 I set out to redesign a whole value stream with agents.
4.2 Fifteen people and a central agent produced one map of how the work flows.
4.3 In two workshop days the people who mapped the work learned how the work flows and left with a plausible proposal.
4.4 By the decision meeting the urgency had gone, and the proposal got neither a yes nor a no.
4.5 The analysis was ready and the decision never came: the leadership had not done the analysis, people they trusted had.
4.6 So the map was the cheap part, and choosing the outcome did not get cheaper.

### 5 What a good training looks like
5.1 So which of the two are my rules?
5.2 My method is traditional guardrailing that a competitor could claim.
5.3 My rules are not a map of how the work flows: every rule says what a good training looks like, and every rule is a choice.
5.4 One rule shows the choice: my agent measured that a word count worked, and I chose lines, because a length ask serves the student's signal.
5.5 The map and the method the next model learns; what good means in your company no model release so far has told anyone, and that part is yours to define.
5.6 So what remains is two things: letting the model inside your company, and then getting the model to make a choice with you.

## ACT TWO: Then choose where it goes [picture 2]

### 6 It is "my quality"
6.1 Where the model goes is the choice, and the choice has two sides.
6.2 One side is the known: the common and the competed, where a company scales and grows in the current market.
6.3 The other side is the not formed: the unknown, the unproven, the formative side.
6.4 My method stands on the known side, and my rules, the choices, point at the not formed.
6.5 Left alone the model veers to the common and the conventional, so you steer the model continuously until the model forms rather than just replicates.
6.6 Steering has two instruments: checking the facts protects the floor, and steering toward what good means raises the ceiling.
6.7 The core activity is encoding my own taste, my own choices and my own will.
6.8 The human input is the golden part, and the model multiplies the human input.
6.9 I challenge the model and keep kicking for higher quality.
6.10 The model lands on the default solution, and the really excellent solution takes my choice.
6.11 So the quality is "my quality".

### 7 Only the customers can really judge
7.1 My quality can be wrong, and only the customers can judge what is value and what is phantasy.
7.2 I have been wrong before: five years ago I thought product thinking would be a super-big movement, and product thinking was just another trend.
7.3 Until customers have used the thing there is nothing to document, so asked ahead the model can only guess.
7.4 My own customers showed me where the value was: around 500 people went through my programmes, and by week 3 people built unprompted on their own processes.
7.5 No assessment had predicted the value: the value showed when people tried real things.
7.6 So a team starts with weekly customer contact, before agents: without customer contact, agents build your guesses faster.
7.7 With a customer, test the switch, not the solution: what would have to be true for the customer to drop what they use today?

### 8 You have to keep moving
8.1 So I am back at the first answer, and the local knowledge is not the map: the local knowledge is my quality and what the customers show.
8.2 What you teach remains until the next model learns it, and what you form remains as long as you keep choosing: that is the corner.
8.3 The loop: I choose and encode what is mine, the model amplifies, the customers judge, the next model moves the line, and I choose again.
8.4 I cannot stay in the same good spot: you have to keep moving.

### 9 Does the bitter lesson work all the way?
9.1 What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes.
9.2 How far the bitter lesson goes is unknown, and we find a way to carry on.
9.3 Strategy has always been choice and knowing your core: teach your AI to amplify your core.
<!-- squint:end -->

## Added after version G was scored (2026-12-08; scored in the three-version round)

- Row 4.3, from his signed story in `lectures/access-is-not-absorption.md`: "On the first workshop day, most of them refined that map together. People had fun, and bit by bit they learned how it works. On the second day a smaller group redesigned the flow." The mappers learned; "The leadership had not done the analysis. People they trusted had." For the judges' point that the reader does not see what choosing looks like for the leader.
- Row 7.2, from his article *For innovators*: "I've tried telling the future a few times. 5 years ago I was wrong. I was thinking product thinking would be a super-big movement. It was just another trend." For the judges' point that no judgement from outside is shown overturning one of his choices.
- The rule that is a choice, asked 12:25, his "Ok." 17:02: the 2 December taste note against magic numbers in prompts, now row 5.4.

## What the judges still name on v2's parent (variant R)

- Why a company would reach for mapping its habits after section 2 (3.3 to 3.4): answered in v2 by "on what to teach".
- Why a rule that says what good is survives when a map does not (5.3 to 5.4), how a method a competitor could claim yields a quality a competitor cannot, and which side the rules stand on: v2 rows 5.4 and 6.4.
- What "the choice" in the first row of act two is a choice between: v2 row 6.1.
- The close: one judge wants the open question last, where his own order ends on the actionable stance. Left in his order.

## Squint v1: the two pictures as the spine (2026-12-08, replaced by v2 after scoring)

Spine he said "go" to: 1 the model learns the industry's best practice; 2 you teach the model your company; 3 what you taught, the next model learns (the hinge); 4 you make the choice with the model; 5 only the customers tell if what you formed is value, then it is known and you choose again. Sections 5 and 6 below are the fifth line. Sections 1 to 3 sit under picture 1, sections 4 to 6 under picture 2.

The rows describe the text that sits under them on the read copy (version F: `drafts/your-own-corner.md`, built from `variants/f1-two-pictures.md` with these changes: one claim per paragraph restored where two had been joined, the "fundamentals" and "thin air" paragraphs and the apology sentence back in, one join into the value stream story, the two sentences that belong to the factory paper out). Section headings are his words; the two act headings are the titles of the pictures.

```
BET: When the model learns every field, two acts remain for a company. Let the model in and teach the model your company. Then make the choice with the model, toward the not formed. Only the customers judge what was formed, and then you choose again.

# Your own corner when the AI starts to learn everything
0.1 A prompt already gives what a consultant holding information would have said.
0.2 Agentic coding tools already surpass my peak as a programmer.
0.3 So the question is mine too: what remains company specific when the model knows every field?
0.4 Two things remain: letting the model inside your company, and getting the model to make a choice with you.

## ACT ONE: Let the model in [picture 1]

### 1 Model learning the industry best practice
1.1 The model keeps growing in capability and creeps inside the company by itself.
1.2 Asked for best practice, the model answers with a well-read average of what the industry has published.
1.3 Every competitor asks the same model and gets much the same answer.
1.4 A plausible solution to any claimed problem is one prompt away for everyone.
1.5 The test for anything an agent drafts: could a competitor claim this line?
1.6 When problem solving is easy for everyone, a business is back at the fundamentals of a great business.

### 2 Teach the model about your company
2.1 The model needs enough information about your company to reason right and to be correct according to your rules.
2.2 The effective way to teach the model today is to curate the right context.
2.3 I have done my hours: my training factory holds more than 300 rules on what a good training looks like.

### 3 Then the bitter lesson arrives to spoil the party
3.1 Built-in human knowledge wins today and loses to the next model.
3.2 My more than 300 rules are built-in human knowledge, so the next model learns what I taught.
3.3 At the start of 2026 I set out to redesign a whole value stream with agents.
3.4 Fifteen people and a central agent produced one map of the work and a plausible proposal.
3.5 By the decision meeting the urgency had gone, and the proposal got neither a yes nor a no.
3.6 The analysis was ready and the decision never came.
3.7 So the model knew the company, and what remains is choosing.

## ACT TWO: Then choose where it goes [picture 2]

### 4 It is "my quality"
4.1 Outside the company lie two sides: the known, where a company scales and grows in the current market, and the not formed.
4.2 The model wants to make the easy one, so you steer the model continuously until the model forms rather than just replicates.
4.3 My method is on the known side: traditional guardrailing that a competitor could claim.
4.4 My rules are choices: every rule says what a good training looks like.
4.5 The core activity is encoding my own taste, my own choices and my own will.
4.6 The human input is the golden part, and the model multiplies the human input.
4.7 I challenge the model and keep kicking for higher quality.
4.8 The pictures of this paper show the kick: two pictures by the model were common, and the two simple pictures came out of rounds of wrong.
4.9 The model lands on the default solution, and the really excellent solution takes my choice.
4.10 So the quality is "my quality".

### 5 Only the customers can really judge
5.1 What I form can be wrong, and only the customers can judge what is value and what is phantasy.
5.2 Until the run there is nothing to document, so before the run the model can only guess.
5.3 My own run: around 500 people through my programmes, and the same pattern by week 3.
5.4 A team starts with weekly customer contact, before agents.

### 6 You have to keep moving
6.1 Two things remain: what you teach remains until the next model learns it, and what you form remains as long as you keep choosing.
6.2 The loop: I choose and encode what is mine, the model amplifies, the customers judge, the next model moves the line, and I choose again.
6.3 I cannot stay in the same good spot: you have to keep moving.
6.4 How far the bitter lesson goes is unknown, and we find a way to carry on.
6.5 Strategy has always been choice and knowing your core: teach your AI to amplify your core.
```

## Out of the text compared with version E (kept in `variants/e1-loop-six-parts.md`)

- Mollick's two views and the bridge "So which of the two are my rules?": rows 4.3 and 4.4 now hang on the two sides of picture 2.
- The rubric exchange: the picture rounds of this paper are the example of the kick (row 4.8). His messages, in first person; flagged to him as his call whether that story goes public.
- "Digital, agile, cloud" and the end of the 500 people paragraph.
- His core sentence "The answer is of course encoding the local knowledge and making that available... to amplify... with evidence": he calls that the mashed version ("I've been actually mashing these two things up"); row 6.1 answers "what remains" twice instead.
