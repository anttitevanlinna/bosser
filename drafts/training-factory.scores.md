
## 2026-12-06, new method round 1: one edit pass (e1) against yesterday's page (r2-pick)

Three blind Opus judges, rubric v2, both texts read in the same context, order varied. Medians (individual scores in brackets). Voice is an extra number outside the rubric: how strongly the text reads as the author of two reference articles ("Steering Without Reading All Text", "Evals is the new black").

| | Frame | Narrative | POV | Stance | Depth | Voice |
|---|---|---|---|---|---|---|
| e1, edit pass (1,427 words, 92% his text) | 64 (63, 64, 66) | 62 (59, 62, 62) | 77 (77, 77, 78) | 68 (68, 68, 72) | 58 (57, 58, 58) | 72 (72, 72, 72) |
| r2-pick, focal-points page (1,034 words, 90%) | 62 (60, 62, 64) | 58 (55, 58, 58) | 75 (72, 75, 76) | 67 (66, 67, 67) | 56 (50, 56, 56) | 61 (58, 61, 64) |

Antti's own score for r2-pick, by glance: about 50 on every dimension ("much less me").

What the judges agree on:
- Lines set apart as headlines do not sound like him; his articles never set lines apart. Cutting the steps between sentences ("Actually not quite") took most of his voice out of r2-pick.
- In e1 the belief comes before the four violations, so the reader goes through the turn; in r2-pick it is reported after.
- Pasted article paragraphs (testers, genie and lion tamer, "You create text. Another agent goes in first") are his words but arrive with nothing leading into them, and the closing run (testers, agents are not humans, code agents) restates instead of moving.
- Insight and amplification are still only labels in the lede and the pictures.
- What the reader on the verge does not get: one comment of his becoming a rule that the next run obeys (how a taste judgement becomes a rule that forces), and how a factory starts (what April looked like, the first rules, the first judge).
- Two of three judges think the target reader finishes the shorter r2-pick more easily; one thinks e1, because the cases connect.

## 2026-12-06, new method round 2: edit pass e2 (positive frame, his sentence as the spine) against e1

His hint before the pass: "A concept is introduced with postive frame"; "starting with negation is not at all needed"; the 90% rule became "should appear 90% as antti's sentences". Three blind Opus judges, same protocol and voice reference as round 1.

| | Frame | Narrative | POV | Stance | Depth | Voice |
|---|---|---|---|---|---|---|
| e2 (1,576 words; 72% his words by the old count) | 72 (72, 72, 74) | 64 (64, 64, 64) | 78 (76, 78, 80) | 72 (72, 72, 74) | 66 (64, 66, 66) | 68 (68, 68, 70) |
| e1 (1,427 words; 92%) | 62 (55, 62, 63) | 57 (52, 57, 58) | 76 (72, 76, 79) | 69 (67, 69, 71) | 55 (48, 52, 55) | 70 (64, 70, 74) |

What the judges agree on:
- All three say the target reader finishes e2: each section answers what the one before raised, and taste is carried through four changes (the model does not have it; the check needs it too; said once, the factory keeps saying it; "my quality").
- Frame is held because the headings are the stages of his sentence; the 24 April section is the weak spot (a quality case placed after insight, arguing a neighbouring idea).
- Narrative: the turn (the belief of 24 April) is real but reported, because Figure 1 and the loops have already given the answer.
- Lines that do not sound like him are now Claude's joins: "Insight is those eyes learning what good looks like.", "That is what quality means here. My taste is written down, and something checks that it is followed." Also flagged in his own text: "Your job is not to stop the drift. Your job is to catch it and encode what you learned." (reads as pep talk), "Same rule, same rules file, same task, four separate violations..." (agent-log register), "three-phrase benediction".
- Biggest gap, all three: how a factory starts. What April looked like, the first rules, the first judge, where a first rule and a first check come from, what the upper loop costs him per session. The reader sees a finished system and no first step.
- One judge read "Module 7 damaged" next to "Module 1: 75% / 4%" as a slip; reworded after judging ("Asked on Module 1 ... Asked on a copy with the idea taken out").

## 2026-12-06, new method round 3: edit pass e3 (compression; the start from the compound skill) against e2

His hint before the pass: "the biggest next gain is compression. More story with less sentences... "The factory started with the compound skill". That bit by bit learns the essential rules from my feedback. a) less is more b) see git for the history of the control systems." and "each sentence really moves the story. Cut the fluff". Three blind Opus judges, same protocol and voice reference.

| | Frame | Narrative | POV | Stance | Depth | Voice |
|---|---|---|---|---|---|---|
| e3 (970 words; 59% his words by the old count) | 70 (68, 70, 74) | 68 (66, 68, 70) | 74 (72, 74, 78) | 70 (66, 70, 72) | 60 (56, 60, 68) | 70 (68, 70, 70) |
| e2 (1,576 words; 72%) | 64 (62, 64, 74) | 58 (58, 58, 60) | 80 (76, 80, 80) | 74 (71, 74, 76) | 60 (58, 60, 64) | 72 (70, 72, 73) |

Note: e2 read 72/64/78/72/66/68 in round 2 and 64/58/80/74/60/72 here, so one run moves a number by up to about 8. Compare inside a run only.

What the pass did: the start is told from the compound skill (22 April, agents-102 commit 983bd83a), 24 April moved into the quality section two days later so the order is April, autumn, December; each part of Figure 1 is introduced by the moment it was born; "less is more" shown on the factory itself (25 April, commit 844e3be3, session start about 572 lines to 93); cut: lion tamer and genie, the eval-layers list, the benediction episode, testers, Claude's definitional joins, one of the two 5 December quotes (it is the caption of the picture).

What the judges agree on:
- All three say the target reader finishes e3 and stops in e2 at the 24 April section (an engineering log after the argument was already accepted).
- Narrative gained most: the belief comes before the failure and the failure before the guardrails, so the order is needed. Insight and amplification could still swap.
- The price: point of view and stance lost detail ("I had to name the gap", "A rule in memory that does not force is worse than no rule", the "maybe I flagged" hedge). Two judges say his thinking aloud is thinner; "the compression is editorial".
- Lines flagged as not him: "One edit, every future agent learns." (the skill's own line), "Less is more holds for the rules too.", "Two days after the compound skill, on 24 April, I learned that written down is not yet followed.", "That call went the way of every correction since April.", "That is the big node in the middle of the picture", and the close of the scale section (lines from his article "Steering Without Reading All Text" without the set-up they have there).
- Scale is asserted in both: "200 trained" is not shown to follow from quality, and the "only" is not argued.
- Biggest gap (three different wordings of one thing): what it takes from him. How "I know good when I see it" becomes a check, what the first week looked like, how much of his time each session still costs; and one judge: whether the trainings were good for the people who took them. "Rounds of wrong" is said, never shown.

## 2026-12-08: the squint scored (rows only, read cold)

His ask (08:37): "I think you could send the squint to Opus judges for scoring". Three blind Opus judges read three squints in one context, order varied, rows only (no bodies, no bet line, pictures marked as [picture]). They were told the intended shape (five sections, first person, one concept developed bit by bit in positive form, open ending, evidence lives in the bodies) and scored what the rows promise on the five rubric dimensions plus Flow (does each row answer the "then what?" of the row before). Files: /home/user/artifact-tf/squint-K.md (v5, today), squint-M.md (v2, the "one idea" squint he rejected on 7 December), squint-N.md (squint of the page as it is, e3).

| Squint | Frame | Narrative | POV | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| v5, today (K) | 74 (72, 74, 82) | 55 (46, 55, 56) | 58 (50, 58, 60) | 55 (44, 55, 56) | 62 (60, 62, 74) | 68 (62, 68, 74) |
| v2, rejected by him (M) | 80 (76, 80, 80) | 62 (60, 62, 64) | 62 (60, 62, 66) | 64 (60, 64, 66) | 70 (66, 70, 72) | 70 (60, 70, 74) |
| the page as it is (N) | 62 (60, 62, 74) | 72 (66, 72, 72) | 72 (70, 72, 74) | 68 (66, 68, 68) | 52 (50, 52, 62) | 55 (55, 55, 62) |

A second set of three Opus judges read v5 alone: 70 / 55 / 55 / 58 / 58 (Frame, Narrative, POV, Stance, Depth).

Two of three judges would build the paper on v2, one on v5. Nobody picks the page as it is, though it leads on Narrative, POV and Stance because its rows keep the lived turns ("I believed... Four LLMs broke one loaded rule", "4.4 against 4.3").

What the judges say about v5:
- "A clear manual with no turn." Row 1.3 says the model creates like me when my taste sits in the context window, and no later row takes that back, so the checks read as extra caution. The positive rewrite of "A rule in context is not a rule in the output" removed the turn the reader lives through.
- Section 3 rows 3.3, 3.4, 3.5 are siblings that could be shuffled, not a chain. "A second feedback" and "the core" are not earned when they arrive.
- 4.1 steps back ("the issue" from nowhere); the "So" of 4.4 does not follow from 4.3; 4.3 repeats 2.5.
- Scale arrives with no setup: correct examples and the library first appear in section 5. The reader learns late what is made and for whom (trainings, for students); "200 trained" can be read two ways.
- The close circles back to the title where the intended shape opens forward. No row names a limit.
- Rows with two claims: 2.1, 2.3, 4.1, 4.4, 5.4. Overclaims named: 1.3, 2.4 ("each type of failure has its own catch"), 4.3 ("every later run applies the rule").

Why v2 scored higher (structure, not content): row 1.2 splits taste into three parts that become sections 2, 3 and 4, so each section is a case of one concept a cold reader can state; and it keeps "A rule in context is not a rule in the output" as the turn.

What the reader would still miss in the best case: how their own judgement becomes something a model can be handed (what plays the part of "my taste" in their domain), and why scale follows if his judgement is the ceiling.

## 2026-12-08, squint round two: v6 (the one idea back, section 3 on his four claims) against v5 and v2

His hint: "ok. let's bring back the one idea. We can build a narrative around it with claims. 1) coworking with LLM, initial learnings and captured taste is not fully right 2) alignment and calibration is what you need (define both in paragraph) 3) story: measuring learning missing the point 4) redefinition that works (feel free to add 5 +6 if needed)". Same protocol, three blind Opus judges, rows only. Files: squint-R.md (v6), squint-K.md (v5), squint-M.md (v2).

| Squint | Frame | Narrative | POV | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| v6 (R) | 74 (72, 74, 76) | 68 (66, 68, 70) | 66 (64, 66, 74) | 64 (62, 64, 68) | 68 (62, 68, 72) | 66 (60, 66, 76) |
| v5 (K) | 70 (66, 70, 74) | 55 (45, 55, 56) | 64 (58, 64, 66) | 55 (52, 55, 60) | 55 (50, 55, 62) | 58 (55, 58, 66) |
| v2 (M) | 70 (66, 70, 78) | 62 (48, 62, 62) | 62 (62, 62, 66) | 64 (62, 64, 68) | 64 (58, 64, 68) | 62 (52, 62, 68) |

v5 and v2 read lower here than in round one (v5 74/55/58/55/62, v2 80/62/62/64/70), so compare inside the run. Two of three judges would build on v6, one on v2.

What the judges agree on for v6:
- Section 3 now holds a turn the reader lives through: the captured taste was not right (3.1), a measure failed (3.3), the redefinition (3.4), and the one idea exposing misalignment (3.5). "That turn changes what taste and rules meant in sections 1 and 2."
- The one idea vanishes after 3.6. Sections 4 and 5 are unchanged, so section 3 is never cashed in. Row 4.3 says nearly what 2.5 says, so amplification reads as quality again; no row says what gets amplified.
- 4.4 to 5.1: the learner switches from "I learn" to the factory learning.
- The close circles back to "I created a training factory in the end" and nothing hands the concept to the reader: what plays "my taste" and "the one idea" in their own domain.
- 3.2 makes two claims (the two definitions he asked for); 3.1 arrives unprepared after a confident section 2 (one judge); "alignment" is used only once after it is defined.
- Not parsed alone: "compound skill", "key beats", "4.4 against 4.3" (which scale), "signal for the student", "200 trained, a second factory". Overclaims named: 1.3, 3.6 ("every other check"), 4.4 ("sets the ceiling").

## 2026-12-08, squint round three: v7 (amplification told with the theory plan) against v6 and v2

His hint (11:05): "amplified. The best story is my work to create the theory plan and intermix that into ae-101 - esp modules 4,5,6 but across. See the git history. It is really the representative story of "mediocre" to stand out for stuff I choose to bring forward." Same protocol, three blind Opus judges, rows only, order varied. Files: squint-T.md (v7), squint-R.md (v6), squint-M.md (v2). v7 and v6 are the same through section 3; they differ in sections 4 and 5.

| Squint | Frame | Narrative | POV | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| v7 (T) | 72 (62, 72, 74) | 63 (56, 63, 64) | 64 (62, 64, 70) | 58 (55, 58, 64) | 64 (56, 64, 66) | 64 (52, 64, 66) |
| v6 (R) | 66 (63, 66, 70) | 52 (50, 52, 55) | 52 (52, 52, 56) | 52 (50, 52, 55) | 52 (50, 52, 58) | 57 (56, 57, 62) |
| v2 (M) | 60 (58, 60, 67) | 46 (44, 46, 55) | 50 (44, 50, 56) | 50 (50, 50, 59) | 48 (44, 48, 61) | 48 (44, 48, 63) |

This run reads everything lower than round two (v6 was 74/68/66/64/68/66 there), so compare inside the run: v7 is above v6 on every dimension, by 6 to 12 points. Two of three judges would build on v7, one on v2 (the same judge scored v7 lowest on Flow, 52).

What the judges agree on for v7:
- Section 4 is now "the only place in any of the three squints where a reader sees the author decide something on a dated case", told in order (cohort, diagnosis, choice, carry, result), and the case returns in 5.2. That carries POV and Depth.
- The close is the biggest open gain (all three): 5.4 restates row 0 ("I created a training factory in the end") where the shape asks for an open forward ending. The idea ready to hand over is 4.8 plus 5.1: my learning sets the ceiling, and using the factory trains me.
- 3.6 to 4.1 is still a break: "what I choose to bring forward" is not tied to "the one idea", and 4.1 restates the section heading.
- 4.7 to 4.8: the "So" does not follow. The theory plan case shows a choice carried, not rounds of wrong; 4.8 borrows from 3.1. 4.7 reads as a summing-up aphorism and as self-praise ("from mediocre to standing out"); two judges would cut it, since 4.6 lands the point. Section 4 is heavy at eight rows.
- One judge: "three laws per module" (4.4) against "one idea per module" (3.4), the reader cannot tell which holds.
- Still there from v6: 1.3 says taste in the context window is enough and 2.3 implies it is not; sections 1 and 2 pose no question, so the turn at 3.1 is reported, not lived; 3.2 holds two definitions; "compound skill", "key beats", "4.4 against 4.3", "the idea in my strategy", "theory plan", "laws", "one map" are not parsed alone. Overclaims named: 3.1 "never fully right", 3.6 "every other check", 4.6 "the one the others are measured against" (needs the measure named in the body).

## 2026-12-08, squint rounds four and five: v8, worked from the judges' open points without a hint

His words (11:13): "No hint at this time, I think you might figure it out." Set-based: three variants against v7, then the merge against the winner. Same protocol, three blind Opus judges per round, rows only, order varied. Variants in `drafts/variants/squint-8*.md`.

Round four. T = v7. U = v7 with the chain and close fixed (4.1 tied to the one idea, summing-up row folded, 5.1 ties rounds of wrong to the cohort, 5.6 hand-over). V = U with an opening question (1.1 "to find out if a model can create at my quality"), 1.3 "as far as", 2.1 without "compound skill". W = U with section 4 told as stance (the general, the map, no best practice handed over).

| Squint | Frame | Narrative | POV | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| v7 (T) | 64 (56, 64, 66) | 50 (50, 50, 55) | 56 (54, 56, 57) | 48 (45, 48, 54) | 54 (52, 54, 54) | 57 (52, 57, 60) |
| 8a (U) | 69 (62, 69, 70) | 57 (55, 57, 58) | 58 (55, 58, 58) | 50 (48, 50, 54) | 58 (58, 58, 60) | 64 (64, 64, 66) |
| 8b (V) | 72 (64, 72, 72) | 63 (60, 63, 64) | 60 (57, 60, 60) | 52 (50, 52, 55) | 62 (58, 62, 62) | 68 (67, 68, 68) |
| 8c (W) | 66 (66, 66, 74) | 54 (50, 54, 54) | 56 (56, 56, 57) | 62 (60, 62, 66) | 64 (60, 64, 66) | 58 (55, 58, 62) |

All three judges build on 8b. All three would carry "louder than the average" and a softened "the average is the general" from 8c into 8b; two would carry the check on borrowed theory, two the "what stands out" line. 8c loses Narrative because the theory plan arrives before the cohort's complaint, and "your codebase" loses the L&D reader.

Round five. X = 8b with those rows carried over, a bridge at 3.1, "half the modules" and "the idea I had set" at 3.5, the theory named at 4.4, 5.3 chained from 5.2, the general in 5.6.

| Squint | Frame | Narrative | POV | Stance | Depth | Flow |
|---|---|---|---|---|---|---|
| 8d (X), now v8 | 72 (70, 72, 72) | 60 (60, 60, 60) | 65 (62, 65, 66) | 62 (60, 62, 63) | 66 (62, 66, 67) | 64 (64, 64, 65) |
| 8b (V) | 66 (64, 66, 68) | 56 (56, 56, 58) | 64 (60, 64, 64) | 54 (52, 54, 55) | 58 (54, 58, 58) | 56 (55, 56, 56) |

All three build on X, and prefer X's version of every row that differs (two prefer V's cleaner 4.7 wording merged with X's link; all three want V's "one correction at a time" back on 5.6, done in v8). Each run reads on its own level (8b scored 72/63/60/52/62/68 in round four and 66/56/64/54/58/56 in round five), so only gaps inside a run count. Against v7 over the two runs: Stance and Depth up most (about 14 and 12 points), Frame about 8.

Open in v8 per the judges:
- 5.5 ("Quality is "my quality"... I created a training factory in the end") restates the opening and stands between scale and the open ending. Two judges: let 5.5 say what "my quality" means by now (corrected, aimed at one idea, chosen against the general). It is his sentence, so his call.
- Row 0 promises "insight" and section 3 never uses the word (one judge names this the biggest gain; two mention it).
- 4.2 to 4.3: no bridge from "the model already supplies the general" into the cohort case.
- 4.7: all the credit goes to the theory plan; the body must name the measure. 4.8: "so my learning sets the ceiling" is still a step.
- 3.3: say in the row who rated, and that the gutted module scored higher. 4.1, 5.3 and 3.2 hold two claims. "catch", "asked cold", "rounds of wrong", "act of training", "library" are not parsed alone.
- 1.1 to 1.3 (one judge): the question is answered two rows after it is asked.

## 2026-12-08, new method round 4: edit pass e4 (the full text under squint v8) against e3

His words (11:44): "I'm feeling now is a suitable time to write the full text based on what you select as optimal. The opus scoring and I will see what I see." e4 has one paragraph per squint row, about 1,970 words as judged (e3: 970). Three blind Opus judges, rubric v2, both texts in one context, order varied. Files: judge-S.md (e4), judge-R.md (e3).

| | Frame | Narrative | POV | Stance | Depth | Voice |
|---|---|---|---|---|---|---|
| e4 (S) | 74 (74, 74, 78) | 66 (64, 66, 70) | 78 (76, 78, 80) | 68 (68, 68, 68) | 64 (64, 64, 70) | 70 (70, 70, 70) |
| e3 (R) | 63 (60, 63, 64) | 56 (52, 56, 57) | 72 (70, 72, 72) | 58 (58, 58, 60) | 48 (46, 48, 48) | 73 (66, 73, 80) |

All three would publish on e4. Gains: Frame +11, Narrative +10, POV +6, Stance +10, Depth +16; Voice −3. Share of his words by the strict count: 50% as judged (e3: 61%); the squint rows are Claude's wording and each opens a paragraph.

What the judges agree is open in e4 (as what the reader does not get):
1. One coherent account of the measurement story: the rating test was on Module 7 and the one-question test on Module 1, 75% served as proof and as the number after the fix, and who noticed the blind rating was unclear. FIXED after judging from the repo: both measures now on Module 7 (rating 4.3 against 4.4; one question 50% against 0%, `curriculum/evals/teaching/README.md`), the picture redrawn, Module 1's 17% to 75% told as its own fact.
2. What amplification did for the people trained: the cohort's "doesn't work for us" has no after-verdict or after-number on the page, so "the one the others are measured against", 200 trained and the second factory are taken on trust. Only he has this.
3. What the factory costs him (hours, attention, which judgements never become rules) and where a reader in another domain would start or where the lens stops. Only he has this.

Also named: "Anything general a training can tell you, the LLM already knows or soon will" is sweeping and unargued; the five-item catch list reads like a spec and repeats Figure 1 (two judges); the alignment and calibration definitions slow the reader. Lines that do not sound like him (two or three judges): "Your job is not to stop the drift..." (cut after judging), "The theory doesn't need to grow; it needs a spine and a body", "Every other check is now a guard rail around the one idea", "What stands out is what I choose, amplified", "a scar it actually walked". The lines lifted from the Steering article read as pasted (trimmed after judging).

Small fixes applied after judging, not rescored: the Module 7 numbers and picture; "Three days after the compound skill" and "On 24 April" as anchors; cut "So it is actually measuring all levels...", the drift lines, the code-agents sentence and the differentiation sentence; a question before "Actually: the model figured that out"; figure labels now Figure 1 and Figure 2. After the fixes: 1,876 words.
