"""My AI Made Me Rich v5: the red convertible, v2 proportions (13 Dec, after Tomas's reference photos).

The reference was measured for PROPORTIONS only (wheelbase, overhangs, beltline, windscreen and wheel size as shares of the length).
The shapes are our own and avoid the reference's signatures: no round lamps on the wings, no sloping fastback, no side intake,
no spoiler, no crest. The badge is a gold coin with a $ (MY AI's car).

Units: car units, ground at 680; Eva's standing height E = 316 (the beltline is 0.56 of her, as in a real sports car).
Layers as in v1: car2_back (shadow, tub, seats, cash stack) / the people / car2_front (windscreen, rim, body, wheels).
"""
import math, cairo
from props import _p, _pf, wheel, cash_stack, coin, hx, INK, rr, ell, fs, AI, BL, LEATHER, LEATHER_D, CAR_RED, CAR_RED_D

E = 316.0
L = 2.4 * E                      # 758: the reference is 2.7 Eva-heights long; 2.4 keeps it in the 9:16 frame (cartoon compression)
X0, GROUND = 140.0, 680.0
R = .085 * L                     # wheel radius: diameter 0.17 L (reference 0.155; a touch bigger reads sporty)
FW = X0 + .17 * L                # front wheel centre: front overhang 0.17 L (reference 0.16)
RW = FW + .60 * L                # rear wheel: wheelbase 0.60 L (reference 0.63)
X1 = X0 + L
BELT = GROUND - .56 * E          # door top
WS_TOP = GROUND - .78 * E        # windscreen top
NOSE = GROUND - .20 * L          # the nose's top at the bumper: 0.20 L as the reference, above the wheel's top
CAR2 = dict(front_wheel=(FW, GROUND - R), rear_wheel=(RW, GROUND - R), rim=(FW + 150, BELT - 18), rim_r=22,
            stack=(FW + 228, BELT + 22, .46, 5), seat=FW + 290, mid=(X0 + X1) / 2)
STACK_TOP = CAR2['stack'][1] - (CAR2['stack'][3] * 13 + 44) * CAR2['stack'][2]

RATIOS = dict(wheelbase=.60, front_overhang=.17, rear_overhang=.23, beltline=(GROUND - BELT) / L, windscreen_top=(GROUND - WS_TOP) / L,
              wheel=2 * R / L, length_in_eva=L / E)

def space(c, x, y, k):
    c.translate(x, y); c.scale(k, k); c.translate(-CAR2['mid'], -GROUND)

def back(c, x, y, k=1.0, stack=True):
    c.save(); space(c, x, y, k)
    ell(c, CAR2['mid'], GROUND - 4, L * .52, 12); c.set_source_rgba(.1, .13, .22, .35); c.fill()
    rr(c, FW + 120, BELT - 34, RW - FW - 60, 70, 30); fs(c, LEATHER_D, 3)                                  # the tub, cream leather
    for dx, col in ((22, LEATHER_D), (0, LEATHER)):                                                          # far seat (Eva's), near seat (the driver's)
        sx = CAR2['seat'] + dx; rr(c, sx, BELT - 98, 54, 104, 20); fs(c, col, 3)
        c.move_to(sx + 12, BELT - 80); c.line_to(sx + 12, BELT - 14); c.set_source_rgb(*hx('b89f74')); c.set_line_width(3); c.stroke()
    if stack: cash_stack(c, *CAR2['stack'])
    c.restore()

def body_path(c):
    a = R + 12                                                                                                # wheel-arch radius
    c.move_to(X0 + 6, GROUND - 34)
    c.curve_to(X0 - 8, GROUND - 70, X0 - 4, NOSE + 26, X0 + 26, NOSE)                                            # the nose, rounded
    c.curve_to(X0 + 90, NOSE - 10, FW + 20, BELT + 8, FW + 70, BELT + 4)                                    # the bonnet up to the cowl
    c.line_to(RW - 80, BELT)                                                                                  # the beltline, straight
    c.curve_to(RW + 30, BELT - 2, X1 - 40, BELT + 6, X1 - 8, BELT + 30)                                      # a flat rear deck, a soft tail
    c.curve_to(X1 + 4, BELT + 50, X1 + 4, GROUND - 70, X1 - 4, GROUND - 34)
    c.curve_to(X1 - 10, GROUND - 26, X1 - 24, GROUND - 26, X1 - 30, GROUND - 26)
    th = math.asin((R - 26) / a)                                                                               # where the sill meets the arch
    c.arc_negative(RW, GROUND - R, a, th, math.pi - th)
    c.arc_negative(FW, GROUND - R, a, th, math.pi - th)
    c.line_to(X0 + 20, GROUND - 26); c.close_path()

def front(c, x, y, k=1.0, t=0.0):
    c.save(); space(c, x, y, k)
    wx0, wx1 = FW + 64, FW + 132                                                                               # the windscreen: cowl to top, raked back
    c.move_to(wx0, BELT + 10); c.line_to(wx1, WS_TOP); c.line_to(wx1 + 16, WS_TOP + 4); c.line_to(wx0 + 40, BELT + 6); c.close_path(); fs(c, hx('91c6db'), 4)
    c.move_to(wx0 + 14, BELT - 4); c.line_to(wx1 - 2, WS_TOP + 18); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    rx, ry = CAR2['rim']; c.move_to(rx - 22, BELT + 14); c.line_to(rx, ry); c.set_source_rgb(*hx('46536b')); c.set_line_width(8); c.stroke()
    ell(c, rx, ry, CAR2['rim_r'], CAR2['rim_r']); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*hx('4e5869')); c.set_line_width(3); c.stroke()
    body_path(c); c.set_source_rgb(*CAR_RED); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.save(); body_path(c); c.clip()                                                                            # the lower body darker: weight to the ground
    c.rectangle(X0 - 20, GROUND - 52, L + 40, 60); c.set_source_rgb(*CAR_RED_D); c.fill(); c.restore()
    c.move_to(X0 + 40, NOSE + 6); c.curve_to(FW, BELT + 22, RW - 60, BELT + 12, X1 - 30, BELT + 36)          # the highlight along the shoulder
    c.set_source_rgba(1, .55, .52, .9); c.set_line_width(5); c.stroke()
    c.save(); c.translate(X0 + 52, NOSE + 16); c.rotate(-.12)                                                 # the lamp: a long almond in the nose (not a round lamp on the wing)
    c.move_to(-26, 4); c.curve_to(-10, -12, 24, -12, 32, -2); c.curve_to(20, 10, -10, 12, -26, 4); c.close_path(); fs(c, hx('fff6d8'), 3); c.restore()
    c.move_to(X0 + 2, GROUND - 52); c.line_to(X0 + 70, GROUND - 52); c.set_source_rgb(*hx('232536')); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()   # front lip
    coin(c, X0 + 104, NOSE + 6, .42)                                                                            # the badge: a gold $ coin, MY AI's car
    dx0, dx1 = FW + 120, RW - 110                                                                              # the door
    c.move_to(dx0, BELT + 6); c.line_to(dx0 - 6, GROUND - 46); c.curve_to(dx0 - 4, GROUND - 34, dx0 + 8, GROUND - 32, dx0 + 20, GROUND - 32); c.line_to(dx1, GROUND - 32)
    c.set_source_rgb(*hx('ae1023')); c.set_line_width(3); c.stroke()
    rr(c, dx1 - 70, BELT + 22, 34, 8, 4); fs(c, hx('881524'), 1)
    c.save(); body_path(c); c.clip()
    for wx in (FW, RW):                                                                                         # the arch lips, inside the body only
        c.arc(wx, GROUND - R, R + 22, math.radians(200), math.radians(340)); c.set_source_rgb(*hx('b5092a')); c.set_line_width(4); c.stroke()
    c.restore()
    rr(c, X1 - 22, BELT + 34, 16, 34, 6); fs(c, hx('ff5a4a'), 3)                                              # a tall tail lamp
    c.move_to(X1 - 40, GROUND - 46); c.line_to(X1 + 2, GROUND - 46); c.set_source_rgb(*hx('232536')); c.set_line_width(9); c.stroke()
    _pf(c, 'M%d %d L%d %d H%d L%d %dZ' % (wx0 + 8, BELT + 14, wx0 + 7, BELT - 2, wx0 + 24, wx0 + 24, BELT + 14), hx('15161f'), 2)   # the mirror on the cowl
    rr(c, wx0 - 14, BELT - 14, 34, 17, 8); fs(c, hx('e23b3b'), 2)
    for wx in (FW, RW): c.save(); c.translate(wx, GROUND - R); c.scale(R / 48, R / 48); wheel(c, 0, 0, t); c.restore()
    c.restore()

def driver(c, report=None):
    """MY AI on the stack, its screen-left hand on the rim (pose solved), legs in the seat."""
    s = E * .6 / 464; x = CAR2['stack'][0] + 4; gy = STACK_TOP + 60 * s
    tgt = (CAR2['rim'][0] - 2, CAR2['rim'][1] - CAR2['rim_r'] + 2); best = None
    for a1 in range(0, 166, 2):
        for a2 in range(-140, 141, 4):
            hx_, hy = AI.hand_at(x, gy, s, -1, (a1, a2)); d = math.hypot(hx_ - tgt[0], hy - tgt[1])
            if best is None or d < best[0]: best = (d, (a1, a2), (hx_, hy))
    c.save(); c.rectangle(0, 0, 3000, STACK_TOP + 2); c.clip()
    AI.myai(c, x, gy, s, eye='happy', arms=(best[1], 'down')); BL.bling(c, x, gy, s, arms=(best[1], 'down'), bracelet=False); c.restore()
    if report is not None: report.update(reach_miss=round(best[0], 1), pose=best[1])
    return best[2], s

def car2(c, x, y, k=1.0, with_driver=True, report=None):
    back(c, x, y, k)
    hand = None
    if with_driver: c.save(); space(c, x, y, k); hand, s = driver(c, report); c.restore()
    front(c, x, y, k)
    if hand: c.save(); space(c, x, y, k); ell(c, hand[0], hand[1], AI.HAND_R * s, AI.HAND_R * s); fs(c, hx('ffffff'), max(2, 6 * s)); c.restore()
