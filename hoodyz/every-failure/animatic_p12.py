"""Every Failure - animatic p12 (6 Dec, Tomas: "analyse the cover and the arm - what anatomy is this?"): p11 with two fixes, p11 untouched.
1) The leap and stumble (8.4-8.9 s): his balance arms ('fanhi', 'fanlo', 'fanout') came out of his collar, ended in ball cuffs and starfish hands. Changed the
   gesture, not the pose: his arms stay down at his sides; the shock is carried by his face, the knee coming up and the lean back.
2) The SUCCESS sign stood on one pole that ran straight into Eva's hair (it read as growing out of her head). The sign now hangs on two
   wires from above, no pole; the medal still hangs from its bottom edge."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cast_v7 as CV
import keyposes_v11 as K11
import animatic_p11 as P11
from kit import INK

_h2 = CV.hoody2
def hoody2(*a, **k):                                                                         # 1) no flailing 'fan' arms: down at his sides
    if any(str(a).startswith('fan') for a in k.get('arms', ())): k['arms'] = ('rest', 'ease')   #    (the pose he settles into right after)
    return _h2(*a, **k)
CV.hoody2 = hoody2

_sign = K11.F.success_sign
def hanging_sign(c, x, y, lit=0.0, word=True):                                                # 2) no pole: two wires up out of frame
    w, h = 300, 104
    for q in (-1, 1):
        c.move_to(x + q * 110, y - h / 2 - 14); c.line_to(x + q * 120, y - 1200); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.save(); c.rectangle(0, -5000, 5000, 5000 + y + h / 2 + 14); c.clip(); _sign(c, x, y, lit, word); c.restore()
K11.F.success_sign = hanging_sign

NF = P11.NF
draw = P11.draw
