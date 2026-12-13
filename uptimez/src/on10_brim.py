"""Office Noir v10, 10B beat 3 (13 Dec, his pick "1"): Don's own right arm (the pyjama rig's kit.arm, two bones of 48)
rises from the blanket's fold to the hat's brim by canon_hands.arm_ik, the elbow out on his own side (TUCK) and inside
the bend corridor (arm_check). The hand at its end is the film's brim hand (a mitten and one finger), drawn by the rig's
hand hook, then once more over the brim ("one hand, two passes"). v9 drew a sleeve from below the frame instead, which
the v10 camera lift left hanging mid-frame."""
import math
import kit
import don_on as d
import canon_hands

L1 = L2 = 48.0
SHOULDER = (40.0, d.BT + 14)                 # the rig's screen-right shoulder, rig units


def finger_hand(k, hx, hy, s, seed=871):
    """The brim hand in rig units (scaled by s): the palm centred at (hx, hy), one finger up to the brim."""
    kit.ellipse(k, hx, hy, 8 * s, 7 * s, d.SKIN, seed, shadow=False, lw=2.2)
    kit.cut(k, [(hx - 2.2 * s, hy - 4 * s), (hx + 2.2 * s, hy - 4 * s), (hx + 2.2 * s, hy - 10 * s),
                (hx - 2.2 * s, hy - 10 * s)], d.SKIN, shadow=False, lw=2.0)


DMIN = 58.0                                   # 2 x 48 x sin(37 deg): nearer than this, the elbow folds under 74


def pose_for(target):
    """target: the palm in rig units. Returns (pose tuple for don_pj, elbow, hand, faults). A target nearer the shoulder
    than DMIN is pushed out along the same line (the rise arcs round the shoulder: rules, "a target near the shoulder
    folds the arm")."""
    dx, dy = target[0] - SHOULDER[0], target[1] - SHOULDER[1]
    r = math.hypot(dx, dy) or 1e-6
    if r < DMIN:
        target = (SHOULDER[0] + dx / r * DMIN, SHOULDER[1] + dy / r * DMIN)
    best = None
    for mode in ("out", "low"):
        e, h = canon_hands.arm_ik(SHOULDER, target, L1, L2, elbow=mode, side=1)
        f = canon_hands.arm_check(SHOULDER, e, h, inward=-1)
        if best is None or (len(f) < len(best[3])):
            best = (mode, e, h, f)
        if not f:
            break
    _, e, h, f = best
    a1 = math.degrees(math.atan2(e[0] - SHOULDER[0], e[1] - SHOULDER[1]))
    a2 = math.degrees(math.atan2(h[0] - e[0], h[1] - e[1])) - a1
    left = kit.ARM_POSES["stand"][:2]
    return (left[0], left[1], a1, a2), e, h, f


def hook():
    """kit.HAND for the right arm only: the brim hand; the left keeps the rig's round hand."""
    def f(k, hx, hy, w, skin, seed, dirv, side):
        if hx > 0:
            finger_hand(k, hx, hy, 1.0)
        else:
            kit.ellipse(k, hx, hy, w / 1.15 * 0.6, w / 1.15 * 0.6, skin, seed, shadow=False, lw=2)
    return f
