"""My AI Made Me Rich v5: the red convertible, v3 (13 Dec, second and last polish round, after the V2 audit).

V2's proportions kept (wheelbase .61, overhangs .17/.22, beltline .23, windscreen .33, length 2.4 Eva). New: bucket seats in
cognac leather reclined 15 deg, a red rear deck with a dark folded-roof cover (the body surrounds the people), dark wheel wells
with a small gap, a flatter angular nose with a thin blue-white lamp and a black intake, a slim horizontal tail lamp, a raised
rear shoulder, a sill, two door seams, one shoulder highlight, a dashboard and a steering column. No badge, no spoiler.
Layers: back (shadow, far seat, near seat, cash stack) / the people / front (roof cover, dash, windscreen, rim, body, wheels).
"""
import math, cairo
from props import wheel, cash_stack, hx, INK, rr, ell, fs, AI, BL, CAR_RED, CAR_RED_D

E = 316.0; L = 2.4 * E; X0, GROUND = 140.0, 680.0
R = .08 * L                                   # wheel diameter .16 L
FW = X0 + .17 * L; RW = FW + .61 * L; X1 = X0 + L
BELT = GROUND - .56 * E; WS_TOP = GROUND - .78 * E; NOSE = GROUND - .20 * L
ARCH = R + 7                                  # V2 had R + 12 and showed the background: the gap smaller, the well dark
COGNAC, COGNAC_D, WELL = hx('b8703a'), hx('8a4f26'), hx('1b1d2a')
CAR3 = dict(front_wheel=(FW, GROUND - R), rear_wheel=(RW, GROUND - R), rim=(FW + 166, BELT - 16), rim_r=21,
            stack=(FW + 232, BELT + 4, .46, 5), seat=FW + 262, mid=(X0 + X1) / 2)
STACK_TOP = CAR3['stack'][1] - (CAR3['stack'][3] * 13 + 44) * CAR3['stack'][2]
def stack_top(): n = STACK_LAYERS[0] if 'STACK_LAYERS' in globals() and STACK_LAYERS[0] else CAR3['stack'][3]; return CAR3['stack'][1] - (n * 13 + 44) * CAR3['stack'][2]
RATIOS = dict(wheelbase=(RW - FW) / L, front_overhang=(FW - X0) / L, rear_overhang=(X1 - RW) / L, beltline=(GROUND - BELT) / L,
              windscreen_top=(GROUND - WS_TOP) / L, wheel=2 * R / L, length_in_eva=L / E)

def space(c, x, y, k): c.translate(x, y); c.scale(k, k); c.translate(-CAR3['mid'], -GROUND)

def seat(c, x, col, dark):
    """A bucket seat, side view, reclined 15 deg: a tapered back, an integrated narrow headrest, a side bolster."""
    c.save(); c.translate(x, BELT + 14); c.rotate(.26)
    c.move_to(-4, 0); c.curve_to(-10, -40, -8, -70, 0, -84); c.curve_to(2, -100, 8, -108, 16, -108)
    c.curve_to(26, -108, 30, -98, 30, -86); c.curve_to(36, -60, 36, -30, 34, 0); c.close_path(); fs(c, col, 3.5)
    c.move_to(-2, -6); c.curve_to(-6, -40, -4, -62, 4, -78); c.curve_to(10, -62, 10, -30, 8, -6); c.close_path(); c.set_source_rgb(*dark); c.fill()   # the bolster
    c.move_to(8, -84); c.line_to(28, -84); c.set_source_rgb(*dark); c.set_line_width(3); c.stroke()                                                  # the headrest seam
    c.restore()

FAR_SEAT_DX = [26]                               # stage 9 (the car audit: Eva and MY AI read as one body): the passenger seat behind the driver's, in car units
CUSHIONS = [False]                               # stage 9: the seats' cushions and their backs outlined
WHEEL_DY = [0.0]                                 # stage 9: the body's bounce, undone for the wheels (car units)
STACK_LAYERS = [None]                            # stage 9 car audit 2: the cash as a thin cushion on its seat (None: the tuple's 5)


def back(c, x, y, k=1.0, stack=True):
    c.save(); space(c, x, y, k)
    ell(c, CAR3['mid'], GROUND - 4, L * .52, 12); c.set_source_rgba(.1, .13, .22, .35); c.fill()
    rr(c, FW + 120, BELT - 8, CAR3['seat'] - FW - 50, 40, 8); fs(c, WELL, 0)                     # the dark cabin floor behind the door top
    if CUSHIONS[0]:                                                                              # stage 9: the cushions (their front edges show over the door top)
        for sx_, col in ((CAR3['seat'] + FAR_SEAT_DX[0], COGNAC_D), (CAR3['seat'], COGNAC)):
            rr(c, sx_ - 74, BELT - 6, 80, 18, 8); fs(c, col, 3.5)
    seat(c, CAR3['seat'] + FAR_SEAT_DX[0], COGNAC_D, hx('6f3d1c'))                               # the far seat (Eva's)
    seat(c, CAR3['seat'], COGNAC, COGNAC_D)                                                      # the near seat (the driver's)
    if stack:                                                                                    # G3 audit: the stack sits on a visible cushion edge
        sx = CAR3['stack'][0]; rr(c, sx - 62, BELT - 8, 124, 16, 7); fs(c, COGNAC, 3)
        st_ = CAR3['stack']; cash_stack(c, *(st_[:3] + (STACK_LAYERS[0] or st_[3],)))
    c.restore()

def body_path(c):
    th = math.asin((R - 26) / ARCH)
    c.move_to(X0 + 16, GROUND - 26)
    c.line_to(X0 + 2, GROUND - 44); c.line_to(X0 - 2, NOSE + 34)                               # the bumper's face, near upright
    c.curve_to(X0 - 2, NOSE + 14, X0 + 8, NOSE + 6, X0 + 26, NOSE + 2)                          # a tight corner into the bonnet (not a round snout)
    c.curve_to(X0 + 110, NOSE - 8, FW + 30, BELT + 10, FW + 74, BELT + 4)                       # the bonnet, flat and low, up to the cowl
    c.line_to(RW - 120, BELT)                                                                    # the beltline
    c.curve_to(RW - 50, BELT - 12, RW + 40, BELT - 12, X1 - 44, BELT + 4)                       # the raised rear shoulder over the wheel
    c.curve_to(X1 - 14, BELT + 10, X1, BELT + 22, X1 + 2, BELT + 40)                            # the tail's top corner
    c.curve_to(X1 + 4, BELT + 80, X1 - 6, GROUND - 60, X1 - 22, GROUND - 26)                    # the tail tucks in at the bottom
    c.arc_negative(RW, GROUND - R, ARCH, th, math.pi - th)
    c.arc_negative(FW, GROUND - R, ARCH, th, math.pi - th)
    c.close_path()

def front(c, x, y, k=1.0, t=0.0):
    c.save(); space(c, x, y, k)
    for wx in (FW, RW): ell(c, wx, GROUND - R, ARCH + 3, ARCH + 3); c.set_source_rgb(*WELL); c.fill()          # dark wells behind the tyres
    s0 = CAR3['seat'] + 58                                                                                      # the folded-roof cover: low, dark, behind the seats
    c.move_to(s0, BELT + 6); c.curve_to(s0 + 6, BELT - 22, s0 + 30, BELT - 24, s0 + 60, BELT - 22)
    c.curve_to(RW - 60, BELT - 20, RW - 10, BELT - 16, RW + 20, BELT + 2); c.close_path(); fs(c, hx('232536'), 3.5)
    wx0, wx1 = FW + 66, FW + 134
    c.move_to(wx0 + 30, BELT + 8); c.curve_to(wx0 + 50, BELT - 26, wx0 + 96, BELT - 30, CAR3['rim'][0] + 6, BELT + 8); c.close_path(); fs(c, hx('232536'), 3.5)   # the dashboard
    c.move_to(wx0, BELT + 10); c.line_to(wx1, WS_TOP); c.line_to(wx1 + 14, WS_TOP + 4); c.line_to(wx0 + 34, BELT + 6); c.close_path(); fs(c, hx('91c6db'), 4)
    c.move_to(wx0 + 14, BELT - 4); c.line_to(wx1 - 2, WS_TOP + 18); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    rx, ry = CAR3['rim']
    for st, col in ((11, INK), (5, hx('8e9bb0'))):                                                              # the column, from the dash to the rim's hub
        c.move_to(rx - 34, BELT - 6); c.line_to(rx, ry); c.set_source_rgb(*col); c.set_line_width(st); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ell(c, rx, ry, CAR3['rim_r'], CAR3['rim_r']); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*hx('4e5869')); c.set_line_width(3); c.stroke()
    ell(c, rx, ry, 5, 5); fs(c, hx('8e9bb0'), 2)
    body_path(c); c.set_source_rgb(*CAR_RED); c.fill()
    c.save(); body_path(c); c.clip()
    c.move_to(X0 - 20, GROUND - 52); c.curve_to(FW + 100, GROUND - 46, RW - 100, GROUND - 46, X1 + 20, GROUND - 62)          # the sill: a darker band, rising to the tail
    c.line_to(X1 + 20, GROUND); c.line_to(X0 - 20, GROUND); c.close_path(); c.set_source_rgb(*CAR_RED_D); c.fill()
    c.rectangle(X0 - 10, GROUND - 46, 62, 30); c.set_source_rgb(*hx('1b1d2a')); c.fill()                                        # the front bumper's black intake, in the body
    c.rectangle(X1 - 60, GROUND - 48, 80, 30); c.set_source_rgb(*hx('1b1d2a')); c.fill()                                        # the rear diffuser, in the body
    for wx in (FW, RW): c.arc(wx, GROUND - R, ARCH + 9, math.radians(200), math.radians(340)); c.set_source_rgb(*hx('b5092a')); c.set_line_width(3.5); c.stroke()
    c.move_to(FW + 40, BELT + 44); c.curve_to(FW + 150, BELT + 22, RW - 170, BELT + 26, RW - 30, BELT + 12)                     # one shoulder highlight, arch to arch
    c.set_source_rgba(1, .55, .52, .9); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
    body_path(c); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.save(); c.translate(X0 + 54, NOSE + 15); c.rotate(-.1)                                                                    # the lamp: thin, blue-white
    c.move_to(-28, 3); c.curve_to(-10, -8, 26, -9, 36, -3); c.curve_to(22, 6, -10, 8, -28, 3); c.close_path(); fs(c, hx('e6f3fa'), 3)
    c.move_to(-14, 0); c.line_to(22, -3); c.set_source_rgb(*hx('9fd0e8')); c.set_line_width(2.5); c.stroke(); c.restore()
    dx0, dx1 = FW + 122, RW - 112                                                                                               # the door: both seams and the bottom
    c.move_to(dx0, BELT + 5); c.curve_to(dx0 - 8, BELT + 60, dx0 - 8, GROUND - 70, dx0 + 4, GROUND - 52); c.line_to(dx1 - 8, GROUND - 50)
    c.curve_to(dx1 + 4, GROUND - 70, dx1 + 6, BELT + 50, dx1, BELT + 1); c.set_source_rgb(*hx('8f0d20')); c.set_line_width(3); c.stroke()
    rr(c, dx1 - 62, BELT + 24, 32, 8, 4); fs(c, hx('7a1020'), 1.5)
    c.move_to(dx0 + 6, BELT + 1); c.line_to(CAR3['seat'] + 40, BELT - 1); c.set_source_rgb(*COGNAC); c.set_line_width(5); c.stroke()   # the narrow leather edge on the door top
    rr(c, X1 - 46, BELT + 34, 44, 10, 5); fs(c, hx('ff5a4a'), 3)                                                              # a slim horizontal tail lamp
    c.move_to(wx0 + 8, BELT + 12); c.line_to(wx0 + 8, BELT - 2); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()     # the mirror
    rr(c, wx0 - 14, BELT - 16, 34, 17, 8); fs(c, hx('e23b3b'), 2.5)
    for wx in (FW, RW): c.save(); c.translate(wx, GROUND - R - WHEEL_DY[0]); c.scale(R / 48, R / 48); wheel(c, 0, 0, t); c.restore()   # WHEEL_DY: the body bounced, the tyres stay down
    c.restore()

def driver(c, report=None):
    """MY AI on the stack, its screen-left hand on the rim's top: the pose solved, the elbow bent (not a pole)."""
    s = E * .6 / 464; x = CAR3['stack'][0]; gy = STACK_TOP + 60 * s
    tgt = (CAR3['rim'][0] + 2, CAR3['rim'][1] - CAR3['rim_r'] + 2); best = None
    for a1 in range(0, 166, 2):
        for a2 in range(24, 141, 4):                                          # the elbow at least 24 deg off straight
            hx_, hy = AI.hand_at(x, gy, s, -1, (a1, a2)); d = math.hypot(hx_ - tgt[0], hy - tgt[1])
            if best is None or d < best[0]: best = (d, (a1, a2), (hx_, hy))
    c.save(); c.rectangle(0, 0, 3000, STACK_TOP + 2); c.clip()
    AI.myai(c, x, gy, s, eye='happy', arms=(best[1], 'down')); BL.bling(c, x, gy, s, arms=(best[1], 'down'), bracelet=False); c.restore()
    if report is not None: report.update(reach_miss=round(best[0], 1), pose=best[1], elbow_inner=180 - abs(best[1][1]))
    return best[2], s

def car3(c, x, y, k=1.0, with_driver=True, report=None):
    back(c, x, y, k); hand = None
    if with_driver: c.save(); space(c, x, y, k); hand, s = driver(c, report); c.restore()
    front(c, x, y, k)
    if hand: c.save(); space(c, x, y, k); ell(c, hand[0], hand[1], AI.HAND_R * s, AI.HAND_R * s); fs(c, hx('ffffff'), max(2, 6 * s)); c.restore()
