---
title: "The End of Carefulness Driven Development"
slug: "the-end-of-carefulness-driven-development"
author: "Antti Tevanlinna"
created_at: "2026-12-17"
tags: ["ai", "software", "quality", "leadership"]
newsletter: false
estimated_reading_time: ""
status: ready
---

# The End of Carefulness Driven Development

I have been recently thinking of carefulness driven work.

At a time when software creation was really a craft, the work was so much about the carefulness of the developer. I started my career early 2000s and it felt every developer had their style. This was the time of the software engineering craft before agile. The craft was that the requirements were right, that the design was right, and especially that the code was right. That the code would not crash, that your creation would not cause trouble.

The main way of doing the quality was that the developer took very precise care and caution and thought through every change very deliberately. Not to add anything in the software that would cause the software to misbehave or to crash or to have bugs.

This intense care is what I mean by carefulness-driven development.

## I know it will work

One story about my work about 20 years ago.

I used to work with a developer, and he was responsible single-handedly for a system critical component, a backend service. If that service was down for more than a day, we would be in crisis mode. Nobody else was able to change or deploy a new version.

The service actually wasn't that big. Assume something like 10 to 20 classes, a database with maybe 8 tables. So something that you would call a very small microservice today.

Often, we would find ourselves bottlenecked on that component. We would talk to the developer and get estimates on how long things would take. Sometimes a change would take a month for a change that some of us felt was small. Not trivial but easy enough.

I remember talking to the developer. I asked him: how do you verify things, and how do you test things? He said that he does a few things, that he tries out the database queries by hand and so forth.

But then he plainly said: I think through the change. After I thought through the change, I can write the code, and then I basically know that it will work.

This is my prime example of carefulness-driven development. Maybe that's not the right word, even. That is a case where the human analyzes through the change and the system fully. And then since you know the system works, there is a good likelihood that it will work, whatever the change is.

## The limit of a single mind

The thing is that, of course, this method of thinking-through-it sets the upper limit to how much a single mind can crunch through and analyze in breadth and depth. We've known the limits, and the limit is pretty fixed.

## The carefulness craft died once already

I think the modern software engineering killed the original craft. The unit testing, BDD, automated system testing became the norm, and that allowed us to maintain velocity at scale much better than this meticulous mental checking and manual testing - the very traditional approaches that we had around year 2000.

So in the sense of scaling software with just-think-it-through was dead in 2010. That method got less acceptable year on year.

Before agentic coding we've actually done a semi-good job with clear acceptance criteria. We write system tests, we write integration tests, we write unit tests, we have our test pyramid at hand. To change software, we write a test that captures the new behaviour we need. We make the test pass, and make the next release. If tests have coverage and they pass, all is good. No need to really think through everything on every detail. The tests ensure thinking has resulted in correct behaviour of software all across.

This is the heart of test driven development to me. 

Yes, carefulness still lives on team level in most companies. We have PRs, peer review, feedback and iteration. This iteration maintains the social vibe of "this is good enough" and this is not yet good enough. Enough of samples of that, and you can deduce the quality requirement. The level is social and often intangible.

## The same ceiling, at 2X or 4X

And now LLMs and agentic development change the whole landscape.

The more I look at this, you can't really scale agentic coding beyond what you can check as human, as long as you're working in the old style. The old style is that it's carefulness, and human checks and human spot checking and human evaluation based.

It is not that much different than the traditional way, where you first thought through it and then you code it. Now you first have the LLM code it, and then you still need to think through it to be able to evaluate the resulting code as human.

This carefulness-driven, qualitative definitions and checks by human is pretty much bound to the 2x or 4x that we're seeing quite a lot now.

## One level upwards

I think the missing piece is moving your contribution and control one level upwards. It's to go into definitions of architecture, definitions of latency of responses, definitions of reliability of services. The solution is to spell out quality as outcomes.

And that outcomes is all you need is, of course, where we're going. Where we're going is outcome-driven development. You specify the outcome as measurable phenomena, properties of the resulting system. Then you leave the agent to build it against those criteria and metrics and outcomes, and the agent will get there.

"Onboarding is possible in 30 seconds using phone screen"  
"Company vibe in all messaging"  
"Fits into our architecture and product strategy"

I see I'm having a hard time finding the examples. Now how do I express more with less words? How do I take it one level upward so that so much is implied. I don't want to be stuck on the minute detail. That matters but agents can eventually derive that. 

I say again: once we have those one level upwards outcomes, instead of simple binary low-level acceptance criteria, then what happens is that your agents start to define implied lower level acceptance criteria and the sufficient checks. And then that scales.

The only way to get beyond the ceiling is to start writing down the higher level outcomes, the systemic properties of the software that you need. Only when you can define those properties, only once you can have your agent check against those and double check and triple check, and only when you have calibrated and found trust on those checks, only then you get past this 2x, 4x. 

You are no longer watching for all detail all the time. 

It is quite interesting as I write, I notice that the traditional "let's write a few detailed acceptance criteria down and let's then get coding, and maybe talk to humans in the meanwhile" paradigm is just now dead.

Agile and XP software craft moved from analytical carefulness to methodical carefulness.  
Agentic moves from low level criteria to higher level criteria.  
Agentic moves us from writing in detail to co-creation with agent for the higher level outcomes. 

It is a different kind of carefulness. It is a different target for our focus. 

## Can you measure that higher level?

I feel yes. But you need agents again for that. The point is getting your agents observe the outcomes and the higher level phenomena. 

## And trust?

Calibration and reliability, I think, will be large enough topics for their own post and discussion.

But the short answer is: how is trust built? Trust is built from repeated piecemeal correctness. Trust matching the assumptions of whoever is the person trusting.

## And how you get there?

Compound. 
