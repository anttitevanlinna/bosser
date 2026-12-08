# Paper judging pack

You are one of three independent judges. You read cold. You have not seen these texts, their author, or any earlier scores.

Three versions of the same paper follow, labelled P, Q and R. They share most of their sentences; they differ in a handful of passages that one version has and another lacks, and in one heading near the end. The paper is a short theoretical piece (about six printed pages), in the first person, by a consultant and trainer who builds with AI agents. Readers: a business leader on the verge of committing to AI, and an AI transformation lead who should nod. Two pictures are described in square brackets where they stand. The author writes in a thinking-aloud voice on purpose; do not mark that voice down as unpolished.

Read each version start to finish as its own paper, in the order given here, before comparing. Then judge each by the rubric below: five dimensions, 0 to 100. Answer each dimension's test from the page with short quoted lines. Because the versions share most text, do the full test once on the first version you read, then for the other two say what changes and quote the passages that make the change. Use the full range and the numbers between the rungs. The versions may differ by many points on a dimension, or by none. Say which.

Then compare:

- List every passage that one version has and another lacks. For each: does the argument lose something without it (removal test)? Keep or cut, one line of reason.
- Which version would you publish. If the best paper is a mix, say exactly which passages from which version.
- Is the paper too long for what it says? Name anything that could go without loss, and anything that must stay.
- Three smallest moves for the version you chose: one sentence each, naming what the reader does not get yet. A smallest move never names a device to add.

## Output

Return your whole report as the text of your final answer (you cannot write files). Keep the report under 1,900 words. End the report with exactly three lines in this form (integers):

SCORES P: Frame=.. Narrative=.. POV=.. Stance=.. Depth=..
SCORES Q: Frame=.. Narrative=.. POV=.. Stance=.. Depth=..
SCORES R: Frame=.. Narrative=.. POV=.. Stance=.. Depth=..

# The rubric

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

## Guards, reported and not scored

- **Dropped-in device.** Quote any passage that reads as placed to satisfy a rubric and fails the removal test.
- **Voice.** Quote up to five sentences that do not sound like the author: summarising aphorisms, consultancy register, pep talk.

## Output per text

`## Frame` · `## Narrative` · `## Point of view` · `## Stance` · `## The pair` · `## Depth`, each with its test answered in quotes. Then `## Scores` (five numbers), `## Guards`, and `## Smallest moves`: three, one sentence each, naming what the reader does not get yet. A smallest move never names a device to add.

# The three versions, in your reading order

---

## VERSION P

TITLE: Your own corner when the AI starts to learn everything

They say consultancy is also dead. Just prompt and you get what a consultant would have said too. I'm a consultant so I'm dead as business. Eventually - at least like just a person holding information and parroting it out.

Current best-in-class agentic coding tools easily surpass my peak performance in my career. I used to be quite a programmer way back then.

So the question is mine too. What remains company specific when models start to know all the fields better than humans can? What remains for a company to compete on, and what remains for the company to add value for?

### Let the model in

[Picture 1, Let the model in: one circle, your company. A green arrow from the left: you teach the model enough about your company to reason right. A red arrow from the right: the model learns the industry's best practice.]

#### Model learning the industry best practice

The model is all the time growing in capability, so it is creeping inside your company.

The weights hold the written record. More of the field than you will read in a career. Ask for best practice and that is what answers: a well-read average of what other people published.

It is a classic good old: LLM gives you the average, LLM gives you the common. Your competitors can use the same models you do. Ask any of them about your market and they get much the same answer you would.

I so see it in front of me. Plausible solutions for any claimed problem are just one prompt away. The conversation is stuck in my solution vs your solution. My idea is better than yours. But all these solutions are plausible.

So once problem solving becomes easy enough, even for business problems, then we are going to be back at the fundamentals of what makes for a great business.

And we come back to differentiation, choosing your battles and being yourself, curating, choosing where we are going to be the absolute best in our chosen field.

A quick test on anything an agent drafts: could a competitor claim this line? "Saves your team time." Anyone can print that.

#### Teach the model about your company

The first answer is the local knowledge: what a competitor cannot claim. Nobody's model will work for your domain fully out of the box.

You have to give the model enough of information about your company to operate efficiently and to reason right, to have enough context for the decisions and whatever the model does to be correct according to your rules.

Sure: you can tell your agent: go learn our company. But the effective current way is that you teach your agent by curating the right context.

Fix the output, then fix the rule. If the same miss comes back when you ask again, the agent lacks context: sharpen the memory, tighten a rule or rewrite the prompt. You find the next mistakes by using the system and watching where it goes wrong.

I have done my hours. My training factory can create a full training from training strategy all the way to polished and tested and ready to publish training. The majority of the control has been encoded into more than 300 rules on what a good training looks like mechanically. There are rules like that the material never refers to a classroom, or that there is no pep talk for students, which is sounding cheesy. The model might create them on the first go, but still another model comes in, flags it, and it gets removed or corrected.

#### Then the bitter lesson arrives to spoil the party

Sutton's bitter lesson: built-in human knowledge wins today and loses to the next model. My programming already went that way. Today's right procedure, your gates and workflow, yours or the agent's, is superseded too. It is not only about the hand-built. It is also what we built with current agents.

Encoded local knowledge is built-in human knowledge. What you teach, the next model learns.

My more than 300 rules too?

That depends on what you teach. Ethan Mollick's *The Bitter Lesson versus The Garbage Can* sets two views side by side. In the first, you define the outcome, give the agent examples and feedback, and the agent finds its own path. In the second, a company gets its real work done through unwritten habits and workarounds, and an agent needs those mapped first.

#### I have tried the map

At the start of 2026 I set out to redesign a whole value stream with agents. We picked the slice that takes a company's flagship product to its millions of customers. Many teams touch it.

We built a multi-agent system for the work. About fifteen people across those teams mapped their own part and uploaded their own documents. A central agent pulled it all into one map of how the work flows today. We left with a plausible proposal and the analysis to decide on it.

We had chosen this topic with the senior leadership before we started. By the decision meeting, the urgency had gone. New priorities had come up, and fires were burning elsewhere. The proposal got neither a yes nor a no.

The analysis was ready. The decision never came. The leadership had not done the analysis. People they trusted had. Companies, even when they go agentic, work first and foremost on the human principle. Today, at least. Who knows about the future.

So the map was the cheap part. Analysis is getting cheap, the way building did. Choosing the outcome, placing the bet, reading the signal even when it says no. None of those got cheaper.

#### What a good training looks like

So which of the two are my rules?

Take the method first. There is actually quite little to defend here. What I have settled on is actually quite traditional guardrailing systems and ways of developing AI systems. A competitor could claim it.

The rules are something else. They are not a map of how the work flows. They say what a good training looks like, and every one of them is a choice. That is the first view: the outcome, the examples, the feedback.

A map and a method the next model can pick up. No model release so far has told anyone what good means in your company. That part is yours to define.

So what remains is not one thing. It actually is two things. It is an act of letting the model inside your company and really helping the model to know your company. But then right after that, or even concurrently to that, it is an act of getting the model to make a choice with you.

### Then choose where it goes

[Picture 2, Then choose where it goes: the same circle. Outside, the formed on the left and the not formed on the right. A red arrow to the left: replicate, where the model veers by default. A green arrow to the right: form, where you keep steering it.]

#### It is "my quality"

Where the model goes is the choice, and the choice has two sides.

The left side represents the current business environment. It represents the common, it represents the competed, it represents the known, it represents the opportunity to scale and grow in the current market.

The right hand side is the unknown, unproven. It is the not known. It is the not formed. I think the not formed is the word I like the most. It is the formative side of it.

My method stands on the left. My rules, the choices, point to the right.

The model wants to make the easy one. So you steer the model continuously, that it does not veer to the common, that it does not veer towards the conventional, but that the model makes the unconventional choice, that the model explores the unknown, and that the model forms rather than just replicates. And that is an act of really making choices.

Steering has two instruments. A check protects the floor: every name appears in the source, every claim cites evidence or admits the gap. Not enough. Two mails both stay grounded. One is forgettable. The other makes the reader act. Groundedness protects the floor. Steering raises the ceiling.

Maybe the core learning is that the core activity is encoding your own taste and your own choices and your own will, encoding that, calibrating that, making that available for the model to easily take on.

Differentiation doesn't come out of thin air. Alignment and calibration with style doesn't come out of thin air. There's an amount of human input that needs to come in, and that is probably more golden than what the model thinks. But then all the human input that comes in actually gets multiplied by the model.

What I still do that factory cannot: I challenge the model. The model tries to find interesting stuff and often fumbles. I keep kicking for higher quality.

The agent scored the first version of this paper and asked for my own failure on the page. I asked: "Is that a rubric requirement or your thinking?" It was both. I said: "Saying something that specific as dimension requirement is a smell to me. Fix the rubric to be more general based on material you have available. Re-score."

You do not disappear from this system. You move one level up: you design the loop and own the yardstick.

Default solution != really excellent solution.

But quality again does not come out of thin air. It is "my quality".

#### Only the customers can really judge

And my quality can be wrong. The interesting bit about AI is that it creates plausible solutions. The better our LLMs get, the more likeable the products are. But are they "true"? AI thinks it did a marvellous piece of art. You might think too. How do you know? No answer to be found inside the company. Only the customers can really judge what is value and what is phantasy.

The missing evidence is local. No document holds it because, until the run, there is nothing to document. Asked ahead, the model predicts. The LLM can make a guess, but still it's a guess. Precision does not come from more prompting. Precision comes from more iterations with the customers.

My own run, with my own customers. Around 500 people have been through my training programmes. I've personally trained about 100 of them. The pattern is consistent. Week 2: scepticism, curiosity, first working agent. Week 3: unprompted building. People discover their own high-value processes.

Nobody told them to. They could suddenly see it. The curiosity was always there before. The practical "how" was the gap. Not from an assessment. From people trying to do real things.

Without customer contact, agents build your guesses faster. Agents build them in days, and the team ships them before any customer can say a guess was wrong. So a team that does not talk with its customers every week should start there, before agents. Book the interviews, sit in on support calls, read what customers did last month. That sells less of my training. It is still where to start.

And once you sit with a customer: test the switch, not the solution. What would have to be true for this customer to drop what they use today? Their answer is the evidence. The plan is still the hypothesis.

#### You have to keep moving

So I am back at the first answer, and the local knowledge is not the map. It is my quality, and the evidence.

What you teach remains until the next model learns it. What you form remains as long as you keep choosing. That is the corner. A competitor could not claim it.

I choose and encode what is mine, the model amplifies it, the customers judge it, the next model moves the line, and I choose again.

I have my own differentiation and my own corner that I want to defend in all my public work. But I've played football for my whole youth. You cannot stay in the same good spot all the time. The defence would always come and mark you. So, you have to keep moving. Procedure has to be ever-evolving.

What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes. Then the question of what each of us is for opens again.

The question is of course does the bitter lesson work all the way. Should I know? Should you (the reader) know? It is like a person getting old. Not everything is anymore possible as strength wanes. Yet, we find a way to carry on. I'm sorry for taking the philosophical stance when I could just say that future is unknown.

The actionable stance is: strategy has always been choice and knowing your core. You have to work on your core with the AI. Teach your AI to amplify your core. You notice the fluff automates.

---

## VERSION Q

TITLE: Your own corner when the AI starts to learn everything

They say consultancy is also dead. Just prompt and you get what a consultant would have said too. I'm a consultant so I'm dead as business. Eventually - at least like just a person holding information and parroting it out.

Current best-in-class agentic coding tools easily surpass my peak performance in my career. I used to be quite a programmer way back then.

So the question is mine too. What remains company specific when models start to know all the fields better than humans can? What remains for a company to compete on, and what remains for the company to add value for?

### Let the model in

[Picture 1, Let the model in: one circle, your company. A green arrow from the left: you teach the model enough about your company to reason right. A red arrow from the right: the model learns the industry's best practice.]

#### Model learning the industry best practice

The model is all the time growing in capability, so it is creeping inside your company.

The weights hold the written record. More of the field than you will read in a career. Ask for best practice and that is what answers: a well-read average of what other people published.

It is a classic good old: LLM gives you the average, LLM gives you the common. Your competitors can use the same models you do. Ask any of them about your market and they get much the same answer you would.

I so see it in front of me. Plausible solutions for any claimed problem are just one prompt away. The conversation is stuck in my solution vs your solution. My idea is better than yours. But all these solutions are plausible.

So once problem solving becomes easy enough, even for business problems, then we are going to be back at the fundamentals of what makes for a great business.

And we come back to differentiation, choosing your battles and being yourself, curating, choosing where we are going to be the absolute best in our chosen field.

A quick test on anything an agent drafts: could a competitor claim this line? "Saves your team time." Anyone can print that.

#### Teach the model about your company

The first answer is the local knowledge: what a competitor cannot claim. Nobody's model will work for your domain fully out of the box.

You have to give the model enough of information about your company to operate efficiently and to reason right, to have enough context for the decisions and whatever the model does to be correct according to your rules.

Sure: you can tell your agent: go learn our company. But the effective current way is that you teach your agent by curating the right context.

Fix the output, then fix the rule. If the same miss comes back when you ask again, the agent lacks context: sharpen the memory, tighten a rule or rewrite the prompt. You find the next mistakes by using the system and watching where it goes wrong.

I have done my hours. My training factory can create a full training from training strategy all the way to polished and tested and ready to publish training. The majority of the control has been encoded into more than 300 rules on what a good training looks like mechanically. There are rules like that the material never refers to a classroom, or that there is no pep talk for students, which is sounding cheesy. The model might create them on the first go, but still another model comes in, flags it, and it gets removed or corrected.

#### Then the bitter lesson arrives to spoil the party

Sutton's bitter lesson: built-in human knowledge wins today and loses to the next model. My programming already went that way. Today's right procedure, your gates and workflow, yours or the agent's, is superseded too. It is not only about the hand-built. It is also what we built with current agents.

Encoded local knowledge is built-in human knowledge. What you teach, the next model learns.

My more than 300 rules too?

That depends on what you teach. Ethan Mollick's *The Bitter Lesson versus The Garbage Can* sets two views side by side. In the first, you define the outcome, give the agent examples and feedback, and the agent finds its own path. In the second, a company gets its real work done through unwritten habits and workarounds, and an agent needs those mapped first.

#### I have tried the map

At the start of 2026 I set out to redesign a whole value stream with agents. We picked the slice that takes a company's flagship product to its millions of customers. Many teams touch it.

We built a multi-agent system for the work. About fifteen people across those teams mapped their own part and uploaded their own documents. A central agent pulled it all into one map of how the work flows today.

On the first workshop day, most of them refined that map together. People had fun, and bit by bit they learned how it works. On the second day a smaller group redesigned the flow. We left with a plausible proposal and the analysis to decide on it.

We had chosen this topic with the senior leadership before we started. By the decision meeting, the urgency had gone. New priorities had come up, and fires were burning elsewhere. The proposal got neither a yes nor a no.

The analysis was ready. The decision never came. The leadership had not done the analysis. People they trusted had. Companies, even when they go agentic, work first and foremost on the human principle. Today, at least. Who knows about the future.

So the map was the cheap part. Analysis is getting cheap, the way building did. Choosing the outcome, placing the bet, reading the signal even when it says no. None of those got cheaper.

#### What a good training looks like

So which of the two are my rules?

Take the method first. There is actually quite little to defend here. What I have settled on is actually quite traditional guardrailing systems and ways of developing AI systems. A competitor could claim it.

The rules are something else. They are not a map of how the work flows. They say what a good training looks like, and every one of them is a choice. That is the first view: the outcome, the examples, the feedback.

Take one. A prompt in my training asks for a reply "in 3–5 lines". The replies ran long, so my agent proposed "in under 120 words", and measured that it worked. I said: "lines is easier to grasp for students. not better like this." "I would like to avoid those 'magic numbers'." "the point is actually to maximize signal for student. Not about the word counts directly." The rule now reads: a length ask serves the student's signal, no magic numbers.

A map and a method the next model can pick up. No model release so far has told anyone what good means in your company. That part is yours to define.

So what remains is not one thing. It actually is two things. It is an act of letting the model inside your company and really helping the model to know your company. But then right after that, or even concurrently to that, it is an act of getting the model to make a choice with you.

### Then choose where it goes

[Picture 2, Then choose where it goes: the same circle. Outside, the formed on the left and the not formed on the right. A red arrow to the left: replicate, where the model veers by default. A green arrow to the right: form, where you keep steering it.]

#### It is "my quality"

Where the model goes is the choice, and the choice has two sides.

The left side represents the current business environment. It represents the common, it represents the competed, it represents the known, it represents the opportunity to scale and grow in the current market.

The right hand side is the unknown, unproven. It is the not known. It is the not formed. I think the not formed is the word I like the most. It is the formative side of it.

My method stands on the left. My rules, the choices, point to the right.

The model wants to make the easy one. So you steer the model continuously, that it does not veer to the common, that it does not veer towards the conventional, but that the model makes the unconventional choice, that the model explores the unknown, and that the model forms rather than just replicates. And that is an act of really making choices.

Steering has two instruments. A check protects the floor: every name appears in the source, every claim cites evidence or admits the gap. Not enough. Two mails both stay grounded. One is forgettable. The other makes the reader act. Groundedness protects the floor. Steering raises the ceiling.

Maybe the core learning is that the core activity is encoding your own taste and your own choices and your own will, encoding that, calibrating that, making that available for the model to easily take on.

Differentiation doesn't come out of thin air. Alignment and calibration with style doesn't come out of thin air. There's an amount of human input that needs to come in, and that is probably more golden than what the model thinks. But then all the human input that comes in actually gets multiplied by the model.

What I still do that factory cannot: I challenge the model. The model tries to find interesting stuff and often fumbles. I keep kicking for higher quality.

The agent scored the first version of this paper and asked for my own failure on the page. I asked: "Is that a rubric requirement or your thinking?" It was both. I said: "Saying something that specific as dimension requirement is a smell to me. Fix the rubric to be more general based on material you have available. Re-score."

You do not disappear from this system. You move one level up: you design the loop and own the yardstick.

Default solution != really excellent solution.

But quality again does not come out of thin air. It is "my quality".

#### Only the customers can really judge

And my quality can be wrong. The interesting bit about AI is that it creates plausible solutions. The better our LLMs get, the more likeable the products are. But are they "true"? AI thinks it did a marvellous piece of art. You might think too. How do you know? No answer to be found inside the company. Only the customers can really judge what is value and what is phantasy.

I've tried telling the future a few times. 5 years ago I was wrong. I was thinking product thinking would be a super-big movement. It was just another trend.

The missing evidence is local. No document holds it because, until the run, there is nothing to document. Asked ahead, the model predicts. The LLM can make a guess, but still it's a guess. Precision does not come from more prompting. Precision comes from more iterations with the customers.

My own run, with my own customers. Around 500 people have been through my training programmes. I've personally trained about 100 of them. The pattern is consistent. Week 2: scepticism, curiosity, first working agent. Week 3: unprompted building. People discover their own high-value processes.

Nobody told them to. They could suddenly see it. The curiosity was always there before. The practical "how" was the gap. Not from an assessment. From people trying to do real things.

Without customer contact, agents build your guesses faster. Agents build them in days, and the team ships them before any customer can say a guess was wrong. So a team that does not talk with its customers every week should start there, before agents. Book the interviews, sit in on support calls, read what customers did last month. That sells less of my training. It is still where to start.

And once you sit with a customer: test the switch, not the solution. What would have to be true for this customer to drop what they use today? Their answer is the evidence. The plan is still the hypothesis.

#### You have to keep moving

So I am back at the first answer, and the local knowledge is not the map. It is my quality, and the evidence.

What you teach remains until the next model learns it. What you form remains as long as you keep choosing. That is the corner. A competitor could not claim it.

I choose and encode what is mine, the model amplifies it, the customers judge it, the next model moves the line, and I choose again.

I have my own differentiation and my own corner that I want to defend in all my public work. But I've played football for my whole youth. You cannot stay in the same good spot all the time. The defence would always come and mark you. So, you have to keep moving. Procedure has to be ever-evolving.

What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes. Then the question of what each of us is for opens again.

The question is of course does the bitter lesson work all the way. Should I know? Should you (the reader) know? It is like a person getting old. Not everything is anymore possible as strength wanes. Yet, we find a way to carry on. I'm sorry for taking the philosophical stance when I could just say that future is unknown.

The actionable stance is: strategy has always been choice and knowing your core. You have to work on your core with the AI. Teach your AI to amplify your core. You notice the fluff automates.

---

## VERSION R

TITLE: Your own corner when the AI starts to learn everything

They say consultancy is also dead. Just prompt and you get what a consultant would have said too. I'm a consultant so I'm dead as business. Eventually - at least like just a person holding information and parroting it out.

Current best-in-class agentic coding tools easily surpass my peak performance in my career. I used to be quite a programmer way back then.

So the question is mine too. What remains company specific when models start to know all the fields better than humans can? What remains for a company to compete on, and what remains for the company to add value for?

### Let the model in

[Picture 1, Let the model in: one circle, your company. A green arrow from the left: you teach the model enough about your company to reason right. A red arrow from the right: the model learns the industry's best practice.]

#### Model learning the industry best practice

The model is all the time growing in capability, so it is creeping inside your company.

The weights hold the written record. More of the field than you will read in a career. Ask for best practice and that is what answers: a well-read average of what other people published.

It is a classic good old: LLM gives you the average, LLM gives you the common. Your competitors can use the same models you do. Ask any of them about your market and they get much the same answer you would.

I so see it in front of me. Plausible solutions for any claimed problem are just one prompt away. The conversation is stuck in my solution vs your solution. My idea is better than yours. But all these solutions are plausible.

So once problem solving becomes easy enough, even for business problems, then we are going to be back at the fundamentals of what makes for a great business.

And we come back to differentiation, choosing your battles and being yourself, curating, choosing where we are going to be the absolute best in our chosen field.

A quick test on anything an agent drafts: could a competitor claim this line? "Saves your team time." Anyone can print that.

#### Teach the model about your company

The first answer is the local knowledge: what a competitor cannot claim. Nobody's model will work for your domain fully out of the box.

You have to give the model enough of information about your company to operate efficiently and to reason right, to have enough context for the decisions and whatever the model does to be correct according to your rules.

Sure: you can tell your agent: go learn our company. But the effective current way is that you teach your agent by curating the right context.

Fix the output, then fix the rule. If the same miss comes back when you ask again, the agent lacks context: sharpen the memory, tighten a rule or rewrite the prompt. You find the next mistakes by using the system and watching where it goes wrong.

I have done my hours. My training factory can create a full training from training strategy all the way to polished and tested and ready to publish training. The majority of the control has been encoded into more than 300 rules on what a good training looks like mechanically. There are rules like that the material never refers to a classroom, or that there is no pep talk for students, which is sounding cheesy. The model might create them on the first go, but still another model comes in, flags it, and it gets removed or corrected.

#### Then the bitter lesson arrives to spoil the party

Sutton's bitter lesson: built-in human knowledge wins today and loses to the next model. My programming already went that way. Today's right procedure, your gates and workflow, yours or the agent's, is superseded too. It is not only about the hand-built. It is also what we built with current agents.

Encoded local knowledge is built-in human knowledge. What you teach, the next model learns.

My more than 300 rules too?

That depends on what you teach. Ethan Mollick's *The Bitter Lesson versus The Garbage Can* sets two views side by side. In the first, you define the outcome, give the agent examples and feedback, and the agent finds its own path. In the second, a company gets its real work done through unwritten habits and workarounds, and an agent needs those mapped first.

#### I have tried the map

At the start of 2026 I set out to redesign a whole value stream with agents. We picked the slice that takes a company's flagship product to its millions of customers. Many teams touch it.

We built a multi-agent system for the work. About fifteen people across those teams mapped their own part and uploaded their own documents. A central agent pulled it all into one map of how the work flows today.

On the first workshop day, most of them refined that map together. People had fun, and bit by bit they learned how it works. On the second day a smaller group redesigned the flow. We left with a plausible proposal and the analysis to decide on it.

We had chosen this topic with the senior leadership before we started. By the decision meeting, the urgency had gone. New priorities had come up, and fires were burning elsewhere. The proposal got neither a yes nor a no.

The analysis was ready. The decision never came. The leadership had not done the analysis. People they trusted had. Companies, even when they go agentic, work first and foremost on the human principle. Today, at least. Who knows about the future.

So the map was the cheap part. Analysis is getting cheap, the way building did. Choosing the outcome, placing the bet, reading the signal even when it says no. None of those got cheaper.

#### What a good training looks like

So which of the two are my rules?

Take the method first. There is actually quite little to defend here. What I have settled on is actually quite traditional guardrailing systems and ways of developing AI systems. A competitor could claim it.

The rules are something else. They are not a map of how the work flows. They say what a good training looks like, and every one of them is a choice. That is the first view: the outcome, the examples, the feedback.

Take one. A prompt in my training asks for a reply "in 3–5 lines". The replies ran long, so my agent proposed "in under 120 words", and measured that it worked. I said: "lines is easier to grasp for students. not better like this." "I would like to avoid those 'magic numbers'." "the point is actually to maximize signal for student. Not about the word counts directly." The rule now reads: a length ask serves the student's signal, no magic numbers.

A map and a method the next model can pick up. No model release so far has told anyone what good means in your company. That part is yours to define.

So what remains is not one thing. It actually is two things. It is an act of letting the model inside your company and really helping the model to know your company. But then right after that, or even concurrently to that, it is an act of getting the model to make a choice with you.

### Then choose where it goes

[Picture 2, Then choose where it goes: the same circle. Outside, the formed on the left and the not formed on the right. A red arrow to the left: replicate, where the model veers by default. A green arrow to the right: form, where you keep steering it.]

#### It is "my quality"

Where the model goes is the choice, and the choice has two sides.

The left side represents the current business environment. It represents the common, it represents the competed, it represents the known, it represents the opportunity to scale and grow in the current market.

The right hand side is the unknown, unproven. It is the not known. It is the not formed. I think the not formed is the word I like the most. It is the formative side of it.

My method stands on the left. My rules, the choices, point to the right.

The model wants to make the easy one. So you steer the model continuously, that it does not veer to the common, that it does not veer towards the conventional, but that the model makes the unconventional choice, that the model explores the unknown, and that the model forms rather than just replicates. And that is an act of really making choices.

Steering has two instruments. A check protects the floor: every name appears in the source, every claim cites evidence or admits the gap. Not enough. Steering raises the ceiling.

Maybe the core learning is that the core activity is encoding your own taste and your own choices and your own will, encoding that, calibrating that, making that available for the model to easily take on.

Differentiation doesn't come out of thin air. Alignment and calibration with style doesn't come out of thin air. There's an amount of human input that needs to come in, and that is probably more golden than what the model thinks. But then all the human input that comes in actually gets multiplied by the model.

What I still do that factory cannot: I challenge the model. The model tries to find interesting stuff and often fumbles. I keep kicking for higher quality.

Default solution != really excellent solution.

But quality again does not come out of thin air. It is "my quality".

#### Only the customers can really judge

And my quality can be wrong. The interesting bit about AI is that it creates plausible solutions. The better our LLMs get, the more likeable the products are. But are they "true"? AI thinks it did a marvellous piece of art. You might think too. How do you know? No answer to be found inside the company. Only the customers can really judge what is value and what is phantasy.

I've tried telling the future a few times. 5 years ago I was wrong. I was thinking product thinking would be a super-big movement. It was just another trend.

The missing evidence is local. No document holds it because, until the run, there is nothing to document. Asked ahead, the model predicts. The LLM can make a guess, but still it's a guess.

My own run, with my own customers. Around 500 people have been through my training programmes. I've personally trained about 100 of them. The pattern is consistent. Week 2: scepticism, curiosity, first working agent. Week 3: unprompted building. People discover their own high-value processes.

Nobody told them to. They could suddenly see it. Not from an assessment. From people trying to do real things.

Without customer contact, agents build your guesses faster. Agents build them in days, and the team ships them before any customer can say a guess was wrong. So a team that does not talk with its customers every week should start there, before agents. Book the interviews, sit in on support calls, read what customers did last month. That sells less of my training. It is still where to start.

And once you sit with a customer: test the switch, not the solution. What would have to be true for this customer to drop what they use today?

#### You have to keep moving

So I am back at the first answer, and the local knowledge is not the map. It is my quality, and the evidence.

What you teach remains until the next model learns it. What you form remains as long as you keep choosing. That is the corner. A competitor could not claim it.

I choose and encode what is mine, the model amplifies it, the customers judge it, the next model moves the line, and I choose again.

I have my own differentiation and my own corner that I want to defend in all my public work. But I've played football for my whole youth. You cannot stay in the same good spot all the time. The defence would always come and mark you. So, you have to keep moving. Procedure has to be ever-evolving.

#### Does the bitter lesson work all the way?

What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes. Then the question of what each of us is for opens again.

The question is of course does the bitter lesson work all the way. Should I know? Should you (the reader) know? It is like a person getting old. Not everything is anymore possible as strength wanes. Yet, we find a way to carry on. I'm sorry for taking the philosophical stance when I could just say that future is unknown.

The actionable stance is: strategy has always been choice and knowing your core. You have to work on your core with the AI. Teach your AI to amplify your core. You notice the fluff automates.

