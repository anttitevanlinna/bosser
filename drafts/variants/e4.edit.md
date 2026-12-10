# This is how a training factory works.

<!--
Editing copy of the training factory paper, made 2026-12-08 from the text on the reading copy (edit pass four, squint v9).
A line that starts with ">" is the claim of the paragraph under it (the squint row, with its number). Keep, change or delete a claim as you like.
Everything else is the text. A line in [square brackets] is a picture and stays where the picture should sit.
-->

> **0** The system is a factory to create quality, insight and amplification. Scale only follows.

It is a factory to create quality, insight and amplification. From that follows scale only.

## 1 Creations that are looking like me

> **1.1** I started in April to find out if a model can create at my quality: creations that look like me.

The training factory was started in April, with the specific aim of actually making a system that can create quality stuff that is looking like me. Can a model create at my quality? An AI system could maybe write an email or answer a support chat. This one had to create material that covers two days of training.

> **1.2** What looks like me is my taste: what good is, what the one idea is, what the student must hear.

LLM gives you the average. Passable won't do. What looks like me is my taste: what good is, what the one idea of a module is, what the student must hear.

> **1.3** The model creates like me as far as my taste sits in the model's context window.

The model creates like me as far as my taste sits in its context window. On 5 December I asked the LLM to draw the factory. It drew a conveyor belt.

[PICTURE s1: the conveyor belt the LLM drew, struck out]

I said: "this is an excellent showcase how the LLM (you) don't hold what you need in your immediate context window. this is at the heart of what I'm doing for the LLM with the factory."

> **1.4** The factory is the system that holds my taste and loads the right part of my taste into the context window.

So the factory is the system that holds my taste for the model. It puts the right piece in front of the model at the moment the model needs it.

## 2 Quality: my taste, encoded

> **2.1** My taste gets encoded into the system one correction at a time: the factory started as a way to turn a correction of mine into a rule.

My taste gets encoded one correction at a time. The factory started with the compound skill: when I correct the model, the correction becomes a rule. Bit by bit it learned the essential rules from my feedback. Each comment is a potential source of better and more complete definitions of the rules and the taste. Today the majority of the control has been encoded into more than 300 rules on what a good training looks like mechanically. There are rules like that the material never refers to a classroom, or that there is no pep talk for students. Pretty much all of the pep talk sounds cheesy.

> **2.2** Less is more: each kind of text loads its own few rules, right when the model starts to write that text.

Less is more. Three days after the compound skill, what loads at the start of every session went from about 572 lines to 93. Each kind of text has its own few rules: a lecture, an exercise, a slide, a prompt. They load right when the model starts to write that kind of text. The trick is curating your rules, context and even taste into format that you can apply with your agent.

> **2.3** The factory is a graph: strategy comes in, rules and taste sit in the middle with an edge to every part, and everything converges in the module library.

This is the factory as I would draw it. Strategy comes in from the left. Each training has a strategy that reminds the LLM of the real storyline. In the middle is one big node, rules and taste, with an edge to every part. Everything in the picture converges in the module library.

[FIGURE 1: the factory as a graph, as first drawn]

## 3 Quality: my taste, applied

> **3.1** The rules work twice: the model writes with the rules, and the output is checked with the same rules.

The rules work twice. I believed at first: "You, in a way, compel the right output by having the right stuff in the context." On 24 April I learned the other half. There is a word in our writing rules that is hard-banned. The rule was loaded into context. Claude used it twice in the third turn. When I dispatched three subagents in parallel, three of them used the same word. The grep pass caught each one. The LLM self-check did not. So the key is both: the model writes with the rules, and what comes out is checked with the same rules.

> **3.2** Each type of failure has its own catch, and each catch goes back to the part that failed.

Each type of failure has its own catch, and each catch goes back to the part that failed. It is the same picture, now with the checks.

- A wrong word: search finds it on every edit and fixes it.
- A broken rule: there's an eval system for rules. The model might create pep talk on the first go, but still another model comes in, flags it, and it gets removed or corrected, whichever is the right solution.
- A prompt that fails: a real agent session runs the prompts, one after another.
- A broken handover: a judge reads the two modules together.
- A lost learner: there's an eval system for learnings, and there's a system that actually drives the full end-to-end training as a student, so I can actually measure and simulate the effects that I'm looking for.

[FIGURE 2: the same graph with the checks, one catch per type of failure]

> **3.3** What all the catches miss, I catch when I sample, and my catch becomes the next rule.

What all the catches miss, I catch when I sample. I don't read all. You sample to learn what your system does not yet catch right.

On 2 December the factory found a real issue. Replies to students ran 390 to 470 words. The factory proposed to ask for them "in under 120 words", tested it, and it worked. The 120 words was so mechanistic. The right solution was to really use for instance 3-5 short lines. On the card I wrote: "the point is actually to maximize signal for student. Not about the word counts directly." A great example where model can find issues. But still: model misses the common sense in that case. Or should I say: default solution is not really excellent solution. My catch became the next rule: a length ask serves the student's signal, no magic numbers.

## 4 Insight: the one idea

> **4.1** The system holds my taste as I knew my taste at the time: co-working with the LLM, my first learnings and my first captured taste are not fully right.

The system holds my taste as I knew it at the time. Co-working with the LLM, my first learnings and my first captured taste are not fully right. It takes rounds of wrong for me to know what I really want. I pretty much never spell out the right concept and right quality at start of true creation session.

> **4.2** Co-working takes alignment and calibration: alignment is the factory aiming at what I mean, and calibration is a measure agreeing with my own judgement.

So co-working takes alignment and calibration. Alignment is the factory aiming at what I really mean. Calibration is a measure agreeing with my own judgement. Alignment and calibration with style doesn't come out of thin air. An eval tells if you got the solution right or not. As simple as that on the surface. You can make the second prompt to the AI: "Did you do it right?" Will you believe what the LLM says?

> **4.3** The first measure of learning missed the point: a module with its key parts taken out was rated 4.4 out of 7, the whole module 4.3.

The first measure of learning missed the point. In the autumn simulated students rated each module from 1 to 7. Then a copy of Module 7 was damaged on purpose: its key parts were taken out. The original scored 4.3. The damaged copy 4.4. Who saw that the rating could not tell them apart? Actually: the model figured that out. But I remember that maybe I flagged that results and what looks on the surface don't match.

> **4.4** The redefinition that works is one idea per module: asked cold, a student states the one idea in the student's own words.

The redefinition that works is one idea per module. The simulated student gets one question, cold: "A colleague missed this module. In one or two sentences, what is the one idea from it they should not miss?" The measure is the share of students who state the idea in their own words. Asked on Module 7, 50% state the idea. Asked on the copy with the idea taken out, none.

[PICTURE s3: two measures on Module 7, 4.3 against 4.4 and 50% against 0%]

> **4.5** The one idea showed where the factory was not aligned: half the modules taught something other than the idea I had set for the module.

Then the one idea showed where the factory was not aligned. On four of the eight modules the share was 21%, 17%, 8% and 4%. The students took home something else than the idea I had set for the module. What the module taught and what the strategy said were two different things. Module 1 was at 17%, and went to 75% when its idea moved to my own wording.

> **4.6** Every other check is now a guard rail around the one idea.

Every other check is now a guard rail around the one idea. It is a great example of how the measurement system itself has gone through so many updates until it starts to really calibrate right.

## 5 Amplification: what I choose to bring forward

> **5.1** The one idea is what I choose to bring forward in one module; amplification is the factory making what I choose to bring forward louder than the average, through a whole training.

The one idea is what I choose to bring forward in one module. Amplification is the factory making what I choose to bring forward louder than the average, through a whole training. Assume that the LLM output is gray and mediocre, maybe a bit too wordy. The core message gets lost into the sentences. Find the core claim, amplify that and dampen the rest.

[FIGURE 3: from a thin signal to a loud one]

> **5.2** The average is the general, and the model already supplies the general.

The average is the general, and the model already supplies the general. Anything general a training can tell you, the LLM already knows or soon will.

> **5.3** In the summer a cohort said one training had too much material and too little structure.

In the summer the feedback from a cohort on one training escalated from "too little theory" to "as it stands, this doesn't work for us." Too much material, too little structure.

> **5.4** The theory, why the techniques work, was already in the training, carried as practice and said aloud by the trainer.

The theory was there. The theory is why the techniques work. But it was carried as practice, delivered verbally. If a student didn't hear the trainer name it, the theory didn't exist for them.

> **5.5** I chose to bring the theory forward in a theory plan: one map for the whole training, and each module's place on the map.

So I chose to bring the theory forward. The theory doesn't need to grow; it needs a spine and a body. The spine is one map, given on day one: here's the whole territory, today we're here. The body is at most three laws per module, each with its position on the map. One map, at most three laws. Less is more again.

> **5.6** The factory carried the theory plan across the training, most of all into Modules 4, 5 and 6.

The factory carried that choice across the training. Five modules were reworked, reviewed and fixed in one sweep, with bridges from module to module. Most of all the second day: Module 4 creates the evidence of what works in the student's own work, Module 5 interprets it, Module 6 encodes it. And a borrowed piece of theory stays only if the training can show a scar it actually walked.

> **5.7** With the theory plan, the training went from mediocre to the one the other trainings are measured against.

With the theory plan the training went from mediocre to the one the other trainings are measured against. Every other training is now scored in a pair with it.

> **5.8** What stands out is what I choose, amplified, so my learning sets the ceiling.

What stands out is what I choose, amplified. What I still do that factory cannot: I challenge the model. The model tries to find interesting stuff and often fumbles. The model wants to make the easy one. I keep kicking for higher quality. So: the generation and quality is bounded by my learning first. Then factory encodes that and makes it into an instrument for quality.

## 6 From that follows scale

> **6.1** I learn in rounds of wrong: the cohort's verdict in the summer was one round.

I learn in rounds of wrong. The cohort's verdict in the summer was one round. The 120 words was another. The conveyor belt was another.

> **6.2** Using a factory is an act of training: what I learn in a round, the factory keeps.

Using a factory is an act of training. It's very similar to AI post-training: you have to sample what it does, you have to judge: is this creating the outcomes and outputs that I really need? The stronger words you use, the more information you can pack into your feedback to the model, the better it aligns with what you really need. What I learn in a round, the factory keeps.

> **6.3** What the factory keeps turns into correct examples, and correct examples make the next creation easier: the next two trainings each got a theory plan of their own.

What the factory keeps turns into correct examples. The more you have correct examples, then the easier it is to make more. The next two trainings each got a theory plan of their own.

> **6.4** Scale follows from the library of correct examples: 200 people trained, a second factory at a customer.

Scale follows from that library of correct examples. Trainings from factory trained to 200 at my customers. Also: factory is being replicated at one of my other customers.

> **6.5** Quality is "my quality": by creating a factory that encodes and guardrails to my taste, I created a training factory in the end.

Quality is "my quality": my taste, corrected in rounds, aimed at one idea, chosen over the average. The core activity is encoding your own taste and your own choices and your own will, calibrating that, making that available for the model to easily take on. Can a model create at my quality? As far as I keep doing that. By creating a factory that encodes and guardrails to my taste, I created a training factory in the end.

> **6.6** In another domain the model supplies the general too, so a factory there starts where mine did: with the taste of the person the creations should look like, one correction at a time.

In another domain the model supplies the general too. It could be the legal department figuring out if they could build their own agent set. A factory there starts where mine did: with the taste of the person the creations should look like, one correction at a time.
