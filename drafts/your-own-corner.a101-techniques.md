# Agents 101 techniques for "your own corner": a source map for scene 3

Antti, 2026-12-08: "intermix some learnings from agents-101. Audience: business people: hint: there are techniques that really can do the things outlined in the abstract part. Could be scene 3?"

This is a source map, not a draft. Every quote was checked against its file in agents-102/curriculum on 2026-12-08. Two quotes a subagent offered were not in the files; they are corrected below. The paper thread writes scene 3 from this. Antti's voice leads; these are the receipts under his claims.

The abstract claims in the squint that need a technique under them:

- **A. Teach the model your company** (section 2, "Teach the model about your company")
- **B. Steer it to form, not replicate** (section 4, "It is my quality")
- **C. Let the outside judge** (section 5, "Only the customers can really judge")

For business readers: show the move, not the machinery. Several eval-loop pieces need unattended agent tools; present the principle (a fixed judge that reads every output), not the setup.

## A. Teach the model your company

**Best pick: fix the output, then fix the rule.**
`trainings/agents-101/building-agent-systems.md`, "## Fix the output, then fix the rule":
> "A miss that comes back on a rerun is context the agent still lacks: sharpen the memory, tighten a rule, rewrite the prompt."

Business action: every time you correct the agent, ask whether the correction should become a written rule. Corrections that stay in your head are taught again tomorrow.

Supporting:
- `slides/only-what-someone-wrote-down.md`: "Most of what you know about your company sits in heads and corridors, and nobody has written it down." (Why teaching is work, not a prompt.)
- `lectures/compounding.md`, "## Could a competitor claim this?": "…the memory is growing but not compounding" / "Generic AI becomes your AI when you build the memory it reads." (Ties to the existing "could a competitor claim this line?" test in section 1.)
- `prompts/a101-m1-debrief-rules-retro.md`: "Assume the rules file is at least 30% wrong or thin. Find that 30%." (A concrete ritual: the rules are never done.)
- `trainings/agents-101/security.md`: "A skill packages the *how* of a recurring judgment or workflow…"

Fits with: the 300 rules paragraph. The technique explains how the 300 came to exist: one fixed miss at a time.

## B. Steer it to form, not replicate

**Best pick: groundedness protects the floor, steering raises the ceiling.**
`slides/steering-raises-the-ceiling.md`:
> "Two mails both avoid overclaiming; one is forgettable, the other makes the reader act."
> "Groundedness protects the floor. Steering raises the ceiling."

Business action: checking facts keeps the agent from being wrong. It does not make it good. Write down what "good" means for you, separately, and make the agent meet it.

Supporting:
- `exercises/personal-site-with-guardrails.md`, Phase 4: "Invert the easy thing. Define what you're for by inverting what you're against." / "Vague input drifts back to the statistical-default you." (Strongest line for "the model wants to make the easy one".)
- `trainings/agents-101/getting-going.md`, "## Get a cold read": "Where the critic sees generic, your context is thin: add one sharp detail, then regenerate." (Generic output is a diagnosis of thin teaching, links B back to A.)
- `prompts/three-minds-one-synthesis-1.md`: "…don't smooth the disagreement." / `exercises/joint-double-diamond.md`: "Do not average the room." (Forming needs the edge kept, not averaged away.)
- `prompts/a101-m6-debrief-tactic-sharpen.md`: removing a rule as a move (quote not separately verified; use the idea only).

Fits with: "Default solution != really excellent solution" and the picture-rounds kick.

## C. Let the outside judge

**Best pick: test the switch, not the solution.**
`exercises/test-the-sharing-plan.md`:
> "Test the switch, not the solution."
> (line 40, rubric) "Revises the outcome or candidate when the real conversation contradicts the builder's hypothesis."
Also, line 5: "The technical and people plans are hypotheses."

Business action: before building more, take one real person and ask what would make them drop what they use today. Their answer overrides the plan.

Supporting:
- `slides/are-you-sure.md`, heading: "\"Are you sure?\" is another fluent answer"; line 4: "…asking the agent \"Are you sure?\" returns another answer from the same source, in the same confident voice." (Why the inside cannot judge: the same source grades itself.)
- `lectures/grounded.md`: "Advice won't tell you what it misses…"
- `lectures/new-human-role-in-the-loop.md`: "Read one piece of the work the loop produced, the way the person receiving it will."
- `exercises/hallucination-bakeoff.md`: "Mark five claims yourself" (not separately verified).

Corrected: "Their answer is the evidence. The plan is still the hypothesis." and "A check has to touch the source" are NOT in the curriculum. Do not use them.

## The turn line between the acts

`lectures/when-the-score-stops-moving.md`, line 17:
> "Your judge catches claims that float free of the evidence. Every model release makes that check cheaper. No release so far has told anyone what good means in your company."

This is the bridge from "Let the model in" to "Then choose where it goes", and it agrees with the bitter lesson section: what you teach gets cheaper with every release; what good means stays yours.

## Where scene 3 could go

Three options, for Antti to choose:

1. **New section after "Teach the model about your company"**, before the bitter lesson: "What this looks like on a Monday". A, B, C as three short moves. Risk: the bitter lesson then reads as undoing the techniques.
2. **Merge into the current section 3 (the bitter lesson)**: the techniques are what survives the lesson, because they are about choosing, not about encoding. Uses the turn line above. This keeps the two-act spine and gives the lesson a practical landing.
3. **Spread across**: A at the end of section 2, B inside "my quality", C inside "customers judge", one or two lines each. Least new text, closest to "align, don't add".

Recommendation: 3 for the 90% rule, or 2 if he wants one practical scene that business readers can lift whole.

Rules that apply: his text leads; no course pitch; no names; no em dashes; first-person repo stories only with his check.
