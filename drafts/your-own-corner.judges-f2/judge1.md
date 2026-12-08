# Judge 1: "Your own corner when the AI starts to learn everything" (f2-scored)

Read: rubric v2, the paper, fig-teach.svg, fig-choose.svg. Nothing else.

## Frame

**The frame in one sentence:** when the model knows the field, what stays yours is what you teach it about your company (until the next model learns it) and, above all, the choices you keep making about where it goes, which only customers can judge.

Stated on the page: "It is an act of letting the model inside your company and really helping the model to know your company. But then right after that, or even concurrently to that, it is an act of getting the model to make a choice with you." And at the close: "What you teach remains until the next model learns it. What you form remains as long as you keep choosing. That is the corner."

Section by section:
- *Model learning the industry best practice*: a case. "LLM gives you the average, LLM gives you the common. Your competitors can use the same models you do." Without the frame it would be a generic "AI commoditises" paragraph; with it, it sets the outside of the circle.
- *Teach the model about your company*: a case. "you teach your agent by curating the right context" and the "more than 300 rules".
- *Then the bitter lesson arrives*: a case, and the section that gives the frame its limit: "Encoded local knowledge is built-in human knowledge. What you teach, the next model learns."
- The value-stream story inside that section: partly a neighbouring thesis. Its stated lesson is "Companies, even when they go agentic, work first and foremost on the human principle", which is about organisational decision failure, not about forming versus replicating. The bridge sentence "What remains is choosing: the outcome, the bet, the signal even when it says no" pulls it back in, but the case shows a decision missing, not a choice made.
- *It is "my quality"*: a case. "The rules are something else. They say what a good training looks like, and every one of them is a choice."
- *Only the customers can really judge*: a case of the frame's second half ("my quality can be wrong"). The 500-people paragraph sits loosely: "Week 3: unprompted building. People discover their own high-value processes" is evidence about learners, not about customers judging his choices.
- *You have to keep moving*: a case, the loop: "I choose and encode what is mine, the model amplifies it, the customers judge it, the next model moves the line, and I choose again."

**Unmentioned case:** a law firm's contract templates. Through the frame: the templates are teaching (the next model will learn the clause library), the firm's choice of which risks to refuse is the corner, and clients deciding whether that refusal is worth paying for is the judgement. The frame travels. The portable test "could a competitor claim this line?" also travels. What the reader cannot tell is where the line between "taught" and "chosen" falls inside one artefact: the paper says the rules are "every one of them is a choice" and also that "What you teach, the next model learns. My more than 300 rules too?" without saying which of the two a given rule is. So the reach is usable but its edge is blurred.

Score: **72**. Most sections are cases; the value-stream case and the 500-people paragraph argue neighbouring things.

## Narrative

**Five sentences with a turn.** A consultant and former programmer admits the model now outdoes him and asks what stays company-specific. The answer looks like local knowledge: teach the model your company, as his 300-rule factory does. The bitter lesson says that teaching expires, and a value-stream project shows a model that knew the company producing a proposal nobody decided on. Turn: knowing was the cheap part; what remains is choosing, and steering the model toward the not formed. But his choices can be wrong, so customers judge, the next model moves the line, and he keeps moving.

**The turn:** "So the model knew the company. A plausible proposal was the cheap part. Analysis is getting cheap, the way building did. What remains is choosing: the outcome, the bet, the signal even when it says no."

**Before:** the reader believes, with the first section, that the answer is teaching the model your company ("What remains, first, is the local knowledge"). **After:** teaching is necessary but temporary and cheap; choosing is the durable part. The question has weight first: "My more than 300 rules too?" is asked before the answer, and the value-stream case is told in order ("We had chosen this topic with the senior leadership before we started. By the decision meeting, the urgency had gone").

**Order:** mostly necessary. Teach must precede bitter lesson, which must precede choose; customers must follow "my quality". The weaker spot: the intro already gives the two-part answer ("It actually is two things"), so the turn is partly announced before the reader goes through it. And the case teaches "the decision never came", which the reader lives; that it means "choose" rather than "align your leadership" is reported in one line. The second turn, "And my quality can be wrong", is a real reversal, quickly resolved.

The opening "They say consultancy is also dead... I'm a consultant so I'm dead as business" gives a reader in a knowledge job their own before; the close "You notice the fluff automates" returns to it obliquely.

Score: **66**. A turn the reader mostly goes through, pre-announced by the intro and resting on a case whose lesson is slightly off-axis.

## Point of view

**Who is telling this:** a consultant and trainer, once "quite a programmer", who has built a training factory with "more than 300 rules", ran a multi-agent value-stream redesign in early 2026 with "About fifteen people across those teams", and has had "Around 500 people" through his programmes, "about 100" trained personally.

**Three places the narrator shows:**
1. "There are rules like that the material never refers to a classroom, or that there is no pep talk for students, which is sounding cheesy. The model might create them on the first go, but still another model comes in, flags it, and it gets removed or corrected." A working habit from the inside.
2. "The model drew the first picture for this paper. I said: 'The picture is \"nothing\" to me... It is just parroting what other pictures have done.' ... Then one morning: 'I think I have the pictures in my head.'" Present at the point where "choosing" is argued, and it shows the act.
3. "We had chosen this topic with the senior leadership before we started. By the decision meeting, the urgency had gone... The proposal got neither a yes nor a no." A dated case at the turn.

**Three strongest claims, could a stranger write them?**
- "What remains is choosing": a stranger could write the sentence; the value-stream case makes it his, though the case's link to the claim is thin.
- "The rules are something else... every one of them is a choice": only someone with the rule file writes this; "never refers to a classroom" is specific.
- "Only the customers can really judge what is value and what is phantasy": a stranger could write it, and the narrator's support ("Week 2: scepticism, curiosity, first working agent. Week 3: unprompted building") does not show customers judging his choices. Here the experience is present but not under the claim.

Elsewhere anonymous instruction creeps in: "strategy has always been choice and knowing your core. You have to work on your core with the AI."

Score: **74**. Present at the turns, concrete; one of three strongest claims rests on experience that does not bear its weight.

## Stance

Positions someone in the field would dispute:

1. **Encoded company knowledge is temporary, including the author's own.** "Encoded local knowledge is built-in human knowledge. What you teach, the next model learns. My more than 300 rules too?" Defended with Sutton and his own career ("My programming already went that way"). Cost: it undercuts his factory as a moat. Defended by mechanism, not by a case of a rule actually superseded.
2. **The method is not defensible, the choices are.** "Take the method. There is actually quite little to defend here... A competitor could claim it. The rules are something else." Defended by the competitor-claim test. Cost: concedes his engineering is commodity. A reader who disagrees knows what to show: a method that is hard to copy.
3. **Teams without weekly customer contact should start there, before agents.** "So a team that does not talk with its customers every week should start there, before agents... That sells less of my training. It is still where to start." Defended with a mechanism: "Agents build them in days, and the team ships them before any customer can say a guess was wrong." Cost stated: against his commercial interest. Strongest position on the page.
4. **Analysis is cheap; deciding is the scarce part.** "Analysis is getting cheap, the way building did." Defended with the value-stream case. Checkable in outline, but the case is one project where urgency faded, which a sceptic could read as ordinary priority churn rather than evidence about AI.
5. **The model defaults to the common and must be steered.** "The model wants to make the easy one." Defended by the pictures anecdote. Fairly consensus.

Hedges: "Today, at least. Who knows about the future." and "I'm sorry for taking the philosophical stance when I could just say that future is unknown." The second hedges the close.

Score: **68**. Disputable positions with mechanisms and one cost openly paid; the central "choose" claim rests on a case that could be explained away, and the close hedges.

## The pair

Both. Stance: "That sells less of my training. It is still where to start." Self-challenge: "My more than 300 rules too?" and "And my quality can be wrong." and "It takes rounds of wrong for me to know what I really want." Someone who has been there, not a pitch. The doubt is not pursued to an answer about the rules, though: the question "My more than 300 rules too?" is reframed ("every one of them is a choice") rather than answered.

## Depth

**Carried idea 1: teaching the model your company.**
- First: "What remains, first, is the local knowledge... you teach your agent by curating the right context."
- Change 1: "Encoded local knowledge is built-in human knowledge. What you teach, the next model learns." Teaching becomes perishable. Needs the first.
- Change 2: "The rules are something else. They say what a good training looks like, and every one of them is a choice." The same rules are re-read as taste, not knowledge. Needs change 1.
- Change 3: "What you teach remains until the next model learns it." A summary of change 1 rather than new meaning.
Two real changes, each needing the one before. **76.**

**Carried idea 2: choosing / forming.**
- First: "it is an act of getting the model to make a choice with you."
- Change 1: "What remains is choosing: the outcome, the bet, the signal even when it says no." Choice as a decision the organisation failed to make.
- Change 2: "that the model forms rather than just replicates. And that is an act of really making choices." Choice as steering against the default; "the not formed is the word I like the most."
- Change 3: "And my quality can be wrong." Choice becomes a bet that customers settle.
- Close: "I choose and encode what is mine, the model amplifies it, the customers judge it, the next model moves the line, and I choose again." The opening could not say this: choice is a loop, not an act. But change 1 and change 2 do not need each other; the organisational decision and the taste-steering are two senses side by side. **72.**

**Carried idea 3: plausible.**
- First: "But all these solutions are plausible."
- Change: "A plausible proposal was the cheap part."
- Change: "it creates plausible solutions. The better our LLMs get, the more likeable the products are. But are they 'true'?" Plausible turns from cheap to dangerous.
Changes once meaningfully. **62.**

Mean: (76 + 72 + 62) / 3 = **70**.

Stated once, outside the mean: consultancy is dead (opening, not returned to directly); "Differentiation doesn't come out of thin air"; football marking ("You cannot stay in the same good spot all the time"); ageing ("It is like a person getting old"); "Default solution != really excellent solution." The football and ageing images crowd the close, where the carried ideas should land.

Figures: Picture 1 shows two arrows into the company ("YOU TEACH THE MODEL" / "THE MODEL LEARNS"); Picture 2 reverses them outward ("REPLICATE" / "FORM", dashed line "into the unformed"). The reversal carries idea 2 visually: the same circle, arrows turned from in to out. It earns its place.

## Scores

| Frame | Narrative | Point of view | Stance | Depth |
|---|---|---|---|---|
| 72 | 66 | 74 | 68 | 70 |

**Shape:** the piece trades narrative and depth for point of view. It is strongest where the author is at work (rules, pictures, the 300-rule factory) and weakest where the argument has to bridge from his cases to the claim they are meant to carry (value stream to "choosing", 500 learners to "customers judge").

## Guards

**Dropped-in device:**
- "I'm sorry for taking the philosophical stance when I could just say that future is unknown." Removal test: the argument loses nothing.
- "It is like a person getting old. Not everything is anymore possible as strength wanes. Yet, we find a way to carry on." Fails the removal test.
- "My own run. Around 500 people..." Present for credibility; as placed, it supports learners discovering processes, not customers judging quality.

**Voice:**
- "The actionable stance is: strategy has always been choice and knowing your core." (consultancy register)
- "You notice the fluff automates." (aphorism)
- "Maybe the core learning is that the core activity is encoding your own taste and your own choices and your own will, encoding that, calibrating that, making that available for the model to easily take on." (thinking aloud, but loose)
- "Default solution != really excellent solution." (summarising aphorism)
- "Teach your AI to amplify your core." (pep talk)

## Smallest moves

1. The reader does not see what "choosing" would have looked like in the value-stream project, so the turn from knowing to choosing is told rather than lived.
2. The reader does not learn what customers actually judged in the 500-person run, or whether any judgement changed one of his rules, so "only the customers can really judge" rests on nothing he did.
3. The reader cannot tell which of the 300 rules the next model will learn and which are choices it will not, so the frame's dividing line has no example and its reach stays blurred.
