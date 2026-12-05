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
    b += mono(48, y - 10, s, 9.5, DIM, ls=1.6, weight=400, anchor='start')
    d = f'M48 {y} H150 C232 {y} 232 {CY} 292 {CY}' if y != CY else f'M48 {y} H292'
    b += path(d, TEAL, 2.0, arrow=False)
entry = (300, CY); hub = (412, CY); research = (340, 228)
parts = [(540, 204), (590, 252), (546, 302), (604, 344), (552, 388), (598, 436), (544, 484), (644, 216), (646, 466)]
judges = [(716, 216), (744, 272), (744, 408), (716, 464)]
antti = (732, CY); exit_ = (814, CY)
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
    b += edge(q, exit_, DIM, 1.3, 0.7)
b += edge(antti, exit_, DIM, 1.3, 0.7)
b += f'<path d="M292 {CY} H{hub[0]-48}" stroke="{TEAL}" stroke-width="4.5" fill="none" marker-end="url(#a-teal)"/>'
# the one feedback loop, through Antti
AN = (566, 152)
b += f'<path d="M{judges[0][0]+2} {judges[0][1]-11} C{judges[0][0]+2} 168 660 {AN[1]} {AN[0]+17} {AN[1]}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
b += f'<path d="M{AN[0]-14} {AN[1]} C470 {AN[1]} {hub[0]} 176 {hub[0]} {hub[1]-49}" fill="none" stroke="{RUST}" stroke-width="3.6" marker-end="url(#a-rust)"/>'
b += f'<circle cx="{AN[0]}" cy="{AN[1]}" r="13" fill="{INK}"/>'
b += mono(AN[0], AN[1] - 22, 'ANTTI', 10, INK, ls=2)
b += t(AN[0], AN[1] + 30, 'samples, makes the calls', size=10.5, fill=DIM, halo=True)
b += mono(690, 150, 'WHAT WAS FOUND', 9.5, RUST, ls=1.6, anchor='start', halo=True)
b += mono(452, 150, 'WRITTEN BACK', 9.5, RUST, ls=1.6, anchor='end', halo=True)
b += t(452, 166, 'one improvement every session', size=10.5, fill=DIM, anchor='end', halo=True)
# nodes
b += f'<circle cx="{entry[0]}" cy="{entry[1]}" r="8" fill="{TEAL}"/>'
b += f'<circle cx="{research[0]}" cy="{research[1]}" r="8" fill="{RUST}"/>' + mono(research[0] - 14, research[1] + 4, 'RESEARCH', 9, RUST, ls=1.4, anchor='end', halo=True)
b += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="44" fill="{RIM}" stroke="{INK}" stroke-width="2.8"/>'
b += mono(hub[0], hub[1] - 10, 'RULES', 10, INK, ls=1.6) + mono(hub[0], hub[1] + 4, 'AND TASTE', 10, INK, ls=1.6) + t(hub[0], hub[1] + 22, '300+', SLAB, 13, INK)
b += t(hub[0], hub[1] + 62, 'one node,', size=10.5, fill=DIM, halo=True) + t(hub[0], hub[1] + 76, 'an edge to every part', size=10.5, fill=DIM, halo=True)
for x, y in parts:
    b += loop_node(x, y, 10, DIM)
for x, y in judges:
    b += loop_node(x, y, 8, RUST, 1.6)
b += loop_node(antti[0], antti[1], 8, RUST, 1.6)
b += f'<circle cx="{exit_[0]}" cy="{exit_[1]}" r="8" fill="{INK}"/>'
b += mono(594, 520, 'THE PARTS', 9.5, MUTE, ls=1.8, weight=400) + t(594, 536, 'each one a loop of its own', size=10.5, fill=DIM)
b += mono(732, 520, 'THE JUDGES', 9.5, MUTE, ls=1.8, weight=400) + t(732, 536, 'every part, several checks', size=10.5, fill=DIM)
# what comes out, and only then scale
b += f'<path d="M{exit_[0]} {CY} H936" stroke="{INK}" stroke-width="4.5" fill="none"/>'
for i, s in enumerate(('QUALITY', 'INSIGHT', 'AMPLIFICATION')):
    b += mono(830, CY - 54 + i * 17, s, 10.5, RED, ls=2, anchor='start')
b += t(830, CY + 22, 'what the graph creates', size=10.5, fill=MUTE, anchor='start')
for y, s in ((240, None), (290, '200 people trained'), (340, None), (390, 'a second factory'), (440, None)):
    d = f'M936 {CY} C990 {CY} 990 {y} 1034 {y}' if y != CY else f'M936 {CY} H1034'
    b += path(d, DIM, 2.0)
    if s:
        b += t(1044, y + 4, s, size=11, fill=INK, anchor='start')
b += mono(986, 480, 'ONLY THEN', 9.5, MUTE, ls=2, weight=400)

fk = frame(660, 'Prototype K. Read left to right. Three strategy lines, the real storyline, who us is and the stance on the future, become one and enter the factory. The factory is a graph: one large shared node, rules and taste, more than 300, has an edge to every part. Every part is a small loop of its own and is read by several judges. One bold arrow runs back from the judges, through Antti, who samples and makes the calls, into rules and taste: what was found is written back, one improvement every session. One thick line leaves the graph carrying what it creates: quality, insight and amplification. Only then it fans out into scale: 200 people trained and a second factory.',
           'THE ANATOMY OF THE FACTORY · PROTO K', 'Strategy in. A graph of loops. Scale out.', 'the loop inside a node finds its own way · the control lives on the edges · one loop feeds the shared node',
           'A factory to create quality, insight and amplification. From that follows scale only.', 'PROTO K', b)
out = '        ' + fk.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'proto-k.html'), 'w').write(out)
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(out)
open('/tmp/protos-test.html', 'w').write('<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Roboto+Slab&family=Inter:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + out + '</div></body></html>')
print('ok')
