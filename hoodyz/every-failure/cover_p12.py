"""Every Failure cover (p12: the sign hangs on wires): Hoody lifts BROKE onto his pile of failures, the robot wears the gold medal and Eva photographs
the robot. (Frame 258, the collapse, was dropped: his flailing arms come out of his neck, end in ball cuffs and starfish hands.)
Title in the sky left of the SUCCESS sign, so the FAIL stones stay readable. Writes cover_p12.png."""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
import animatic_p12 as P
from kit import txt, WHITE, YEL
S = P.draw(246); c = cairo.Context(S)
c.save(); c.translate(310, 415); c.rotate(-.05)
txt(c, 'EVERY', 0, 0, 104, YEL, lw=11); txt(c, 'FAILURE', 0, 108, 112, WHITE, lw=12)
c.restore()
S.write_to_png(os.path.join(HERE, 'cover_p12.png')); print('cover ok')
