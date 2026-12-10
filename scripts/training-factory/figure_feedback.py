#!/usr/bin/env python3
"""Redraw of Figure 1 with the feedback aspect (Antti, 2026-12-08: 'not pyramid. it is feedback per type of
fail mode and feedbacks to find the core. Catch is per type. IMHO aligns with factory = graph picture. Could be
an overlay or redraw with that aspect captured.').
Proto L: K's shape (strategy in, graph, module library, scale out). The judges become five typed catch loops,
each back to the part that failed; what they all miss comes back through him; a second feedback, in the
strategy colour, reads what came out and goes back to strategy and taste.
Antti, 2026-12-08 17:08: "I wanted 2 pictures fo the graph factory. one without the ckecks. Second with the
checks." So the same graph is drawn twice, same positions: build(False) writes figures/graph-plain.html
(Figure 1, no checks), build(True) writes figures/proto-l.html (Figure 2, with the checks)."""
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])
g = {'__file__': os.path.join(HERE, 'figure_graph.py')}
exec(open(os.path.join(HERE, "figure_graph.py")).read().split("random.seed(5)")[0], g)
edge, loop_node, RIM = g['edge'], g['loop_node'], g['RIM']

def build(checks):
    H = 770 if checks else 640
    CY = 356
    b = ''
    b += mono(48, 196, 'STRATEGY', 13, INK, ls=3, anchor='start')
    b += mono(1152, 196, 'SCALE', 13, INK, ls=3, anchor='end')
    for y, s in ((256, 'THE REAL STORYLINE'), (356, 'WHO “US” IS'), (456, 'THE STANCE ON THE FUTURE')):
        b += mono(48, y + 18 if y > 400 else y - 10, s, 9.5, DIM, ls=1.6, weight=400, anchor='start')
        d = f'M48 {y} H104 C176 {y} 176 {CY} 228 {CY}' if y != CY else f'M48 {y} H228'
        b += path(d, TEAL, 2.0, arrow=False)
    entry = (236, CY); hub = (348, CY); research = (276, 244)
    parts = [(462, 232), (504, 282), (462, 332), (506, 380), (462, 428), (504, 478)]
    X0, X1, RY = 560, 722, 23
    catches = [
        (232, 'A WRONG WORD', 'search and auto-fix'),
        (294, 'A BROKEN RULE', 'a judge per kind of text'),
        (356, 'A PROMPT THAT FAILS', 'a real agent session'),
        (418, 'A BROKEN HANDOVER', 'a judge between modules'),
        (480, 'A LOST LEARNER', 'simulated students'),
    ]
    exit_ = (808, CY)

    # thin edges: strategy and research into parts, hub to every part
    for j in (0, 2, 4):
        b += edge(entry, parts[j], TEAL, 1.2, 0.45)
    for j in (0, 1):
        b += edge(research, parts[j], RUST, 1.1, 0.5)
    b += edge(research, (hub[0] - 20, hub[1] - 38), RUST, 1.2, 0.6)
    for p in parts:
        b += edge((hub[0] + 30, hub[1]), p, TEAL, 1.6, 0.8)
    if checks:
        # parts into the catch loops, loops into the library
        for i, p in enumerate(parts):
            for k in sorted(set((max(0, i - 1), min(4, i)))):
                b += edge((p[0] + 10, p[1]), (X0, catches[k][0]), DIM, 1.0, 0.55)
        for cy, _, _ in catches:
            b += edge((X1, cy), (exit_[0] - 31, exit_[1]), DIM, 1.2, 0.6)
    else:
        # no checks: every part goes straight into the library
        for p in parts:
            b += edge((p[0] + 10, p[1]), (exit_[0] - 31, exit_[1]), DIM, 1.4, 0.7)
        b += t(650, 520, 'what the model writes goes straight into the library', size=10.5, fill=DIM, halo=True)
    b += f'<path d="M228 {CY} H{hub[0]-48}" stroke="{TEAL}" stroke-width="4.5" fill="none" marker-end="url(#a-teal)"/>'

    if checks:
        # five catch loops, one per type of failure: out along the top, back along the bottom
        b += mono(X1 - 8, 196, 'FEEDBACK PER TYPE OF FAILURE', 10, RUST, ls=2, anchor='end', halo=True)
        for cy, kind, who in catches:
            xa, xb = X0 + RY, X1 - RY
            b += f'<path d="M{xa} {cy-RY} H{xb} A{RY} {RY} 0 0 1 {xb} {cy+RY} H{xa+34}" fill="{BG}" stroke="{RUST}" stroke-width="3" marker-end="url(#a-rust)"/>'
            b += f'<path d="M{xa+34} {cy+RY} H{xa} A{RY} {RY} 0 0 1 {xa} {cy-RY}" fill="none" stroke="{RUST}" stroke-width="3"/>'
            b += mono((X0 + X1) / 2, cy - 3, kind, 9, INK, ls=1.2)
            b += t((X0 + X1) / 2, cy + 12, who, size=10.5, fill=DIM)
        b += t(X0 - 6, 520, 'back to the part that failed', size=10.5, fill=DIM, anchor='end', halo=True)

        # what all of them miss: through me, into rules and taste
        AN = (548, 150)
        b += f'<path d="M{exit_[0]} {exit_[1]-33} C{exit_[0]} 190 700 {AN[1]} {AN[0]+17} {AN[1]}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
        b += f'<path d="M{AN[0]-14} {AN[1]} C430 {AN[1]} {hub[0]} 190 {hub[0]} {hub[1]-49}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
        b += f'<circle cx="{AN[0]}" cy="{AN[1]}" r="13" fill="{INK}"/>'
        b += mono(AN[0], AN[1] - 22, 'ME', 10, INK, ls=2)
        b += t(AN[0], AN[1] + 30, 'I sample, I make the calls', size=10.5, fill=DIM, halo=True)
        b += mono(700, 142, 'WHAT ALL OF THEM MISS', 9.5, RUST, ls=1.6, anchor='start', halo=True)
        b += mono(420, 142, 'THE NEXT RULE', 9.5, RUST, ls=1.6, anchor='end', halo=True)

        # feedback to find the core: reads what came out, goes back to strategy and taste
        YB = 596
        b += f'<path d="M{exit_[0]} {exit_[1]+33} C{exit_[0]} 540 780 {YB} 716 {YB} H330 C262 {YB} {entry[0]} 540 {entry[0]} {entry[1]+12}" fill="none" stroke="{TEAL}" stroke-width="3.6" marker-end="url(#a-teal)"/>'
        for x, s in ((690, 'WHAT STUDENTS SAY THEY GOT'), (520, 'SCORES ON THE STORY'), (370, 'MY PICKS')):
            b += f'<circle cx="{x}" cy="{YB}" r="7" fill="{BG}" stroke="{TEAL}" stroke-width="2.4"/>'
            b += mono(x, YB + 24, s, 9, TEAL, ls=1.2, halo=True)
        b += mono(530, YB + 52, 'FEEDBACK TO FIND THE CORE', 10, TEAL, ls=2)
        b += t(530, YB + 68, 'what came out is read again, and the reading goes back to strategy and taste', size=10.5, fill=DIM)

    # nodes
    b += f'<circle cx="{entry[0]}" cy="{entry[1]}" r="8" fill="{TEAL}"/>'
    b += f'<circle cx="{research[0]}" cy="{research[1]}" r="8" fill="{RUST}"/>' + mono(research[0] - 14, research[1] + 4, 'RESEARCH', 9, RUST, ls=1.4, anchor='end', halo=True)
    b += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="44" fill="{RIM}" stroke="{INK}" stroke-width="2.8"/>'
    b += mono(hub[0], hub[1] - 10, 'RULES', 10, INK, ls=1.6) + mono(hub[0], hub[1] + 4, 'AND TASTE', 10, INK, ls=1.6) + t(hub[0], hub[1] + 22, '400+', SLAB, 13, INK)
    b += t(hub[0], hub[1] + 62, 'written with, checked with' if checks else 'written with', size=10.5, fill=DIM, halo=True)
    for x, y in parts:
        b += loop_node(x, y, 10, DIM)
    b += f'<circle cx="{exit_[0]}" cy="{exit_[1]}" r="32" fill="{RIM}" stroke="{INK}" stroke-width="2.8"/>'
    b += mono(exit_[0], exit_[1] - 2, 'MODULE', 9.5, INK, ls=1.5) + mono(exit_[0], exit_[1] + 12, 'LIBRARY', 9.5, INK, ls=1.5)
    b += loop_node(58, 540, 10, DIM) + t(76, 544, 'a part: a loop of its own', size=10.5, fill=DIM, anchor='start')
    if not checks:
        b += mono(484, 196, 'THE PARTS', 10, INK, ls=2, halo=True)
        b += t(484, 212, 'lectures, exercises, slides, prompts', size=10.5, fill=DIM, halo=True)

    # what comes out, and only then scale
    b += f'<path d="M{exit_[0]+32} {CY} H950" stroke="{INK}" stroke-width="4.5" fill="none"/>'
    for i, s in enumerate(('QUALITY', 'INSIGHT', 'AMPLIFICATION')):
        b += mono(850, CY - 54 + i * 17, s, 10.5, RED, ls=2, anchor='start')
    b += t(850, CY + 22, 'what the graph creates', size=10.5, fill=MUTE, anchor='start')
    for y, s in ((256, 'Agentic Engineering 101'), (306, 'Agents 101'), (356, '200 people trained'), (406, 'a second factory'), (456, None)):
        d = f'M950 {CY} C994 {CY} 994 {y} 1026 {y}' if y != CY else f'M950 {CY} H1026'
        b += path(d, DIM, 2.0)
        if s:
            b += t(1036, y + 4, s, size=11, fill=INK, anchor='start')
    b += mono(996, 496, 'ONLY THEN', 9.5, MUTE, ls=2, weight=400)

    if checks:
        fl = frame(H, 'Figure 2, the same graph with the checks. Read left to right. Three strategy lines, the real storyline, who us is and the stance on the future, become one and enter the factory. One large shared node, rules and taste, more than 400, has an edge to every part: the parts are written with the rules and checked with the rules. Between the parts and the module library sit five loops, one per type of failure, each going back to the part that failed: a wrong word is caught by search and auto-fix, a broken rule by a judge per kind of text, a prompt that fails by a real agent session, a broken handover by a judge between modules, a lost learner by simulated students. What all of them miss comes back from the module library through me, I sample and make the calls, and becomes the next rule. A second feedback, drawn in the colour of strategy, reads what came out: what students say they got, scores on the story, my picks. It goes back to strategy and taste, to find the core. One thick line leaves the module library carrying quality, insight and amplification. Only then it fans out into scale: Agentic Engineering 101, Agents 101, 200 people trained, a second factory, and one arrow left open.',
                   'THE SAME FACTORY, WITH THE CHECKS', 'Catch is per type. Feedback finds the core.', 'each type of failure has its own loop back to the part that failed · what all of them miss comes back through me · a second feedback reads what came out',
                   'A factory to create quality, insight and amplification. From that follows scale only.', 'FIGURE 2', b)
        name = 'proto-l.html'
    else:
        fl = frame(H, 'Figure 1, the factory without the checks. Read left to right. Three strategy lines, the real storyline, who us is and the stance on the future, become one and enter the factory. One large shared node, rules and taste, more than 400, has an edge to every part: the parts, lectures, exercises, slides and prompts, are written with the rules. Every part is a small loop of its own. Research feeds the rules and the parts. With no checks drawn, what the model writes goes straight into the module library. One thick line leaves the module library carrying quality, insight and amplification. Only then it fans out into scale: Agentic Engineering 101, Agents 101, 200 people trained, a second factory, and one arrow left open.',
                   'THE ANATOMY OF THE FACTORY', 'My taste, encoded and loaded.', 'strategy comes in · rules and taste sit in the middle, with an edge to every part · everything converges in the module library',
                   'Strategy in, my taste in the middle, the module library where everything converges.', 'FIGURE 1', b)
        name = 'graph-plain.html'
    out = '        ' + fl.replace('\n', '\n        ') + '\n'
    open(os.path.join(HERE, 'figures', name), 'w').write(out)
    open('/tmp/' + name.replace('.html', '-test.html'), 'w').write('<html><head></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + out + '</div></body></html>')


build(False)
build(True)
print('ok')
