#!/usr/bin/env python3
"""The small picture in the calibration section: two measures, the same kind of damage.
Left: the 1-to-7 rating (original 4.3, damaged copy 4.4): cannot tell. Right: one question (Module 7: 50% with the idea, 0% without): sees it.
Writes figures/pic-s3.html. Type is large because the picture is shown at about 700 px."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "generate-figures.py")).read()
exec(src[:src.index("def frame(")])
W, H = 1200, 520
b = ''
BASE = 400; TOP = 170; FULL = BASE - TOP


def bar(x, frac, col, value, label, w=120):
    h = max(4, FULL * frac)
    o = f'<rect x="{x}" y="{BASE-h:.0f}" width="{w}" height="{h:.0f}" fill="{col}" opacity="0.88"/>'
    o += t(x + w / 2, BASE - h - 16, value, SLAB, 44, INK)
    o += mono(x + w / 2, BASE + 30, label, 15, DIM, ls=1.6, weight=400)
    return o


# left panel: the rating
b += mono(90, 76, 'A RATING FROM 1 TO 7', 17, RED, ls=3, anchor='start')
b += t(90, 106, 'simulated students rate the module', SANS, 17, MUTE, 'start')
b += f'<path d="M90 {BASE} H530" stroke="{DIM}" stroke-width="2"/>'
b += bar(150, 4.3 / 7, TEAL, '4.3', 'ORIGINAL')
b += bar(350, 4.4 / 7, RUST, '4.4', 'DAMAGED COPY')
b += t(310, BASE + 82, 'cannot tell them apart', SER, 27, DIM, style='italic')
# divider
b += f'<path d="M600 60 V{H-50}" stroke="#c5b68d" stroke-width="1.5" stroke-dasharray="4 6"/>'
# right panel: the question
b += mono(670, 76, 'ONE QUESTION', 17, RED, ls=3, anchor='start')
b += t(670, 106, '“What is the one idea they should not miss?”', SANS, 17, MUTE, 'start')
b += f'<path d="M670 {BASE} H1110" stroke="{DIM}" stroke-width="2"/>'
b += bar(730, 0.50, TEAL, '50%', 'WITH THE IDEA')
b += bar(930, 0.006, RUST, '0%', 'IDEA TAKEN OUT')
b += t(890, BASE + 82, 'sees it', SER, 27, DIM, style='italic')
label = ('Two measures. Left, a rating from 1 to 7 by simulated students: the original module scored 4.3 and the copy damaged on purpose scored 4.4, '
         'so the rating cannot tell them apart. Right, one question, what is the one idea they should not miss: 50 percent state the idea when it is there and none when it is taken out, so this measure sees it.')
out = f'''<figure class="paper-figure small">
<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(label)}" style="display:block;width:100%;height:auto;background:{BG};border:1px solid #c5b68d;border-radius:7px;">
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="7" fill="{BG}"/><rect x="12" y="12" width="{W-24}" height="{H-24}" fill="none" stroke="#d6c8a3" stroke-width="1"/>
{b}
</svg>
</figure>'''
out = '        ' + out.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'pic-s3.html'), 'w').write(out)
print('ok')
