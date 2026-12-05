#!/usr/bin/env python3
"""Hero figure for the corner paper, take 3: the known world seen from the top (Antti, 2026-12-05).
"I'm feeling like the flat-earther or medieval sailor who has to dare to sail beyond the known
waters." "at the edges there are both sea monsters but also loopholes new worlds" "I imagine
seeing from the top".
The model's map is a round world seen from above: red water, every ship on the same charted route.
Each model redraws the rim further out. One ship has left the route and is past the rim, in the
only blue water on the sheet. Beyond it: a sea monster (phantasy) and a new coast (value).
Palette and type of the factory paper's figures.
Writes drafts/your-own-corner.disc.svg and drafts/your-own-corner.disc.html."""
import html, math, os, random
BG='#efe6d2'; TEAL='#2f6b6b'; RUST='#a05a2c'; INK='#1f1a13'; MUTE='#786c56'; DIM='#4a4234'; RED='#8a3a2a'
MONO='ui-monospace,Menlo,Consolas,monospace'; SANS='Inter,-apple-system,sans-serif'; SLAB='Roboto Slab,Georgia,serif'; SER='EB Garamond,Georgia,serif'
e = html.escape
rnd = random.Random(11)

def t(x, y, s, font=SANS, size=11, fill=DIM, anchor='middle', ls=0, weight=None, style=None, halo=False, op=None):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    a += f' letter-spacing="{ls}"' if ls else ''
    a += f' font-weight="{weight}"' if weight else ''
    a += f' font-style="{style}"' if style else ''
    a += f' opacity="{op}"' if op else ''
    a += f' paint-order="stroke" stroke="{BG}" stroke-width="4" stroke-linejoin="round"' if halo else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{e(s)}</text>'
def mono(x, y, s, size=10, fill=INK, ls=2.2, weight=700, **k): return t(x, y, s, MONO, size, fill, ls=ls, weight=weight, **k)

H = 750
TOP, BOT = 112, 668
CX, CY = 540, 390          # the centre of the known world
R0 = 225                   # today's rim: where the ink of the model's map ends
R1 = 268                   # where the next model draws it
OLD = (98, 162)            # where earlier models drew it

def blob(cx, cy, r, n=26, jag=0.26, sx=1.0, sy=1.0):
    pts = []
    for i in range(n):
        a = 2*math.pi*i/n
        rr = r*(1 + jag*(rnd.random()-0.5)*2)
        pts.append((cx + sx*rr*math.cos(a), cy + sy*rr*math.sin(a)))
    d = ''
    for i in range(n):
        p0, p1, p2 = pts[i-1], pts[i], pts[(i+1) % n]
        m0 = ((p0[0]+p1[0])/2, (p0[1]+p1[1])/2); m1 = ((p1[0]+p2[0])/2, (p1[1]+p2[1])/2)
        d += (f'M{m0[0]:.1f} {m0[1]:.1f} ' if i == 0 else '') + f'Q{p1[0]:.1f} {p1[1]:.1f} {m1[0]:.1f} {m1[1]:.1f} '
    return d + 'Z'

def land(d):
    o = ''
    for k in (3, 2, 1):     # the old cartographer's shore lines
        o += f'<path d="{d}" fill="none" stroke="{TEAL}" opacity="{0.10 + 0.06*(3-k):.2f}" style="stroke-width:{2+k*6}px;stroke-linejoin:round"/>'
    return o + f'<path d="{d}" fill="#e6dbbf" stroke="{INK}" stroke-width="1.6"/>'

def ship(x, y, deg, s=1.0, fill=RED, wake=True, sw=1.4):
    """A hull seen from the top, bow towards deg (0 = east, screen degrees)."""
    a = math.radians(deg)
    def R(px, py): return x + s*(px*math.cos(a) - py*math.sin(a)), y + s*(px*math.sin(a) + py*math.cos(a))
    bow, p1, p2, st, p4, p5 = R(34, 0), R(16, -11), R(-22, -10), R(-28, 0), R(-22, 10), R(16, 11)
    o = ''
    if wake:
        for k in (1, 2):
            ax, ay = R(-30, 0); w1 = R(-30 - 22*k, -9*k - 3); w2 = R(-30 - 22*k, 9*k + 3)
            o += f'<path d="M{w1[0]:.1f} {w1[1]:.1f} L{ax:.1f} {ay:.1f} L{w2[0]:.1f} {w2[1]:.1f}" fill="none" stroke="{TEAL}" stroke-width="1.1" opacity="{0.62 - 0.14*k:.2f}"/>'
    o += (f'<path d="M{bow[0]:.1f} {bow[1]:.1f} Q{p1[0]:.1f} {p1[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} L{st[0]:.1f} {st[1]:.1f} '
          f'L{p4[0]:.1f} {p4[1]:.1f} Q{p5[0]:.1f} {p5[1]:.1f} {bow[0]:.1f} {bow[1]:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>')
    y1, y2, c = R(4, -19), R(4, 19), R(10, 0)   # the yard, seen from above
    o += f'<path d="M{y1[0]:.1f} {y1[1]:.1f} Q{c[0]:.1f} {c[1]:.1f} {y2[0]:.1f} {y2[1]:.1f}" fill="none" stroke="{INK}" stroke-width="{max(1.0, 2.2*s):.1f}" stroke-linecap="round"/>'
    m = R(4, 0)
    return o + f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="{max(1.2, 2.6*s):.1f}" fill="{INK}"/>'

def bez(p0, c1, c2, p3, u):
    x = (1-u)**3*p0[0] + 3*(1-u)**2*u*c1[0] + 3*(1-u)*u*u*c2[0] + u**3*p3[0]
    y = (1-u)**3*p0[1] + 3*(1-u)**2*u*c1[1] + 3*(1-u)*u*u*c2[1] + u**3*p3[1]
    dx = 3*(1-u)**2*(c1[0]-p0[0]) + 6*(1-u)*u*(c2[0]-c1[0]) + 3*u*u*(p3[0]-c2[0])
    dy = 3*(1-u)**2*(c1[1]-p0[1]) + 6*(1-u)*u*(c2[1]-c1[1]) + 3*u*u*(p3[1]-c2[1])
    return x, y, math.degrees(math.atan2(dy, dx))

def ring_path(i, r, top=True):
    return f'<path id="{i}" d="M{CX-r} {CY} A{r} {r} 0 0 {1 if top else 0} {CX+r} {CY}" fill="none"/>'
def on_ring(i, s, off, size=8.5, fill=MUTE, ls=2.4, halo=True):
    h = f' paint-order="stroke" stroke="{BG}" stroke-width="4" stroke-linejoin="round"' if halo else ''
    return (f'<text font-family="{MONO}" font-size="{size}" font-weight="700" letter-spacing="{ls}" fill="{fill}" text-anchor="middle"{h}>'
            f'<textPath href="#{i}" startOffset="{off}%">{e(s)}</textPath></text>')

d = '<defs>'
d += f'<clipPath id="yd-sheet"><rect x="24" y="{TOP}" width="1152" height="{BOT-TOP}"/></clipPath>'
d += f'<clipPath id="yd-disc"><circle cx="{CX}" cy="{CY}" r="{R0}"/></clipPath>'
d += f'<pattern id="yd-red" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><path d="M0 0 V7" stroke="{RED}" stroke-width="0.8"/></pattern>'
d += f'<pattern id="yd-waves" width="30" height="11" patternUnits="userSpaceOnUse"><path d="M0 6 Q7.5 1 15 6 T30 6" fill="none" stroke="{TEAL}" stroke-width="1"/></pattern>'
d += '<radialGradient id="yd-fade"><stop offset="0.35" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
d += ring_path('yd-r-old1', OLD[0]+14, top=False) + ring_path('yd-r-old2', OLD[1]+7) + ring_path('yd-r-now', R0+12) + ring_path('yd-r-next', R1+9)
d += '</defs>'

b = '<g clip-path="url(#yd-sheet)">'
# ---- the next model's ring, behind everything: the map grows in every direction
b += f'<circle cx="{CX}" cy="{CY}" r="{R1}" fill="{MUTE}" opacity="0.08"/>'
b += f'<circle cx="{CX}" cy="{CY}" r="{R0}" fill="{BG}"/>'
# ---- the known world: red water, rhumb lines, coasts, soundings
g = f'<circle cx="{CX}" cy="{CY}" r="{R0}" fill="{RED}" opacity="0.10"/>'
g += f'<circle cx="{CX}" cy="{CY}" r="{R0}" fill="url(#yd-red)" opacity="0.30"/>'
for i in range(32):
    a = 2*math.pi*i/32
    g += f'<path d="M{CX} {CY} L{CX+400*math.cos(a):.1f} {CY+400*math.sin(a):.1f}" stroke="{RUST if i % 4 == 0 else MUTE}" stroke-width="{0.9 if i % 4 == 0 else 0.5}" opacity="0.5"/>'
for r in OLD:   # where earlier models drew the rim
    g += f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{RUST}" stroke-width="1.1" stroke-dasharray="3 5" opacity="0.8"/>'
islands = [((620, 262), 34, 1.3, 0.8), ((595, 527), 34, 1.5, 0.7), ((405, 400), 50, 0.9, 1.3), ((462, 262), 28, 1.2, 0.9), ((492, 508), 17, 1.0, 1.0)]
for (ix, iy), r, sx, sy in islands:
    g += land(blob(ix, iy, r, sx=sx, sy=sy))
n = 0
while n < 95:   # soundings: the record is dense
    x = rnd.uniform(CX-R0, CX+R0); y = rnd.uniform(CY-R0, CY+R0)
    rr = math.hypot(x-CX, y-CY)
    if rr > R0-12 or rr < 30 or OLD[0]+4 < rr < OLD[0]+26 or OLD[1] < rr < OLD[1]+20: continue   # keep the ring labels clear
    g += t(x, y, str(rnd.randint(3, 40)), SER, 8.5, MUTE); n += 1
# the charted route between two ports, and everybody on it
P0, C1, C2, P3 = (648, 284), (712, 330), (712, 452), (642, 510)
g += f'<path d="M{P0[0]} {P0[1]} C{C1[0]} {C1[1]} {C2[0]} {C2[1]} {P3[0]} {P3[1]}" fill="none" stroke="{RUST}" stroke-width="1.4" stroke-dasharray="6 4"/>'
LEAVE = 0.44
pts = [bez(P0, C1, C2, P3, LEAVE*i/14) for i in range(15)]   # my own track starts on the same route
g += '<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y, _ in pts) + f'" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="1.5 5.5" stroke-linecap="round"/>'
for k in range(8):
    u = 0.06 + k*0.125
    x, y, deg = bez(P0, C1, C2, P3, u)
    g += ship(x, y, deg, 0.46, fill='#e6dbbf', wake=False, sw=1.1)
# compass rose at the centre of the world
for i in range(8):
    a = math.pi/4*i - math.pi/2; L = 40 if i % 2 == 0 else 22
    x1, y1 = CX + L*math.cos(a), CY + L*math.sin(a)
    xl, yl = CX + 6*math.cos(a - math.pi/2), CY + 6*math.sin(a - math.pi/2)
    xr, yr = CX + 6*math.cos(a + math.pi/2), CY + 6*math.sin(a + math.pi/2)
    g += f'<path d="M{xl:.1f} {yl:.1f} L{x1:.1f} {y1:.1f} L{xr:.1f} {yr:.1f} Z" fill="{RUST if i % 2 == 0 else BG}" stroke="{INK}" stroke-width="1"/>'
g += f'<circle cx="{CX}" cy="{CY}" r="4.5" fill="{INK}"/>'
b += f'<g clip-path="url(#yd-disc)">{g}</g>'
# ---- the rim: a scale all round, like the border of an old world map
for i in range(72):
    a = 2*math.pi*i/72; L = 9 if i % 9 == 0 else 5
    b += f'<path d="M{CX+(R0-L)*math.cos(a):.1f} {CY+(R0-L)*math.sin(a):.1f} L{CX+R0*math.cos(a):.1f} {CY+R0*math.sin(a):.1f}" stroke="{INK}" stroke-width="0.9"/>'
b += f'<circle cx="{CX}" cy="{CY}" r="{R0}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
b += f'<circle cx="{CX}" cy="{CY}" r="{R0-10}" fill="none" stroke="{INK}" stroke-width="0.7"/>'
b += f'<circle cx="{CX}" cy="{CY}" r="{R1}" fill="none" stroke="{MUTE}" stroke-width="1.5" stroke-dasharray="5 6"/>'
for deg in (30, 75, 120, 165, 210, 255, 300):     # the rim is on its way out, everywhere
    a = math.radians(deg); r1, r2 = R0 + 12, R1 - 9
    x1, y1, x2, y2 = CX + r1*math.cos(a), CY + r1*math.sin(a), CX + r2*math.cos(a), CY + r2*math.sin(a)
    b += f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{MUTE}" stroke-width="1.2"/>'
    for sgn in (-1, 1):
        hx, hy = x2 - 7*math.cos(a + sgn*0.5), y2 - 7*math.sin(a + sgn*0.5)
        b += f'<path d="M{x2:.1f} {y2:.1f} L{hx:.1f} {hy:.1f}" stroke="{MUTE}" stroke-width="1.2"/>'
b += on_ring('yd-r-old1', 'TWO MODELS AGO', 66, fill=RUST) + on_ring('yd-r-old2', 'THE LAST MODEL', 50, fill=RUST)
b += on_ring('yd-r-now', 'THE EDGE OF THE MAP', 27, size=9.5, fill=INK) + on_ring('yd-r-next', 'THE NEXT MODEL MOVES THE LINE', 25, size=9, fill=MUTE)

# ---- the one ship that left the route: its track, its soundings, the only blue water on the sheet
SX, SY, SDEG = 880, 330, -13
x0, y0, _ = bez(P0, C1, C2, P3, LEAVE)
b += f'<ellipse cx="{SX+26}" cy="{SY-6}" rx="118" ry="74" fill="{TEAL}" opacity="0.18" mask="url(#yd-m)"/>'
b = b.replace('<g clip-path="url(#yd-sheet)">', f'<mask id="yd-m" maskUnits="userSpaceOnUse" x="{SX-110}" y="{SY-90}" width="270" height="170"><ellipse cx="{SX+26}" cy="{SY-6}" rx="118" ry="74" fill="url(#yd-fade)"/></mask><g clip-path="url(#yd-sheet)">', 1)
b += f'<ellipse cx="{SX+26}" cy="{SY-6}" rx="118" ry="74" fill="url(#yd-waves)" opacity="0.9" mask="url(#yd-m)"/>'
track = f'M{x0:.1f} {y0:.1f} C{x0+34:.1f} {y0-2:.1f} {SX-150} {SY+30} {SX-30} {SY+7}'
b += f'<path d="{track}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="1.5 5.5" stroke-linecap="round"/>'
for x, y, n in ((752, 352, 14), (796, 368, 9), (836, 327, 17)):
    b += t(x, y, str(n), SER, 11, RED, style='italic', halo=True)
b += ship(SX, SY, SDEG, 1.45)
b += mono(SX+70, SY+36, 'YOUR OWN CORNER', 11, RED, ls=2.6, anchor='start', halo=True)
b += t(SX+70, SY+53, 'a heading, not a place', size=11.5, fill=RED, anchor='start', style='italic', halo=True)
b += t(800, 404, 'soundings · only the customers can really judge', size=11, fill=RED, anchor='start', style='italic', halo=True)

# ---- beyond the known waters
b += t(1000, 458, 'BEYOND THE KNOWN WATERS', SER, 16, MUTE, ls=3.2, style='italic')
b += t(1000, 478, 'until the run, there is nothing to document', size=11, fill=MUTE, style='italic')
# a new world, half drawn, in the corner the round map does not reach
nw = 'M1010 112 C1022 150 1074 150 1096 186 C1114 216 1150 214 1176 250'
b += f'<path d="{nw} L1176 112 Z" fill="{TEAL}" opacity="0.09"/>'
b += f'<path d="{nw}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="7 5"/>'
b += mono(1160, 142, 'A NEW WORLD', 9.5, TEAL, ls=2.2, anchor='end')
b += t(1160, 158, 'value', size=11.5, fill=TEAL, anchor='end', style='italic')
# a sea monster, seen from the top: coils breaking the surface
MX, MY = 1004, 556
body = f'M{MX-96} {MY+18} C{MX-70} {MY-30} {MX-40} {MY+50} {MX-12} {MY+4} C{MX+12} {MY-34} {MX+40} {MY+40} {MX+62} {MY-6}'
for rr in (22, 34):
    b += f'<ellipse cx="{MX-12}" cy="{MY+6}" rx="{rr*3.4}" ry="{rr*1.3}" fill="none" stroke="{TEAL}" stroke-width="0.9" opacity="{0.45 if rr == 22 else 0.25}"/>'
b += f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>'
b += f'<path d="{body}" fill="none" stroke="#d9cba7" stroke-width="9.5" stroke-linecap="round"/>'
b += f'<path d="{body}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
b += f'<ellipse cx="{MX+70}" cy="{MY-12}" rx="12" ry="8" transform="rotate(-38 {MX+70} {MY-12})" fill="#d9cba7" stroke="{INK}" stroke-width="1.6"/>'
b += f'<circle cx="{MX+68}" cy="{MY-17}" r="1.8" fill="{INK}"/><circle cx="{MX+75}" cy="{MY-11}" r="1.8" fill="{INK}"/>'
b += f'<path d="M{MX+79} {MY-21} l10 -9 M{MX+79} {MY-21} l12 -3" stroke="{RED}" stroke-width="1.3" fill="none"/>'
b += mono(MX-14, MY+64, 'A SEA MONSTER', 9.5, INK, ls=2.2, halo=True)
b += t(MX-14, MY+80, 'phantasy', size=11.5, fill=DIM, style='italic', halo=True)

# ---- what the round map is
b += mono(44, 196, 'THE KNOWN WATERS', 10, INK, ls=2.4, anchor='start')
for i, s in enumerate(('everything the model has read.', 'ask for a route and every', 'competitor gets the same one.')):
    b += t(44, 214 + i*15, s, size=11.5, fill=DIM, anchor='start')
b += '</g>'

alt = ('An old world map seen from the top: the known world is a round disc, dense with ink, its water hatched red. Inside it, '
       'coasts, a compass rose, hundreds of soundings and one charted route between two ports, with nine identical ships '
       'nose to tail on it. Label: the known waters, everything the model has read; ask for a route and every competitor gets '
       'the same one. Dashed rings inside the disc show where the rim was two models ago and one model ago. The rim is the '
       'edge of the map; a dashed ring outside it reads: the next model moves the line. One red ship has left the route '
       'and sails past the rim, in the only patch of blue water on the sheet: your own corner, a heading, not a place. '
       'Its track carries soundings: only the customers can really judge. Beyond the known waters the paper is blank: until '
       'the run, there is nothing to document. In one corner, a half-drawn new world, value. Below, a sea monster, phantasy. '
       'Caption: You have to keep moving.')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {H}" role="img" aria-label="{e(alt)}" style="display:block;width:100%;height:auto;background:{BG};">
{d}
<rect x="0.5" y="0.5" width="1199" height="{H-1}" rx="7" fill="{BG}" stroke="#c5b68d"/><rect x="12" y="12" width="1176" height="{H-24}" fill="none" stroke="#d6c8a3" stroke-width="1"/>
{t(48,47,'YOUR OWN CORNER · THE EDGE OF THE MAP',MONO,10,RED,'start',ls=3)}{t(48,74,'The model holds the map. Your corner is past its edge.',SLAB,20,INK,'start')}{t(48,96,'At the edges there are both sea monsters but also loopholes, new worlds.',SANS,11.5,MUTE,'start')}
<rect x="24" y="{TOP}" width="1152" height="{BOT-TOP}" fill="none" stroke="#c5b68d" stroke-width="1"/>
{b}
{t(600,H-38,'You have to keep moving.',SER,20,DIM,style='italic')}
{t(1160,H-22,'FIGURE 1',MONO,9,RED,'end',ls=2)}
</svg>'''
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
open(os.path.join(root, 'drafts', 'your-own-corner.disc.svg'), 'w').write(svg + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.disc.html'), 'w').write(
    '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Your own corner · the known world from the top</title></head>'
    f'<body style="margin:0;padding:24px;background:#f7f1e3"><figure style="margin:0 auto;max-width:1200px">{svg}</figure></body></html>\n')
print('ok')
