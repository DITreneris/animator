"""The canon's arm: one cut-out, tapered (hands migration step 1, Tomas 11 Dec /grill-me: "vienas TAPER į kanoną").

Rules page, "The arm": the wrist is narrower than the forearm, the upper arm wider, the elbow a real joint; equal widths
read as a rubber tube, and a sleeve wider than the canon's wrist shows as "two wrists" (Saved to Cloud, 10 Dec).
Before this file there were three tapers, one per episode (animator: da_arms.tapered, ep 15, two outlined segments;
rv_hands.arm_tapered, ep 16, one cut-out; sofia_on5.ARM_TAPER, Noir 5). This is episode 16's: acts_ob.arm's one cut-out
(no line across the elbow, a round shoulder, a round outer elbow) with episode 15's widths: w + 3 at the shoulder, w + 1 at
the elbow, w - 4 at the wrist. Episode 16's SHOULDER pivot and ELBOW crease are not part of it.

  arm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17)    kit.arm's arguments, hand and return value
  enable() / disable()                                    kit.arm and acts_ob.arm (Don's and Pam's arms()) become arm()

kit.py and acts_ob.py are not edited; a film that does not call enable() draws as before. canon_hands.setup() calls
enable() only when canon_hands.TAPER[0] is set (off until Tomas picks it, after the v6/v7 comparison)."""
import math

import kit
from kit import cut, ellipse

_ORIG = {}


def arm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    d1, d2 = d(a1), d(a1 + a2)
    ex, ey = sx + d1[0] * ln, sy + d1[1] * ln
    hx, hy = ex + d2[0] * ln, ey + d2[1] * ln
    hs, he, hw = (w + 3) / 2.0, (w + 1) / 2.0, (w - 4) / 2.0      # half widths: shoulder, elbow, wrist
    n1, n2 = (-d1[1], d1[0]), (-d2[1], d2[0])
    turn = d1[0] * d2[1] - d1[1] * d2[0]
    sg = 1 if turn >= 0 else -1                                   # the side the arm bends toward: the elbow's inside
    if abs(a2) > 4:
        mx, my = n1[0] + n2[0], n1[1] + n2[1]
        m = math.hypot(mx, my) or 1.0
        cosh = max(0.45, m / 2.0)                                 # cos of half the bend
        inner = [(ex + sg * mx / m * he / cosh, ey + sg * my / m * he / cosh)]
        b1, b2 = math.atan2(-sg * n1[1], -sg * n1[0]), math.atan2(-sg * n2[1], -sg * n2[0])
        dd = (b2 - b1 + math.pi) % (2 * math.pi) - math.pi
        outer = [(ex + he * math.cos(b1 + dd * i / 4.0), ey + he * math.sin(b1 + dd * i / 4.0)) for i in range(5)]
    else:
        inner = [(ex + sg * n1[0] * he, ey + sg * n1[1] * he)]
        outer = [(ex - sg * n1[0] * he, ey - sg * n1[1] * he)]
    b0 = math.atan2(sg * n1[1], sg * n1[0])                       # the shoulder, round, from the inner side round the back
    back = math.atan2(-d1[1], -d1[0])
    dd = (back - b0 + math.pi) % (2 * math.pi) - math.pi
    cap = [(sx + hs * math.cos(b0 + 2 * dd * i / 4.0), sy + hs * math.sin(b0 + 2 * dd * i / 4.0)) for i in range(4, -1, -1)]
    pts = (cap + inner + [(hx + sg * n2[0] * hw, hy + sg * n2[1] * hw), (hx - sg * n2[0] * hw, hy - sg * n2[1] * hw)]
           + outer[::-1])
    cut(k, pts, col, shadow=False, lw=2)
    if kit.ARM_RIM[0] and sum(col) < 0.6:                         # kit's opt-in rim for a black sleeve on a black suit
        c = k.c
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgb(*kit.ARM_RIM[0]); c.set_line_width(2.2); c.stroke()
    if kit.HAND[0]:
        kit.HAND[0](k, hx, hy, w * 1.15, skin, seed, d2, 1 if a2 >= 0 else -1)
    else:
        ellipse(k, hx, hy, w * 0.6, w * 0.6, skin, seed, shadow=False, lw=2)
    return hx, hy


def enable():
    """Before hands_lr.setup(): hands_lr wraps whatever kit.arm is when it is set up."""
    import acts_ob
    if _ORIG:
        return
    _ORIG["kit"], _ORIG["acts_ob"] = kit.arm, acts_ob.arm
    kit.arm = arm
    acts_ob.arm = arm


def disable():
    import acts_ob
    if not _ORIG:
        return
    kit.arm, acts_ob.arm = _ORIG.pop("kit"), _ORIG.pop("acts_ob")
