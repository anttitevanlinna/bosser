#!/usr/bin/env python3
"""Round four of Figure 1 (Antti, 2026-12-05: 'F is best. But kind of too linearly. Maybe "graph
engineering" instead of loop engineering.'). Proto J: the factory as a graph of loops.
Writes figures/proto-j.html and figures/fig1.html (J, then F for comparison)."""
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])
RIM = '#e2d6b8'


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def arc_d(cx, cy, r, a0, a1):
    x0, y0 = pol(cx, cy, r, a0); x1, y1 = pol(cx, cy, r, a1)
    return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if abs(a1-a0) > 180 else 0} {1 if a1 > a0 else 0} {x1:.1f} {y1:.1f}'


def edge(p, q, col, sw=1.2, op=0.6, dash=None):
    (x0, y0), (x1, y1) = p, q
    dx = (x1 - x0) * 0.5
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M{x0} {y0} C{x0+dx:.0f} {y0} {x1-dx:.0f} {y1} {x1} {y1}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="{op}"{ds}/>'


def loop_node(x, y, r, col, sw=1.8):
    """A node is a small loop: the model inside it finds its own path."""
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BG}" stroke="{col}" stroke-width="{sw}"/>'
    o += f'<path d="{arc_d(x, y, r * 0.5, -150, 110)}" fill="none" stroke="{col}" stroke-width="1.2"/>'
    ax, ay = pol(x, y, r * 0.5, 110)
    o += f'<path d="M{ax-3.2:.1f} {ay-3.4:.1f} L{ax:.1f} {ay:.1f} L{ax+4.2:.1f} {ay-1.6:.1f}" fill="none" stroke="{col}" stroke-width="1.2"/>'
    return o


random.seed(5)
b = ''
b += mono(48, 150, 'STRATEGY', 13, INK, ls=3, anchor='start')
b += mono(1152, 150, 'SCALE', 13, INK, ls=3, anchor='end')
strat = [(64, 250, 'THE REAL STORYLINE'), (64, 340, 'WHO “US” IS'), (64, 430, 'THE STANCE ON THE FUTURE')]
research = (206, 196)
rules, taste = (330, 268), (330, 418)
parts = [(500, 204), (544, 262), (506, 322), (562, 372), (512, 432), (556, 492), (612, 226), (624, 312), (616, 442)]
judges = [(752, 208), (786, 252), (752, 296), (786, 402), (752, 446), (786, 490)]
antti = (770, 348)
trainings = [(930, 222), (930, 292), (930, 362), (930, 432), (930, 502)]
people = (1046, 262); second = (1092, 446)

# edges first
for i, (x, y, _) in enumerate(strat):
    for j in random.sample(range(9), 3):
        b += edge((x, y), parts[j], TEAL, 1.3, 0.55)
    b += edge((x, y), rules if i < 2 else taste, TEAL, 1.3, 0.55)
for j in (0, 6, 2):
    b += edge(research, parts[j], RUST, 1.2, 0.55)
b += edge(research, rules, RUST, 1.2, 0.55)
for p in parts:
    b += edge(rules, p, TEAL, 1.5, 0.75)
    b += edge(taste, p, RED, 1.5, 0.75)
    for j in random.sample(range(6), 2):
        b += edge(p, judges[j], RUST, 1.0, 0.45)
    for j in random.sample(range(5), random.choice((1, 2, 2, 3))):
        b += edge(p, trainings[j], DIM, 1.0, 0.4)
for tr in trainings:
    b += edge(tr, people, DIM, 1.3, 0.7)
for tr in trainings[3:]:
    b += edge(tr, (second[0] - 52, second[1]), DIM, 1.3, 0.7, dash='4 4')
# what is written back: the cycles of the graph
b += path(f'M{judges[0][0]} {judges[0][1]-8} C690 166 450 166 {rules[0]+22} {rules[1]-20}', RUST, 1.8, dash='5 4')
b += path(f'M{judges[5][0]} {judges[5][1]+8} C700 580 440 580 {taste[0]+20} {taste[1]+24}', RUST, 1.8, dash='5 4')
b += path(f'M{antti[0]-14} {antti[1]+3} L{taste[0]+30} {taste[1]-8}', INK, 1.8, dash='5 4')
b += mono(560, 571, 'WRITTEN BACK', 9, RUST, ls=1.6, weight=400, halo=True)
# nodes
for x, y, s in strat:
    b += f'<circle cx="{x}" cy="{y}" r="8" fill="{TEAL}"/>'
    b += mono(48, y - 17, s, 9.5, TEAL, ls=1.5, anchor='start', halo=True)
b += f'<circle cx="{research[0]}" cy="{research[1]}" r="10" fill="{RUST}"/>' + mono(research[0], research[1] - 18, 'RESEARCH', 9.5, RUST, ls=1.5, halo=True)
for (x, y), s in ((rules, 'RULES'), (taste, 'TASTE')):
    b += f'<circle cx="{x}" cy="{y}" r="30" fill="{RIM}" stroke="{INK}" stroke-width="2.6"/>' + mono(x, y + 4, s, 10, INK, ls=1.6)
for x, y in parts:
    b += loop_node(x, y, 10, DIM)
for x, y in judges:
    b += loop_node(x, y, 8, RUST, 1.6)
b += f'<circle cx="{antti[0]}" cy="{antti[1]}" r="14" fill="{INK}"/>' + mono(antti[0] + 22, antti[1] + 4, 'ANTTI', 9.5, INK, ls=1.5, anchor='start', halo=True)
for x, y in trainings:
    b += f'<circle cx="{x}" cy="{y}" r="11" fill="{BG}" stroke="{TEAL}" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="4" fill="{TEAL}"/>'
# column names
b += mono(560, 150, 'THE PARTS', 9.5, MUTE, ls=1.8, weight=400) + mono(770, 150, 'THE JUDGES', 9.5, MUTE, ls=1.8, weight=400) + mono(930, 150, 'TRAININGS', 9.5, MUTE, ls=1.8, weight=400)
# what the graph creates, where it happens
b += mono(170, 498, 'INSIGHT', 10.5, RED, ls=2, halo=True) + t(170, 514, 'chosen before anything is written', size=10.5, fill=DIM, halo=True)
b += mono(330, 472, 'AMPLIFICATION', 10.5, RED, ls=2, halo=True) + t(330, 488, 'one node, an edge to every part', size=10.5, fill=DIM, halo=True)
b += mono(858, 548, 'QUALITY', 10.5, RED, ls=2, halo=True) + t(858, 564, 'every part, several judges', size=10.5, fill=DIM, halo=True)
# scale: people, and the graph itself copied
for i in range(8):
    for j in range(5):
        b += f'<circle cx="{1056 + i * 11}" cy="{240 + j * 11}" r="2.8" fill="{RUST}"/>'
b += mono(1096, 222, '200 PEOPLE TRAINED', 9.5, INK, ls=1.3)
b += f'<circle cx="{second[0]}" cy="{second[1]}" r="52" fill="{BG}" stroke="{DIM}" stroke-width="1.6" stroke-dasharray="4 4"/>'
mini = [(-30, -12), (-30, 16), (-4, -26), (0, 0), (-2, 26), (28, -14), (28, 14)]
for a, c in ((0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 5), (3, 5), (3, 6), (4, 6)):
    b += f'<path d="M{second[0]+mini[a][0]} {second[1]+mini[a][1]} L{second[0]+mini[c][0]} {second[1]+mini[c][1]}" stroke="{DIM}" stroke-width="1" opacity="0.7"/>'
for i, (dx, dy) in enumerate(mini):
    b += f'<circle cx="{second[0]+dx}" cy="{second[1]+dy}" r="{5.5 if i < 2 else 3.6}" fill="{RIM if i < 2 else BG}" stroke="{INK if i < 2 else TEAL}" stroke-width="1.5"/>'
b += mono(second[0], second[1] + 72, 'A SECOND FACTORY', 9.5, INK, ls=1.3) + t(second[0], second[1] + 88, 'the graph itself, copied', size=10.5, fill=DIM)

fj = frame(680, 'Prototype J. The factory drawn as a graph, read left to right. On the left, three strategy nodes, the real storyline, who us is, the stance on the future, and a research node. Two large hub nodes, rules and taste, each have an edge to every part. Every part is a small loop of its own. Each part connects to several judges and to one or more trainings. Dashed edges run back from the judges and from Antti to rules and taste: what was found is written back. Insight is created where strategy and research choose what goes in, amplification where one taste node reaches every part, quality where every part meets several judges. On the right, scale: 200 people trained, and a second factory, the graph itself copied.',
           'THE ANATOMY OF THE FACTORY · PROTO J', 'A graph of loops', 'every node is a loop the model runs its own way · the edges are engineered · the shared nodes carry everything',
           'The loop inside a node finds its own way. The control lives on the edges.', 'PROTO J', b)
out = '        ' + fj.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'proto-j.html'), 'w').write(out)
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(out + open(os.path.join(HERE, 'figures', 'proto-f.html')).read())
open('/tmp/protos-test.html', 'w').write('<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Roboto+Slab&family=Inter:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + out + '</div></body></html>')
print('ok')
