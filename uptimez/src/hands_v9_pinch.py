"""Hands attempt v9: `pinch` on a thin rim, from v8 (outside audit 1 Dec: v8 7/10, "the base to polish"; v2 5, v6 6).
The audit's aim: "not more anatomy, more organic".

Changes from v8 (the audit's P0/P1):
  - the thumb 15-20 % shorter, thicker, set lower and out to the side: thumb and index no longer mirror each other
    (reach read "pliers", "a V sign")
  - the index curves toward the contact point in every pose (reach included: the beak opens forward, not up)
  - one contact: the rim between the pads, the thumb's pad behind it, the index's pad over it
  - wrist, palm, the thumb and the curled three are ONE outline (outlines first, fills over them): no inside lines
    where they join
  - the other three a relaxed, rounded group with one fold line; in hold a little looser
  - fewer inside lines: one joint crease on the index, only at sizes where it can be seen (w >= 40)
Same frame as hands_ps.draw (+x along the forearm to the fingertips, s_ the side), same line weight hp.LW.
v9.1 (blind test 1 Dec, 2/2 over v8; both: "the line crosses the whole hand"): the rim starts between the pads and
runs away from the hand. Accepted by Tomas, 1 Dec ("Aproved, update canon with new poses"): ACCEPTED pinch = v9.1,
through canon_hands.setup() and canon_hands.pinch(..., pose=).

The three poses (one hand, one job):
  reach  pre-shaped on its way to the thing: the beak open FORWARD (index curved toward the contact point, the thumb
         low and out); no rim
  grip   the pads close on the rim: the thumb behind it, the index over it
  hold   the same contact, the wrist turned by the caller, the three others a little looser
Animate reach -> grip -> hold with the rim fixed to the contact point from grip on (the thing and the hand move as
one: the outside audit, "GRIP -> HOLD: the rim must not slide between the fingers").
Attempt v8 (hands_v8_pinch.py) stays as history."""
import math

import hands_ps as hp

INK = hp.INK
LW = hp.LW


def _side(arm):
    return -1 if arm < 0 else 1


def _pts(w, s_, pts):
    return [(x * w, s_ * y * w) for x, y in pts]


def pose_geometry(pose):
    """(index polyline, thumb polyline, curled-group (x, y, rx, ry)) in hand units, side +1."""
    if pose == "reach":
        idx = [(0.44, -0.20), (0.76, -0.30), (0.98, -0.30), (1.10, -0.20)]
        thb = [(0.12, 0.24), (0.42, 0.40), (0.66, 0.42), (0.80, 0.30)]
        grp = (0.48, -0.20, 0.20, 0.15)
    elif pose == "hold":
        idx = [(0.44, -0.20), (0.74, -0.27), (0.94, -0.20), (1.02, -0.05)]
        thb = [(0.12, 0.24), (0.46, 0.32), (0.74, 0.24), (0.94, 0.07)]
        grp = (0.50, -0.20, 0.21, 0.16)
    else:
        idx = [(0.44, -0.20), (0.74, -0.27), (0.94, -0.20), (1.02, -0.05)]
        thb = [(0.12, 0.24), (0.46, 0.32), (0.74, 0.24), (0.94, 0.07)]
        grp = (0.50, -0.21, 0.19, 0.15)
    return idx, thb, grp


RIM_X = 0.99      # the contact: the rim starts here, between the two pads (hand units)
RIM_OUT = (0.75, -0.10)   # v9.1 (blind test 1 Dec, 2/2: "the line crosses the whole hand, it is not clamped"): the
#   rim runs from the pads AWAY from the hand only, the index's tip over its end, the thumb's under it


def _poly(c, pts):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)


def _tapered(c, pts, t0, t1, col, extra=0.0):
    n = len(pts) - 1
    for i in range(n):
        t = t0 + (t1 - t0) * i / max(1, n - 1)
        c.set_source_rgb(*col); c.set_line_width(t + extra); c.set_line_cap(1); c.set_line_join(1)
        _poly(c, pts[i:i + 2]); c.stroke()


def draw_local(c, w, skin, arm, pose="grip", rim=True):
    s_ = _side(arm)
    idx_u, thb_u, (gx, gy, grx, gry) = pose_geometry(pose)
    idx, thb = _pts(w, s_, idx_u), _pts(w, s_, thb_u)
    wrist = [(-0.55 * w, 0), (0.05 * w, 0)]
    palm = (0.20 * w, -s_ * 0.02 * w, 0.35 * w, 0.31 * w)
    grp = (gx * w, s_ * gy * w, grx * w, gry * w)

    def ell(e, extra):
        x, y, rx, ry = e
        c.save(); c.translate(x, y); c.scale(rx + extra / 2, ry + extra / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

    # one silhouette: wrist, palm, the curled group and the thumb. Outlines first (2 x LW wide), fills over them.
    for col, extra in ((INK, 2 * LW), (skin, 0.0)):
        c.set_source_rgb(*col)
        c.new_path(); ell(grp, extra); c.fill()
        c.new_path(); ell(palm, extra); c.fill()
        _tapered(c, wrist, 0.60 * w, 0.60 * w, col, extra)
        _tapered(c, thb, 0.32 * w, 0.27 * w, col, extra)
    hp._crease(c, [((gx + 0.04) * w, s_ * (gy - 0.12) * w), ((gx + 0.14) * w, s_ * (gy - 0.02) * w)], 1.0)
    if rim and pose != "reach":                       # the rim: behind the index, in front of the thumb's pad
        c.set_source_rgb(*INK); c.set_line_width(max(1.4, 0.06 * w)); c.set_line_cap(1)
        c.move_to(RIM_X * w, s_ * 0.01 * w); c.line_to((RIM_X + RIM_OUT[0]) * w, s_ * RIM_OUT[1] * w); c.stroke()
    _tapered(c, idx, 0.25 * w, 0.22 * w, INK, 2 * LW)  # the index: its own outline, over the palm and the rim
    _tapered(c, idx, 0.25 * w, 0.22 * w, skin, 0.0)
    if w >= 40:
        x, y = idx[1]
        hp._crease(c, [(x - 0.02 * w, y + s_ * 0.07 * w), (x + 0.03 * w, y - s_ * 0.05 * w)], 1.0)


def draw(c, x, y, w, skin, d, arm, pose="grip", rim=True):
    c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0]))
    draw_local(c, w, skin, arm, pose, rim)
    c.restore()


# ---------------------------------------------------------------- the canon's entry points (Tomas 1 Dec: "Approved")
def pinch(c, w, skin, arm):
    """hands_v4.DRAW's signature (local frame, no rim): the `grip` pose. canon_hands.setup() puts this in for
    `pinch`, so hands_ps.draw(k, "pinch", ...) draws v9.1 in a film that opts in."""
    draw_local(c, w, skin, arm, "grip", rim=False)


def pinch_sheet(c, x, y, w, skin, arm):
    """The class sheet's signature: (x, y) the wrist, +x into the hand."""
    c.save(); c.translate(x, y); draw_local(c, w, skin, arm, "grip", rim=False); c.restore()


POSES = ("reach", "grip", "hold")
