#!/usr/bin/env python3
"""Hero figure for the corner paper, take 2: the chart and its edge (Antti, 2026-12-05).
"Seth Godin says you have to go to the edges... the medieval sailor who has to dare to sail
beyond the known waters." "At the edges there are both sea monsters but also loopholes new worlds."
The model holds the map (the written record). The corner is past its edge, and the next
edition of the map follows the ship. Palette and type of the factory paper's figures.
Writes drafts/your-own-corner.map.svg and drafts/your-own-corner.map.html."""
import html, math, os, random
BG='#efe6d2'; TEAL='#2f6b6b'; RUST='#a05a2c'; INK='#1f1a13'; MUTE='#786c56'; DIM='#4a4234'; RED='#8a3a2a'
MONO='ui-monospace,Menlo,Consolas,monospace'; SANS='Inter,-apple-system,sans-serif'; SLAB='Roboto Slab,Georgia,serif'; SER='EB Garamond,Georgia,serif'
e = html.escape
rnd = random.Random(7)
def t(x,y,s,font=SANS,size=11,fill=DIM,anchor='middle',ls=0,weight=None,style=None,halo=False,rot=None):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    a += f' letter-spacing="{ls}"' if ls else ''
    a += f' font-weight="{weight}"' if weight else ''
    a += f' font-style="{style}"' if style else ''
    a += f' paint-order="stroke" stroke="{BG}" stroke-width="4" stroke-linejoin="round"' if halo else ''
    a += f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{e(s)}</text>'
def mono(x,y,s,size=11,fill=INK,ls=2,weight=700,**k): return t(x,y,s,MONO,size,fill,ls=ls,weight=weight,**k)

H = 720
TOP, BOT = 118, 610            # the chart area
EDGE = 640                     # where the ink of today's map ends
NEXT = 760                     # where the next edition already reaches

def blob(cx, cy, r, n=28, jag=0.28, sx=1.0, sy=1.0):
    pts = []
    for i in range(n):
        a = 2*math.pi*i/n
        rr = r*(1 + jag*(rnd.random()-0.5)*2)
        pts.append((cx + sx*rr*math.cos(a), cy + sy*rr*math.sin(a)))
    # smooth closed path through the points
    d = ''
    for i in range(n):
        p0, p1, p2 = pts[i-1], pts[i], pts[(i+1) % n]
        m0 = ((p0[0]+p1[0])/2, (p0[1]+p1[1])/2); m1 = ((p1[0]+p2[0])/2, (p1[1]+p2[1])/2)
        d += (f'M{m0[0]:.1f} {m0[1]:.1f} ' if i == 0 else '') + f'Q{p1[0]:.1f} {p1[1]:.1f} {m1[0]:.1f} {m1[1]:.1f} '
    return d + 'Z'

def land(d, ink=INK, ripples=3):
    o = ''
    for k in range(ripples, 0, -1):   # the old cartographer's ripple lines round a coast
        o += f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="{0.7}" opacity="{0.10 + 0.07*(ripples-k)}" transform="translate(0 0)" style="stroke-width:{2+k*7}px;stroke-linejoin:round"/>'
    o += f'<path d="{d}" fill="#e2d6b8" stroke="{ink}" stroke-width="1.8"/>'
    return o

b = ''
b += '<defs><clipPath id="chart"><rect x="24" y="%d" width="1152" height="%d"/></clipPath>' % (TOP, BOT-TOP)
b += f'<linearGradient id="fade" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity="1"/></linearGradient></defs>'
b += f'<g clip-path="url(#chart)">'
# ---- the known world: rhumb lines from a compass rose, coasts, soundings
RX, RY = 250, 360
for i in range(32):
    a = 2*math.pi*i/32
    b += f'<path d="M{RX} {RY} L{RX+900*math.cos(a):.1f} {RY+900*math.sin(a):.1f}" stroke="{RUST if i%4==0 else MUTE}" stroke-width="{0.9 if i%4==0 else 0.5}" opacity="0.55"/>'
b += land(blob(150, 210, 70, sx=1.5, sy=0.8))
b += land(blob(470, 520, 80, sx=1.4, sy=0.7))
b += land(blob(560, 215, 46, sx=1.2, sy=0.9))
b += land(blob(110, 520, 55, sx=1.1, sy=1.0))
b += land(blob(380, 300, 26))
for _ in range(90):   # soundings: the record is dense
    x = rnd.uniform(40, EDGE); y = rnd.uniform(TOP+10, BOT-8)
    b += t(x, y, str(rnd.randint(3, 40)), SER, 8.5, MUTE)
# compass rose
for i in range(8):
    a = math.pi/4*i - math.pi/2; L = 46 if i % 2 == 0 else 26
    x1, y1 = RX + L*math.cos(a), RY + L*math.sin(a)
    xl, yl = RX + 7*math.cos(a - math.pi/2), RY + 7*math.sin(a - math.pi/2)
    xr, yr = RX + 7*math.cos(a + math.pi/2), RY + 7*math.sin(a + math.pi/2)
    b += f'<path d="M{xl:.1f} {yl:.1f} L{x1:.1f} {y1:.1f} L{xr:.1f} {yr:.1f} Z" fill="{RUST if i % 2 == 0 else BG}" stroke="{INK}" stroke-width="1"/>'
b += f'<circle cx="{RX}" cy="{RY}" r="5" fill="{INK}"/>'
# fade the ink out towards today's edge, then blank parchment
b += f'<rect x="{EDGE-150}" y="{TOP}" width="150" height="{BOT-TOP}" fill="url(#fade)"/>'
b += f'<rect x="{EDGE}" y="{TOP}" width="{1176-EDGE}" height="{BOT-TOP}" fill="{BG}"/>'
# the next edition: already inked out to where the ship was yesterday
b += f'<rect x="{EDGE}" y="{TOP}" width="{NEXT-EDGE}" height="{BOT-TOP}" fill="{MUTE}" opacity="0.07"/>'
for _ in range(14):
    x = rnd.uniform(EDGE+8, NEXT-8); y = rnd.uniform(TOP+40, BOT-20)
    b += t(x, y, str(rnd.randint(3, 40)), SER, 8.5, MUTE, style='italic')
b += '</g>'
# today's edge and the next edition's edge
b += f'<path d="M{EDGE} {TOP} V{BOT}" stroke="{INK}" stroke-width="2.2"/>'
b += f'<path d="M{NEXT} {TOP} V{BOT}" stroke="{MUTE}" stroke-width="1.6" stroke-dasharray="5 6"/>'
b += mono(EDGE-10, TOP+22, 'THE MAP · THE WRITTEN RECORD', 9.5, INK, ls=2, anchor='end', halo=True)
b += t(EDGE-10, TOP+40, 'ask for a route and you get the best charted one', size=11, fill=DIM, anchor='end', halo=True)
b += t(EDGE-10, TOP+55, 'the same one it gives everyone', size=11, fill=DIM, anchor='end', halo=True)
b += mono(NEXT+8, TOP+22, 'NEXT MODEL', 9.5, MUTE, ls=2, anchor='start')
b += t(NEXT+8, TOP+38, 'the next edition copies', size=10.5, fill=MUTE, anchor='start', style='italic')
b += t(NEXT+8, TOP+52, 'yesterday’s coastline', size=10.5, fill=MUTE, anchor='start', style='italic')
b += t(930, 262, 'TERRA INCOGNITA', SER, 22, MUTE, ls=6, style='italic')
b += t(930, 284, 'until the run, there is nothing to document', size=11, fill=MUTE, style='italic')

# ---- the ship, its track and its soundings
SX, SY = 900, 410
track = f'M{EDGE-40} 452 C{EDGE+20} 446 {NEXT-30} 430 {SX-26} {SY+10}'
b += f'<path d="{track}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="2 5" stroke-linecap="round"/>'
for x, y, n in ((EDGE+20, 436, 12), (NEXT-50, 426, 9), (NEXT+30, 412, 17)):
    b += t(x, y, str(n), SER, 10.5, RED, style='italic')
b += t(EDGE+70, 480, 'soundings · only the customers can really judge', size=10.5, fill=RED, anchor='middle', style='italic', halo=True)
# seen from the top: a hull heading out, its wake opening behind it
ang = math.radians(-8)
def R(x, y):
    return SX + x*math.cos(ang) - y*math.sin(ang), SY + x*math.sin(ang) + y*math.cos(ang)
pts = [R(34, 0), R(16, -11), R(-22, -10), R(-28, 0), R(-22, 10), R(16, 11)]
(bx, by), (p1x, p1y), (p2x, p2y), (sx_, sy_), (p4x, p4y), (p5x, p5y) = pts
b += f'<path d="M{bx:.1f} {by:.1f} Q{p1x:.1f} {p1y:.1f} {p2x:.1f} {p2y:.1f} L{sx_:.1f} {sy_:.1f} L{p4x:.1f} {p4y:.1f} Q{p5x:.1f} {p5y:.1f} {bx:.1f} {by:.1f} Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
for k in (1, 2, 3):   # wake
    ax, ay = R(-30, 0); w1x, w1y = R(-30 - 34*k, -12*k - 4); w2x, w2y = R(-30 - 34*k, 12*k + 4)
    b += f'<path d="M{w1x:.1f} {w1y:.1f} L{ax:.1f} {ay:.1f} L{w2x:.1f} {w2y:.1f}" fill="none" stroke="{TEAL}" stroke-width="1" opacity="{0.55 - 0.13*k:.2f}"/>'
yx1, yy1 = R(4, -20); yx2, yy2 = R(4, 20); cx_, cy_ = R(10, 0)
b += f'<path d="M{yx1:.1f} {yy1:.1f} Q{cx_:.1f} {cy_:.1f} {yx2:.1f} {yy2:.1f}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'   # the yard, seen from above
mx_, my_ = R(4, 0)
b += f'<circle cx="{mx_:.1f}" cy="{my_:.1f}" r="2.6" fill="{INK}"/>'
b += mono(SX+10, SY+42, 'YOUR OWN CORNER', 10.5, RED, ls=2.4, halo=True)
b += t(SX+10, SY+58, 'a heading, not a place', size=11, fill=RED, style='italic', halo=True)

# ---- a new world, half drawn
nw = f'M1176 300 C1140 304 1118 330 1124 362 C1128 388 1110 404 1120 428 C1128 446 1150 452 1176 450'
b += f'<path d="{nw}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="7 5"/>'
b += f'<path d="{nw} Z" fill="{TEAL}" opacity="0.08"/>'
b += mono(1158, 336, 'NEW WORLDS', 9.5, TEAL, ls=2, anchor='end', halo=True)
b += t(1158, 352, 'loopholes', size=11, fill=TEAL, anchor='end', style='italic', halo=True)

# ---- sea monsters
MX, MY = 1000, 528
# seen from the top: a serpent's coils breaking the surface
body = f'M{MX-96} {MY+18} C{MX-70} {MY-30} {MX-40} {MY+50} {MX-12} {MY+4} C{MX+12} {MY-34} {MX+40} {MY+40} {MX+62} {MY-6}'
b += f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>'
b += f'<path d="{body}" fill="none" stroke="#d9cba7" stroke-width="9.5" stroke-linecap="round"/>'
b += f'<path d="{body}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
b += f'<ellipse cx="{MX+70}" cy="{MY-12}" rx="12" ry="8" transform="rotate(-38 {MX+70} {MY-12})" fill="#d9cba7" stroke="{INK}" stroke-width="1.6"/>'
b += f'<circle cx="{MX+68}" cy="{MY-17}" r="1.8" fill="{INK}"/><circle cx="{MX+75}" cy="{MY-11}" r="1.8" fill="{INK}"/>'
b += f'<path d="M{MX+79} {MY-21} l10 -9 M{MX+79} {MY-21} l12 -3" stroke="{RED}" stroke-width="1.3" fill="none"/>'
for rr in (22, 34):
    b += f'<ellipse cx="{MX-12}" cy="{MY+6}" rx="{rr*3.4}" ry="{rr*1.3}" fill="none" stroke="{TEAL}" stroke-width="0.9" opacity="{0.45 if rr == 22 else 0.25}"/>'
b += mono(MX-14, MY+62, 'SEA MONSTERS', 9.5, INK, ls=2, halo=True)
b += t(MX-14, MY+78, 'value, or phantasy?', size=11, fill=DIM, style='italic', halo=True)

# ---- frame
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {H}" role="img" aria-label="{e('An old sea chart. On the left, the known world is dense with ink: coastlines, a compass rose, rhumb lines and hundreds of soundings, labelled the map, the written record: ask for a route and you get the best charted one, the same one it gives everyone. The ink fades to a hard edge. Just past it, a dashed border marked next model: the next edition copies yesterday’s coastline. Beyond lies blank parchment, terra incognita: until the run, there is nothing to document. A small ship labelled your own corner, a heading, not a place, sails out past both borders, trailing a dotted track with soundings: only the customers can really judge. Ahead, a half-drawn coastline of new worlds, loopholes; below, sea monsters: value, or phantasy? Caption: The model holds the map. Your corner is past its edge.')}" style="display:block;width:100%;height:auto;background:{BG};">
<rect x="0.5" y="0.5" width="1199" height="{H-1}" rx="7" fill="{BG}" stroke="#c5b68d"/><rect x="12" y="12" width="1176" height="{H-24}" fill="none" stroke="#d6c8a3" stroke-width="1"/>
{t(48,47,'YOUR OWN CORNER · THE EDGE OF THE MAP',MONO,10,RED,'start',ls=3)}{t(48,74,'The model holds the map. Your corner is past its edge.',SLAB,20,INK,'start')}{t(48,96,'At the edges there are both sea monsters but also loopholes, new worlds.',SANS,11.5,MUTE,'start')}
<rect x="24" y="{TOP}" width="1152" height="{BOT-TOP}" fill="none" stroke="#c5b68d" stroke-width="1"/>
{b}
{t(600,H-46,'You have to keep moving.',SER,19,DIM,style='italic')}
{t(1160,H-22,'FIGURE 1',MONO,9,RED,'end',ls=2)}
</svg>'''
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
open(os.path.join(root, 'drafts', 'your-own-corner.map.svg'), 'w').write(svg + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.map.html'), 'w').write(
    '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Your own corner · the edge of the map</title></head>'
    f'<body style="margin:0;padding:24px;background:#f7f1e3"><figure style="margin:0 auto;max-width:1200px">{svg}</figure></body></html>\n')
print('ok')
