"""DADDY'S HOME: Don from behind, the work frames for Gemini (Tomas 24 Dec: "Don is nugaros blogas"). The look is the canon turnaround's back (uptimez
don_library_T_turn.png, cells 5 and 16) in this film's own dress: navy vest, grey ear pieces, no band, no microphone, no hair, as he is from the front.
  python3 dh_back_order.py OUT      a flat grey ground, the head on one mark in both, his painted pointing hand already on the arm"""
import os
import sys

import cairo

import dh_loop2 as Q
import dh_back as db
import dh_gem_hands as GH
import of_scenes as osc
from kit import Ctx, INK, cut, ellipse

W, H, X, Y, S = 1080, 1350, 450, 480, 2.3
NAVY, SHIRT, PAD, GROUND = (0.125, 0.19, 0.33), (0.98, 0.98, 0.96), (0.56, 0.56, 0.57), (0.80, 0.81, 0.84)


def limb(c, *q):
    for e, col in ((3.0, INK), (0.0, SHIRT)):
        for a, b, wa, wb in q:
            osc._limb(c, a, b, wa, wb, col, e)


def figure(point):
    """his front's own proportions: the head a little wider than the body, sitting on the collar"""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(*GROUND); c.paint(); c.translate(X, Y); c.scale(S, S); k = Ctx(c, 0); C = db.SKIN
    limb(c, ((-88, 132), (-120, 260), 44, 40), ((-120, 260), (-124, 440), 40, 38))
    if point:
        el, hd = (196, 176), (170, 26); d = (hd[0] - el[0], hd[1] - el[1]); limb(c, ((88, 132), el, 44, 40), (el, hd, 40, 32))
    else:
        limb(c, ((88, 132), (120, 260), 44, 40), ((120, 260), (124, 440), 40, 38))
    cut(k, [(-88, 118), (-58, 104), (58, 104), (88, 118), (92, 200), (94, 440), (-94, 440), (-92, 200)], NAVY, shadow=False, lw=3)
    cut(k, [(-60, 112), (-50, 84), (50, 84), (60, 112)], NAVY, shadow=False, lw=3)
    for sx in (-1, 1):
        cut(k, [(sx * 88, -30), (sx * 112, -26), (sx * 112, 24), (sx * 86, 30)], PAD, shadow=False, lw=2.8)
    ellipse(k, 0, -8, 100, 102, C, 7100, shadow=False, lw=3)
    c.save(); c.translate(-30, -72); c.rotate(-0.5); c.scale(26, 12); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    if point:
        GH.lay(k, "don", "aim", hd[0], hd[1], 44, d, 1)
    return s


if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    figure(False).write_to_png(o + "/don_back_1_rest_work.png"); figure(True).write_to_png(o + "/don_back_2_point_work.png")
