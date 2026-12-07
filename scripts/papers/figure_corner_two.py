#!/usr/bin/env python3
"""The corner paper's two pictures, as Antti drew them on paper (2026-12-06), drawn simply.
1 Teaching: the company is a circle, the model outside. The model creeps in as it grows;
  the striking arrow is you teaching the model your company.
2 Choosing: the same circle, the model now inside. Outside: left the formed (known, common,
  competed, scale), right the not formed. Two arrows out from the centre are the choice.
Same geometry in both, on purpose: two arrows in, then two arrows out. Green is your act in both
(teach, form), red is the common in both (the industry's best practice, replicate).
Palette of the factory paper's figures plus the green he asked for (2026-12-07).
Writes drafts/your-own-corner.fig-teach.svg, .fig-choose.svg, .figs.html and the variant
.fig-teach-ring.svg (picture 1 with the creeping arrows kept)."""
import html, math, os
BG='#efe6d2'; TEAL='#2f6b6b'; RUST='#a05a2c'; INK='#1f1a13'; MUTE='#786c56'; DIM='#4a4234'; RED='#8a3a2a'; GREEN='#4e7a3c'
MONO='ui-monospace,Menlo,Consolas,monospace'; SANS='Inter,-apple-system,sans-serif'; SLAB='Roboto Slab,Georgia,serif'; SER='EB Garamond,Georgia,serif'
e = html.escape
def t(x,y,s,font=SANS,size=12,fill=DIM,anchor='middle',ls=0,weight=None,style=None):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    a += f' letter-spacing="{ls}"' if ls else ''
    a += f' font-weight="{weight}"' if weight else ''
    a += f' font-style="{style}"' if style else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{e(s)}</text>'
def mono(x,y,s,size=11,fill=INK,ls=2.4,weight=700,**k): return t(x,y,s,MONO,size,fill,ls=ls,weight=weight,**k)
def arrow(x0,y0,x1,y1,col,sw,dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    m = {INK:'ink', RED:'red', MUTE:'mute', TEAL:'teal', GREEN:'green'}[col]
    return f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="round"{ds} marker-end="url(#h-{m})"/>'
def frame(H, label, kicker, title, caption, body):
    marks = ''.join(f'<marker id="h-{n}" markerWidth="4.2" markerHeight="4.2" viewBox="0 0 8 8" refX="6.5" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{c}"/></marker>'
                    for n, c in (('ink', INK), ('red', RED), ('mute', MUTE), ('teal', TEAL), ('green', GREEN)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {H}" role="img" aria-label="{e(label)}" style="display:block;width:100%;height:auto;background:{BG};">
<defs>{marks}</defs>
<rect x="0.5" y="0.5" width="1199" height="{H-1}" rx="7" fill="{BG}" stroke="#c5b68d"/>
{t(48,50,kicker,MONO,10,RED,'start',ls=3)}{t(48,80,title,SLAB,22,INK,'start')}
{body}
{t(600,H-34,caption,SER,19,DIM,style='italic')}
</svg>'''

H = 640
CX, CY, R = 600, 350, 140

def company(sub):
    return (f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{BG}" stroke="{INK}" stroke-width="3"/>'
            + mono(CX, CY - 34, 'YOUR COMPANY', 12) + t(CX, CY - 13, sub, size=12.5, fill=MUTE, style='italic'))

# ---------------- 1 Teaching: same layout as 2, two arrows in
b = ''
b += company('your business, your rules')
b += arrow(170, CY + 24, CX - 14, CY + 24, GREEN, 4.5)      # you teach the model your company
b += arrow(1030, CY + 24, CX + 14, CY + 24, RED, 4.5)       # the model learns the industry
b += mono(312, CY + 6, 'YOU TEACH THE MODEL', 11, GREEN)
b += t(312, CY + 52, 'enough about your company to reason right', size=12.5, fill=GREEN, style='italic')
b += mono(888, CY + 6, 'THE MODEL LEARNS', 11, RED)
b += t(888, CY + 52, 'the industry’s best practice', size=12.5, fill=RED, style='italic')
ring = ''                                   # variant: the creep kept, from all round, short and patient
for k in range(14):
    deg = k * 360 / 14 + 8
    if min(deg % 180, 180 - deg % 180) < 30:  # leave room for the two arrows
        continue
    a = math.radians(deg)
    ring += arrow(CX + (R + 78) * math.cos(a), CY + (R + 78) * math.sin(a), CX + (R + 14) * math.cos(a), CY + (R + 14) * math.sin(a), MUTE, 1.8, dash='3 5')
ring += t(866, 556, 'the model creeps in as it grows', size=12.5, fill=MUTE, anchor='middle', style='italic')
teach = frame(H,
    'Picture 1. A circle, your company: your business, your rules. Two arrows point into its centre. From the left, green: you teach the model enough about your company to reason right. From the right, red: the model learns the industry’s best practice.',
    'YOUR OWN CORNER · 1 · TEACHING', 'Let the model in', 'You have to teach the model about your company.', b)
teach_ring = frame(H,
    'Picture 1, with the creep kept. A circle, your company: your business, your rules. Short dashed arrows press in on the circle from all round: the model creeps in as it grows. Two arrows point into its centre. From the left, green: you teach the model enough about your company to reason right. From the right, red: the model learns the industry’s best practice.',
    'YOUR OWN CORNER · 1 · TEACHING', 'Let the model in', 'You have to teach the model about your company.', ring + b)

# ---------------- 2 Choosing
b = ''
b += f'<rect x="1" y="110" width="{CX-1}" height="{H-110-70}" fill="{MUTE}" opacity="0.10"/>'
b += f'<path d="M{CX} 110 V{CY-R}" stroke="{INK}" stroke-width="1.6"/><path d="M{CX} {CY+R} V{H-70}" stroke="{INK}" stroke-width="1.6"/>'
b += mono(48, 140, 'THE FORMED', 12, INK, anchor='start')
b += t(48, 160, 'the known, the common, the competed', size=12.5, fill=DIM, anchor='start', style='italic')
b += t(48, 178, 'scale and growth in today’s market', size=12.5, fill=DIM, anchor='start', style='italic')
b += mono(1152, 140, 'THE NOT FORMED', 12, GREEN, anchor='end')
b += t(1152, 160, 'the unknown, the unproven, the formative', size=12.5, fill=GREEN, anchor='end', style='italic')
b += company('with the model, taught')
b += arrow(CX - 14, CY + 24, 170, CY + 24, RED, 4.5)
b += arrow(CX + 14, CY + 24, 1000, CY + 24, GREEN, 4.5)
b += f'<path d="M1010 {CY+24} H1150" stroke="{GREEN}" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>'
b += mono(330, CY + 6, 'REPLICATE', 11, RED)
b += t(330, CY + 52, 'where the model veers by default', size=12.5, fill=RED, style='italic')
b += mono(880, CY + 6, 'FORM', 11, GREEN)
b += t(880, CY + 52, 'where you keep steering it', size=12.5, fill=GREEN, style='italic')
b += mono(CX, CY + 84, 'THE CHOICE', 11, INK)
choose = frame(H,
    'Picture 2. The same circle: your company, with the model, taught. The outside is split in two by a vertical line. Left, shaded: the formed, the known, the common, the competed, scale and growth in today’s market. Right: the not formed, the unknown, the unproven, the formative. Two arrows leave the centre: left, replicate, where the model veers by default; right, form, where you keep steering it, its line running on dashed into the unformed. Between them: the choice.',
    'YOUR OWN CORNER · 2 · CHOOSING', 'Then choose where it goes', 'The model forms rather than just replicates.', b)

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
open(os.path.join(root, 'drafts', 'your-own-corner.fig-teach.svg'), 'w').write(teach + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.fig-choose.svg'), 'w').write(choose + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.fig-teach-ring.svg'), 'w').write(teach_ring + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.figs.html'), 'w').write(
    '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Your own corner · two pictures</title></head>'
    f'<body style="margin:0;padding:24px;background:#f7f1e3"><div style="max-width:1200px;margin:0 auto;display:grid;gap:24px">{teach}{choose}</div></body></html>\n')
print('ok')
