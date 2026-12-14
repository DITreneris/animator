"""Row press_two (13 Dec 2026, Tomas picked "2"): two fingertips press a sticker onto a coat, close-up, the hand out of
the frame's edge. Built on tap_insert v10 (hands_v10_insert: the back of the hand, the tapered wrist, the forearm and a
cuff from the edge) with the middle finger out beside the index: about 17 % shorter, 10 deg toward it, a slight bend, the
web between them filled; both pads ON the thing pressed (drawn after it). The thumb follows the anatomy rule (elbow
below: thumb up, arm=-1 for a forearm rising from the left edge).
Test, docs/hands-press-two-test-v1.md: two fresh viewers, three hands. The old two capsules read "sticks, chopsticks, a
pole" 2/2; tap_insert and this row read as a hand 2/2, but as pointing while the pad only touched the edge; with the pads
on the sticker they read as a press. First use: animator Office Noir v10, shot 7B (its copy: uptimez/src/on10_press.py)."""
import math
import hands_ps as hp
import hands_v6 as h6
import hands_v9_pinch as h9
import hands_v10_insert as h10

INK, LW = hp.INK, hp.LW
ANG = -0.25                         # the forearm rises from the left edge: elbow below, so the thumb is up (arm=-1)
W = 86.0


def press2_local(c, w, skin, arm):
    s_ = -1 if arm < 0 else 1
    h6.wrist(c, w, skin)
    hp._blob(c, 0.30 * w, s_ * 0.47 * w, 0.26 * w, 0.13 * w, skin, rot=s_ * 0.18)          # the folded thumb's base
    iy, my = s_ * 0.335 * w, s_ * 0.06 * w
    idx = [(0.74 * w, iy), (1.12 * w, iy), (1.45 * w, iy), (1.72 * w, iy)]
    a = -s_ * math.radians(10)

    def rot(p):
        x0, y0 = 0.74 * w, my
        dx, dy = p[0] - x0, p[1] - y0
        return (x0 + dx * math.cos(a) - dy * math.sin(a), y0 + dx * math.sin(a) + dy * math.cos(a))
    mid = [rot(p) for p in [(0.74 * w, my), (1.06 * w, my + s_ * 0.02 * w), (1.34 * w, my + s_ * 0.06 * w),
                             (1.56 * w, my + s_ * 0.06 * w)]]
    h9._tapered(c, mid, 0.26 * w, 0.20 * w, INK, 2 * LW)
    h9._tapered(c, idx, 0.27 * w, 0.21 * w, INK, 2 * LW)
    for ky in (-0.115, -0.345):                                                             # ring and little, curled
        hp._blob(c, 0.80 * w, s_ * ky * w, 0.15 * w, 0.125 * w, skin)
    h6._round_block(c, 0.02 * w, -0.48 * w, 0.82 * w, 0.48 * w, 0.22 * w, skin)
    for ky in (0.0, -0.23):
        hp._crease(c, [(0.66 * w, s_ * ky * w), (0.80 * w, s_ * ky * w)], 1.2)
    # the web between the two fingers: skin over the outlines where they meet, so no dark wedge shows at their base
    mx1, my1 = rot((1.00 * w, my))
    c.new_path(); c.move_to(0.66 * w, iy); c.line_to(1.00 * w, iy); c.line_to(mx1, my1); c.line_to(0.66 * w, my)
    c.close_path(); c.set_source_rgb(*skin); c.fill()
    h9._tapered(c, [(0.66 * w, my)] + mid, 0.26 * w, 0.20 * w, skin, 0.0)
    h9._tapered(c, [(0.66 * w, iy)] + idx, 0.27 * w, 0.21 * w, skin, 0.0)
    ex, ey = rot((1.10 * w, my))                                                            # one crease where they part
    hp._crease(c, [(0.90 * w, (iy + my) / 2), (1.00 * w, (iy + my1) / 2 + s_ * 0.0 * w), (ex, (iy + ey) / 2)], 1.2)
    for jx in (1.10, 1.42):                                                                 # the index's two joints
        hp._crease(c, [(jx * w, iy + s_ * 0.03 * w), (jx * w, iy + s_ * 0.10 * w)], 1.0)
    jx_, jy_ = rot((1.12 * w, my))
    hp._crease(c, [(jx_, jy_ - s_ * 0.03 * w), (jx_, jy_ + s_ * 0.05 * w)], 1.0)            # the middle's joint


def press_from_left(k, tip, skin, cuff, w=W, arm=-1, ang=ANG):
    """The index pad at tip; the forearm and the cuff out of the frame's left edge along ang (as tap_insert_v10)."""
    dvec = (math.cos(ang), math.sin(ang))
    hx, hy = h10.tap_hand_point(tip[0], tip[1], dvec, w, arm)
    c = k.c; far = 1100
    ex, ey = hx - dvec[0] * far, hy - dvec[1] * far
    for col, lw_ in ((INK, 0.58 * w + 2 * LW), (skin, 0.58 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
        c.move_to(hx - dvec[0] * 0.58 * w, hy - dvec[1] * 0.58 * w); c.line_to(ex, ey); c.stroke()
    cx0, cy0 = hx - dvec[0] * 0.9 * w, hy - dvec[1] * 0.9 * w
    for col, lw_ in ((INK, 0.90 * w + 2 * LW), (cuff, 0.90 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw_)
        c.move_to(cx0, cy0); c.line_to(ex, ey); c.stroke()
    c.save(); c.translate(hx, hy); c.rotate(ang); press2_local(c, w, skin, arm); c.restore()
