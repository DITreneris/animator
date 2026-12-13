"""Every Failure - frame 0 v6 (28 Nov; Tomas: the robot takes too much room, the chasm looks comically small - "steps up to the top,
the robot stands on them, lower"). Steps cut into the left cliff lead up to his ledge; MY AI stands on them, its head below his
shoulders; the crevasse is ~25 % wider (the same shape, scaled about its centre); the sign and Eva move right to the new far lip.
A still for approval; frame0_v5.py is untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, pit_v1 as P1, cast_v5 as CV, frame0_v5 as F5
from keyposes import A, GL, HS, AS
from frame0 import W, H, INK, WHITE, hx, ell, fs, txt, rock

PK, PC = 1.2, 575                                        # crevasse: scale x about its centre (380-760 -> ~327-810)
HX6, AX6, EX6, SX6 = 272, 104, 920, 885                   # Hoody, the robot (on the steps), Eva, the sign
STEPS = [(0, 70, GL + 276), (70, 140, GL + 184), (140, 206, GL + 92)]   # (x0, x1, top y): up to his ledge at x 206
LEDGE_X = 206

def crevasse_wide(c):
    c.save(); c.translate(PC, 0); c.scale(PK, 1); c.translate(-PC, 0); P1.crevasse(c); c.restore()

def steps(c):
    """Cut the ground away left of the ledge and draw three big steps rising to it."""
    c.rectangle(0, GL - 2, LEDGE_X, H); c.set_source_rgb(*hx('f6dcae')); c.fill()                      # the far plain, past the cut
    for i, (x0, x1, ty) in enumerate(STEPS):
        c.rectangle(x0, ty, x1 - x0, H - ty); c.set_source_rgb(*hx('c99d62')); c.fill()                 # each step's front face (rock)
        c.rectangle(x0, ty, x1 - x0, 22); c.set_source_rgb(*F.SAND); c.fill()                          # its tread
        c.move_to(x0, ty); c.line_to(x1, ty); c.line_to(x1, STEPS[i + 1][2] if i + 1 < len(STEPS) else GL); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.move_to(x0 + 6, ty + 22); c.line_to(x1, ty + 22); c.set_source_rgba(*INK, .35); c.set_line_width(3); c.stroke()
    c.move_to(LEDGE_X, GL); c.line_to(W, GL); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def draw(f=0, flash=0.0, expr='shock'):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    F4.backdrop(c); crevasse_wide(c); steps(c)
    F.success_sign(c, SX6, 470, 0); F5.pole_medal(c, SX6 - 70, 560)
    F.shadow(c, EX6, 70); CV.eva2(c, EX6 + 30, GL, HS, 'evacalm', pose='out2', gaze=-26, flash=flash)
    gy_r = STEPS[1][2]; F.shadow(c, AX6, 50, gy_r); A.myai(c, AX6, gy_r, AS, eye='open', look=(16, -16))   # on the middle step, looking up at him
    F.shadow(c, HX6 + 10, 95)
    c.save(); c.translate(HX6, GL); c.rotate(.07); c.translate(-HX6, -GL)
    hy = GL - 300 * HS - 332 * HS; rc = (HX6 + 4, hy - 168 * HS)
    hands, _ = CV.hoody2(c, HX6, GL, HS, expr, 'light', gaze=18, arms=('brace', 'brace'), rock=rc)
    F.rock(c, rc[0], rc[1], 1.18, 'FAIL', rot=-.06, ty=-30)
    for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS, CV.SKIN_H, 'tips')
    F.sweat(c, HX6 + 140 * HS, hy - 20 * HS, HS)
    c.restore()
    F.topbar(c, 'HIS FAIL')
    return S

if __name__ == '__main__':
    S = draw(); S.write_to_png(os.path.join(HERE, 'frame0_v6.png'))
    old = F5.draw()
    P = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2 + 40, H + 90); c = cairo.Context(P); c.set_source_rgb(.2, .2, .2); c.paint()
    for i, (s_, t) in enumerate(((old, 'PRIES (v5)'), (S, 'PO (v6: laipteliai, platesne praraja)'))):
        c.set_source_surface(s_, i * (W + 40), 90); c.paint(); txt(c, t, i * (W + 40) + W / 2, 46, 48, WHITE, lw=0)
    P.write_to_png(os.path.join(HERE, 'frame0_v6_pries_po.png')); print('ok')
