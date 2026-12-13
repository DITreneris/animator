"""Every Failure - frame 0 v9 (28 Nov, Tomas 4a): frame0_v8 with the FAIL stone 20 % smaller (it was too big), its underside kept where it was
(the stone sits lower by the size it lost). The arms stay straight: under a stone over his head they cannot bend (measured, rock_variants.png).
frame0_v8.py untouched.

v8 notes: Every Failure - frame 0 v8 (28 Nov, after the v7 audit): the stone 15 % bigger and tipped down to screen-right, that elbow folded,
the knees bent (the weight in his body); a broken corner of the lip under his front shoe with two chips falling; the sign on ONE pole (behind
her), so her phone is against open sky; bar = an A/B: with and without the HIS FAIL capsule (the series label is Tomas's call).

v7 notes: Every Failure - frame 0 v7 (28 Nov; Tomas: steps on the left up to his ledge (1a), every character ~25 % smaller so the chasm is
big (2a), the robot fully seen on the steps, lower (3b)). The whole set is drawn 200 px higher, so far more of the crevasse shows
below the ledge, and continued to the frame's bottom; the sign keeps its place under the title bar. frame0_v6.py and frame0_v7.py are untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, pit_v1 as P1, cast_v5 as CV, frame0_v5 as F5, frame0_v6 as F6
from keyposes import A, GL, HS, AS
from frame0 import W, H, INK, WHITE, hx, ell, fs, txt, rock

K = .75; HS7, AS7 = HS * K, AS * K
DY = 200                                                                  # the set is drawn this much higher: GL 1300 -> 1100 on screen
PK, PC = 1.2, 575
HX7, AX7, EX7, SX7 = 300, 108, 905, 845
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

def sign1(c, x, y):
    """The SUCCESS sign on one pole (its right one, behind her): its left pole is not drawn, so the space left of her is sky."""
    c.save(); c.rectangle(0, 0, W, H + DY); c.rectangle(x - 80, y + 60, 22, H + DY); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    F.success_sign(c, x, y, 0); c.restore()

def lip_break(c, f=0):
    """A broken corner of the lip under his front shoe, and two chips falling into the dark."""
    lx = PC + (380 - PC) * PK                                                       # the left lip, scaled
    c.move_to(lx - 26, GL); c.line_to(lx + 2, GL); c.line_to(lx - 6, GL + 26); c.line_to(lx - 20, GL + 14); c.close_path(); c.set_source_rgb(*hx('3a2618')); c.fill()
    c.move_to(lx - 26, GL); c.line_to(lx - 20, GL + 14); c.line_to(lx - 6, GL + 26); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for (dx, dy, r, a) in ((-4, 70, 9, .5), (10, 140, 6, 1.4)):
        rock(c, lx + dx, GL + dy, r / 60, '', rot=a)
        c.move_to(lx + dx, GL + dy - 30); c.line_to(lx + dx, GL + dy - 16); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(3); c.stroke()

RK = .8                                                                          # v9: the stone's size against v8
def draw(f=0, flash=0.0, expr='shock', capsule=True):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(0, -DY)
    set_(c)
    sign1(c, SX7, 470 + DY); F5.pole_medal(c, SX7 - 96, 470 + DY + 80, k=.8)                     # hung from the sign's lower left corner
    F.shadow(c, EX7, 56); CV.eva2(c, EX7 + 24, GL, HS7, 'evacalm', pose='out2', gaze=-26, flash=flash)
    lip_break(c)
    gy_r = STEPS[1][2]; F.shadow(c, AX7, 44, gy_r); A.myai(c, AX7, gy_r, AS7, eye='open', look=(16, -16))
    F.shadow(c, HX7 + 8, 74)
    c.save(); c.translate(HX7, GL); c.rotate(.07); c.translate(-HX7, -GL)
    CR = 34                                                                         # knees bent
    hy = GL - 300 * HS7 + CR * HS7 - 332 * HS7; rc = (HX7 + 6, hy - 186 * HS7 + (1 - RK) * 1.36 * K * 60)
    hands, _ = CV.hoody2(c, HX7, GL, HS7, expr, 'light', gaze=18, arms=('brace', 'braceLo'), rock=rc, crouch=CR)
    F.rock(c, rc[0], rc[1], 1.36 * K * RK, 'FAIL', rot=.2, ty=-30)                       # +15 %, tipped down to screen-right
    for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
    F.sweat(c, HX7 + 140 * HS7, hy - 20 * HS7, HS7)
    c.restore(); c.restore()
    if capsule: F.topbar(c, 'HIS FAIL')
    else: F.topbar_plain(c) if hasattr(F, 'topbar_plain') else bar_plain(c)
    return S

def bar_plain(c):
    """The series bar without the label capsule (A/B for Tomas): drawn with a blank pill, then the pill painted out."""
    F.topbar(c, ' ')
    c.rectangle(748, 236, 194, 96); c.set_source_rgb(1, 1, 1); c.fill()

if __name__ == '__main__':
    S = draw(); S.write_to_png(os.path.join(HERE, 'frame0_v9.png')); S2 = draw(capsule=False)
    import frame0_v7 as F7; old = F7.draw()
    P = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 3 + 80, H + 90); c = cairo.Context(P); c.set_source_rgb(.2, .2, .2); c.paint()
    for i, (s_, t) in enumerate(((old, 'PRIES (v7)'), (S, 'PO A: su HIS FAIL'), (S2, 'PO B: be kapsules'))):
        c.set_source_surface(s_, i * (W + 40), 90); c.paint(); txt(c, t, i * (W + 40) + W / 2, 46, 48, WHITE, lw=0)
    P.write_to_png(os.path.join(HERE, 'frame0_v8_pries_po.png')); print('ok')
