"""Every Failure - frame 0 v7 (28 Nov; Tomas: steps on the left up to his ledge (1a), every character ~25 % smaller so the chasm is
big (2a), the robot fully seen on the steps, lower (3b)). The whole set is drawn 200 px higher, so far more of the crevasse shows
below the ledge, and continued to the frame's bottom; the sign keeps its place under the title bar. frame0_v6.py is untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, pit_v1 as P1, cast_v5 as CV, frame0_v5 as F5, frame0_v6 as F6
from keyposes import A, GL, HS, AS
from frame0 import W, H, INK, WHITE, hx, ell, fs, txt, rock

K = .75; HS7, AS7 = HS * K, AS * K
DY = 200                                                                  # the set is drawn this much higher: GL 1300 -> 1100 on screen
PK, PC = 1.2, 575
HX7, AX7, EX7, SX7 = 300, 108, 905, 880
STEPS = [(0, 72, GL + 300), (72, 150, GL + 200), (150, 226, GL + 100)]   # (x0, x1, top y) in set coordinates; his ledge from x 226
LEDGE_X = 226

def steps(c):
    c.rectangle(0, GL - 2, LEDGE_X, H); c.set_source_rgb(*hx('f6dcae')); c.fill()
    for i, (x0, x1, ty) in enumerate(STEPS):
        c.rectangle(x0, ty, x1 - x0, H - ty + DY); c.set_source_rgb(*hx('c99d62')); c.fill()
        c.rectangle(x0, ty, x1 - x0, 22); c.set_source_rgb(*F.SAND); c.fill()
        c.move_to(x0, ty); c.line_to(x1, ty); c.line_to(x1, STEPS[i + 1][2] if i + 1 < len(STEPS) else GL); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.move_to(x0 + 6, ty + 22); c.line_to(x1, ty + 22); c.set_source_rgba(*INK, .35); c.set_line_width(3); c.stroke()
    c.move_to(LEDGE_X, GL); c.line_to(W, GL); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def set_(c):
    """The set, already shifted up by DY by the caller; continues the ground and the crevasse to the frame's bottom."""
    F4.backdrop(c)
    c.rectangle(0, H, W, DY + 20); c.set_source_rgb(*F.SAND); c.fill()                              # ground below the old frame edge
    c.save(); c.translate(PC, GL); c.scale(PK, (H + DY + 20 - GL) / (H - GL)); c.translate(-PC, -GL)      # wider, and stretched down to the new bottom
    P1.crevasse(c)
    c.restore()
    steps(c)

def draw(f=0, flash=0.0, expr='shock'):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(0, -DY)
    set_(c)
    F.success_sign(c, SX7, 470 + DY, 0); F5.pole_medal(c, SX7 - 84, 470 + DY + 80, k=.8)              # hung from the sign's lower left corner, clear of her head
    F.shadow(c, EX7, 56); CV.eva2(c, EX7 + 24, GL, HS7, 'evacalm', pose='out2', gaze=-26, flash=flash)
    gy_r = STEPS[1][2]; F.shadow(c, AX7, 44, gy_r); A.myai(c, AX7, gy_r, AS7, eye='open', look=(16, -16))
    F.shadow(c, HX7 + 8, 74)
    c.save(); c.translate(HX7, GL); c.rotate(.07); c.translate(-HX7, -GL)
    hy = GL - 300 * HS7 - 332 * HS7; rc = (HX7 + 3, hy - 168 * HS7)
    hands, _ = CV.hoody2(c, HX7, GL, HS7, expr, 'light', gaze=18, arms=('brace', 'brace'), rock=rc)
    F.rock(c, rc[0], rc[1], 1.18 * K, 'FAIL', rot=-.06, ty=-30)
    for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
    F.sweat(c, HX7 + 140 * HS7, hy - 20 * HS7, HS7)
    c.restore(); c.restore()
    F.topbar(c, 'HIS FAIL')
    return S

if __name__ == '__main__':
    S = draw(); S.write_to_png(os.path.join(HERE, 'frame0_v7.png'))
    old = F6.draw()
    P = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2 + 40, H + 90); c = cairo.Context(P); c.set_source_rgb(.2, .2, .2); c.paint()
    for i, (s_, t) in enumerate(((old, 'PRIES (v6)'), (S, 'PO (v7: -25 %, laipteliai, gilesne praraja)'))):
        c.set_source_surface(s_, i * (W + 40), 90); c.paint(); txt(c, t, i * (W + 40) + W / 2, 46, 48, WHITE, lw=0)
    P.write_to_png(os.path.join(HERE, 'frame0_v7_pries_po.png')); print('ok')
