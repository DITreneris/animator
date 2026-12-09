"""Covers for the two "Corporate Paradise" remixes, drawn with the films' own rigs (docs/rules-covers.md,
lesson 284), 1080x1920 (drawn at 540x960, 2x).

THE BLUEPRINT (part 1, The Onboarding's rigs: ob_anim, client_ob, acts_ob, set_ob)
  A  SAFE WITH US.   object: the roll going into the shredder. Don blissful, pushing it in; the Client behind, shocked.
  B  WHERE'S MY PLAN? object: the blue strips raining down. The Client outraged in front; Don behind, grinning.
  C  ZERO RESULTS.   object: the bin full of strips. Both over it: the Client staring in, Don proud of it.
UPTIME 99.9 (part 2, The Offer's rigs: of_cast, of_set)
  A  UPTIME 99.9     object: the MY GARAGES plan on fire. Father calm in front; the Client behind, bored.
  B  UPTIME 99.9     object: the phone. Don on the throne, sweating, DAD on his phone.
  C  UPTIME 99.9     object: the burning plan behind the deal: Father and the Client, the guard's lighter.

Usage: python3 cover_blueprint.py [outdir]  (default: this folder)
"""
import os
import sys
import math
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src")
sys.path.insert(0, SRC)
os.chdir(SRC)
# The Onboarding's rigs import client_of, whose patch of client_ob.client no longer applies since Office Noir 2 v44
# (a45ad4b changed client_ob). Pin client_ob to the version The Onboarding v22 was built with, read from git.
import subprocess  # noqa: E402
import tempfile  # noqa: E402
_PIN = tempfile.mkdtemp(prefix="pin_ob_")
with open(os.path.join(_PIN, "client_ob.py"), "w") as _f:
    _f.write(subprocess.check_output(["git", "show", "a45ad4b^:uptimez/src/client_ob.py"], text=True))
sys.path.insert(0, _PIN)
import kit  # noqa: E402
import brand  # noqa: E402

INK = (0.13, 0.11, 0.10)
W, H = 540, 960


def headline(c, txt, y, size=120, col=(1, 1, 1), rot=0.0):
    """The jokes' title type (Lilita One), white on a dark outline, at 1080 px."""
    c.save(); c.translate(572, y); c.rotate(rot)          # a little right of centre: the small mark sits at its left
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 840:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = -e.x_advance / 2
    c.move_to(x + 8, 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, 0); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(size * 0.14); c.set_line_join(1); c.stroke_preserve()   # v2 (review 9 Dec): 22 % thinner
    c.set_source_rgb(*col); c.fill()
    c.restore()


def small_mark(c, x=44, y=246, s=68):          # v2: 17 % bigger
    """The brand once, small (inside the grid crop, clear of the bottom UI)."""
    brand.mark(c, x, y, s, zzz=False)


def lit_wall(c, cx, cy, r, col=None):
    g = cairo.RadialGradient(cx, cy, 30, cx, cy, r)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, 0.45); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0)
    c.set_source(g); c.paint()


# ------------------------------------------------------------------ part 1: The Onboarding's rigs
def _ob():
    import ob_anim as a
    return a


def ob_stage(draw, cam=None):
    a = _ob()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2 * W, 2 * H)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    m = c.get_matrix(); m.invert(); a.BASE[0] = m; a.PX[0] = 2.0
    a.CUR.update(t=30.0, tl=0.6, d=1.9, u=0.3, shot="9.9", n=48)
    k = kit.Ctx(c, 0)
    a.wall(k)
    if cam:                                   # (cx, cy, z): the point that lands at the frame's (270, 560), and the zoom
        cx, cy, z = cam
        c.translate(270, 560); c.scale(z, z); c.translate(-cx, -cy)
    draw(a, k, c)
    c.restore()
    return surf, c


def roll_in(a, k, x, top, y_end, s):
    """The blue roll half into the slot: clipped at the shredder's mouth (as 4.5 draws it)."""
    c = k.c
    c.save(); c.rectangle(0, -100, W, top + 14 + 100); c.clip()
    a.ac.roll(k, x, y_end, s, 0.0, ln=110)
    c.restore()


def strips_rain(a, k, n, seed, box, s=1.4):
    x0, y0, x1, y1 = box
    a.st.confetti(k, x0, y0, x1, y1, n=n, seed=seed, s=s)


def p1_a():
    """SAFE WITH US.: Don, blissful, pushing the roll into the shredder; the Client behind him, shocked."""
    def d(a, k, c):
        lit_wall(c, 270, 520, 460)
        a.client(k, 375, 410, 1.25, "stand", "shock", look=(-1.0, 1.2))
        sx, sfl, ss = 138, 900, 1.7
        top = sfl - 112 * ss + 8
        roll_in(a, k, sx, top, top - 30, 1.5)
        a.don(k, 230, 470, 1.25, "push", look=(-1, 0.5), shut=True, face="grin")
        a.ac.shredder(k, sx, sfl, ss, fill=0.5)
    surf, c = ob_stage(d, (270, 560, 1.3))
    headline(c, "SAFE WITH US.", 330)
    small_mark(c)
    return surf


def plan_pieces(a, k, pieces):
    """v2 (review: "blue birthday confetti"): a few big strips of the plan itself, a garage and its number on each
    (acts_ob.plan_strip, the strip the film puts in his palm); 7 keeps its red ring."""
    keep = a.ac.GARAGES[0]
    try:
        for x, y, s, n, ang in pieces:
            a.ac.GARAGES[0] = (n == 7)
            a.ac.plan_strip(k, x, y, s, n=n, ang=ang, seed=60 + n)
    finally:
        a.ac.GARAGES[0] = keep


def p1_b():
    """WHERE'S MY PLAN? v2: the Client in front, suspicious and angry (kit 'suspicious', picked at 120 px), big pieces
    of his plan coming down round him; Don behind, pleased with himself, 7 % further in."""
    def d(a, k, c):
        lit_wall(c, 270, 420, 420)
        a.don(k, 380, 450, 1.0, "pro", look=(-1, 0.2), face="grin")
        a.client(k, 230, 540, 1.45, "open", "suspicious", look=(0.2, -0.5))
        strips_rain(a, k, 10, 5, (10, 330, 530, 880), s=1.4)
        plan_pieces(a, k, [(96, 430, 1.25, 7, -0.35), (470, 640, 1.15, 3, 0.45), (96, 760, 1.05, 9, 0.25),
                           (300, 352, 0.95, 1, 1.25)])
    surf, c = ob_stage(d, (270, 600, 1.25))
    headline(c, "WHERE'S MY PLAN?", 330)
    small_mark(c)
    return surf


def p1_c():
    """ZERO RESULTS.: the bin full of strips; the Client staring into it, Don proud of it."""
    def d(a, k, c):
        lit_wall(c, 270, 420, 420)
        a.client(k, 150, 470, 1.25, "stand", "shock", look=(0.8, 1.6))
        a.don(k, 400, 500, 1.15, "holds", look=(-1, 0.6), shut=True, face="grin")
        a.ac.shredder(k, 270, 1000, 2.2, fill=0.95)
    surf, c = ob_stage(d, (270, 600, 1.25))
    headline(c, "ZERO RESULTS.", 330)
    small_mark(c)
    return surf


# ------------------------------------------------------------------ part 2: The Offer's rigs (of_scenes.render)
def _of():
    import of_scenes as sc
    import of_set as gs
    byid = {}
    for _t, _p, n, shots in sc.SCENES:
        for sh in shots:
            byid[sh["id"]] = (sh, n)
    return sc, gs, byid


def of_shot(sid, cam=None, state=None, no_sign=True):
    """One of the film's own set-ups drawn through the film's renderer, with our camera; the GARAGE 7 sign off
    (nothing behind the title)."""
    import copy
    sc, gs, byid = _of()
    sh, n = byid[sid]
    sh = copy.deepcopy(sh)
    if cam:
        sh["cam"] = cam
    sh["state"].update(state or {})
    keep = gs.sign
    if no_sign:
        gs.sign = lambda *a, **kw: None
    try:
        surf, f, cam_, msgs = sc.render(sh, n)
    finally:
        gs.sign = keep
    return surf


def lowered(surf, dy, dx=0):
    """The picture moved down dy px (1080 scale), the top filled with its own top row: a plain wall for the title."""
    import numpy as np
    from PIL import Image
    w, h = surf.get_width(), surf.get_height()
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)[:, :w].copy()
    if dy > 0:
        a = np.concatenate([np.repeat(a[:1], dy, axis=0), a[:-dy]], axis=0)
    if dx > 0:                                   # the picture moved left dx px, the right edge filled with its own column
        a = np.concatenate([a[:, dx:], np.repeat(a[:, -1:], dx, axis=1)], axis=1)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = np.frombuffer(out.get_data(), np.uint8).reshape(h, out.get_stride() // 4, 4)
    buf[:, :w] = a; buf[..., 3] = 255
    out.mark_dirty()
    return out


def p2_a():
    """UPTIME 99.9 v2: Don on the throne, DAD calling; one drop of sweat, a guilty sideways look (kit 'confused',
    picked at 120 px), the picture 40 px left so the shredder reads (The Offer 3.7)."""
    surf = lowered(of_shot("3.7", state=dict(don_over=dict(sweat=1, forward=1.0, face="confused", look=(0.9, 0.3)))), 240, 40)
    c = cairo.Context(surf)
    headline(c, "UPTIME 99.9", 340)
    small_mark(c)
    return surf


def p2_b():
    """UPTIME 99.9: the plan on fire over the guard's lighter; the Client sits on, bored (The Offer 1.3)."""
    surf = lowered(of_shot("1.3", (360, 640, 1.35), dict(fire=1.0, fire_t=2.0)), 260)
    c = cairo.Context(surf)
    headline(c, "UPTIME 99.9", 340)
    small_mark(c)
    return surf


def p2_c():
    """UPTIME 99.9: Father, calm, in front; the Client at the car; the burnt hole above them (The Offer 2.4)."""
    surf = lowered(of_shot("2.4", (450, 640, 1.5)), 260)
    c = cairo.Context(surf)
    headline(c, "UPTIME 99.9", 340)
    small_mark(c)
    return surf


def main(out):
    os.makedirs(out, exist_ok=True)
    for n, f in (("p1_A", p1_a), ("p1_B", p1_b), ("p1_C", p1_c), ("p2_A", p2_a), ("p2_B", p2_b), ("p2_C", p2_c)):
        f().write_to_png(os.path.join(out, f"blueprint_cover_{n}.png"))
        print(n)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE)
