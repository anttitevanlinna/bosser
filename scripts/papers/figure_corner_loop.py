#!/usr/bin/env python3
"""Hero figure for the corner paper: the loop (Antti, 2026-12-05).
"I choose and encode what is mine, the model amplifies it, the customers judge it,
the next model moves the line, and I choose again." / "You have to keep moving."
Style and helpers are those of scripts/training-factory/generate-figures.py on the
claude/training-factory-case branch (copied below so this file runs alone).
Writes drafts/your-own-corner.loop.svg (standalone) and drafts/your-own-corner.loop.html."""
import html, math, os
BG='#efe6d2'; TEAL='#2f6b6b'; RUST='#a05a2c'; INK='#1f1a13'; MUTE='#786c56'; DIM='#4a4234'; RED='#8a3a2a'
MONO='ui-monospace,Menlo,Consolas,monospace'; SANS='Inter,-apple-system,sans-serif'; SLAB='Roboto Slab,Georgia,serif'; SER='EB Garamond,Georgia,serif'
e = html.escape
def t(x,y,s,font=SANS,size=11,fill=DIM,anchor='middle',ls=0,weight=None,style=None,halo=False):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    a += f' letter-spacing="{ls}"' if ls else ''
    a += f' font-weight="{weight}"' if weight else ''
    a += f' font-style="{style}"' if style else ''
    a += f' paint-order="stroke" stroke="{BG}" stroke-width="4" stroke-linejoin="round"' if halo else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{e(s)}</text>'
def mono(x,y,s,size=11,fill=INK,ls=2,weight=700,**k): return t(x,y,s,MONO,size,fill,ls=ls,weight=weight,**k)
def path(d,col=TEAL,sw=2.4,dash=None,arrow=True):
    m = f' marker-end="url(#a-{"teal" if col==TEAL else "rust" if col==RUST else "mute"})"' if arrow else ''
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{ds}{m}/>'
def frame(H,label,kicker,title,sub,caption,tag,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {H}" role="img" aria-label="{e(label)}" style="display:block;width:100%;height:auto;background:{BG};">
<rect x="0.5" y="0.5" width="1199" height="{H-1}" rx="7" fill="{BG}" stroke="#c5b68d"/><rect x="12" y="12" width="1176" height="{H-24}" fill="none" stroke="#d6c8a3" stroke-width="1"/>
<defs><marker id="a-teal" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{TEAL}"/></marker><marker id="a-rust" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{RUST}"/></marker><marker id="a-mute" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{MUTE}"/></marker></defs>
{t(48,48,kicker,MONO,11,RED,'start',ls=3)}{t(48,80,title,SLAB,25,INK,'start')}{t(48,106,sub,SANS,14,MUTE,'start')}
{body}
{t(600,H-42,caption,SER,25,DIM,style='italic')}
{t(1160,H-24,tag,MONO,10,RED,'end',ls=2)}
</svg>'''

H = 792
CX, CY, RX, RY = 600, 346, 272, 142
def ell(deg):
    a = math.radians(deg); return CX + RX*math.cos(a), CY + RY*math.sin(a)
def arc(a0, a1, n=24):
    pts = [ell(a0 + (a1-a0)*i/n) for i in range(n+1)]
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

b = ''
# ---- the line, rising: below it, what every model gives everyone
LAST, NEXT = H - 138, H - 184          # y of the line under the last model, and after the next one
b += f'<rect x="24" y="{LAST}" width="1152" height="58" fill="{MUTE}" opacity="0.13"/>'
b += f'<rect x="24" y="{NEXT}" width="1152" height="{LAST-NEXT}" fill="{RUST}" opacity="0.13"/>'
b += f'<path d="M24 {LAST} H1176" stroke="{MUTE}" stroke-width="1.6" stroke-dasharray="6 6"/>'
b += f'<path d="M24 {NEXT} H1176" stroke="{RUST}" stroke-width="2.8"/>'
b += mono(1160, NEXT - 10, 'THE LINE · NEXT MODEL', 11.5, RUST, ls=2, anchor='end')
b += mono(1160, LAST - 9, 'THE LINE · LAST MODEL', 11.5, MUTE, ls=2, weight=400, anchor='end')
b += mono(48, LAST + 24, 'BELOW THE LINE · A WELL-READ AVERAGE', 11.5, DIM, ls=2, anchor='start')
b += t(48, LAST + 45, 'what every competitor’s model also gives', size=14, fill=MUTE, anchor='start')
b += t(48, NEXT + 29, 'retire what the next model outgrows', size=14, fill=RUST, anchor='start', style='italic')
for x in (470, 700, 880):
    b += path(f'M{x} {LAST - 4} V{NEXT + 7}', RUST, 1.8)

# ---- the loop, clockwise from the top
b += f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="none" stroke="#d6c8a3" stroke-width="1"/>'
gaps = {-90: 37, 0: 19, 90: 37, 180: 19}
order = [-90, 0, 90, 180, 270]
for a0, a1 in zip(order, order[1:]):
    s = a0 + gaps[((a0 + 90) % 360) - 90]
    f = a1 - gaps[((a1 + 90) % 360) - 90]
    col = RUST if a0 == 180 else TEAL
    b += path(arc(s, f), col, 2.6 if a0 != 180 else 3.2)

def station(deg, n, head, sub, col=INK, w=292):
    x, y = ell(deg)
    o = f'<rect x="{x-w/2:.1f}" y="{y-37:.1f}" width="{w}" height="74" rx="8" fill="{BG}" stroke="{col}" stroke-width="2.4"/>'
    o += mono(x, y - 6, f'{n} · {head}', 14, col, ls=1.6)
    o += t(x, y + 18, sub, size=14, fill=MUTE)
    return o
b += station(-90, 1, 'I CHOOSE AND ENCODE', 'what is mine', INK)
b += station(0, 2, 'THE MODEL AMPLIFIES', 'teach your AI to amplify your core', TEAL)
b += station(90, 3, 'THE CUSTOMERS JUDGE', 'only the customers can really judge', TEAL)
b += station(180, 4, 'THE NEXT MODEL', 'moves the line', RUST)
# return arc label
lx, ly = ell(225)
b += t(lx - 30, ly - 22, 'and I choose again', SER, 21, INK, anchor='end', style='italic', halo=True)
# from the next model down to the line it moves
x4, y4 = ell(180)
b += path(f'M{x4-60:.1f} {y4+37:.1f} C{x4-60:.1f} {y4+120:.1f} {x4-110:.1f} {NEXT-70} {x4-110:.1f} {NEXT-6}', RUST, 1.8, dash='5 5')

# ---- the hub
b += f'<circle cx="{CX}" cy="{CY}" r="66" fill="{BG}" stroke="{INK}" stroke-width="2.4"/>'
b += mono(CX, CY - 4, 'MY CORNER', 13.5, INK, ls=2)
b += t(CX, CY + 19, 'what remains', size=14, fill=MUTE, style='italic')

svg = frame(H,
    'The loop of the corner paper. Four stations on an ellipse, clockwise: one, I choose and encode what is mine; two, the model amplifies it; three, the customers judge it; four, the next model moves the line. An arrow returns to the first station, labelled and I choose again. At the hub: my corner, what remains. Below the loop runs the line. Under it, shaded, a well-read average, what every competitor’s model also gives. The line has risen from where the last model left it to where the next model puts it; the strip in between is labelled retire what the next model outgrows.',
    'YOUR OWN CORNER · THE LOOP',
    'You cannot stay in the same good spot all the time',
    'I choose and encode what is mine, the model amplifies it, the customers judge it, the next model moves the line, and I choose again.',
    'You have to keep moving.', 'FIGURE 1', b)

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
open(os.path.join(root, 'drafts', 'your-own-corner.loop.svg'), 'w').write(svg + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.loop.html'), 'w').write(
    f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Your own corner · the loop</title></head>'
    f'<body style="margin:0;padding:24px;background:#f7f1e3"><figure class="paper-figure" style="margin:0 auto;max-width:1200px">{svg}</figure></body></html>\n')
print('ok')
