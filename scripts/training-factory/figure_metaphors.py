#!/usr/bin/env python3
"""Round three of Figure 1 (Antti, 2026-12-05: '3 more with wholly new metaphor / visual idea.
Tell the concept really visually'). G the signal, H the loom and the red yarn, I the tree.
Writes figures/proto-g.html, proto-h.html, proto-i.html, then figures/fig1.html = protos d to i."""
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])
RIM = '#e2d6b8'; GREY = '#a89c84'


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def arc_d(cx, cy, r, a0, a1):
    x0, y0 = pol(cx, cy, r, a0); x1, y1 = pol(cx, cy, r, a1)
    return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if abs(a1-a0) > 180 else 0} {1 if a1 > a0 else 0} {x1:.1f} {y1:.1f}'


def poly(pts, col, sw, op=1):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/>'


# ---------------------------------------------------------------- Proto G: the signal
b = ''
Y = 330
random.seed(11)
def shape(x): return (math.sin((x - 48) / 17.0) + 0.5 * math.sin((x - 48) / 6.3 + 1.2)) / 1.45
def amp(x): return 12 if x < 880 else min(58, 12 + (x - 880) * 1.6)
b += poly([(x, Y - amp(x) * shape(x)) for x in range(60, 880, 2)], RED, 1.9)
b += poly([(x, Y - amp(x) * shape(x)) for x in range(878, 1050, 2)], RED, 3.4)
for col, sw in ((MUTE, 1.2), (GREY, 1.1), (DIM, 0.9)):
    b += poly([(x, Y + random.uniform(-52, 52)) for x in range(62, 322, 3)], col, sw, 0.85)
b += poly([(x, Y + random.uniform(-15, 15)) for x in range(360, 580, 3)], GREY, 1.1, 0.9)
b += f'<circle cx="56" cy="{Y}" r="5" fill="{RED}"/>'
# three instruments: a sieve, a lens, an amplifier
b += f'<rect x="324" y="232" width="32" height="196" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="2.6"/>'
for yy in range(246, 420, 12):
    b += f'<path d="M331 {yy} H349" stroke="{TEAL}" stroke-width="1.5"/>'
b += f'<ellipse cx="600" cy="{Y}" rx="17" ry="100" fill="{BG}" stroke="{RUST}" stroke-width="2.6"/>'
b += f'<path d="M600 240 V420" stroke="{RUST}" stroke-width="1" opacity="0.5"/>'
b += f'<path d="M836 240 L896 {Y} L836 420 Z" fill="{BG}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
b += t(856, Y + 6, '+', SLAB, 18, INK)
for x, name, l1, l2 in ((340, 'QUALITY', 'rules and judges', 'dampen what is wrong'), (600, 'INSIGHT', 'research and stance', 'find the core'),
                        (860, 'AMPLIFICATION', 'his taste, every session,', 'makes the core louder')):
    b += mono(x, 212, name, 11.5, INK, ls=2.2)
    b += t(x, 462, l1, size=10.5, fill=DIM) + t(x, 477, l2, size=10.5, fill=DIM)
for x, s in ((192, 'THE MODEL’S DEFAULT'), (470, 'CORRECT, STILL GRAY'), (730, 'THE CORE'), (975, 'THE CORE, LOUDER')):
    b += mono(x, 168, s, 9.5, MUTE, ls=1.8, weight=400)
b += t(192, 184, 'passable, gray, wordy', size=10.5, fill=MUTE)
b += mono(48, 452, 'STRATEGY', 12.5, RED, ls=2.6, anchor='start') + t(48, 470, 'a thin signal:', size=10.5, fill=DIM, anchor='start') + t(48, 485, 'the real storyline', size=10.5, fill=DIM, anchor='start')
b += path(f'M56 438 V342', RED, 1.4, arrow=False)
for i, r in enumerate((24, 42, 60, 78)):
    b += f'<path d="{arc_d(1056, Y, r, -52, 52)}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" opacity="{0.95 - i * 0.2:.2f}"/>'
b += mono(1094, 452, 'SCALE', 12.5, INK, ls=2.6) + t(1094, 470, '200 people trained', size=10.5, fill=DIM) + t(1094, 485, 'a second factory', size=10.5, fill=DIM)
fg = frame(620, 'Prototype G. The factory drawn as a signal chain, left to right. Strategy enters on the left as a thin red signal, the real storyline, buried in the wide gray noise of the model’s default: passable, gray, wordy. A sieve named quality, rules and judges, dampens what is wrong: correct, still gray. A lens named insight, research and stance, finds the core. An amplifier named amplification, his taste written back every session, makes the core louder. On the right the loud signal is broadcast: scale, 200 people trained and a second factory.',
           'THE ANATOMY OF THE FACTORY · PROTO G', 'From a thin signal to a loud one', 'strategy is the signal · the model’s default is the noise · the factory is the three instruments between',
           'Dampen what is wrong, find the core, amplify it. From that follows scale only.', 'PROTO G', b)

# ---------------------------------------------------------------- Proto H: the loom and the red yarn
b = ''
Y = 335; ys = [200 + i * 11.25 for i in range(25)]
# spool
b += f'<rect x="84" y="296" width="62" height="78" fill="{BG}" stroke="{RED}" stroke-width="2"/>'
for yy in range(301, 374, 6):
    b += f'<path d="M85 {yy} H145" stroke="{RED}" stroke-width="2.2"/>'
b += f'<rect x="72" y="286" width="86" height="10" rx="3" fill="{RIM}" stroke="{DIM}" stroke-width="1.8"/><rect x="72" y="374" width="86" height="10" rx="3" fill="{RIM}" stroke="{DIM}" stroke-width="1.8"/>'
b += mono(115, 258, 'STRATEGY', 13, INK, ls=2.8) + t(115, 412, 'the red yarn:', size=10.5, fill=DIM) + t(115, 427, 'the real storyline', size=10.5, fill=DIM)
# warp
for i, yy in enumerate(ys):
    if i != 12:
        b += f'<path d="M301 {yy:.1f} H1002" stroke="{TEAL}" stroke-width="1.2" opacity="0.85"/>'
# cloth: weft
for x in range(598, 932, 7):
    b += f'<path d="M{x} {ys[0]-3:.1f} V{ys[-1]+3:.1f}" stroke="{DIM}" stroke-width="1.1" opacity="0.55"/>'
b += f'<rect x="596" y="{ys[0]-4:.1f}" width="336" height="{ys[-1]-ys[0]+8:.1f}" fill="none" stroke="{DIM}" stroke-width="1.6"/>'
# the pattern
for row_y in (ys[5] + 5.6, ys[18] + 5.6):
    for x in range(632, 915, 52):
        b += f'<path d="M{x} {row_y-17:.1f} L{x+15} {row_y:.1f} L{x} {row_y+17:.1f} L{x-15} {row_y:.1f} Z" fill="{RUST}" opacity="0.85"/>'
# the red yarn through everything
b += f'<path d="M146 {Y} H1002" stroke="{RED}" stroke-width="3.6" fill="none"/>'
# back beam, reed, cloth roll
b += f'<rect x="292" y="186" width="12" height="298" rx="4" fill="{RIM}" stroke="{DIM}" stroke-width="1.8"/>'
b += f'<rect x="566" y="184" width="20" height="302" rx="3" fill="{BG}" stroke="{INK}" stroke-width="2.4"/>'
for yy in range(192, 482, 5):
    b += f'<path d="M569 {yy} H583" stroke="{INK}" stroke-width="0.9"/>'
b += f'<rect x="940" y="180" width="64" height="310" rx="30" fill="{RIM}" stroke="{INK}" stroke-width="2.4"/>'
for x in (954, 966, 978, 990):
    b += f'<path d="M{x} 192 V478" stroke="{DIM}" stroke-width="1" opacity="0.7"/>'
b += f'<path d="M940 {Y} H1004" stroke="{RED}" stroke-width="3.6"/>'
# shuttle
b += f'<path d="M470 196 V474" stroke="{RUST}" stroke-width="1.3" stroke-dasharray="4 5"/>'
b += f'<path d="M470 226 L483 266 L470 306 L457 266 Z" fill="{BG}" stroke="{RUST}" stroke-width="2.4" stroke-linejoin="round"/>'
b += mono(470, 168, 'THE MODEL', 10, RUST, ls=2) + t(470, 183, 'writes row after row', size=10.5, fill=MUTE)
# labels under the loom
b += mono(388, 512, 'RULES AND TASTE', 10, TEAL, ls=1.8) + t(388, 528, 'the warp · 300+ threads,', size=10.5, fill=DIM) + t(388, 543, 'one more every session', size=10.5, fill=DIM)
b += mono(576, 512, 'JUDGES', 10, INK, ls=1.8) + t(576, 528, 'beat every', size=10.5, fill=DIM) + t(576, 543, 'row tight', size=10.5, fill=DIM)
for x, name, l in ((660, 'QUALITY', 'a tight weave'), (764, 'INSIGHT', 'the pattern is ours'), (876, 'AMPLIFICATION', 'the red yarn shows')):
    b += mono(x, 512, name, 10, RED, ls=1.6) + t(x, 528, l, size=10.5, fill=DIM)
b += mono(1082, 318, 'SCALE', 13, INK, ls=2.8) + t(1082, 340, '200 people trained', size=10.5, fill=DIM) + t(1082, 355, 'a second factory', size=10.5, fill=DIM)
b += t(1082, 380, 'more cloth,', size=10.5, fill=MUTE) + t(1082, 395, 'the same yarn', size=10.5, fill=MUTE)
fh = frame(640, 'Prototype H. The factory drawn as a loom seen from above. On the left a spool of red yarn: strategy, the real storyline. The red yarn runs through the whole loom. The warp threads are rules and taste, more than 300, one more every session. The model is the shuttle that writes row after row. The reed, the judges, beats every row tight. The woven cloth shows quality as a tight weave, insight as a pattern that is ours, and amplification as the red yarn showing all the way through. On the right the cloth rolls up: scale, 200 people trained and a second factory, more cloth and the same yarn.',
           'THE ANATOMY OF THE FACTORY · PROTO H', 'The red yarn through the loom', 'strategy is the yarn · rules and taste are the warp · the model only passes the shuttle',
           'The red yarn goes in once and shows in every row. Length follows.', 'PROTO H', b)

# ---------------------------------------------------------------- Proto I: the tree
b = ''
GR = 470; tx = 430
b += f'<path d="M48 {GR} H1152" stroke="{MUTE}" stroke-width="1.6"/>'
for x in range(60, 1150, 26):
    b += f'<path d="M{x} {GR+6} l8 0" stroke="{MUTE}" stroke-width="1" opacity="0.6"/>'
# roots = strategy
for d in (f'M{tx-12} {GR} C{tx-30} 505 {tx-90} 508 {tx-142} 542', f'M{tx} {GR} V552', f'M{tx+12} {GR} C{tx+30} 505 {tx+90} 508 {tx+142} 542',
          f'M{tx-70} 506 C{tx-80} 520 {tx-84} 528 {tx-82} 540', f'M{tx+70} 506 C{tx+80} 520 {tx+84} 528 {tx+82} 540', f'M{tx} 520 C{tx-10} 530 {tx-22} 536 {tx-34} 540', f'M{tx} 520 C{tx+10} 530 {tx+22} 536 {tx+34} 540'):
    b += f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="{3.2 if d.startswith(f"M{tx-12}") or d.startswith(f"M{tx} {GR}") or d.startswith(f"M{tx+12}") else 1.6}" stroke-linecap="round"/>'
b += mono(tx - 150, 566, 'THE REAL STORYLINE', 9.5, TEAL, ls=1.4) + mono(tx, 576, 'WHO “US” IS', 9.5, TEAL, ls=1.4) + mono(tx + 164, 566, 'THE STANCE ON THE FUTURE', 9.5, TEAL, ls=1.4)
b += mono(60, 512, 'STRATEGY', 14, INK, ls=3, anchor='start') + t(60, 532, 'under the ground,', size=10.5, fill=DIM, anchor='start') + t(60, 547, 'feeding everything above it', size=10.5, fill=DIM, anchor='start')
# trunk and branches
b += f'<path d="M{tx-22} {GR} C{tx-17} 420 {tx-15} 385 {tx-13} 350 L{tx+13} 350 C{tx+15} 385 {tx+17} 420 {tx+22} {GR} Z" fill="{RIM}" stroke="{DIM}" stroke-width="2.2" stroke-linejoin="round"/>'
for d in (f'M{tx-6} 354 C{tx-34} 318 {tx-80} 306 {tx-112} 280', f'M{tx} 352 V240', f'M{tx+6} 354 C{tx+34} 318 {tx+80} 306 {tx+112} 280'):
    b += f'<path d="{d}" fill="none" stroke="{DIM}" stroke-width="7" stroke-linecap="round"/>'
crowns = [(tx - 134, 236, 'QUALITY', 'correct details'), (tx, 186, 'AMPLIFICATION', 'his taste, in all of it'), (tx + 134, 236, 'INSIGHT', 'a point of view')]
for cx_, cy_, name, l in crowns:
    b += f'<circle cx="{cx_}" cy="{cy_}" r="58" fill="{BG}" stroke="{TEAL}" stroke-width="2.6"/>'
    for a in (200, 250, 300, 340):
        x0, y0 = pol(cx_, cy_, 46, a)
        b += f'<path d="{arc_d(x0, y0, 9, a - 80, a + 60)}" fill="none" stroke="{TEAL}" stroke-width="1.2" opacity="0.7"/>'
    b += mono(cx_, cy_ + 2, name, 10, RED, ls=1.6) + t(cx_, cy_ + 19, l, size=10, fill=MUTE)
for fx, fy in ((tx + 178, 268), (tx + 160, 284), (tx + 186, 244), (tx + 44, 216), (tx + 52, 196), (tx - 176, 272), (tx - 96, 276)):
    b += f'<circle cx="{fx}" cy="{fy}" r="4.6" fill="{RUST}"/>'
# inside the trunk: rings
ix, iy = 815, 300
b += f'<path d="M{tx+20} 410 L{ix-90} {iy+26}" stroke="{MUTE}" stroke-width="1.3" stroke-dasharray="4 5"/>'
b += f'<circle cx="{ix}" cy="{iy}" r="88" fill="{BG}" stroke="{INK}" stroke-width="2.6"/>'
for i, r in enumerate(range(8, 86, 8)):
    b += f'<circle cx="{ix}" cy="{iy}" r="{r}" fill="none" stroke="{TEAL}" stroke-width="{1 + (i % 3) * 0.5:.1f}" opacity="0.9"/>'
b += mono(ix, 412, 'RULES AND TASTE', 10, INK, ls=1.8) + t(ix, 429, 'one ring every session,', size=10.5, fill=DIM) + t(ix, 444, '475 so far', size=10.5, fill=DIM)
# scale: the fruit and the next tree
sx = 1062
b += path(f'M{tx+190} 240 C760 118 1010 150 {sx-3} 366', RUST, 1.8, dash='5 5')
b += f'<path d="M{sx} {GR} V424" stroke="{DIM}" stroke-width="4.5" stroke-linecap="round"/>'
b += f'<circle cx="{sx}" cy="400" r="27" fill="{BG}" stroke="{TEAL}" stroke-width="2.4"/>'
for d in (f'M{sx} {GR} C{sx-8} 482 {sx-18} 486 {sx-26} 492', f'M{sx} {GR} C{sx+8} 482 {sx+18} 486 {sx+26} 492'):
    b += f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-linecap="round"/>'
b += mono(sx, 516, 'A SECOND FACTORY', 9.5, INK, ls=1.4) + t(sx, 532, 'at a customer', size=10.5, fill=DIM)
b += mono(1152, 150, 'SCALE', 14, INK, ls=3, anchor='end') + t(1152, 170, 'the fruit: 200 people trained', size=10.5, fill=DIM, anchor='end') + t(1152, 185, 'the seed: the next tree', size=10.5, fill=DIM, anchor='end')
fi = frame(660, 'Prototype I. The factory drawn as a tree. Under the ground, the roots are strategy: the real storyline, who us is, the stance on the future. The trunk, cut open, shows rings of rules and taste: one ring every session, 475 so far. Three crowns grow from it: quality, amplification and insight. Scale is the fruit, 200 people trained, and the seed: a second, smaller tree to the right, a second factory at a customer.',
           'THE ANATOMY OF THE FACTORY · PROTO I', 'It grows. It is not assembled.', 'strategy under the ground · a ring of rules and taste every session · scale is what it bears',
           'Strategy is the root. Every session adds a ring. Scale is the fruit, and the next tree.', 'PROTO I', b)

out = {}
for k, f in (('g', fg), ('h', fh), ('i', fi)):
    out[k] = '        ' + f.replace('\n', '\n        ') + '\n'
    open(os.path.join(HERE, 'figures', f'proto-{k}.html'), 'w').write(out[k])
allsix = ''.join(open(os.path.join(HERE, 'figures', f'proto-{k}.html')).read() for k in 'defghi')
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(allsix)
open('/tmp/protos-test.html', 'w').write('<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Roboto+Slab&family=Inter:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + ''.join(out.values()) + '</div></body></html>')
print('ok')
