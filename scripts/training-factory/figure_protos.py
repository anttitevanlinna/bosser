#!/usr/bin/env python3
"""Three prototypes for Figure 1, the anatomy of the factory (Antti, 2026-12-05:
'make 3 new protos for the drawing ... that factory is not like a conveyer belt.
It is a factory to create quality, insight and amplification. From that follows scale only').
Reuses the helpers at the top of generate-figures.py.
Writes figures/proto-a.html, proto-b.html, proto-c.html and figures/fig1.html (all three)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])


def row(x, y, w, h, head, line, col=TEAL):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{BG}" stroke="{col}" stroke-width="1.6"/>'
    o += f'<rect x="{x}" y="{y}" width="5" height="{h}" fill="{col}"/>'
    o += mono(x + 18, y + 22, head, 9.5, INK, ls=1.6, weight=700, anchor='start')
    o += t(x + 18, y + 41, line, size=11, fill=DIM, anchor='start')
    return o


def item(x, y, head, line):
    return t(x, y, head, size=12, fill=INK, anchor='start', weight=600) + t(x, y + 17, line, size=10.5, fill=MUTE, anchor='start')


# ---------------------------------------------------------------- Proto A: the window
b = ''
b += mono(173, 140, 'WHAT THE FACTORY KNOWS', 9.5, MUTE, ls=1.8, weight=400)
stores = [('STRATEGY', 'the real storyline of the training'), ('RULES', 'more than 300, kept by surface'),
          ('TASTE', 'his calls on real text'), ('RESEARCH', 'what is new, checked')]
for i, (a, s) in enumerate(stores):
    y = 152 + i * 76
    b += box(48, y, 250, 62, a, [s], col=TEAL)
    b += path(f'M298 {y+31} H335', TEAL, 1.8, arrow=False)
b += path('M335 183 V411', TEAL, 1.8, arrow=False)
# the window
b += f'<rect x="372" y="128" width="436" height="330" rx="9" fill="{BG}" stroke="{INK}" stroke-width="2.6"/>'
b += f'<path d="M372 162 H808" stroke="{INK}" stroke-width="1.2"/>'
for cx in (390, 404, 418):
    b += f'<circle cx="{cx}" cy="145" r="3.5" fill="none" stroke="{MUTE}" stroke-width="1.2"/>'
b += mono(604, 150, 'THE MODEL’S CONTEXT WINDOW', 11.5)
rows = [('SESSION STARTS', 'the short list that is always on', TEAL),
        ('EVERY PROMPT', 'the surface is detected, the rules for it load', TEAL),
        ('ABOUT TO ACT ON A RULE', 'the full rule is fetched, with where it stops applying', TEAL),
        ('THE WORK', 'one part: a lecture, an exercise, a slide, a prompt', RUST)]
for i, (a, s, c) in enumerate(rows):
    y = 176 + i * 68
    b += row(390, y, 400, 56, a, s, c)
    if i < 3:
        b += path(f'M335 {y+28} H387', TEAL, 1.8)
# right column: the part, the judges, Antti
b += box(892, 378, 260, 76, 'ONE PART', ['a gate before each write', 'a fix and a stale stamp after'], col=RUST)
b += box(892, 262, 260, 80, 'JUDGES', ['another model, seven kinds', 'they read with the full rules'], col=RUST)
b += box(892, 148, 260, 80, 'ANTTI, AT THE GATE', ['only text a student will read', 'before · after · why · risk'], col=INK)
b += path('M790 408 H889', RUST, 2.2)
b += path('M1022 378 V345', RUST, 2.2)
b += path('M1022 262 V231', RUST, 2.2)
# the way back
b += path('M1022 454 V500 H173 V445', TEAL, 2.2)
b += mono(650, 490, 'END OF TURN · WHAT WAS FOUND IS WRITTEN BACK: A RULE, A TASTE NOTE, A BETTER MEASURE', 9, TEAL, ls=1.2, weight=400, halo=True)
b += mono(266, 520, 'THE NEXT SESSION LOADS IT', 9, TEAL, ls=1.2, weight=400)
fa = frame(600, 'Prototype A. In the centre is the model’s context window. On the left is what the factory knows: strategy, more than 300 rules kept by surface, taste, research. It enters the window at the moment of need: the short list when a session starts, the rules for the detected surface on every prompt, the full rule before acting on it. The model writes one part of the library, with a gate before each write and a fix after. Judges read it with the full rules, and Antti decides only the text a student will read. At the end of the turn what was found is written back as a rule, a taste note or a better measure, and the next session loads it.',
           'THE ANATOMY OF THE FACTORY · PROTO A', 'The factory decides what is in the window', 'the right context in front of the model at the moment of need · not a conveyor belt',
           'The model does not hold what it needs in its window. The factory puts it there.', 'PROTO A', b)

# ---------------------------------------------------------------- Proto B: three halls
b = ''
G = 540
b += f'<path d="M24 {G} H1176" stroke="{MUTE}" stroke-width="1.6" fill="none"/>'
b += f'<path d="M60 {G} V150 L350 196 V150 L640 196 V150 L930 196 V{G}" fill="none" stroke="{DIM}" stroke-width="2.2" stroke-linejoin="round"/>'
halls = [('QUALITY', TEAL, [('More than 300 rules', 'loaded by surface, at the moment of need'),
                            ('Checks inside the work', 'before a write, after it, at end of turn'),
                            ('Judges and a simulated student', 'another model reads; an agent runs it all')]),
         ('INSIGHT', RUST, [('Continuous research', 'what is new, tested against evidence'),
                            ('A strategy for each training', 'the real storyline, the hidden big points'),
                            ('Frame, point of view, stance', 'judged on every training, like the rules')]),
         ('AMPLIFICATION', INK, [('His calls on real text', 'kept as taste notes, the newest first'),
                                 ('The gate', 'he decides the text a student will read'),
                                 ('One improvement every session', 'written back as a rule or a measure')])]
for i, (name, col, items) in enumerate(halls):
    x = 75 + i * 290
    b += f'<rect x="{x}" y="212" width="270" height="214" rx="8" fill="{BG}" stroke="{col}" stroke-width="2.4"/>'
    b += mono(x + 135, 241, name, 13, INK, ls=3)
    b += f'<path d="M{x+16} 254 H{x+254}" stroke="{col}" stroke-width="1.2"/>'
    for j, (h, l) in enumerate(items):
        b += item(x + 18, 280 + j * 50, h, l)
# foundation
b += f'<rect x="75" y="436" width="850" height="42" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>'
b += mono(95, 461, 'CONTEXT AT THE MOMENT OF NEED', 10, INK, ls=1.8, anchor='start')
b += t(905, 461, 'session start · every prompt · every write · end of turn', size=11, fill=MUTE, anchor='end')
b += f'<rect x="75" y="486" width="850" height="42" rx="5" fill="{BG}" stroke="{DIM}" stroke-width="1.8"/>'
b += mono(95, 511, 'THE FLOOR', 10, INK, ls=1.8, anchor='start')
b += t(905, 511, 'an agent of the Claude Code class · one orchestrator, parallel workers · public work, private rules', size=11, fill=MUTE, anchor='end')
# scale follows
b += path('M930 320 H997', DIM, 2.2)
b += mono(1075, 246, 'FROM THAT FOLLOWS', 9, MUTE, ls=1.6, weight=400)
b += box(1000, 262, 150, 116, 'SCALE', ['200 trained', 'a second factory', 'at a customer'], col=DIM)
fb = frame(620, 'Prototype B. The factory drawn as a building in cross-section with three halls. The quality hall holds more than 300 rules loaded by surface, checks inside the work, judges and a simulated student. The insight hall holds continuous research, a strategy for each training, and frame, point of view and stance, judged. The amplification hall holds his calls on real text, the gate where he decides what a student will read, and one improvement written back every session. Under the halls: context at the moment of need, and the floor, an agent of the Claude Code class. Outside the wall, scale follows: 200 trained and a second factory at a customer.',
           'THE ANATOMY OF THE FACTORY · PROTO B', 'Three halls, one floor', 'what the factory is built to create · and what only follows from it',
           'A factory to create quality, insight and amplification. From that follows scale only.', 'PROTO B', b)

# ---------------------------------------------------------------- Proto C: the loop that compounds
b = ''
cx, cy = 470, 335
for i, r in enumerate((60, 69, 78, 87)):
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TEAL}" stroke-width="{1.2 + i * 0.4:.1f}" opacity="{0.5 + i * 0.16:.2f}"/>'
b += mono(cx, cy - 20, 'RULES', 11, INK, ls=1.8)
b += mono(cx, cy - 4, 'AND TASTE', 11, INK, ls=1.8)
b += t(cx, cy + 16, 'April: none', size=10.5, fill=DIM)
b += t(cx, cy + 31, 'December: 300+', size=10.5, fill=DIM)
b += box(350, 138, 240, 74, '1 · LOAD', ['strategy, rules, taste, research', 'only what this work needs'], col=TEAL)
b += box(620, 298, 240, 74, '2 · WORK', ['a model writes one part', 'checks fire inside the work'], col=RUST)
b += box(350, 458, 240, 74, '3 · JUDGE', ['another model, a simulated student', 'Antti, for the calls only he can make'], col=RUST)
b += box(80, 298, 240, 74, '4 · WRITE BACK', ['one improvement every session', '475 lessons so far'], col=TEAL)
b += path('M590 175 Q740 175 740 295', TEAL, 2.2)
b += path('M740 372 Q740 495 593 495', RUST, 2.2)
b += path('M350 495 Q200 495 200 375', RUST, 2.2)
b += path('M200 298 Q200 175 347 175', TEAL, 2.2)
b += path(f'M320 {cy} H{cx-90}', TEAL, 2.0)
b += path(f'M{cx} {cy-87} V215', TEAL, 2.0)
# what it creates
b += mono(1040, 152, 'WHAT IT CREATES', 9.5, MUTE, ls=1.8, weight=400)
outs = [('QUALITY', 'correct details, in every file'), ('INSIGHT', 'a point of view of its own'), ('AMPLIFICATION', 'his taste, in all it makes')]
b += path('M860 324 H900', DIM, 2.0, arrow=False) + path('M900 196 V324', DIM, 2.0, arrow=False)
for i, (a, s) in enumerate(outs):
    y = 168 + i * 64
    b += box(930, y, 220, 56, a, [s], col=INK)
    b += path(f'M900 {y+28} H927', DIM, 2.0)
b += path('M1040 352 V411', DIM, 2.0)
b += mono(1092, 386, 'ONLY THEN', 9, MUTE, ls=1.4, weight=400)
b += box(930, 414, 220, 70, 'SCALE', ['200 trained', 'a second factory at a customer'], col=DIM)
fc = frame(640, 'Prototype C. The factory drawn as a loop around a growing core. Four steps go around: load only what this work needs from strategy, rules, taste and research; a model writes one part while checks fire inside the work; another model, a simulated student and Antti judge it; one improvement is written back every session as a rule, a taste note or a measure. The core, rules and taste, grew from none in April to more than 300 in December. The loop creates quality, insight and amplification. Only then scale: 200 trained and a second factory at a customer.',
           'THE ANATOMY OF THE FACTORY · PROTO C', 'A loop around what the factory knows', 'every session loads from the core and writes back to it',
           'Not a conveyor belt. Every turn leaves the factory knowing more.', 'PROTO C', b)

out = {}
for k, f in (('a', fa), ('b', fb), ('c', fc)):
    out[k] = '        ' + f.replace('\n', '\n        ') + '\n'
    open(os.path.join(HERE, 'figures', f'proto-{k}.html'), 'w').write(out[k])
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(out['a'] + out['b'] + out['c'])
open('/tmp/protos-test.html', 'w').write('<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Roboto+Slab&family=Inter:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + ''.join(out.values()) + '</div></body></html>')
print('ok')
