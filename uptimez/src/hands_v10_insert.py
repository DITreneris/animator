"""The canon's hands for a phone INSERT (accepted by Tomas, 8 Dec 2026: "tvirtinu"; docs/hands-attempts-v10-insert.md).

At film size (w 17 / 15) the rows stay as they are: `point_t` for a tap, `phone_grip` v4c for a phone. Enlarged about ten
times for an insert they read as "a ball with a rod, a lollipop" and "separate ovals, a boomerang thumb" (blind tests,
8 Dec). An insert draws these instead:

  tap_insert_v10(k, x, y, edge, w, skin, cuff, arm)   the pad at (x, y); the back of a pointing hand (the v6 fist's block
        and three knuckles, the index tapered with two joints, the thumb's base a bump), a tapered wrist, a forearm and
        a cuffed stub out of the frame edge. Attempt 2 over attempt 1 2/2, attempt 1 over point_t 2/2.
  phone_v5(k, x, y, s, screen, skin, thumb, cuff, stub)   the palm at (x, y) as v4c; four fingertips of four sizes round
        the far edge (on the bezel, never on the screen), the heel and a tapered thumb in one piece, a cuffed stub.
        Attempt 2 over attempt 1 2/2, attempt 1 over v4c 2/2 large.

Through canon_hands: canon_hands.tap_insert(...), canon_hands.phone_insert(...). Known and accepted as they are: the
thumb's bump on the tap ("an ear, not joined" 2/2), a thin wrist on both (2/2), the thumb and heel "a little like a boot"
(2/2). Both rows have had their two attempts.
"""
import math

import hands_ps as hp
import hands_v6 as h6
import hands_v9_pinch as h9
import of_cast as oc

INK, LW = hp.INK, hp.LW


def _side(arm):
    return -1 if arm < 0 else 1


def tap_local(c, w, skin, arm):
    """tap v10 in hands_ps's frame: +x along the forearm to the fingertip, the thumb on side `arm`."""
    s_ = _side(arm)
    h6.wrist(c, w, skin) if hasattr(h6, "wrist") else hp._wrist(c, w, skin)
    hp._blob(c, 0.30 * w, s_ * 0.47 * w, 0.26 * w, 0.13 * w, skin, rot=s_ * 0.18)          # the thumb's base, under the block
    iy = s_ * 0.335 * w                                                                      # the index, out of its knuckle
    idx = [(0.74 * w, iy), (1.12 * w, iy), (1.45 * w, iy), (1.72 * w, iy)]
    h9._tapered(c, idx, 0.27 * w, 0.21 * w, INK, 2 * LW)                                     # its outline, under the block
    for ky in (0.115, -0.115, -0.345):                                                       # middle, ring, little: curled
        hp._blob(c, 0.80 * w, s_ * ky * w, 0.15 * w, 0.125 * w, skin)
    h6._round_block(c, 0.02 * w, -0.48 * w, 0.82 * w, 0.48 * w, 0.22 * w, skin)              # the back of the hand
    for ky in (0.0, -0.23):
        hp._crease(c, [(0.66 * w, s_ * ky * w), (0.80 * w, s_ * ky * w)], 1.2)
    h9._tapered(c, [(0.66 * w, iy)] + idx, 0.27 * w, 0.21 * w, skin, 0.0)                    # its skin, over the block's edge
    for jx in (1.10, 1.42):                                                                  # two joints, on its outer half
        hp._crease(c, [(jx * w, iy + s_ * 0.03 * w), (jx * w, iy + s_ * 0.10 * w)], 1.0)


TAP_TIP = 1.66                                               # the pad that touches, along the forearm from the hand point


def tap_hand_point(x, y, d, w, arm):
    """The hand point that puts the index's PAD at (x, y): the index is not on the forearm's axis but 0.335 w to the
    thumb's side of it (8 Dec, The Onboarding 6.3: the pad landed beside the button it was aimed at)."""
    n = math.hypot(*d) or 1.0
    ux, uy = d[0] / n, d[1] / n
    o = _side(arm) * 0.335 * w
    return x - ux * TAP_TIP * w + uy * o, y - uy * TAP_TIP * w - ux * o


def tap_draw(k, x, y, w, skin, d, arm):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0]))
    tap_local(c, w, skin, arm)
    c.restore()


def tap_insert_v10(k, x, y, edge, w, skin, cuff=(0.20, 0.22, 0.30), arm=1, far=1100, attempt=2):
    """row tap_insert with the v10 hand: the pad at (x, y), the forearm and a cuffed stub out of the frame edge.
    attempt 2 (blind test 1: "the wrist's sides are heavy, a bottle neck" 2/2): the forearm starts where the tapered
    wrist ends, flat, so its outline no longer shows beside the narrower wrist."""
    d = {"bottom": (0.0, -1.0), "right": (-1.0, 0.0), "left": (1.0, 0.0)}[edge]
    hx, hy = tap_hand_point(x, y, d, w, arm)
    c = k.c
    ex, ey = hx - d[0] * far, hy - d[1] * far
    f0 = 0.3 if attempt == 1 else 0.58
    for col, lw_ in ((INK, (0.62 if attempt == 1 else 0.58) * w + 2 * LW), (skin, (0.62 if attempt == 1 else 0.58) * w)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(1 if attempt == 1 else 0)
        c.move_to(hx - d[0] * f0 * w, hy - d[1] * f0 * w); c.line_to(ex, ey); c.stroke()
    cx0, cy0 = hx - d[0] * 0.9 * w, hy - d[1] * 0.9 * w
    for col, lw_ in ((INK, 0.90 * w + 2 * LW), (cuff, 0.90 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
        c.move_to(cx0, cy0); c.line_to(ex, ey); c.stroke()
    tap_draw(k, hx, hy, w, skin, d, arm)


def phone_v5(k, x, y, s, screen, skin, thumb=-1, cuff=(0.20, 0.22, 0.30), stub=True, far=1100, attempt=2):
    """phone hold v5, upright, the palm at (x, y) as v4c: thumb: the screen side of the thumb (-1 left)."""
    hold_v5(k, x, y, s, skin, thumb, "back", cuff=cuff, stub=stub, far=far, attempt=attempt)
    oc.phone(k, x, y - 22.0 * s, s, screen)
    hold_v5(k, x, y, s, skin, thumb, "front", attempt=attempt)


def hold_v5(k, x, y, s, skin, thumb=-1, part="back", cuff=(0.20, 0.22, 0.30), stub=True, far=1100, attempt=2):
    """The v5 hold in two passes, for a film that draws its own device between them (a tablet): part "back" (the stub,
    the palm, its side and heel: BEFORE the device), "front" (the four fingertips and the thumb: AFTER it). The device is
    the phone's size against the hand: 44 s wide, its bottom edge 16 s below (x, y)... above it: its middle at
    (x, y - 22 s). A wider device needs a bigger s; the hand is never stretched."""
    c = k.c
    t_, fr = thumb, -thumb
    w, edge = 26.0 * s, 22.0 * s
    grow = 2 * LW * (s if s > 1.5 else 1.0) ** 0.5
    c.save(); c.translate(x, y)

    def stroke(pts, t0, t1, col, extra):
        h9._tapered(c, pts, t0, t1, col, extra)

    heel = [(t_ * 0.10 * w, 0.52 * w), (t_ * (edge - 2.0 * s), 24.0 * s)]
    if attempt == 2:                                           # blind test 1: "the thumb joins at a sharp notch, a separate
        heel = [(t_ * 0.10 * w, 0.52 * w), (t_ * 12.0 * s, 22.5 * s), (t_ * (edge + 0.5 * s), 22.5 * s)]   # lozenge" 2/2: one curve
    side = [(fr * 0.40 * w, 0.66 * w), (fr * (edge + 2.5 * s), 0.20 * w), (fr * (edge + 3.0 * s), -4.0 * s)]
    thb = [(t_ * (edge - 2.0 * s), 24.0 * s), (t_ * (edge + 3.0 * s), 15.0 * s), (t_ * (edge + 2.2 * s), 7.0 * s),
           (t_ * (edge - 1.4 * s), 1.5 * s)]
    if attempt == 2:
        thb = [(t_ * (edge + 0.5 * s), 22.5 * s), (t_ * (edge + 3.2 * s), 15.5 * s), (t_ * (edge + 2.4 * s), 7.5 * s),
               (t_ * (edge - 1.4 * s), 2.0 * s)]
    if part == "back":
        for col, extra in ((INK, grow), (skin, 0.0)):                                        # behind the device
            if stub:
                for cc, lw_ in (((INK, 0.62 * w + extra), (skin, 0.62 * w)) if col == INK else ((skin, 0.62 * w),)):
                    c.set_source_rgb(*cc); c.set_line_width(lw_); c.set_line_cap(1)
                    c.move_to(0, 0.6 * w); c.line_to(0, far); c.stroke()
            c.save(); c.translate(0, 0.46 * w); c.scale(0.66 * w + extra / 2, 0.44 * w + extra / 2)
            c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col); c.fill()
            stroke(side, 9.0 * s, 8.0 * s, col, extra)
            stroke(heel, 0.33 * w, 0.33 * w, col, extra)
        if stub:
            for col, lw_ in ((INK, 0.90 * w + grow), (cuff, 0.90 * w)):
                c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
                c.move_to(0, 1.25 * w); c.line_to(0, far); c.stroke()
        c.restore()
        return
    # four fingertips round the far edge: each comes from behind the device, its pad on the bezel (never on the screen)
    # fy, how far its pad comes onto the bezel, thickness, how far it stands out past the edge, its slant
    fingers = [(-25.0, 3.2, 0.245, 3.4, -0.6), (-16.3, 3.8, 0.26, 3.4, -0.6), (-7.6, 3.5, 0.25, 3.4, -0.6), (1.1, 2.6, 0.225, 3.4, -0.6)]
    if attempt == 2:                                           # blind test 1: "four identical, a stack of sausages" 2/2:
        fingers = [(-25.3, 3.0, 0.235, 3.0, -1.5), (-16.6, 3.9, 0.265, 4.4, -0.7), (-7.6, 3.6, 0.25, 4.0, 0.2),   # four lengths,
                   (0.6, 2.3, 0.205, 2.4, 1.2)]                                                             # fanned
    for col, extra in ((INK, grow), (skin, 0.0)):
        for fy, tip_in, t, out, slant in fingers:
            pts = [(fr * (edge + out * s), (fy + slant) * s), (fr * (edge + 0.2 * s), fy * s), (fr * (edge - tip_in * s), (fy - slant * 0.5 + 0.4) * s)]
            stroke(pts, t * w, t * w * 0.9, col, extra)
    for col, extra in ((INK, grow), (skin, 0.0)):
        stroke(thb, 0.33 * w, 0.26 * w, col, extra)
    if attempt == 2:                                           # the heel and the thumb are one piece: no line across the join
        c.save(); c.rectangle(-10 * w, 17.5 * s, 20 * w, 10 * w); c.clip()               # below the device only
        stroke([heel[0], heel[1], heel[2], thb[1]], 0.33 * w, 0.33 * w, skin, 0.0)
        c.restore()
    jx, jy = thb[2]
    hp._crease(c, [(jx - t_ * 0.04 * w, jy - 0.01 * w), (jx - t_ * 0.12 * w, jy + 0.02 * w)], max(1.2, 0.3 * grow))
    c.restore()
