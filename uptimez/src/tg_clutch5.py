"""Raises for Everyone v5: a refined clutch for Pam's board_two (Tomas 13 Dec, option 3 polish: "the thumbs look like
hanging fifth fingers", "all four fingers identical"). of_cast.clutch (the canon row's drawing, v3) is not touched:
frozen films draw with it. This is the same hand, same anchor and side rule (hands_v6.clutch), with:
  - the thumb 22 % shorter and turned in toward the sheet's centre, pressing on it;
  - four fingers of four lengths: the middle longest, the little finger 15 % shorter and a touch narrower;
  - the wrist: a short tapered stub up the forearm's line into the sleeve, so the sleeve runs into the hand.
If Tomas approves it, it goes to uptimez as the row's next version (rules-hands-and-phones.md, board_two/clutch)."""
import math

import of_cast as oc

FINGERS = ((-0.40, 0.40, 0.22), (-0.13, 0.46, 0.225), (0.14, 0.42, 0.22), (0.41, 0.34, 0.19))   # (x, tip y, width)
THUMB = ((-0.56, 0.26), (-0.74, 0.46), 0.19)          # root, tip (in w), width: shorter, its tip in toward the sheet


def clutch(k, x, y, w, skin, arm=1, wrist=None):
    """arm: the hand's screen side (-1 the screen-left hand, mirrored as hands_v6.clutch). wrist: (dx, dy) in user units
    from (x, y) toward the elbow, for the stub into the sleeve (None: no stub)."""
    import hands_ps as hp
    hp._guard()
    c = k.c
    oc.log_grip(c, "clutch", x, y)
    c.save()
    if arm < 0:
        c.translate(2 * x, 0); c.scale(-1, 1)
        if wrist is not None:
            wrist = (-wrist[0], wrist[1])
    c.translate(x, y)
    if wrist is not None:                              # the wrist: from the back of the hand up the forearm, tapering
        n = math.hypot(*wrist) or 1.0
        ux, uy = wrist[0] / n, wrist[1] / n
        L = min(n, 0.55 * w)
        for col, lw in ((oc.INK, 0.46 * w + 4.4), (skin, 0.46 * w)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
            c.move_to(0, -0.18 * w); c.line_to(ux * L, -0.18 * w + uy * L); c.stroke()
    (rx, ry), (tx, ty), tw = THUMB
    oc._capsule(c, rx * w, ry * w, tx * w, ty * w, tw * w, skin)                    # the thumb, on the sheet
    c.save(); c.translate(0, -0.18 * w); c.scale(0.60 * w, 0.30 * w); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*oc.INK); c.set_line_width(2.2); c.stroke()
    for kx, tip, fw in FINGERS:                                                     # four fingers, down over the front
        oc._capsule(c, kx * w, -0.05 * w, kx * w, tip * w, fw * w, skin)
        c.set_source_rgb(*(oc.KNUCKLE[0] or (0.99, 0.93, 0.88)))
        c.arc(kx * w, -0.02 * w, 0.07 * w, 0, 2 * math.pi); c.fill()
    c.restore()


def board_two(k, cx, cy, bw, bh, w, skin, draw_board, wrists=(None, None)):
    """hands_v4.board_two's places (one clutch at each upper corner, 0.42 w in from the side), this clutch."""
    draw_board(k)
    for side, wr in zip((-1, 1), wrists):
        clutch(k, cx + side * (bw / 2 - 0.42 * w), cy - bh / 2, w, skin, side, wr)
