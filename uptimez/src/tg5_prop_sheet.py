"""Raises for Everyone v5, step 4: the prop sheet for joke A (Tomas's rule: a new prop or a known prop in a new
state gets its sheet, the thing, its black silhouette, before it goes into a shot).
Row 1: the turkey with 2, 1, 0 legs (film scale x2). Row 2: their black silhouettes. Row 3: the leg's flight in five
steps and held. Right: the row at feed size (x0.5 of film scale).
  python3 tg5_prop_sheet.py -> ../raises-for-everyone/regress/tg5_turkey_sheet.png"""
import os

import cairo
import kit
from kit import Ctx

import tg_props5 as tp

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raises-for-everyone", "regress")
BG = (0.93, 0.89, 0.82)


def cell(draw, w, h, sc, black=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    if not black:
        c.set_source_rgb(*BG); c.paint()
    c.scale(sc, sc)
    draw(Ctx(c, 0))
    if black:
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        o = cairo.Context(out); o.set_source_rgb(1, 1, 1); o.paint()
        o.set_source_rgb(0, 0, 0); o.mask_surface(s, 0, 0)
        return out
    return s


def main():
    os.makedirs(OUT, exist_ok=True)
    W, H = 1500, 980
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(1, 1, 1); c.paint()
    k0 = Ctx(c, 0)
    kit.text(k0, "Raises for Everyone v5 - joke A props: the turkey 2 / 1 / 0 legs, silhouettes, the leg's flight",
             W / 2, 30, 20, (0, 0, 0), font="Inter", bold=True)
    labels = ("2 legs (frame 0)", "1 leg (after the slap, 0.15 s)", "0 legs (after the tear, 17 s)")
    for i, legs in enumerate((2, 1, 0)):
        def d(k, legs=legs):
            tp.turkey(k, 100, 105, legs, 1.0, 984)
        for row, black in ((0, False), (1, True)):
            s = cell(d, 340, 190, 1.7, black)
            c.save(); c.translate(30 + i * 360, 60 + row * 210); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        kit.text(k0, labels[i], 30 + i * 360 + 170, 60 + 200, 14, (0.2, 0.2, 0.2), font="Inter")
        s = cell(d, 100, 56, 0.5)
        c.save(); c.translate(1120 + i * 115, 120); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    kit.text(k0, "feed size (x0.5)", 1280, 100, 13, (0.2, 0.2, 0.2), font="Inter")

    p0 = tp.leg_start(100, 190)
    p1 = (330, 150, 1.0, -160)

    def flight(k):
        tp.turkey(k, 100, 190, 1, 1.0, 984)
        for tt in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
            tp.flying_leg(k, tt, p0, p1, apex_h=110)
        k.c.set_source_rgba(0.8, 0.1, 0.1, 0.8); k.c.arc(p1[0], p1[1], 4, 0, 6.3); k.c.fill()
    s = cell(flight, 1080, 300, 1.4)
    c.save(); c.translate(30, 490); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    kit.text(k0, "the flight on one arc, six steps at their real places (t 0 .. 1): it leaves the turkey's right side, spins once, "
             "and settles to Don's held angle and size (red dot: where his hand closes)",
             W / 2, 820, 13, (0.2, 0.2, 0.2), font="Inter")
    p = os.path.join(OUT, "tg5_turkey_sheet.png")
    sheet.write_to_png(p)
    print("wrote", p)


if __name__ == "__main__":
    main()
