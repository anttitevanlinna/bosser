#!/usr/bin/env python3
"""Figure 1 redrawn as a factory (Antti: 'anatomy of the factory, as drawn as factory').
Reuses the helpers at the top of generate-figures.py. Writes figures/fig1.html."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])

b = ''
GROUND = 430
# ground and building: sawtooth roof, chimney
b += f'<path d="M24 {GROUND} H1176" stroke="{MUTE}" stroke-width="1.6" fill="none"/>'
roof = 'M60 430 V190 '
x = 60
while x < 1000:
    roof += f'V150 L{x+190} 190 '
    x += 190
roof += f'V{GROUND}'
b += f'<path d="{roof}" fill="none" stroke="{DIM}" stroke-width="2.2" stroke-linejoin="round"/>'
b += f'<rect x="905" y="96" width="34" height="78" fill="{BG}" stroke="{DIM}" stroke-width="2.2"/>'
b += f'<circle cx="930" cy="80" r="7" fill="none" stroke="{MUTE}" stroke-width="1.4"/><circle cx="946" cy="64" r="10" fill="none" stroke="{MUTE}" stroke-width="1.4"/>'
# rules pipe overhead, loaded at every station
b += f'<path d="M36 232 H905" stroke="{TEAL}" stroke-width="2.4" fill="none"/>'
b += mono(480, 218, 'THE RULES · 300+ · LOADED AT EVERY STATION', 9.5, TEAL, ls=1.6, weight=400, halo=True)
# conveyor
b += f'<path d="M78 {GROUND-46} H1010" stroke="{DIM}" stroke-width="2.2" fill="none"/>'
for cx in range(96, 1000, 36):
    b += f'<circle cx="{cx}" cy="{GROUND-38}" r="5" fill="{BG}" stroke="{MUTE}" stroke-width="1.3"/>'
b += f'<path d="M78 {GROUND-30} H1010" stroke="{MUTE}" stroke-width="1.3" fill="none"/>'
for lx in (120, 400, 680, 960):
    b += f'<path d="M{lx} {GROUND-30} V{GROUND}" stroke="{MUTE}" stroke-width="1.3"/>'
# stations
xs = [92, 277, 462, 647, 832]; w = 150; h = 106; y = GROUND - 46 - h - 2
steps = [('STRATEGY', ['the real storyline']), ('TITLES', ['read cold, they', 'tell the story']), ('WRITING', ['lectures · exercises', 'slides · prompts']),
         ('JUDGES', ['another model', 'reads every file']), ('STUDENT RUN', ['an agent takes', 'the whole training'])]
for i, (sx, (ti, li)) in enumerate(zip(xs, steps)):
    col = TEAL if i < 3 else RUST
    b += box(sx, y, w, h, ti, li, col=col)
    b += mono(sx + 16, y + 18, f'0{i+1}', 9, MUTE, ls=1.5, weight=400, anchor='start')
    b += path(f'M{sx+w/2} 233 V{y-3}', TEAL, 1.8)
    if i < 4:
        b += path(f'M{sx+w} {y+h/2} H{xs[i+1]-3}', col if i != 2 else RUST)
        b += f'<rect x="{sx+w+17.5-(10+i*3)/2}" y="{GROUND-61}" width="{10+i*3}" height="{14}" fill="{BG}" stroke="{RUST}" stroke-width="1.6"/>'
# in
# out to the room
b += path(f'M{xs[4]+w} {y+h/2} H1037', RUST)
b += box(1040, y + 8, 124, 90, 'THE ROOM', ['real learners', '200 trained'], col=RUST)
# way back: what went wrong returns as rules and taste, up into the rules pipe
b += path(f'M1102 {y+98} V490 H724', RUST, 2.2)
b += box(444, 460, 280, 60, 'RULES AND TASTE', ['what the factory now knows'], col=TEAL)
b += mono(912, 480, 'WHAT WENT WRONG', 9, RUST, ls=1.2, weight=400, halo=True)
b += path('M444 490 H36 V235', TEAL, 2.2, arrow=False)
b += mono(240, 480, 'THE NEXT RUN STARTS BETTER', 9, TEAL, ls=1.2, weight=400, halo=True)
# brackets on the roofline
b += mono(346, 142, 'DECIDE, THEN WRITE', 9.5, DIM, ls=2.2, weight=400)
b += mono(760, 142, 'CHECK, THEN SHIP', 9.5, DIM, ls=2.2, weight=400)

f1 = frame(600, 'The anatomy of the factory, drawn as a factory building. One conveyor runs through five stations: strategy, titles, writing, judges, student run. The first three decide and write, the last two check. A pipe overhead loads more than 300 rules at every station. The finished training leaves for the room with real learners, 200 trained. What went wrong there comes back under the floor as rules and taste and feeds the rules pipe for the next run.',
           'THE ANATOMY OF THE FACTORY', 'From strategy to a tested training', 'five stations on one line · the rules loaded at every station · one way back',
           'So where does the control live?', 'FIGURE 1', b)
f1 = '        ' + f1.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(f1)
open('/tmp/fig1-test.html', 'w').write('<html><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + f1 + '</div></body></html>')
print('ok')
