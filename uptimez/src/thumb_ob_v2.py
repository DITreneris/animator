"""Covers v2 for "The Onboarding" (The First Client), after the v23 film (14 Dec). v1 (thumb_ob.py) showed the
frame round his neck, a gag the v22 cut removed, in a navy title band, with eleven words on it.

Each cover is the film's own shot function drawn through a cover camera (vectors at 1080, never a cropped frame),
the faces chosen at 120 px, no bubbles, no wall signs; the headline in Lilita One on the plain wall.
A  NEVER LOSE IT.   4.3: Don, beaming, takes the roll of the Client's garage plan to the shredder; the Client's face.
B  NOT VERIFIED.    2.2: the robot's red paddle between Don's hand and the Client's.
C  WELCOME ABOARD.  8.2: the cannon has gone off: Don overjoyed, the Client deadpan under pieces of his own plan.
Usage: python3 thumb_ob_v2.py OUTDIR [A|B|C ...]
"""
import math
import os
import sys
import cairo
import kit
import brand
import ob_anim as A
import acts_ob as ac
import client_ob as co
import set_ob as st
from kit import INK

FACE = {}                                                  # who -> face, forced for the cover


def _force_faces():
    cl, dn = A.client, A.don

    def client(k, *a, **kw):
        if "CLIENT" in FACE:
            a = list(a)
            if len(a) >= 5:
                a[4] = FACE["CLIENT"]
            else:
                kw["face"] = FACE["CLIENT"]
        return cl(k, *a, **kw)

    def don(k, *a, **kw):
        if "DON" in FACE:
            kw["face"] = FACE["DON"]
        return dn(k, *a, **kw)
    A.client, A.don = client, don


_force_faces()


def headline(c, txt, y, size=150, col=(1, 1, 1)):
    """The film's joke type (Lilita One), white with a heavy ink outline and a soft drop."""
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 800:                                # clear of the right-hand button column (x > 940)
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2 - e.x_bearing
    c.move_to(x + 9, y + 11); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.30); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def stage(z, x0, y0, draw, title, ty=420):
    """The office set through a cover camera (window left x0, top y0, zoom z, set units), no wall frame, no sign;
    `draw(k)` puts the cast on it with the film's rigs; the headline on the plain wall above them."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    m = c.get_matrix(); m.invert(); A.BASE[0] = m; A.PX[0] = 2.0
    A.CUR.update(t=20.0, tl=0.5, d=2.0, u=0.25, shot="cover", n=240)
    A.OPT["bubbles"] = False
    k = kit.Ctx(c, 0)
    keep = (brand.mark, st.FRAME_AT, st.CANNON_LABEL[0], st.ficus)
    brand.mark = lambda *a_, **kw: None                    # no UptimeZ sign under the title
    st.ficus = lambda *a_, **kw: None                      # nor the little ficus on the door's ledge
    st.FRAME_AT = (-999, -999)                             # no OUR FIRST CLIENT plate: the headline is the only words
    st.CANNON_LABEL[0] = False
    try:
        A.world(k, x0, y0, z)
        draw(k)
        c.restore()
        A.light(k)
    finally:
        brand.mark, st.FRAME_AT, st.CANNON_LABEL[0], st.ficus = keep
    c.restore()
    headline(c, title, ty)
    return surf


F = A.F
CL = lambda x: (x - 4 * 0.66, F + co.HY * 0.66)            # the Client's head point for his feet at x (film scale)
DN = lambda x: (x, F + 14 - 302 * 0.75)                    # Don's


def draw_a(k):
    """NEVER LOSE IT.: Don, beaming, has the roll of the Client's plan; the shredder waits between them."""
    ac.shredder(k, st.SHRED_X, F, 1.0, fill=0.55)              # as in 4.4: the slot beside him, the roll going in
    A.client(k, *CL(152), 0.66, "open", FACE["CLIENT"], (0.7, 0.6), roll=False)
    A.don(k, 304, F + 14 - 302 * 0.75, 0.75, "set_down", (-1, 0.0), face=FACE["DON"])


def draw_b(k):
    """NOT VERIFIED.: his hand out to shake, Don's hand out, the robot's red paddle up between them."""
    A.client(k, *CL(150), 0.66, "offer", FACE["CLIENT"], (0.5, 0.6))
    A.don(k, *DN(290), 0.75, "hand_out", (-0.6, 0.7), face=FACE["DON"])
    A.robot(k, 220, F + 10, 0.58, "block", look=(0, 0))


def draw_c(k):
    """WELCOME ABOARD.: the cannon has gone off; Don overjoyed, the Client under pieces of his own plan."""
    ac.scatter(k, 120, 360, F + 12, 1.0, n=14, seed=9)
    A.client(k, *CL(150), 0.66, "open", FACE["CLIENT"], (0.9, 0.0), roll=False)
    A.don(k, *DN(268), 0.75, "hand_up", (-1, 0.0), strips=True, face=FACE["DON"])
    pieces(k, [(128, 498, 0.45), (176, 520, -0.6), (232, 470, 1.1), (96, 560, -0.2)], 0.42)
    st.confetti(k, 90, 420, 330, 640, n=26, seed=12, s=0.9)


def cover(key):
    z, x0, y0, draw, faces, title = SPEC[key]
    FACE.clear(); FACE.update(faces)
    return stage(z, x0, y0, draw, title)


def pieces(k, spots, s=1.0):
    """Big pieces of his own garage plan (the film's prop: a bay and its number), not confetti."""
    for j, (x, y, a) in enumerate(spots):
        ac.plan_strip(k, x, y, s, n=7 - j % 3, ang=a, seed=66 + j)


SPEC = {
    "A": (2.0, 94, 340, draw_a, {"CLIENT": "shock", "DON": "grin"}, "NEVER LOSE IT."),
    "B": (2.0, 62, 310, draw_b, {"CLIENT": "shock", "DON": "grin"}, "NOT VERIFIED."),
    "C": (2.25, 78, 338, draw_c, {"CLIENT": "exhausted", "DON": "grin"}, "WELCOME ABOARD."),
}
COVERS = {k_: (lambda k_=k_: cover(k_)) for k_ in SPEC}


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../the-onboarding"
    for key in (sys.argv[2:] or sorted(COVERS)):
        COVERS[key]().write_to_png(os.path.join(out, "ob_cover_v2_%s.png" % key))
        print("wrote", key)
