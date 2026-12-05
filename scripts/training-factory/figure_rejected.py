#!/usr/bin/env python3
"""The small picture in the opening: the conveyor-belt drawing of 5 December, struck out.
Reuses the body of figure_factory.py (the drawing Antti rejected) without writing fig1.html.
Writes figures/pic-s1.html."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "figure_factory.py")).read()
g = {'__file__': os.path.join(HERE, 'figure_factory.py')}
exec(src[:src.index("f1 = frame(")], g)
frame, RUST, body = g['frame'], g['RUST'], g['b']
strike = (f'<path d="M70 126 C380 250 800 400 1136 530" fill="none" stroke="{RUST}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>'
          f'<path d="M1130 122 C820 262 400 392 66 534" fill="none" stroke="{RUST}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>')
out = frame(600, 'The drawing I rejected. On 5 December the LLM drew my factory as a factory building with one conveyor belt running through five stations. The whole drawing is struck out with a large cross.',
            '5 DECEMBER', 'The LLM’s drawing of my factory', 'a conveyor belt, five stations, one way back',
            '“You don’t really understand how the factory works.”', 'STRUCK OUT', f'<g opacity="0.62">{body}</g>' + strike)
out = out.replace('<figure class="paper-figure">', '<figure class="paper-figure small">', 1)
out = '        ' + out.replace('\n', '\n        ') + '\n'
open(os.path.join(HERE, 'figures', 'pic-s1.html'), 'w').write(out)
print('ok')
