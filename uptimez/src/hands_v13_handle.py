"""Row handle_grip, attempt v6 (13 Dec 2026, Tomas "A"): the handle grip at FILM size.

Why: v5b (29 Nov) is drawn as four finger bars, a thumb and a palm, each with a 2-unit outline. In a film the grip is
about 11-18 px wide (Pam's mug in The Double Agent 8.1h, rig scale 0.66): the outlines are as thick as the fingers and the
hand reads as "a dark barcode, a black knot" (animator da_15b_8_1h_mug_A_v1.png; this repo's
compare_handle_grip_canon_vs_lib3.png at 25 %). The rules page: "a hand at film size is a silhouette: joints, pads and nails
are noise there; what reads is the outline."

v6, the same anchors and parts as v5b (so a film swaps it in without moving an arm):
  - ONE outline round the whole hand (wrist, palm, the four fingers as one mitten), its width scaled with the hand
    (2.0 at the sheet's male 17, never under 1.0);
  - the fingers wrap: the mitten crosses the handle and its front edge is round, with the handle showing ABOVE and BELOW
    the fist (the wrap shows by the handle going in and coming out, not by finger lines);
  - three short creases from the front edge only (the fingers' gaps), drawn thin and only when the hand is 14 units or more;
  - the thumb: one bump over the mitten's top at the index end, inside the outline's silhouette.
part "back": the wrist and the back of the palm, BEFORE the handle; "front": the mitten and the thumb, AFTER it.
"""
import math

import kit

REF_W = 17.0


def _lw(w):
    """the canon's 2.0 at the sheet's sizes; thinner only when the hand is smaller than the sheet's male 17 (never < 1)"""
    return max(1.0, 2.0 * min(1.0, w / REF_W))


def wrist_anchor(x, y, w, ang, arm=1):
    """As hands_v4.wrist_anchor_v5b: the rig's arm runs into this point."""
    sx = -1 if arm >= 0 else 1
    a = ang + math.pi / 2
    lx = -0.98 * w * sx
    return x + lx * math.cos(a), y + lx * math.sin(a)


def _mitten(c, w):
    """the four fingers as one shape round the handle: from the knuckles (x -0.42 w) over the handle to its far side,
    the front edge round; y runs along the handle (index at -y)."""
    c.new_path()
    c.move_to(-0.42 * w, -0.40 * w)
    c.curve_to(-0.10 * w, -0.46 * w, 0.20 * w, -0.44 * w, 0.27 * w, -0.30 * w)      # over the top (the index)
    c.curve_to(0.36 * w, -0.12 * w, 0.36 * w, 0.16 * w, 0.24 * w, 0.32 * w)          # the round front edge
    c.curve_to(0.14 * w, 0.44 * w, -0.16 * w, 0.44 * w, -0.42 * w, 0.36 * w)        # under (the little finger), shorter
    c.close_path()


def _thumb(c, w):
    c.new_path()
    c.move_to(-0.44 * w, -0.30 * w)
    c.curve_to(-0.36 * w, -0.56 * w, 0.06 * w, -0.58 * w, 0.14 * w, -0.42 * w)
    c.curve_to(0.18 * w, -0.34 * w, 0.10 * w, -0.28 * w, 0.0, -0.31 * w)
    c.curve_to(-0.16 * w, -0.36 * w, -0.30 * w, -0.30 * w, -0.40 * w, -0.22 * w)
    c.close_path()


def handle_grip_v6(c, x, y, w, ang, skin, arm=1, handle=None, part="all", ink=None):
    INK_ = ink or kit.INK
    lw = _lw(w)
    sx = -1 if arm >= 0 else 1

    def frame():
        c.translate(x, y); c.rotate(ang + math.pi / 2); c.scale(sx, 1)
    if part in ("all", "back"):
        c.save(); frame()
        top = lambda: (c.move_to(-0.98 * w, -0.21 * w),
                       c.curve_to(-0.70 * w, -0.24 * w, -0.52 * w, -0.34 * w, -0.36 * w, -0.40 * w))
        bot = lambda: (c.move_to(-0.36 * w, 0.36 * w),
                       c.curve_to(-0.52 * w, 0.30 * w, -0.70 * w, 0.23 * w, -0.98 * w, 0.21 * w))
        c.new_path(); top(); c.line_to(-0.36 * w, 0.36 * w)
        c.curve_to(-0.52 * w, 0.30 * w, -0.70 * w, 0.23 * w, -0.98 * w, 0.21 * w); c.close_path()
        c.set_source_rgb(*skin); c.fill()                                 # the wrist and the palm: only their two edges
        c.set_source_rgb(*INK_); c.set_line_width(lw)                     # are lines (no seam where the fingers start)
        c.new_path(); top(); c.stroke(); c.new_path(); bot(); c.stroke()
        c.restore()
    if part == "back":
        return
    if handle and part == "all":
        handle(c)
    c.save(); frame()
    _mitten(c, w)                                                         # the outline first (wide), then the skin over its
    c.set_source_rgb(*INK_); c.set_line_width(2 * lw); c.stroke_preserve()   # inner half: one outline, no inner seams
    c.set_source_rgb(*skin); c.fill()
    _thumb(c, w)
    c.set_source_rgb(*INK_); c.set_line_width(2 * lw); c.stroke_preserve()
    c.set_source_rgb(*skin); c.fill()
    c.new_path(); c.rectangle(-0.50 * w, -0.40 * w, 0.30 * w, 0.78 * w)    # the palm and the mitten joined (no seam at the
    c.set_source_rgb(*skin); c.fill()                                     # knuckles)
    c.set_source_rgb(*skin)
    _mitten(c, w); c.fill()
    _thumb(c, w); c.fill()
    c.set_source_rgb(*INK_); c.set_line_width(lw); c.set_line_cap(1)    # the thumb's lower edge over the index: one line
    c.new_path(); c.move_to(-0.40 * w, -0.22 * w); c.curve_to(-0.28 * w, -0.32 * w, -0.08 * w, -0.34 * w, 0.02 * w, -0.31 * w)
    c.curve_to(0.10 * w, -0.28 * w, 0.16 * w, -0.33 * w, 0.14 * w, -0.40 * w); c.stroke(); c.set_line_cap(0)
    if w >= 14:                                                           # the fingers' gaps: three short creases from the
        c.set_source_rgb(*INK_); c.set_line_width(max(0.8, 0.6 * lw)); c.set_line_cap(1)   # front edge
        for fy in (-0.14, 0.04, 0.20):
            c.move_to(0.30 * w, fy * w); c.line_to(0.18 * w, fy * w + 0.02 * w); c.stroke()
        c.set_line_cap(0)
    c.restore()


def sheet_draw(c, x, y, w, skin, arm):
    """The class sheet's signature (bp_hand_sheet_v4.DRAWERS)."""
    import bp_hand_sheet as v1
    handle_grip_v6(c, x, y, w, -math.pi / 2, skin, arm, handle=lambda cc: v1._handle(cc, x, y, w))
