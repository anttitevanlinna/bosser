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
hull = f'M{SX-30} {SY} Q{SX} {SY+16} {SX+32} {SY-2} L{SX+24} {SY+10} Q{SX} {SY+20} {SX-24} {SY+8} Z'
b += f'<path d="{hull}" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
b += f'<path d="M{SX} {SY+2} V{SY-52}" stroke="{INK}" stroke-width="1.6"/>'
b += f'<path d="M{SX-18} {SY-40} Q{SX-4} {SY-36} {SX+18} {SY-40} Q{SX+24} {SY-24} {SX+18} {SY-8} Q{SX-4} {SY-12} {SX-18} {SY-8} Q{SX-12} {SY-24} {SX-18} {SY-40} Z" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>'
b += f'<path d="M{SX} {SY-52} l14 4 l-14 4" fill="{RED}"/>'
b += mono(SX+10, SY+42, 'YOUR OWN CORNER', 10.5, RED, ls=2.4, halo=True)
b += t(SX+10, SY+58, 'a heading, not a place', size=11, fill=RED, style='italic', halo=True)

# ---- a new world, half drawn
nw = f'M1176 300 C1140 304 1118 330 1124 362 C1128 388 1110 404 1120 428 C1128 446 1150 452 1176 450'
b += f'<path d="{nw}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="7 5"/>'
b += f'<path d="{nw} Z" fill="{TEAL}" opacity="0.08"/>'
b += mono(1158, 336, 'NEW WORLDS', 9.5, TEAL, ls=2, anchor='end', halo=True)
b += t(1158, 352, 'loopholes', size=11, fill=TEAL, anchor='end', style='italic', halo=True)

# ---- sea monsters
MX, MY = 1012, 540
b += f'<path d="M{MX-110} {MY+6} q12 -6 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" fill="none" stroke="{TEAL}" stroke-width="1.2" opacity="0.7"/>'
for i, (hx, hh) in enumerate(((MX-84, 22), (MX-46, 30), (MX-6, 24))):
    b += f'<path d="M{hx-16} {MY+6} C{hx-14} {MY-hh} {hx+14} {MY-hh} {hx+16} {MY+6}" fill="#d9cba7" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<path d="M{hx-4} {MY-hh+5} l4 -8 l4 8" fill="{RED}" stroke="{INK}" stroke-width="0.8"/>'
b += f'<path d="M{MX+14} {MY+6} C{MX+18} {MY-26} {MX+30} {MY-44} {MX+52} {MY-42} C{MX+66} {MY-40} {MX+70} {MY-28} {MX+60} {MY-24} C{MX+50} {MY-22} {MX+44} {MY-20} {MX+36} {MY+6} Z" fill="#d9cba7" stroke="{INK}" stroke-width="1.6"/>'
b += f'<circle cx="{MX+54}" cy="{MY-35}" r="2.4" fill="{INK}"/>'
b += f'<path d="M{MX+64} {MY-27} l12 3 l-10 4" fill="none" stroke="{RED}" stroke-width="1.4"/>'
b += mono(MX-30, MY+32, 'SEA MONSTERS', 9.5, INK, ls=2, halo=True)
b += t(MX-30, MY+48, 'value, or phantasy?', size=11, fill=DIM, style='italic', halo=True)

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
