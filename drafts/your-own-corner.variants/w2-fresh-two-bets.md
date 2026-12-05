# Your own corner when the AI starts to learn everything

I used to be quite programmer way back then. Current best-in-class agentic coding tools easily surpass my peak performance in my career. SWEBench is one of the benchmarks of agent-based code generation. At October 2024 we were at 49%. At December 2025 we were at 81%. To put these into context 49% is comparable to novice or early career software engineer. 80% can be considered a fluent professional.

They say consultancy is also dead. Just prompt and you get what consultant would have said too. I'm a consultant so I'm dead as business. Eventually - at least like just a person holding information and parroting it out.

So the question is mine too. What remains company specific when models start to be not omniscient, but when models start to know all the fields better than humans can? What remains for a company to compete on, and what remains for the company to add value for?

## The model has read the field

The weights hold the written record. More of the field than you will read in a career. Ask for best practice and that is what answers: a well-read average of what other people published, frozen at a cutoff while the consensus keeps moving.

It is a classic good old: LLM gives you the average, LLM gives you the common. It will give you many plausible things, but the LLM still, without grounding to customers, cannot determine what is optimal and what is not optimal.

Somebody says: we need to re-architect our system for coding agents. Claude can propose 10 different variants with ease. How we select: based on optimal outcomes for our users and our company. As measured by...?

The ill fate is that the competition will do exactly the same. Which means that everybody will have a lot of solutions. So once problem solving becomes easy enough, even for business problems, then we are going to be back at the fundamentals of what makes for a great business. A quick test on anything an agent drafts: could a competitor claim this line?

## Go learn our company

The first answer is the local knowledge. You notice that you cannot easily get your organisation knowledge available for your agents. Sure: you can tell your agent: go learn our company. But the effective current way is that you teach your agent by curating the right context. You have to do the hours in teaching your agent your world.

I have done my share. The Training Factory is, of course, my personal project. It can create a full training from training strategy all the way to polished and tested and ready to publish training. It was started in April, with the specific aim of actually making a system that can create quality stuff that is looking like me, and as proof point that AI can be controlled.

So where does the control live? Well, the majority of the control has been encoded into more than 300 rules on what a good training looks like mechanically. There are rules like that the material never refers to a classroom, or that there is no pep talk for students, which is sounding cheesy. The model might create them on the first go, but still another model comes in, flags it, and it gets removed or corrected.

## The bitter lesson arrives to spoil the party

Sutton's bitter lesson: built-in human knowledge wins today and loses to the next model. My programming already went that way. Today's right procedure, your gates and workflow, yours or the agent's, is superseded too. That is my more than 300 rules too.

The question is of course does the bitter lesson work all the way.

Ethan Mollick's *The Bitter Lesson versus The Garbage Can* sets two views side by side. Either you map the mess and hand over the map, or you define the outcome, supply examples and feedback, and let the model find its own way through. The second is the bitter lesson's bet. Mollick does not call the winner. What I can say is which of the two my rules turned out to be.

I have my own differentiation and my own corner that I want to defend in all my public work. In the method there is actually quite little to defend. A competitor could claim it. What I have settled on is actually quite traditional guardrailing systems and ways of developing AI systems. That part the model has read. Maybe the core learning is that the core activity is encoding your own taste and your own choices and your own will, encoding that, calibrating that, making that available for the model to easily take on, and then that is the stepping stone for actually getting the model to work for you as the quality controller as well.

So the rules do not hand over a map. They say what a good training looks like. And using a factory is an act of training. It's very similar to AI post-training in the sense that you have to sample it, you have to sample what it does, you have to judge basically, like, is this creating the outcomes and outputs that I really need? Now, I've never been doing that in labs, and I don't really know the process. But I have a hunch that up to 90% of reinforcement learning is actually autonomous looping. There is an amount of calibration, there's an amount of human input that needs to come in, and that is probably more golden than what the model thinks. But then all the human input that comes in actually then gets multiplied by the model, basically, for instance, generalizing on taste and generalizing on things that should never happen.

## It is my quality

The rules do not make that input for me. I wrote one lecture about how a module got made. Early in planning I asked Claude to draft it. The first recommended framing was about trust. A confident recommendation. It was also wrong. Our read: much is caused by post-training preferring warmth over directness. I cut the credibility framing and said: the LLM is not a deterministic machine. The rules were loaded every time. The real story was one reframe away and the LLM did not find it on its own. One session. Five taste reversals from me on Claude's confident recommendations.

What I still do that factory cannot: I challenge the model. The model tries to find interesting stuff and often fumbles. The model wants to make the easy one. I keep kicking for higher quality. But quality again does not come out of thin air. It is "my quality".

## The missing evidence is local

And my quality can be wrong. The interesting bit about AI is that it creates plausible solutions. The better our LLMs get, the more likeable the products are. But are they "true"? By true, I mean that those products solve a real job for real customers. AI thinks it did a marvellous piece of art. You might think too. How do you know? No answer to be found inside the company. Only the customers can really judge what is value and what is phantasy. To fully leverage generative AI, you need to turn outward, not in.

My engineering training says the same about a team's own setup: how this task, this model, this repository and this setup behave together in a run. No document holds it because, until the run, there is nothing to document. Asked ahead, the model predicts. A prediction is not a measurement. Every playbook is a candidate until you test it at home.

I have tried things. I have built things. Most have not gone anywhere. I think my yearly contribution is around 10 projects. I count only one as true success. And that success is still on probation. You can read up on the internet all you like. You don't develop data in your own domain and your own world with that.

## What is core anyhow

I have tried the map too. At the start of 2026 I set out to redesign a whole value stream with agents. We picked the slice that takes a company's flagship product to its millions of customers. About fifteen people mapped their own part and uploaded their own documents. A central agent pulled it all into one map of how the work flows today. We left with a plausible proposal and the analysis to decide on it. By the decision meeting, the urgency had gone. The proposal got neither a yes nor a no. The leadership had not done the analysis. People they trusted had.

The actionable stance is: strategy has always been choice and knowing your core. I stick to Geoffrey Moore's definition of Core. It is the set of activities that creates your future competitiveness. It is the set of activities that forms your differentiation. Said this way, any business as usual is mostly non-core.

You have to work on your core with the AI. I run 80% of my work in really new and novel stuff. The agent is a working companion. I critique. The agent critiques me. Bit by bit, something like the "right thing" emerges. I'm still not hurrying up to do the autonomous agents in scale. I feel that currently is for the non-core work of mine. You notice the fluff automates.

Teach your AI to amplify your core. I have thought of a Claude skill, and the skill name would be amplify. It would take on an LLM output and assume that the LLM output is gray and mediocre. It would find the differentiated and novel and core claim, the point the author is trying to make, and amplify that and dampen the rest. And that is, of course, the similarity to differentiation. It is the similarity to being yourself.

So I am back at the first answer, but the local knowledge is not the map anymore. The answer is of course encoding the local knowledge and making that available very efficiently for the model to compound on that and to amplify on that with evidence that it actually works on the market.

## Does the bitter lesson work all the way

The model's frontier moves without you. Every release, it can do more. Your frontier is what you have expressed. It moves when you write, and only then. Retire what the next model outgrows, add what it needs.

One limit I already see. The more we start self-looping, the easier it is for a human to end up in a situation that the outputs appear correct, but then the human cannot trust even the superior answer. The human cannot tell apart the superior answer from the answer that should still be questioned, that should still be attacked.

What would change my mind: agents that start deciding well, choosing the outcome and reading a no as clearly as a yes. Then the question opens again.

Should I know? Should you (the reader) know? I could just say that future is unknown. It is like a person getting old. Not everything is anymore possible as strength wanes. Yet, we find a way to carry on.
