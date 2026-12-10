#!/usr/bin/env python3
"""Round five of Figure 1 (Antti, 2026-12-05: 'add clearer feedback loop (one could be enough) ...
flywheel picture strategy, flywheel, scale is clearer in -> graph -> scale concept. So put the two together.').
Proto K: F's shape (strategy lines converge, scale fans out) with the graph of loops in the middle and one feedback loop.
Writes figures/proto-k.html and figures/fig1.html (K only)."""
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])
g = {'__file__': os.path.join(HERE, 'figure_graph.py')}
exec(open(os.path.join(HERE, "figure_graph.py")).read().split("random.seed(5)")[0], g)
pol, arc_d, edge, loop_node, RIM = g['pol'], g['arc_d'], g['edge'], g['loop_node'], g['RIM']

random.seed(3)
b = ''
CY = 340
b += mono(48, 190, 'STRATEGY', 13, INK, ls=3, anchor='start')
b += mono(1152, 190, 'SCALE', 13, INK, ls=3, anchor='end')
# strategy: three lines become one
for y, s in ((240, 'THE REAL STORYLINE'), (340, 'WHO “US” IS'), (440, 'THE STANCE ON THE FUTURE')):
    b += mono(48, y + 18 if y > CY else y - 10, s, 9.5, DIM, ls=1.6, weight=400, anchor='start')
    d = f'M48 {y} H140 C214 {y} 214 {CY} 268 {CY}' if y != CY else f'M48 {y} H268'
    b += path(d, TEAL, 2.0, arrow=False)
entry = (276, CY); hub = (388, CY); research = (316, 228)
parts = [(516, 204), (566, 252), (522, 302), (580, 344), (528, 388), (574, 436), (520, 484), (620, 216), (622, 466)]
judges = [(692, 216), (720, 272), (720, 408), (692, 464)]
antti = (708, CY); exit_ = (796, CY)
# edges
for j in (0, 2, 4, 6):
    b += edge(entry, parts[j], TEAL, 1.3, 0.55)
for j in (0, 7):
    b += edge(research, parts[j], RUST, 1.2, 0.55)
b += edge(research, (hub[0] - 20, hub[1] - 38), RUST, 1.2, 0.6)
for p in parts:
    b += edge((hub[0] + 30, hub[1]), p, TEAL, 1.6, 0.8)
    for j in random.sample(range(4), 2):
        b += edge(p, judges[j], RUST, 1.0, 0.5)
for j in (1, 3, 5):
    b += edge(parts[j], antti, RUST, 1.0, 0.5)
for q in judges:
    b += edge(q, (exit_[0] - 30, exit_[1]), DIM, 1.3, 0.7)
b += edge(antti, (exit_[0] - 32, exit_[1]), DIM, 1.3, 0.7)
b += f'<path d="M268 {CY} H{hub[0]-48}" stroke="{TEAL}" stroke-width="4.5" fill="none" marker-end="url(#a-teal)"/>'
# the one feedback loop, through Antti
AN = (542, 152)
b += f'<path d="M{judges[0][0]+2} {judges[0][1]-11} C{judges[0][0]+2} 168 636 {AN[1]} {AN[0]+17} {AN[1]}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
b += f'<path d="M{AN[0]-14} {AN[1]} C446 {AN[1]} {hub[0]} 176 {hub[0]} {hub[1]-49}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
b += f'<circle cx="{AN[0]}" cy="{AN[1]}" r="13" fill="{INK}"/>'
b += mono(AN[0], AN[1] - 22, 'ME', 10, INK, ls=2)
b += t(AN[0], AN[1] + 30, 'I sample, I make the calls', size=10.5, fill=DIM, halo=True)
b += mono(666, 150, 'WHAT WAS FOUND', 9.5, RUST, ls=1.6, anchor='start', halo=True)
b += mono(428, 150, 'WRITTEN BACK', 9.5, RUST, ls=1.6, anchor='end', halo=True)
b += t(428, 166, 'one improvement every session', size=10.5, fill=DIM, anchor='end', halo=True)
# nodes
b += f'<circle cx="{entry[0]}" cy="{entry[1]}" r="8" fill="{TEAL}"/>'
b += f'<circle cx="{research[0]}" cy="{research[1]}" r="8" fill="{RUST}"/>' + mono(research[0] - 14, research[1] + 4, 'RESEARCH', 9, RUST, ls=1.4, anchor='end', halo=True)
b += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="44" fill="{RIM}" stroke="{INK}" stroke-width="2.8"/>'
b += mono(hub[0], hub[1] - 10, 'RULES', 10, INK, ls=1.6) + mono(hub[0], hub[1] + 4, 'AND TASTE', 10, INK, ls=1.6) + t(hub[0], hub[1] + 22, '400+', SLAB, 13, INK)
b += t(hub[0], hub[1] + 62, 'one node,', size=10.5, fill=DIM, halo=True) + t(hub[0], hub[1] + 76, 'an edge to every part', size=10.5, fill=DIM, halo=True)
for x, y in parts:
    b += loop_node(x, y, 10, DIM)
for x, y in judges:
    b += loop_node(x, y, 8, RUST, 1.6)
b += loop_node(antti[0], antti[1], 8, RUST, 1.6)
b += f'<circle cx="{exit_[0]}" cy="{exit_[1]}" r="32" fill="{RIM}" stroke="{INK}" stroke-width="2.8"/>'
b += mono(exit_[0], exit_[1] - 2, 'MODULE', 9.5, INK, ls=1.5) + mono(exit_[0], exit_[1] + 12, 'LIBRARY', 9.5, INK, ls=1.5)
b += loop_node(58, 512, 10, DIM) + t(76, 516, 'a part: a loop of its own', size=10.5, fill=DIM, anchor='start')
b += loop_node(58, 540, 8, RUST, 1.6) + t(76, 544, 'a judge: another model', size=10.5, fill=DIM, anchor='start')
# the second loop, without him: LLM self-correction
SC = (606, 530)
b += f'<path d="M{judges[3][0]+2} {judges[3][1]+11} C{judges[3][0]+2} 514 666 {SC[1]} {SC[0]+17} {SC[1]}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
b += f'<path d="M{SC[0]-14} {SC[1]} C556 {SC[1]} {parts[6][0]} 526 {parts[6][0]} {parts[6][1]+15}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
b += loop_node(SC[0], SC[1], 13, RUST, 2.4)
b += mono(SC[0], SC[1] + 34, 'LLM SELF-CORRECTION', 10, RUST, ls=2, halo=True)
b += t(SC[0], SC[1] + 50, 'another model flags it, it gets removed or corrected', size=10.5, fill=DIM, halo=True)
# what comes out, and only then scale
b += f'<path d="M{exit_[0]+32} {CY} H944" stroke="{INK}" stroke-width="4.5" fill="none"/>'
for i, s in enumerate(('QUALITY', 'INSIGHT', 'AMPLIFICATION')):
    b += mono(838, CY - 54 + i * 17, s, 10.5, RED, ls=2, anchor='start')
b += t(838, CY + 22, 'what the graph creates', size=10.5, fill=MUTE, anchor='start')
for y, s in ((240, 'Agentic Engineering 101'), (290, 'Agents 101'), (340, '200 people trained'), (390, 'a second factory'), (440, None)):
    d = f'M944 {CY} C990 {CY} 990 {y} 1024 {y}' if y != CY else f'M944 {CY} H1024'
    b += path(d, DIM, 2.0)
    if s:
        b += t(1034, y + 4, s, size=11, fill=INK, anchor='start')
b += mono(992, 480, 'ONLY THEN', 9.5, MUTE, ls=2, weight=400)

fk = frame(700, 'Figure 1. Read left to right. Three strategy lines, the real storyline, who us is and the stance on the future, become one and enter the factory. The factory is a graph: one large shared node, rules and taste, more than 400, has an edge to every part. Every part is a small loop of its own and is read by several judges. One bold arrow runs back from the judges, through me, I sample and make the calls, into rules and taste: what was found is written back, one improvement every session. A second, smaller bold arrow runs below, from the judges straight back to the parts: LLM self-correction, another model flags it and it gets removed or corrected. Everything converges in the module library. One thick line leaves it carrying what it creates: quality, insight and amplification. Only then it fans out into scale: Agentic Engineering 101, Agents 101, 200 people trained, a second factory, and one arrow left open.',
           'THE ANATOMY OF THE FACTORY', 'Strategy in. A graph of loops. Scale out.', 'the loop inside a node finds its own way · the control lives on the edges · two loops feed back, one of them through me',
           'A factory to create quality, insight and amplification. From that follows scale only.', 'FIGURE 1', b)
out = '        ' + fk.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'proto-k.html'), 'w').write(out)
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(out)
open('/tmp/protos-test.html', 'w').write('<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Roboto+Slab&family=Inter:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + out + '</div></body></html>')
print('ok')
