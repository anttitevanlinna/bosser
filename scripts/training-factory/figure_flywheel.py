#!/usr/bin/env python3
"""Round two of Figure 1 (Antti, 2026-12-05: 'Left = strategy -> spin the flywheel -> scale. 3 new ones.').
Three flywheel drawings: D the wheel opened up, E the wheel getting heavier, F one strategy in and scale fanning out.
Writes figures/proto-d.html, proto-e.html, proto-f.html and figures/fig1.html (all three)."""
import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("# ---------- Figure 1")])
RIM = '#e2d6b8'


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def arc_d(cx, cy, r, a0, a1):
    """a0 to a1 in degrees, screen angles (0 = right, 90 = down). a1 > a0 runs clockwise."""
    x0, y0 = pol(cx, cy, r, a0); x1, y1 = pol(cx, cy, r, a1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} {sweep} {x1:.1f} {y1:.1f}'


def arc_text(pid, cx, cy, r, a0, a1, s, size=10.5, fill=INK, ls=2):
    return (f'<path id="{pid}" d="{arc_d(cx, cy, r, a0, a1)}" fill="none"/>'
            f'<text font-family="{MONO}" font-size="{size}" fill="{fill}" font-weight="700" letter-spacing="{ls}">'
            f'<textPath href="#{pid}" startOffset="50%" text-anchor="middle">{e(s)}</textPath></text>')


def wheel(pid, cx, cy, R, band, size=10.5):
    """Rim with the four steps of a turn written on it, clockwise."""
    o = ''
    mid = R - band / 2
    for a0, col in ((-180, TEAL), (-90, RUST), (0, RUST), (90, TEAL)):
        o += f'<path d="{arc_d(cx, cy, mid, a0, a0 + 90)}" fill="none" stroke="{col}" stroke-width="{band}" opacity="0.2"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2.8"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{R - band}" fill="none" stroke="{DIM}" stroke-width="1.6"/>'
    for a in (0, 90, 180, 270):
        x0, y0 = pol(cx, cy, R - band, a); x1, y1 = pol(cx, cy, R, a)
        o += f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{DIM}" stroke-width="1.4"/>'
    up = mid - size * 0.36; dn = mid + size * 0.36
    o += arc_text(pid + '1', cx, cy, up, -178, -92, '1 · LOAD', size)
    o += arc_text(pid + '2', cx, cy, up, -88, -2, '2 · WORK', size)
    o += arc_text(pid + '3', cx, cy, dn, 88, 2, '3 · JUDGE', size)
    o += arc_text(pid + '4', cx, cy, dn, 178, 92, '4 · WRITE BACK', size)
    return o


def block_arrow(x0, x1, cy, half, col, head=96, wing=33):
    """A wide arrow pointing right from x0 to x1."""
    return (f'<path d="M{x0} {cy-half} H{x1-head} V{cy-half-wing} L{x1} {cy} L{x1-head} {cy+half+wing} V{cy+half} H{x0} Z" '
            f'fill="{BG}" stroke="{col}" stroke-width="2.6" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- Proto D: the wheel opened up
b = ''
cx, cy, R = 600, 345, 175
b += block_arrow(48, 418, cy, 50, TEAL)
b += mono(180, cy - 16, 'STRATEGY', 14, INK, ls=3)
b += t(180, cy + 6, 'the real storyline', size=11, fill=DIM)
b += t(180, cy + 22, 'who “us” is · the stance on the future', size=11, fill=DIM)
b += block_arrow(782, 1152, cy, 50, INK)
b += mono(912, cy - 16, 'SCALE', 14, INK, ls=3)
b += t(912, cy + 6, '200 people trained', size=11, fill=DIM)
b += t(912, cy + 22, 'a second factory at a customer', size=11, fill=DIM)
b += wheel('d', cx, cy, R, 40)
# spokes and the three things it creates
for a in (-30, 90, 210):
    x0, y0 = pol(cx, cy, 52, a); x1, y1 = pol(cx, cy, R - 40, a)
    b += f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{DIM}" stroke-width="1.6"/>'
b += mono(cx, cy - 88, 'AMPLIFICATION', 10, RED, ls=1.6) + t(cx, cy - 71, 'his taste, in all it makes', size=10, fill=MUTE)
qx, qy = pol(cx, cy, 93, 150); ix, iy = pol(cx, cy, 93, 30)
b += mono(qx, qy, 'QUALITY', 10, RED, ls=1.6) + t(qx, qy + 16, 'correct details', size=10, fill=MUTE)
b += mono(ix, iy, 'INSIGHT', 10, RED, ls=1.6) + t(ix, iy + 16, 'a point of view', size=10, fill=MUTE)
b += f'<circle cx="{cx}" cy="{cy}" r="52" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>'
b += mono(cx, cy - 12, 'RULES', 10, INK, ls=1.6) + mono(cx, cy + 2, 'AND TASTE', 10, INK, ls=1.6) + t(cx, cy + 20, '300+', SLAB, 13, INK)
# the turn, and what each step is
b += path(arc_d(cx, cy, 193, -108, -72), DIM, 2.0) + path(arc_d(cx, cy, 193, 72, 108), DIM, 2.0)
b += t(494, 186, 'loads only what this work needs', size=10.5, fill=DIM, anchor='end')
b += t(706, 186, 'a model writes one part,', size=10.5, fill=DIM, anchor='start') + t(716, 201, 'checks fire inside the work', size=10.5, fill=DIM, anchor='start')
b += t(716, 496, 'another model, a simulated student,', size=10.5, fill=DIM, anchor='start') + t(700, 511, 'Antti for the calls only he can make', size=10.5, fill=DIM, anchor='start')
b += t(484, 496, 'one improvement every session,', size=10.5, fill=DIM, anchor='end') + t(500, 511, '475 lessons so far', size=10.5, fill=DIM, anchor='end')
fd = frame(640, 'Prototype D. Strategy enters from the left as a wide arrow: the real storyline, who us is, the stance on the future. It spins a flywheel in the middle. On the rim are the four steps of a turn: load, work, judge, write back. Inside, three spokes divide what the wheel creates: quality, insight and amplification. The hub is rules and taste, more than 300. On the right a wide arrow leaves the wheel: scale, 200 people trained and a second factory at a customer.',
           'THE ANATOMY OF THE FACTORY · PROTO D', 'Strategy spins the flywheel', 'on the rim, one turn of the work · inside, what the wheel creates · at the hub, what it knows',
           'A factory to create quality, insight and amplification. From that follows scale only.', 'PROTO D', b)

# ---------------------------------------------------------------- Proto E: the wheel gets heavier
b = ''
ay = 330
b += block_arrow(48, 238, ay, 42, TEAL, head=62, wing=24)
b += mono(112, ay - 6, 'STRATEGY', 11.5, INK, ls=2) + t(112, ay + 13, 'the real storyline', size=10.5, fill=DIM)
# wheel 1: light
c1 = 306
b += f'<circle cx="{c1}" cy="{ay}" r="46" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="{c1}" cy="{ay}" r="5" fill="{INK}"/>'
for a in (-30, 90, 210):
    x1, y1 = pol(c1, ay, 46, a)
    b += f'<path d="M{c1} {ay} L{x1:.1f} {y1:.1f}" stroke="{DIM}" stroke-width="1.2"/>'
b += path(arc_d(c1, ay, 58, -70, -20), DIM, 1.8)
b += mono(c1, 240, 'APRIL', 10.5, INK, ls=2.5) + t(c1, 404, 'a strategy,', size=10.5, fill=DIM) + t(c1, 419, 'no rules yet', size=10.5, fill=DIM)
b += path(f'M{c1+56} {ay} H{505-96}', DIM, 2.0)
# wheel 2: some mass
c2 = 505
b += f'<circle cx="{c2}" cy="{ay}" r="78" fill="{RIM}" stroke="{INK}" stroke-width="2.4"/><circle cx="{c2}" cy="{ay}" r="66" fill="{BG}" stroke="{DIM}" stroke-width="1.4"/>'
for r in (56, 48):
    b += f'<circle cx="{c2}" cy="{ay}" r="{r}" fill="none" stroke="{TEAL}" stroke-width="1.3"/>'
b += mono(c2, ay - 3, 'RULES', 9, INK, ls=1.4) + mono(c2, ay + 10, 'AND TASTE', 9, INK, ls=1.4)
b += path(arc_d(c2, ay, 92, -70, -24), DIM, 1.8)
b += mono(c2, 210, 'EVERY SESSION', 10.5, INK, ls=2.5) + t(c2, 440, 'one improvement', size=10.5, fill=DIM) + t(c2, 455, 'written back', size=10.5, fill=DIM)
b += path(f'M{c2+88} {ay} H{795-142}', DIM, 2.0)
# wheel 3: heavy
c3 = 795
b += f'<circle cx="{c3}" cy="{ay}" r="130" fill="{RIM}" stroke="{INK}" stroke-width="3"/><circle cx="{c3}" cy="{ay}" r="108" fill="{BG}" stroke="{DIM}" stroke-width="1.6"/>'
for i, r in enumerate((99, 91, 83, 75)):
    b += f'<circle cx="{c3}" cy="{ay}" r="{r}" fill="none" stroke="{TEAL}" stroke-width="{1.9 - i * 0.2:.1f}"/>'
b += mono(c3, ay - 18, 'QUALITY', 10, RED, ls=1.6) + mono(c3, ay + 4, 'INSIGHT', 10, RED, ls=1.6) + mono(c3, ay + 26, 'AMPLIFICATION', 10, RED, ls=1.6)
b += path(arc_d(c3, ay, 144, -68, -32), DIM, 1.8)
b += mono(c3, 166, 'DECEMBER', 10.5, INK, ls=2.5) + t(c3, 488, 'more than 300 rules,', size=10.5, fill=DIM) + t(c3, 503, '475 lessons written back', size=10.5, fill=DIM)
b += block_arrow(942, 1152, ay, 42, INK, head=62, wing=24)
b += mono(1010, ay - 10, 'SCALE', 11.5, INK, ls=2) + t(1010, ay + 8, '200 trained,', size=10.5, fill=DIM) + t(1010, ay + 22, 'a second factory', size=10.5, fill=DIM)
b += path('M260 540 H925', MUTE, 1.4)
b += mono(592, 531, 'THE SAME PUSH · A HEAVIER WHEEL · MORE COMES OUT', 9.5, MUTE, ls=2, weight=400, halo=True)
fe = frame(640, 'Prototype E. Strategy pushes from the left. The same flywheel is drawn three times, growing. In April it is light: a strategy and no rules yet. Every session one improvement is written back and the wheel gains rings of rules and taste. In December it is heavy: more than 300 rules and 475 lessons written back, and it creates quality, insight and amplification. On the right, scale leaves: 200 trained and a second factory.',
           'THE ANATOMY OF THE FACTORY · PROTO E', 'Every turn makes the wheel heavier', 'strategy pushes · each session writes one improvement back · the wheel carries more each time',
           'The wheel is what the factory builds. From that follows scale only.', 'PROTO E', b)

# ---------------------------------------------------------------- Proto F: one strategy in, scale fans out
b = ''
cx, cy, R = 520, 340, 122
b += mono(48, 150, 'STRATEGY', 13, INK, ls=3, anchor='start')
b += mono(cx, 150, 'THE FLYWHEEL', 13, INK, ls=3)
b += mono(1152, 150, 'SCALE', 13, INK, ls=3, anchor='end')
ins = [(240, 'THE REAL STORYLINE'), (340, 'WHO “US” IS'), (440, 'THE STANCE ON THE FUTURE')]
for y, s in ins:
    b += mono(48, y - 10, s, 9.5, DIM, ls=1.6, weight=400, anchor='start')
    d = f'M48 {y} H200 C290 {y} 290 {cy} 366 {cy}' if y != cy else f'M48 {y} H366'
    b += path(d, TEAL, 2.0, arrow=False)
b += path(f'M364 {cy} H{cx-R-4}', TEAL, 4.5)
b += wheel('f', cx, cy, R, 30, size=9.5)
b += f'<circle cx="{cx}" cy="{cy}" r="50" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>'
for a in (-30, 90, 210):
    x0, y0 = pol(cx, cy, 50, a); x1, y1 = pol(cx, cy, R - 30, a)
    b += f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{DIM}" stroke-width="1.5"/>'
b += mono(cx, cy - 10, 'RULES', 10, INK, ls=1.6) + mono(cx, cy + 4, 'AND TASTE', 10, INK, ls=1.6) + t(cx, cy + 22, '300+', SLAB, 13, INK)
for r, a0, a1 in ((136, -150, -120), (146, -146, -124), (136, 30, 60), (146, 34, 56)):
    b += f'<path d="{arc_d(cx, cy, r, a0, a1)}" fill="none" stroke="{MUTE}" stroke-width="1.6" stroke-linecap="round"/>'
# what comes out
b += f'<path d="M{cx+R+2} {cy} H860" stroke="{INK}" stroke-width="4.5" fill="none"/>'
for i, s in enumerate(('QUALITY', 'INSIGHT', 'AMPLIFICATION')):
    b += mono(672, cy - 54 + i * 17, s, 10.5, RED, ls=2, anchor='start')
b += t(672, cy + 22, 'what the wheel creates', size=10.5, fill=MUTE, anchor='start')
fan = [(240, None), (290, '200 people trained'), (340, None), (390, 'a second factory'), (440, None)]
for y, s in fan:
    d = f'M860 {cy} C930 {cy} 930 {y} 1004 {y}' if y != cy else f'M860 {cy} H1004'
    b += path(d, DIM, 2.0)
    if s:
        b += t(1014, y + 4, s, size=11, fill=INK, anchor='start')
b += mono(930, 478, 'ONLY THEN', 9.5, MUTE, ls=2, weight=400)
ff = frame(620, 'Prototype F. On the left three lines, the real storyline, who us is and the stance on the future, converge into one: strategy. It drives a flywheel in the middle with the four steps of a turn on its rim, load, work, judge, write back, around a hub of rules and taste, more than 300. One thick line leaves the wheel carrying what it creates: quality, insight and amplification. Only then it fans out into scale: 200 people trained, a second factory, and more.',
           'THE ANATOMY OF THE FACTORY · PROTO F', 'One strategy in. Scale fans out.', 'three choices become one push · the wheel turns them into quality, insight and amplification · then it widens',
           'A factory to create quality, insight and amplification. From that follows scale only.', 'PROTO F', b)

out = {}
for k, f in (('d', fd), ('e', fe), ('f', ff)):
    out[k] = '        ' + f.replace('\n', '\n        ') + '\n'
    open(os.path.join(HERE, 'figures', f'proto-{k}.html'), 'w').write(out[k])
open(os.path.join(HERE, 'figures', 'fig1.html'), 'w').write(out['d'] + out['e'] + out['f'])
open('/tmp/protos-test.html', 'w').write('<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Roboto+Slab&family=Inter:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;background:#111;padding:24px"><div style="max-width:1200px">' + ''.join(out.values()) + '</div></body></html>')
print('ok')
