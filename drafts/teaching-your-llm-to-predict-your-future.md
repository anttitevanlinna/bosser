---
title: "Teaching Your LLM to Predict Your Future"
slug: "teaching-your-llm-to-predict-your-future"
author: "Antti Tevanlinna"
created_at: "2026-12-02"
tags: ["ai", "strategy", "agents"]
newsletter: false
estimated_reading_time: ""
---

# Teaching Your LLM to Predict Your Future

I was listening to a book that described reinforcement learning of LLMs. I have worked a lot on second brains and creating context for agents, basically to gradually accumulate claims, facts, and direction and just the domain model. Then I realized I can do scenario planning with an LLM. Basically, very similar to what, for instance, Risto Siilasmaa describes in his book, The Paranoid Optimist.

## Scenario planning with agents

In that method, I set out agents to plan ahead according to preferred drivers, constraints, and the domain model. In my case, I'm working out scenarios for replatforming an entire enterprise. So doing work and architecture and program planning that would be way out of the capability of a single person or even a program planning team.

But back to simulation. Basically, an agent plans ahead based on the drivers and goal statement within criteria, as well as a formal planning structure. And that results in an MD file. And then we can have many scenarios.

I'm actually in a position that there have been up to 10 scenarios made. 2 of them have turned out to be quite invalid and poor. Then there's actually 4 primary scenarios, and each of those has a sub scenario based on choices to be made.

Then finally, once those scenarios exist as MD files, we can have the LLM score them, judge them, and evaluate them for fitness with our drivers and the foreseen future. We can then ask the LLM, based on the drivers of the program, which of the scenarios overall scores best. There's a rubric and dimensions, and then we also get sub-dimension scores, and bit by bit it gets better.

## A pattern language for migration

But then coming back to reinforcement learning. As you can see, this is simply like one pass that I have been describing by now.

What starts to happen is that the LLMs can start finding patterns across scenarios which are more desirable, and patterns that are shared, and risks that are recurring. And all of a sudden, that starts to become something that I call a pattern language for migration.

From zero, even Fable would not answer that. But actually, running a process similar to reinforcement learning, all of a sudden, that becomes something that emerges.

And if I make the connection between reinforcement learning and teaching an LLM to think ahead for an optimal business future, I can see process-wise a striking similarity.

## Rewards and judgments

Then we come back to rewards and judgments. I actually also see the similarity there to the current scaling of reinforcement learning.

Now, I've never been doing that in labs, and I don't really know the process. But I have a hunch that up to 90% of reinforcement learning is actually autonomous looping. The model itself can start deducing whether an answer or selection or output is of good value.

There is an amount of calibration, there's an amount of human input that needs to come in, and that is probably more golden than what the model thinks. But then all the human input that comes in actually gets multiplied by the model. For instance, generalizing on taste and generalizing on things that should never happen.

## The scaling dilemma

The final part of the article is a hunch. You know the concept of conceptual debt, or semantic debt, or understanding debt. Debt as the one that you take from the bank. That happens when the LLM starts to do a lot of the work without the human understanding all of it.

And the more we start self-looping for future scenario playing, the easier it is for a human to end up in a situation that the outputs of the scenario play appear correct, but then the human cannot trust even the superior answer. The human cannot tell apart the superior answer from the answer that should still be questioned, that should still be attacked.

So it is an interesting scaling dilemma of trustworthiness of the model output.
