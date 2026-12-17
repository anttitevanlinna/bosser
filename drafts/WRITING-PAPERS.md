# Writing a paper with Antti: what worked

Learnings from the training factory paper ("How my training factory works", published 10 December 2026). Read this before starting or continuing any longer piece in his name. The quotes are his, from the session transcripts (`drafts/training-factory.transcript.md`).

## The short version

1. Find his point of view first. Get his yes on one sentence.
2. Write one full version from his own sentences, on his spine, told from that point of view.
3. After his yes, only small rounds. One remark, one fix.
4. He makes the final fixes himself. Sync the site to his final text.

Two long sessions with squints, variants and judge rounds did not get there. One short session that followed these four steps did, in about an hour.

## 1. Point of view before anything else

- To him, point of view is "to select one (few) ways to really look at the world in my own way. Then describe from that viewpoint." It is not first person and not "I did it".
- A structure without a chosen point of view produces generic text. His verdict on such a draft: "It still does not flow. repetition etc. And I don't really see the depth here. Quite generic stuff."
- Do not ask him to supply it cold. Infer it from his material, offer it in one sentence, and expect a correction. The order of words matters: "The frame is creating and creativity but also control" is a different paper from one about control.
- Look for the carrier of the frame in his own writing. The genie and the lion tamer came from one of his earlier articles. An invented metaphor would not have been his.
- "The spine IMHO is there. But it is lacking the soul and frame / point of view I want to own. Then all is told fluently from that point of view." Keep his spine; change the telling.

## 2. His sentences, sliced and diced

- Target: the text reads as about 90% his. Sources: his dictation, his messages in the thread, his articles on the site, his own edit files.
- "my sentences don't have to be exact. You can slide and dice". Reorder and join; do not rewrite.
- Do not polish his grammar or rhythm. "Scale is outcome of", "now I digging" stay.
- Pronouns: "Close enough is usually ok". Fix a pointer only when it truly dangles. Replacing "it" and "that" with full nouns everywhere made the text clunky and he had most of it reverted: "you wrote your style into those."
- Keep his thinking-aloud turns ("Actually not quite", "Or should I say").
- Name who acts, use the verb for what really happened ("prompted", not "said"), say it flat and sure.
- No customer or employer names. No slogans, no neat antithesis, no set-apart magazine lines.

## 3. Shape

- "About 5 pages", around 1,900 words, "enough pictures so it is not a wall of text". "An explainer, but still showing point of view and stance."
- Tell each thing once, from its real episode, with the date and the number.
- When he says a section is bland, cut it to two paragraphs instead of improving it.
- A concrete outcome example beats a description. Module 5 came from him: "That is a prime example of outcomes from factory."

## 4. Small rounds after his yes

- "Don't mess up too much as I'm worried it bends to worse." After "much better, you have the story", never restructure.
- One remark of his, one change, shown the same minute. Say what changed in one or two lines.
- A judge finding or a rubric gap is never a reason to add a row or a paragraph. His call on length, scope and tone beats the judges.
- "You will never get there with spot fixes. The LLM just gravitates back to gray." Spot fixes are for after the point of view holds, not a way to reach it.
- When a session stops bending to what he means, start a fresh one with a narrow brief: the opening messages for the frame, the last messages, and his own edit file.

## 5. Pictures

- One title line. No kicker, no subtitle, no caption sentence, no explanation under a label. "There is just way too much text above and below - just extra callouts for no real reason."
- Labels must be readable without reading the text, at the size the picture is shown.
- When he asks for a variant of a picture, first offer the one that exists and he approved. Do not redraw.
- Pick the number that tells the story plainly (17% to 75%), not the one that needs explaining.

## 6. Finishing

- Publish to the site by pull request, with his go for the merge.
- He then pastes the page into the LinkedIn editor and makes his own last fixes there. Expect a new title at this point.
- The pictures are inline drawings and do not copy from the browser. Export each as a PNG (element screenshot of `figure.paper-figure svg`, 2x) and hand them over numbered in reading order.
- Covers: `scripts/generate-cover-html.js` for the page, then `node scripts/record-cover-video.js covers/cover-<slug>.html covers/cover-<slug>.webm`. A new title means new covers and a new share image (`scripts/generate-og-images.js`).
- When he sends the final text back, make it the site text word for word, including his closing note.
- The paper's build: text in `drafts/variants/v1.fragment.html`, page built with `scripts/training-factory/page_from_fragment.py`, copied to `docs/cases/training-factory/index.html`.
