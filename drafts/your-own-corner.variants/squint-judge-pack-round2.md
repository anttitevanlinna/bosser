# Squint judging pack

You are one of three independent judges. You read cold. You have not seen this paper, its author, or any earlier scores.

## What a squint is

A squint is the skeleton of a paper before the paragraphs are written out: one row per paragraph, each row stating the claim that paragraph makes, with the body hidden. Headings are rows too. A picture is marked [picture]. You judge the rows only. There are no bodies to read.

## The intended shape (so you do not pull toward another one)

- A theoretical paper of about six printed pages, in the first person, by a consultant and trainer who builds with AI agents. Readers: a business leader on the verge of committing to AI, and an AI transformation lead who should nod.
- One question is carried through: what remains company specific when the model learns every field.
- Concepts are introduced in positive form and developed bit by bit. The ending is open on purpose.
- Evidence, cases, numbers and quotes live in the bodies under the rows. A row only states the claim. Do not mark a row down for lacking evidence the body would hold; do judge whether the row promises something a body can carry.
- Four squints of the same paper follow. Three are organised as two acts, each opened by one simple picture (first: let the model in and teach the model your company; then: choose with the model where it goes). One is organised in sections only. Neither organisation is the preferred one; judge which carries the paper.
- Some squints carry a few "technique" rows: hints for a business reader that the abstract claims can be done in practice. They are hints, not a course.

## Row rules the author works by

A row answers the "then what?" of the row before. One claim per row. Positive form. The word for what actually happens. No "it" or "there" whose referent sits in another row. No overclaim.

## What to do

Four squints follow, labelled K, P, R and S. They share many rows. Read each one start to finish as its own paper, in the order given here, before comparing.

For each squint, score six numbers from 0 to 100:

- Frame, Narrative, Point of view, Stance, Depth: by the rubric below, as far as rows can show them. Score what the rows promise. Answer each dimension's test briefly and quote the rows your number rests on (at least two row numbers per number).
- Flow: does each row answer the "then what?" of the row before, across the whole squint including section and act borders? 0 a list of topics, 40 flows inside sections only, 60 flows with several breaks, 80 one chain with one or two soft joints, 100 every row is pulled by the row before.

Then, for each squint, list:

- Chain breaks: pairs of neighbouring rows where the later row does not answer the "then what?" of the earlier one. Give row numbers and one line on what is missing.
- Rows that cannot be parsed alone. Rows with two claims. Overclaims.

Then compare:

- Which of the four would you build the paper on, and why. If the best version is a mix, say exactly which rows from which squint.
- Where the turn of the paper sits in each squint, and whether the reader goes through the turn or is told the result.
- Three smallest moves for the squint you chose: one sentence each, naming what the reader does not get yet. A smallest move never names a device to add.

Use the full range of the scale and the numbers between the rungs. Squints that share rows may still differ by many points on a dimension if the differing rows matter; they may also score the same. Say which.

## Output

Return your whole report as the text of your final answer (you cannot write files). Keep the report under 1,100 words. End the report with exactly four lines in this form (integers):

SCORES K: Frame=.. Narrative=.. POV=.. Stance=.. Depth=.. Flow=..
SCORES P: Frame=.. Narrative=.. POV=.. Stance=.. Depth=.. Flow=..
SCORES R: Frame=.. Narrative=.. POV=.. Stance=.. Depth=.. Flow=..
SCORES S: Frame=.. Narrative=.. POV=.. Stance=.. Depth=.. Flow=..

# The rubric (five dimensions)

## How to judge

1. **Score what the reader gets.** Each dimension has a quality and a test. Answer the test from the page, with quotes. The number follows from the answer.
2. **A device counts only through its effect.** A failure story, a stated limit, a callback, a caveat: credit one only when the argument needs it. Removal test: take the passage out. If the argument loses nothing, the passage earns nothing.
3. **Never mark down for a missing device.** If the reader gets the quality by another route, the route is fine. A new route counts the same as a listed one.
4. **The rungs are degrees of one quality.** Use the numbers between them.
5. **The form is a paper.** It is read once, alone, start to finish. Whatever the reader lives through, they live through on the page.
6. **Read the five as a shape.** The dimensions pull against each other and not all of them reach 100. Say which trade the piece made.

The common ladder behind every dimension: 0 absent · 20 gestured at · 40 asserted, and the piece would read the same without it · 60 works in parts · 80 carries the whole piece · 100 the reader takes it with them.

## Frame

**Quality.** One lens that makes every part a case of the same thing.

**Test.** State the frame in one sentence. For each section, say whether it would read the same without the frame. Then take a case the piece never mentions and look at it through the frame.

- 0 No lens, stated or implied.
- 20 A shared topic. Not a lens.
- 40 A lens stated once. The sections would read the same without it.
- 60 Some sections are cases of it. Others argue a neighbouring thesis.
- 80 Every section is a case of it, and the judge can state it in one sentence from the page.
- 100 The reader can use it on a case the piece never mentions, and can tell how far it reaches.

Ways it has been earned, none required: an older discipline used as the lens, one image, a named law, a stated break, a rival lens taken seriously.

## Narrative

**Quality.** The piece moves, and the reader moves with it.

**Test.** Tell the piece in five sentences with a turn. Quote the turn. Say what the reader believes before it and after it. Then ask whether the sections could be reordered without loss.

- 0 A sequence of topics.
- 20 A shape named in the headings only.
- 40 A direction, but the sections could be shuffled without loss.
- 60 A turn that is reported. The answer arrives before the question has weight.
- 80 A turn the reader goes through. The question has weight before the answer arrives, and the order is necessary.
- 100 The reader recognises their own situation in the before, so the turn happens to them.

Ways it has been earned, none required: a question held open, a thought experiment followed to its end, a case told in order, a changed mind, the author's own failure, an open ending that hands the story to the reader.

## Point of view

**Quality.** Someone specific is speaking, and the claims are more believable for it.

**Test.** From the page alone, say who is telling this and what they have done. Cite three places the narrator shows. Then take the three strongest claims and ask of each: could a well-read stranger have written it?

- 0 No one. Any well-read stranger could have written all of it.
- 20 An "I" appears. Nothing says who.
- 40 A voice in asides. Experience is claimed, not shown.
- 60 A narrator with first-hand experience in places. Elsewhere, anonymous instruction.
- 80 The narrator is present where the argument turns, and the experience is concrete enough that the claims rest on it.
- 100 Only this person could have written it. The insight comes out of what they did, and the reader can see how.

Ways it has been earned, none required: first-hand numbers, something tried and dropped, a working habit described from the inside, thinking aloud, a colleague credited by name, a dated case, a failure.

## Stance

**Quality.** Positions a reasonable reader could reject, with enough on the page for that reader to argue back.

**Test.** List the positions someone in the field would dispute. For each, quote where it is defended and say with what. For each, say what holding it costs the author.

- 0 Consensus and hedges.
- 20 Attitude without a position.
- 40 Opinions stated, unargued. A bold negative or a sweeping claim stops here until it is argued.
- 60 Positions argued, but the safe ones. The disputable ones are hedged.
- 80 Disputable positions, each defended with something the reader can check: a mechanism, a case, a number.
- 100 The positions cost the author something and stand anyway. A reader who disagrees knows what they would have to show.

Ways it has been earned, none required: a mechanism, a dated case, a number, a limit of the author's own offer, a position against the author's commercial interest, a question about the future held open where a prediction would be easier.

**The pair.** Report stance together with self-challenge. Both: someone who has been there. Doubt only: a hedge. Stance only: a pitch.

## Depth

**Quality.** An idea means more at the end than at the start.

**Test.** Name the ideas the reader carries out, usually one to three. For each, quote where it first appears and every later place where its meaning changes. A restatement counts zero.

- 0 No carried idea.
- 20 Stated once.
- 40 Returns, restated.
- 60 Returns once with a changed meaning.
- 80 Changes meaning more than once, and each change needs the one before.
- 100 By the close the idea says something the opening could not have said, and the carried ideas need each other.

The score is the mean over the carried ideas. Ideas stated once are listed separately and stay out of the mean. Say whether they crowd the carried ones.

Ways it has been earned, none required: one thread carried from start to end, a word whose meaning shifts, a question answered and then asked again.

# The squints, in your reading order

---

## SQUINT K

TITLE: Your own corner when the AI starts to learn everything
0.1 A prompt already gives what a consultant holding information would have said.
0.2 Agentic coding tools already surpass my peak as a programmer.
0.3 So the question is mine too: what remains company specific when the model knows every field?
0.4 Two things remain: letting the model inside your company, and getting the model to make a choice with you.

## ACT ONE: Let the model in [picture]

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

## ACT TWO: Then choose where it goes [picture]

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

---

## SQUINT P

TITLE: Your own corner when the AI starts to learn everything
0.1 A prompt already gives what a consultant holding information would have said.
0.2 Agentic coding tools already surpass my peak as a programmer.
0.3 So the question is mine too: what remains company specific when the model knows every field?

### 1 The model has read the field
1.1 Asked for best practice, the model answers with a well-read average of what the industry has published.
1.2 Every competitor asks the same model and gets much the same answer.
1.3 A plausible solution to any claimed problem is one prompt away for everyone.
1.4 The test for anything an agent drafts: could a competitor claim this line?
1.5 When problem solving is easy for everyone, a business is back at the fundamentals of a great business.

### 2 Go learn our company
2.1 The first answer is the local knowledge: you do the hours of teaching your agent your world by curating the right context.
2.2 I have done my hours: my training factory holds more than 300 rules on what a good training looks like.

### 3 Then the bitter lesson arrives to spoil the party
3.1 Built-in human knowledge wins today and loses to the next model.
3.2 Encoded local knowledge is built-in human knowledge: my more than 300 rules too?
3.3 Two views stand side by side: define the outcome and let the agent find the path, or first map the unwritten habits a company really works by.

### 4 I have tried the map
4.1 At the start of 2026 I set out to redesign a whole value stream with agents.
4.2 Fifteen people and a central agent produced one map of the work and a plausible proposal.
4.3 By the decision meeting the urgency had gone, and the proposal got neither a yes nor a no.
4.4 The analysis was ready and the decision never came.
4.5 So the map was the cheap part, and choosing the outcome did not get cheaper.

### 5 What a good training looks like
5.1 So which of the two are my rules?
5.2 My method is traditional guardrailing that a competitor could claim.
5.3 My rules are not a map of how the work flows: every rule says what a good training looks like, and every rule is a choice.
5.4 The core activity is encoding my own taste, my own choices and my own will.
5.5 The human input is the golden part, and the model multiplies the human input.

### 6 It is "my quality"
6.1 I challenge the model and keep kicking for higher quality.
6.2 The agent scored this paper and asked for my own failure on the page, and I had the rubric fixed and the paper scored again.
6.3 The model lands on the default solution, and the really excellent solution takes my choice.
6.4 So the quality is "my quality".

### 7 Only the customers can really judge
7.1 My quality can be wrong, and only the customers can judge what is value and what is phantasy.
7.2 Until the run there is nothing to document, so before the run the model can only guess.
7.3 My own run: around 500 people through my programmes, and the same pattern by week 3.
7.4 Digital, agile, cloud: a leader could govern from above and felt they knew better beforehand.
7.5 A team starts with weekly customer contact, before agents.

### 8 My own corner
8.1 I am back at the first answer, and the local knowledge is not the map: the local knowledge is my quality and the evidence.
8.2 I cannot stay in the same good spot: you have to keep moving.

### 9 Does the bitter lesson work all the way?
9.1 What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes.
9.2 How far the bitter lesson goes is unknown, and we find a way to carry on.
9.3 Strategy has always been choice and knowing your core: teach your AI to amplify your core.

---

## SQUINT R

TITLE: Your own corner when the AI starts to learn everything
0.1 A prompt already gives what a consultant holding information would have said.
0.2 Agentic coding tools already surpass my peak as a programmer.
0.3 So the question is mine too: what remains company specific when the model knows every field?

## ACT ONE: Let the model in [picture]

### 1 Model learning the industry best practice
1.1 The model keeps growing in capability and is creeping inside every company.
1.2 Asked for best practice, the model answers with a well-read average of what the industry has published.
1.3 Every competitor asks the same model and gets much the same answer.
1.4 A plausible solution to any claimed problem is one prompt away for everyone.
1.5 When problem solving is easy for everyone, a business is back at the fundamentals of a great business.
1.6 The fundamentals are differentiation, choosing your battles and being yourself.
1.7 The test for anything an agent drafts: could a competitor claim this line?

### 2 Teach the model about your company
2.1 The first answer is the local knowledge: nobody's model works for your domain out of the box.
2.2 So you teach the model enough about your company to reason right and to be correct according to your rules.
2.3 The effective way to teach the model today is to curate the right context.
2.4 The technique is small: fix the output, then fix the rule, so that every correction stays in the context the model reads.
2.5 I have done my hours: my training factory holds more than 300 rules on what a good training looks like.

### 3 Then the bitter lesson arrives to spoil the party
3.1 Built-in human knowledge wins today and loses to the next model.
3.2 Encoded local knowledge is built-in human knowledge: what I teach, the next model learns.
3.3 My more than 300 rules too?
3.4 Two views stand side by side: define the outcome and let the agent find the path, or first map the unwritten habits a company really works by.

### 4 I have tried the map
4.1 At the start of 2026 I set out to redesign a whole value stream with agents.
4.2 Fifteen people and a central agent produced one map of how the work flows and a plausible proposal.
4.3 The proposal got neither a yes nor a no: the analysis was ready and the decision never came.
4.4 So the map was the cheap part, and choosing the outcome did not get cheaper.

### 5 What a good training looks like
5.1 So which of the two are my rules?
5.2 My method is traditional guardrailing that a competitor could claim.
5.3 My rules are not a map of how the work flows: every rule says what a good training looks like, and every rule is a choice.
5.4 No model release so far has told anyone what good means in your company.
5.5 So it actually is two things: letting the model inside your company, and then getting the model to make a choice with you.

## ACT TWO: Then choose where it goes [picture]

### 6 It is "my quality"
6.1 On one side of the choice lies the known: the common and the competed, where a company scales and grows in the current market.
6.2 On the other side lies the not formed: the unknown, the unproven, the formative side.
6.3 The model wants to make the easy one, the common, so you steer the model continuously until the model forms rather than just replicates.
6.4 Steering has two instruments: checking the facts protects the floor, and steering toward what good means raises the ceiling.
6.5 The core activity is encoding my own taste, my own choices and my own will.
6.6 The human input is the golden part, and the model multiplies the human input.
6.7 I challenge the model and keep kicking for higher quality.
6.8 I design the loop and own the yardstick: when the agent that scored this paper asked for my own failure on the page, I had the rubric fixed and the paper scored again.
6.9 The model lands on the default solution, and the really excellent solution takes my choice.
6.10 So the quality is "my quality".

### 7 Only the customers can really judge
7.1 My quality can be wrong, and only the customers can judge what is value and what is phantasy.
7.2 Until customers have used the thing there is nothing to document, so asked ahead the model can only guess.
7.3 My own run shows where value comes from: of around 500 people in my programmes, by week 3 people build unprompted on their own processes, from trying real things and not from an assessment.
7.4 Without customer contact agents build your guesses faster, so a team starts with weekly customer contact, before agents.
7.5 With a customer, test the switch, not the solution: what would have to be true for the customer to drop what they use today?

### 8 You have to keep moving
8.1 What you teach remains until the next model learns it, and what you form remains as long as you keep choosing: that is the corner.
8.2 The loop: I choose and encode what is mine, the model amplifies, the customers judge, the next model moves the line, and I choose again.
8.3 I cannot stay in the same good spot: you have to keep moving.
8.4 What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes.
8.5 How far the bitter lesson goes is unknown, and we find a way to carry on.
8.6 Strategy has always been choice and knowing your core: teach your AI to amplify your core.

---

## SQUINT S

TITLE: Your own corner when the AI starts to learn everything
0.1 A prompt already gives what a consultant holding information would have said.
0.2 Agentic coding tools already surpass my peak as a programmer.
0.3 So the question is mine too: what remains company specific when the model knows every field?

## ACT ONE: Let the model in [picture]

### 1 Model learning the industry best practice
1.1 The model keeps growing in capability and is creeping inside every company.
1.2 Asked for best practice, the model answers with a well-read average of what the industry has published.
1.3 Every competitor asks the same model and gets much the same answer.
1.4 A plausible solution to any claimed problem is one prompt away for everyone.
1.5 When problem solving is easy for everyone, a business is back at the fundamentals of a great business.
1.6 The fundamentals are differentiation, choosing your battles and being yourself.
1.7 The test for anything an agent drafts: could a competitor claim this line?

### 2 Teach the model about your company
2.1 The first answer is the local knowledge: nobody's model works for your domain out of the box.
2.2 So you teach the model enough about your company to reason right and to be correct according to your rules.
2.3 The effective way to teach the model today is to curate the right context.
2.4 The technique is small: fix the output, then fix the rule, so that every correction stays in the context the model reads.
2.5 I have done my hours: my training factory holds more than 300 rules on what a good training looks like.

### 3 Then the bitter lesson arrives to spoil the party
3.1 Built-in human knowledge wins today and loses to the next model.
3.2 Encoded local knowledge is built-in human knowledge: what I teach, the next model learns.
3.3 My more than 300 rules too?
3.4 I have tried teaching the model a whole company: at the start of 2026 I set out to redesign a whole value stream with agents.
3.5 Fifteen people and a central agent produced one map of how the work flows and a plausible proposal.
3.6 The proposal got neither a yes nor a no: the analysis was ready and the decision never came.
3.7 So knowing the company was the cheap part, and choosing the outcome did not get cheaper.
3.8 No model release so far has told anyone what good means in your company.
3.9 So it actually is two things: letting the model inside your company, and then getting the model to make a choice with you.

## ACT TWO: Then choose where it goes [picture]

### 4 It is "my quality"
4.1 On one side of the choice lies the known: the common and the competed, where a company scales and grows in the current market.
4.2 On the other side lies the not formed: the unknown, the unproven, the formative side.
4.3 The model wants to make the easy one, the common, so you steer the model continuously until the model forms rather than just replicates.
4.4 Steering has two instruments: checking the facts protects the floor, and steering toward what good means raises the ceiling.
4.5 My method is on the known side: traditional guardrailing that a competitor could claim.
4.6 My rules are choices: every rule says what a good training looks like.
4.7 The core activity is encoding my own taste, my own choices and my own will.
4.8 The human input is the golden part, and the model multiplies the human input.
4.9 I challenge the model and keep kicking for higher quality.
4.10 I design the loop and own the yardstick: when the agent that scored this paper asked for my own failure on the page, I had the rubric fixed and the paper scored again.
4.11 The model lands on the default solution, and the really excellent solution takes my choice.
4.12 So the quality is "my quality".

### 5 Only the customers can really judge
5.1 My quality can be wrong, and only the customers can judge what is value and what is phantasy.
5.2 Until customers have used the thing there is nothing to document, so asked ahead the model can only guess.
5.3 My own run shows where value comes from: of around 500 people in my programmes, by week 3 people build unprompted on their own processes, from trying real things and not from an assessment.
5.4 Without customer contact agents build your guesses faster, so a team starts with weekly customer contact, before agents.
5.5 With a customer, test the switch, not the solution: what would have to be true for the customer to drop what they use today?

### 6 You have to keep moving
6.1 What you teach remains until the next model learns it, and what you form remains as long as you keep choosing: that is the corner.
6.2 The loop: I choose and encode what is mine, the model amplifies, the customers judge, the next model moves the line, and I choose again.
6.3 I cannot stay in the same good spot: you have to keep moving.
6.4 What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes.
6.5 How far the bitter lesson goes is unknown, and we find a way to carry on.
6.6 Strategy has always been choice and knowing your core: teach your AI to amplify your core.

