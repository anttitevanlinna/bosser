#!/usr/bin/env python3
"""The small picture in the calibration section: two measures, the same kind of damage.
Left: the 1-to-7 rating (original 4.3, damaged copy 4.4): cannot tell. Right: one question (Module 7: 50% with the idea, 0% without): sees it.
Writes figures/pic-s3.html. Type is large because the picture is shown at about 700 px."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("def frame(")])
W, H = 1200, 510
b = ''
BASE = 400; TOP = 170; FULL = BASE - TOP


def bar(x, frac, col, value, l1, l2='', w=130):
    h = max(4, FULL * frac)
    o = f'<rect x="{x}" y="{BASE-h:.0f}" width="{w}" height="{h:.0f}" fill="{col}" opacity="0.88"/>'
    o += t(x + w / 2, BASE - h - 16, value, SLAB, 46, INK)
    o += t(x + w / 2, BASE + 36, l1, SANS, 22, INK)
    if l2:
        o += t(x + w / 2, BASE + 64, l2, SANS, 22, INK)
    return o


# left panel: the rating
b += t(90, 84, 'Students rate the module, 1 to 7', SLAB, 27, INK, 'start')
b += f'<path d="M90 {BASE} H530" stroke="{DIM}" stroke-width="2"/>'
b += bar(140, 4.3 / 7, TEAL, '4.3', 'the real', 'module')
b += bar(350, 4.4 / 7, RUST, '4.4', 'key parts', 'ripped out')
# divider
b += f'<path d="M600 60 V{H-50}" stroke="#c5b68d" stroke-width="1.5" stroke-dasharray="4 6"/>'
# right panel: the one idea
b += t(670, 84, 'Students who can state the one idea', SLAB, 27, INK, 'start')
b += f'<path d="M670 {BASE} H1110" stroke="{DIM}" stroke-width="2"/>'
b += bar(720, 0.17, RUST, '17%', 'my first', 'wording')
b += bar(930, 0.75, TEAL, '75%', 'the idea', 'rewritten')
label = ('Two measures. Left, simulated students rate a module from 1 to 7: the real module scored 4.3 and a copy with the key parts ripped out scored 4.4. '
         'Right, the share of students who can state the one idea of a module: 17 percent with my first wording of the idea, 75 percent after the idea was rewritten to what the module really teaches.')
out = f'''<figure class="paper-figure small">
<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(label)}" style="display:block;width:100%;height:auto;background:{BG};border:1px solid #c5b68d;border-radius:7px;">
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="7" fill="{BG}"/><rect x="12" y="12" width="{W-24}" height="{H-24}" fill="none" stroke="#d6c8a3" stroke-width="1"/>
{b}
</svg>
</figure>'''
out = '        ' + out.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'pic-s3.html'), 'w').write(out)
print('ok')
