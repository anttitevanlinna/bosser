#!/usr/bin/env python3
"""The two pictures of the corner paper, as Antti described them (2026-12-06 07:45) and asked for
them (2026-12-07 19:34): "very simple with circles, lines arrows".
Picture 1: the company is a circle, the model is outside. It creeps in by itself, and the more
interesting arrow strikes in: you teach the model about your company.
Picture 2: the same circle. The outside is divided in two, the known on the left and the not
formed on the right. Two arrows from the middle are the choice.
Rust is what the model does by itself, teal is what you do.
Writes drafts/your-own-corner.pic1.svg, .pic2.svg and one .html with both."""
import html, math, os
BG='#efe6d2'; PAPER='#f6f0e0'; TEAL='#2f6b6b'; RUST='#a05a2c'; INK='#1f1a13'; MUTE='#786c56'; DIM='#4a4234'; RED='#8a3a2a'
MONO='ui-monospace,Menlo,Consolas,monospace'; SANS='Inter,-apple-system,sans-serif'; SLAB='Roboto Slab,Georgia,serif'; SER='EB Garamond,Georgia,serif'
e = html.escape
W, H = 1200, 560
CX, CY, R = 600, 300, 118
X0, X1, Y0, Y1 = 36, 1164, 104, 496      # the area around the company

def t(x, y, s, font=SANS, size=14, fill=DIM, anchor='middle', ls=0, weight=None, style=None):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    a += f' letter-spacing="{ls}"' if ls else ''
    a += f' font-weight="{weight}"' if weight else ''
    a += f' font-style="{style}"' if style else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{e(s)}</text>'
def caps(x, y, s, fill=INK, anchor='middle', size=13): return t(x, y, s, MONO, size, fill, anchor, ls=2.4, weight=700)

def arrow(x1, y1, x2, y2, color, w, head):
    """A straight arrow; the line stops short so the head stays sharp."""
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head*math.cos(a), y2 - head*math.sin(a)
    lx, ly = bx - 0.48*head*math.sin(a), by + 0.48*head*math.cos(a)
    rx, ry = bx + 0.48*head*math.sin(a), by - 0.48*head*math.cos(a)
    return (f'<path d="M{x1:.1f} {y1:.1f} L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2:.1f} {y2:.1f} L{lx:.1f} {ly:.1f} L{rx:.1f} {ry:.1f} Z" fill="{color}"/>')

def company(extra=''):
    o = f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>'
    o += caps(CX, CY - 48, 'YOUR COMPANY') + t(CX, CY - 28, 'your business', size=13.5)
    return o + extra

def frame(body, kicker, title, line, alt):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{e(alt)}" style="display:block;width:100%;height:auto;background:{BG};">
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="7" fill="{BG}" stroke="#c5b68d"/>
{t(48, 44, kicker, MONO, 11, RED, 'start', ls=3)}{t(48, 76, title, SLAB, 23, INK, 'start')}
{body}
{t(W/2, H-24, line, SER, 21, DIM, style='italic')}
</svg>'''

# ---------------------------------------------------------------- picture 1: the arrows point in
b = f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" rx="5" fill="{MUTE}" fill-opacity="0.13" stroke="#c5b68d"/>'
b += company()
for deg in (-150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150):      # the model creeps in, all round
    a = math.radians(deg)
    b += arrow(CX + (R+64)*math.cos(a), CY + (R+64)*math.sin(a), CX + (R-16)*math.cos(a), CY + (R-16)*math.sin(a), RUST, 1.8, 11)
b += arrow(150, CY, CX - 6, CY, TEAL, 7, 26)                           # the more interesting arrow
b += caps(150, CY - 24, 'YOU LET THE MODEL IN', TEAL, 'start')
b += t(150, CY + 34, 'enough context to reason right,', anchor='start')
b += t(150, CY + 54, 'correct according to your rules', anchor='start')
b += caps(812, CY - 24, 'THE MODEL CREEPS IN', RUST, 'start')
b += t(812, CY - 2, 'the general knowledge,', anchor='start')
b += t(812, CY + 18, 'all the time growing in capability', anchor='start')
pic1 = frame(b, 'PICTURE 1 · THE ARROWS POINT IN', 'Teach the model about your company.',
             'It is an act of letting the model inside your company.',
             'A circle in the middle is your company, your business. Everything outside it is the model, the general knowledge. '
             'Thin arrows all round the circle point inwards: the model creeps in, all the time growing in capability. '
             'One thick arrow strikes from outside to the middle of the circle: you let the model in, with enough context '
             'to reason right, correct according to your rules.')

# ---------------------------------------------------------------- picture 2: the arrows point out
b = f'<rect x="{X0}" y="{Y0}" width="{CX-X0}" height="{Y1-Y0}" fill="{MUTE}" fill-opacity="0.13"/>'
b += f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" rx="5" fill="none" stroke="#c5b68d"/>'
b += f'<path d="M{CX} {Y0} V{Y1}" stroke="{INK}" stroke-width="1.6"/>'  # the outside is divided in two
b += company(caps(CX, CY + 46, 'THE CHOICE') + t(CX, CY + 66, 'you, with the model', size=13.5))
b += arrow(CX, CY, 236, CY, RUST, 7, 26) + arrow(CX, CY, 964, CY, TEAL, 7, 26)
b += f'<path d="M976 {CY} H1120" stroke="{TEAL}" stroke-width="2.4" stroke-dasharray="3 8" stroke-linecap="round"/>'   # the not formed has no end yet
b += f'<circle cx="{CX}" cy="{CY}" r="8" fill="{INK}"/>'
b += caps(360, CY - 24, 'REPLICATE', RUST) + t(360, CY + 34, 'where the model veers')
b += caps(840, CY - 24, 'FORM', TEAL) + t(840, CY + 34, 'where you steer it')
b += caps(64, Y0 + 40, 'THE KNOWN', INK, 'start', 14)
b += t(64, Y0 + 62, 'the common, the competed', anchor='start')
b += t(64, Y0 + 82, 'scale and grow in the current market', anchor='start')
b += caps(X1 - 28, Y0 + 40, 'THE NOT FORMED', INK, 'end', 14)
b += t(X1 - 28, Y0 + 62, 'the unknown, the unproven', anchor='end')
b += t(X1 - 28, Y0 + 82, 'the formative side', anchor='end')
pic2 = frame(b, 'PICTURE 2 · THE ARROWS POINT OUT', 'Make the choice with the model.',
             'And that is an act of really making choices.',
             'The same circle in the middle is your company. A line divides everything outside it in two. On the left is the '
             'known: the common, the competed, where you scale and grow in the current market. On the right is the not formed: '
             'the unknown, the unproven, the formative side. Two thick arrows start from the middle of the circle, the choice, '
             'made by you with the model. One points left, replicate, where the model veers. One points right, form, where you steer it, and runs on as a dotted line.')

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for name, svg in (('pic1', pic1), ('pic2', pic2)):
    open(os.path.join(root, 'drafts', f'your-own-corner.{name}.svg'), 'w').write(svg + '\n')
open(os.path.join(root, 'drafts', 'your-own-corner.pics.html'), 'w').write(
    '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Your own corner · the two pictures</title></head>'
    '<body style="margin:0;padding:24px;background:#f7f1e3">'
    f'<figure style="margin:0 auto 24px;max-width:1200px">{pic1}</figure><figure style="margin:0 auto;max-width:1200px">{pic2}</figure></body></html>\n')
print('ok')
