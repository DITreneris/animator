"""The rows Tomas accepted on 30 Nov 2026 ("aproved", after the blind cold test in docs/hands-attempts-v6.md):

  palm v6        an open palm: four fingers of four lengths, the thumb out (2/2 over v2)
  fist v6        wider than its wrist, four knuckles, the thumb across the fingers (2/2 over v2)
  clutch v6      of_cast.clutch with a side: the thumb under the edge on the body's side. The mirror only: the
                 attempt's wrist stub read as "a fat thumb" 2/2 and is not here
  wrap_palm v1   a NEW row: a hold seen from the palm side, the palm behind the handle, four fingers round its far
                 edge, the thumb crossing above them (shorter than in the test: "as long as a finger")
  wrist v6       opt-in: one tapered piece, flat-ended, in place of hands_ps's round-ended capsule (the "bead"
                 between sleeve and hand on a rig)

grab stays v2: its two attempts are spent (v3, v6: "a claw, pliers" 2/2). The rule instead: a hold that must read is
drawn from the palm side (wrap_palm), not side-on.

Local drawers (c, w, skin, arm): the wrist at the origin, +x into the hand, as hands_v4's rows. Films reach them
through canon_hands.setup(); hands_ps.py, of_cast.py and hands_v4.py are not edited (the freeze rule).
"""
import math

import hands_ps as hp
import of_cast as oc

INK, LW = hp.INK, hp.LW
GREY = (0.56, 0.58, 0.61)


def _side(arm):
    return -1 if arm < 0 else 1


def _rot(p, deg):
    a = math.radians(deg)
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


def _round_block(c, x0, y0, x1, y1, r, skin):
    c.new_path()
    c.move_to(x0 + r, y0); c.line_to(x1 - r, y0); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0)
    c.line_to(x1, y1 - r); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.line_to(x0 + r, y1); c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi)
    c.line_to(x0, y0 + r); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
    c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(LW); c.stroke()


def palm(c, w, skin, arm):
    s_ = _side(arm)
    hp._wrist(c, w, skin)
    t = 0.215 * w
    hp._cap(c, [(0.14 * w, s_ * 0.30 * w), (0.38 * w, s_ * 0.62 * w), (0.50 * w, s_ * 0.74 * w)], 0.25 * w, skin)   # the thumb
    for y0, ln, fan in ((0.315, 0.50, 8), (0.105, 0.58, 3), (-0.105, 0.52, -3), (-0.315, 0.40, -10)):                # index .. little
        root = (0.56 * w, s_ * y0 * w)
        dx, dy = _rot((ln * w, 0.0), s_ * fan)
        hp._cap(c, [root, (root[0] + dx, root[1] + dy)], t if y0 > -0.3 else t * 0.9, skin)
    _round_block(c, 0.0, -0.45 * w, 0.68 * w, 0.45 * w, 0.22 * w, skin)                                             # the palm
    hp._crease(c, [(0.24 * w, s_ * 0.30 * w), (0.40 * w, s_ * 0.08 * w), (0.38 * w, -s_ * 0.22 * w)])


def fist(c, w, skin, arm):
    s_ = _side(arm)
    hp._wrist(c, w, skin)
    for ky in (-0.345, -0.115, 0.115, 0.345):                                                                       # the knuckles
        hp._blob(c, 0.80 * w, ky * w, 0.15 * w, 0.125 * w, skin)
    _round_block(c, 0.02 * w, -0.48 * w, 0.82 * w, 0.48 * w, 0.22 * w, skin)
    for ky in (-0.23, 0.0, 0.23):
        hp._crease(c, [(0.56 * w, ky * w), (0.80 * w, ky * w)])
    hp._cap(c, [(0.20 * w, s_ * 0.33 * w), (0.50 * w, s_ * 0.35 * w), (0.66 * w, s_ * 0.13 * w)], 0.25 * w, skin)   # the thumb


def clutch(k, x, y, w, skin=oc.SKIN_LIGHT, arm=1):
    """of_cast.clutch with a side. arm: the screen side of the hand (-1 screen-left). The thumb is under the edge on
    the body's side: a screen-right hand as of_cast draws it, a screen-left hand its mirror."""
    c = k.c
    c.save()
    if arm < 0:
        c.translate(2 * x, 0); c.scale(-1, 1)
    oc.clutch(k, x, y, w, skin)
    c.restore()


def board_two(k, cx, cy, bw, bh, ang, w, skin_l, skin_r, draw_board):
    """hands_v4.board_two with a left and a right hand."""
    draw_board(k)
    ca, sa = math.cos(ang), math.sin(ang)
    for side, skin in ((-1, skin_l), (1, skin_r)):
        lx, ly = side * (bw / 2 - 0.42 * w), -bh / 2
        clutch(k, cx + lx * ca - ly * sa, cy + lx * sa + ly * ca, w, skin, side)


def wrap_palm(c, x, y, w, ang, skin, arm=1, part="all", handle=None):
    """Row wrap_palm. (x, y): the handle's centre inside the hand; ang: the handle's axis (pi/2: upright); arm: the
    side the forearm leaves on (+1: screen-right of an upright handle). part "back": the wrist and the palm, drawn
    BEFORE the object; "front": the four fingers and the thumb, AFTER it; "all": both, with handle(c) between them
    (c is in the hand's frame: the handle runs along local y through the origin)."""
    side = 1 if arm > 0 else -1
    c.save()
    c.translate(x, y); c.rotate(ang - math.pi / 2); c.scale(side, 1)
    if part in ("all", "back"):
        hp._cap(c, [(1.30 * w, 0.06 * w), (0.66 * w, 0.04 * w)], 0.56 * w, skin)
        _round_block(c, -0.26 * w, -0.50 * w, 0.84 * w, 0.52 * w, 0.24 * w, skin)
    if part == "all" and handle:
        handle(c)
    if part in ("all", "front"):
        for fy, tip in ((-0.24, 0.30), (-0.03, 0.36), (0.18, 0.32), (0.38, 0.22)):                                  # index .. little
            hp._cap(c, [(-0.30 * w, fy * w), (tip * w, (fy + 0.02) * w)], 0.185 * w, skin)
        hp._cap(c, [(0.66 * w, -0.30 * w), (0.30 * w, -0.52 * w), (-0.02 * w, -0.49 * w)], 0.25 * w, skin)          # the thumb, shorter
    c.restore()


def wrap_wrist_anchor(x, y, w, ang, arm=1):
    """Where a rig's arm arrives for wrap_palm: the far end of its wrist."""
    side = 1 if arm > 0 else -1
    a = ang - math.pi / 2
    lx, ly = side * 1.30 * w, 0.06 * w
    return x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a)


def wrist(c, w, skin):
    x0, x1, a, b = -0.60 * w, 0.10 * w, 0.29 * w, 0.22 * w
    c.new_path(); c.move_to(x0, -a); c.line_to(x1, -b); c.line_to(x1, b); c.line_to(x0, a); c.close_path()
    c.set_source_rgb(*skin); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(LW); c.set_line_cap(1)
    for sgn in (-1, 1):
        c.new_path(); c.move_to(x0, sgn * a); c.line_to(x1, sgn * b); c.stroke()
    c.set_line_cap(0)
