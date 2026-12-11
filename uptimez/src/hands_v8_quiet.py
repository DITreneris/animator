"""`quiet` attempt 2 (v8), step 1 of the hands migration (Tomas 11 Dec: "A"). Attempt 1 (v7's ridge) and v6 both read
"an oval with a bump on the inner side: a lump, a second layer" (2/2, docs/hands-attempts-v7.md). Before v8 is drawn in
the hand style, three outlines as silhouettes (rules section 0, step 2):

  a  mitten     one smooth piece out of the wrist, no thumb at all (as `quiet` from behind already is)
  b  thumb_in   the thumb a short finger along the front edge, its tip free: a small notch near the end, not a bump at
                the wrist
  c  curl       a relaxed hand longer than wide, the fingertips curling toward the body (a bean), the thumb hidden

Local drawers (c, w, skin, arm): the wrist at the origin, +x into the hand, the thumb side `arm` (hands_v6's frame).

  python3 hands_v8_quiet.py    -> pic_hands/quiet_v8_silhouettes_v1.png (and _270), labels 1 2 3 in a shuffled order;
                                  the key is printed, not drawn
"""
import math
import os
import random

import cairo

import hands_ps as hp
import hands_v6 as h6

INK, LW = hp.INK, hp.LW


def _outline(c, pts, skin):
    c.new_path(); c.move_to(*pts[0])
    for i in range(1, len(pts) - 2, 3):
        c.curve_to(*pts[i], *pts[i + 1], *pts[i + 2])
    c.close_path(); c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(LW); c.stroke()


def mitten(c, w, skin, arm):
    h6.wrist(c, w, skin)
    s = h6._side(arm)
    _outline(c, [(0.0, -0.24 * w), (0.30 * w, -0.40 * w), (0.92 * w, -0.40 * w), (0.98 * w, 0.0),
                 (1.02 * w, 0.40 * w), (0.30 * w, 0.42 * w), (0.0, 0.24 * w), (0.0, 0.0), (0.0, 0.0), (0.0, -0.24 * w)],
             skin)
    return s


def thumb_in(c, w, skin, arm):
    s = h6._side(arm)
    h6.wrist(c, w, skin)
    hp._cap(c, [(0.20 * w, s * 0.30 * w), (0.55 * w, s * 0.42 * w), (0.78 * w, s * 0.36 * w)], 0.22 * w, skin)   # thumb
    _outline(c, [(0.0, -s * 0.24 * w), (0.30 * w, -s * 0.40 * w), (0.92 * w, -s * 0.38 * w), (0.96 * w, 0.0),
                 (0.98 * w, s * 0.20 * w), (0.70 * w, s * 0.30 * w), (0.40 * w, s * 0.30 * w),
                 (0.10 * w, s * 0.34 * w), (0.0, s * 0.30 * w), (0.0, s * 0.24 * w),
                 (0.0, 0.0), (0.0, 0.0), (0.0, -s * 0.24 * w)], skin)
    hp._cap(c, [(0.62 * w, s * 0.40 * w), (0.80 * w, s * 0.34 * w)], 0.20 * w, skin)                      # its free tip
    return s


def curl(c, w, skin, arm):
    s = h6._side(arm)
    h6.wrist(c, w, skin)
    _outline(c, [(0.0, -s * 0.24 * w), (0.40 * w, -s * 0.42 * w), (1.10 * w, -s * 0.40 * w), (1.18 * w, -s * 0.02 * w),
                 (1.24 * w, s * 0.30 * w), (0.98 * w, s * 0.42 * w), (0.86 * w, s * 0.20 * w),
                 (0.70 * w, s * 0.06 * w), (0.30 * w, s * 0.40 * w), (0.0, s * 0.24 * w),
                 (0.0, 0.0), (0.0, 0.0), (0.0, -s * 0.24 * w)], skin)
    return s


VARIANTS = {"a": mitten, "b": thumb_in, "c": curl}


def _figure(c, cx, top, hand, w=17, ln=48):
    """A black torso with two hanging tapered arms and the hand at the end: the silhouette test's figure."""
    import arm_taper
    import kit
    k = kit.Ctx(c, 0)
    black = (0, 0, 0)
    c.new_path(); c.rectangle(cx - 40, top, 80, 150); c.set_source_rgb(*black); c.fill()
    c.new_path(); c.arc(cx, top - 34, 30, 0, 2 * math.pi); c.fill()
    old = kit.HAND[0]

    def H(k_, hx, hy, w_, skin, seed, d, side):
        c.save(); c.translate(hx, hy); c.rotate(math.atan2(d[1], d[0])); hand(c, w_, black, side); c.restore()
    kit.HAND[0] = H
    try:
        for side, a1 in ((-1, -7), (1, 7)):
            arm_taper.arm(k, cx + side * 48, top + 10, a1, -side * 3, black, black, 1, ln, w)
    finally:
        kit.HAND[0] = old


def sheet(seed=8):
    hp_ink = hp.INK
    order = list(VARIANTS)
    random.Random(seed).shuffle(order)
    tile, H = 270, 560
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, tile * 3, H)
    c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    import hands_ps
    import hands_v6
    hands_ps.INK = (0, 0, 0); hands_v6.INK = (0, 0, 0)
    global INK
    INK = (0, 0, 0)
    try:
        for i, key in enumerate(order):
            c.save(); c.translate(i * tile, 0)                               # the figure, at the feed's size
            c.rectangle(0, 0, tile, 300); c.clip()
            c.translate(tile / 2, 110); c.scale(1.3, 1.3); c.translate(-tile / 2, -70)
            _figure(c, tile / 2, 70, VARIANTS[key])
            c.restore()
            c.save(); c.translate(i * tile, 300)                             # her screen-right hand, three times larger
            c.rectangle(0, 0, tile, 260); c.clip()
            c.translate(tile / 2, 120); c.scale(3.0, 3.0); c.translate(-(tile / 2 + 52), -180)
            _figure(c, tile / 2, 70, VARIANTS[key])
            c.restore()
            c.set_source_rgb(0.2, 0.2, 0.2); c.select_font_face("Inter", 0, 1); c.set_font_size(24)
            c.move_to(i * tile + 14, 290); c.show_text(str(i + 1))
            if i:
                c.set_source_rgb(0.7, 0.7, 0.7); c.set_line_width(1)
                c.move_to(i * tile + 0.5, 0); c.line_to(i * tile + 0.5, H); c.stroke()
    finally:
        hands_ps.INK = hp_ink; hands_v6.INK = hp_ink; INK = hp_ink
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-blueprint", "rough_work", "pic_hands")
    p = os.path.join(out, "quiet_v8_silhouettes_v1.png"); s.write_to_png(p)
    return p, {str(i + 1): k for i, k in enumerate(order)}


if __name__ == "__main__":
    p, key = sheet()
    print(p, "key:", key)


# ---------------------------------------------------------------- `quiet` v8 in the hand style (Tomas 11 Dec: "taip")
def quiet_v8(c, w, skin, arm):
    """`curl` (silhouettes 2/2): a relaxed hand longer than wide, the fingertips curling toward the body and a little
    back toward the wrist (the toe the viewers saw enlarged pointed sideways), the thumb hidden behind. The hand first,
    then the canon's wrist over its base, so wrist and hand are one outline (v7's joint, kept).
    11 Dec (Tomas: "B"): the palm's edge from the curled tips back to the wrist is straight; the first drawing dipped
    there and rose again, a heel and an instep: "a sock, a boot"."""
    s = h6._side(arm)
    _outline(c, [(0.10 * w, -s * 0.22 * w), (0.40 * w, -s * 0.42 * w), (1.08 * w, -s * 0.40 * w), (1.16 * w, -s * 0.02 * w),
                 (1.22 * w, s * 0.30 * w), (1.02 * w, s * 0.42 * w), (0.86 * w, s * 0.34 * w),
                 (0.60 * w, s * 0.31 * w), (0.30 * w, s * 0.26 * w), (0.10 * w, s * 0.22 * w),      # the palm's edge: straight
                 (0.10 * w, 0.0), (0.10 * w, 0.0), (0.10 * w, -s * 0.22 * w)], skin)               # back to the wrist (B)
    hp._crease(c, [(0.86 * w, s * 0.34 * w), (0.94 * w, s * 0.16 * w)], 1.3)           # where the curled tips fold
    h6.wrist(c, w, skin)
    c.new_path(); c.rectangle(0.04 * w, -0.212 * w, 0.14 * w, 0.424 * w)                 # no line across the joint:
    c.set_source_rgb(*skin); c.fill()                                                   # skin over the seam, the wrist's
    c.set_source_rgb(*INK); c.set_line_width(LW); c.set_line_cap(1)                     # two lines run on into the hand
    for sg in (-1, 1):
        c.new_path(); c.move_to(0.0, sg * 0.226 * w); c.line_to(0.16 * w, sg * 0.235 * w); c.stroke()
    c.set_line_cap(0)


_V8 = {}


def enable():
    import hands_v4 as hv
    if _V8:
        return
    _V8["quiet"] = hv.DRAW.get("quiet")
    hv.DRAW["quiet"] = quiet_v8


def disable():
    import hands_v4 as hv
    if not _V8:
        return
    if _V8["quiet"] is None:
        hv.DRAW.pop("quiet", None)
    else:
        hv.DRAW["quiet"] = _V8["quiet"]
    _V8.clear()
