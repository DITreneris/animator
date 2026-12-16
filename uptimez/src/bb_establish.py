"""E17 establishing-shot study (16 Dec): the canon building (src/bld_set.py, day) with Father and the Client on the
roof terrace at their T0 marks, the $80 invoice falling past the 6th floor, and the end state with smoke out of the
6th floor. Two framings: the canon bird's eye (where: the corner, DOWNTIME, the roof) and a push-in on the roof.
Work frames for Tomas's Gemini paints (people, the club, the smoke) and the invoice frame; not film shots yet.

  python3 bb_establish.py   -> ../the-big-bang/gemini/est_wide_work.png, est_push_work.png, est_push_invoice_v2.png,
                               smoke_work_push.png, t0_work.png
"""
import math
import os
import sys

import cairo

import canon_enforce as ch  # noqa: E402

ch.setup()
import bld_set as B  # noqa: E402
import canon_hands  # noqa: E402
from kit import Ctx  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "gemini")
os.makedirs(OUT, exist_ok=True)
Z = B.H
# T0 marks read back into building metres (terrace-set.md: x = 6.2 + (sx - 150) / 85.2, 2.2 m in from the rail)
FATHER = (6.2 + (440 - 150) / 85.2, 2.2)
CLIENT = (6.2 + (575 - 150) / 85.2, 2.2)
PX_PER_M = 18.2 * B.K_                # one metre up, on screen (logical px)
RIG_H = {"father": 365.0, "client": 459.0}   # rig height per unit of scale, world px (measured on tr_set T0)
CANON_S = {"father": 0.581672, "client": 0.52}


def _person(c, who, x, y):
    """the canon rig, scaled so Father is 1.8 m; the Client keeps his canon ratio to Father."""
    fx, fy = B.P(x, y, Z)
    s = 1.8 * PX_PER_M / RIG_H["father"] * (CANON_S[who] / CANON_S["father"])
    k = Ctx(c, 0)
    with canon_hands.people():
        if who == "father":
            import dh_cast as dc
            dc.father(k, fx, fy, s, "stand", "hard", (0.0, 0.0))
        else:
            import client_ps as cp
            cp.client(k, fx, fy, s, look=(0.0, 0.0))


def invoice(c, x, z, tilt):
    """the crumpled $80 sheet, falling just in front of the facade (y = -0.6)."""
    cx, cy = B.P(x, -0.6, z)
    c.save()
    c.translate(cx, cy)
    c.rotate(tilt)
    w, h = 0.30 * PX_PER_M, 0.24 * PX_PER_M
    c.move_to(-w / 2, -h / 2)
    c.line_to(w / 2, -h / 2 + 0.6)
    c.line_to(w / 2 - 0.5, h / 2)
    c.line_to(-w / 2 + 0.4, h / 2 - 0.4)
    c.close_path()
    c.set_source_rgb(0.97, 0.96, 0.92)
    c.fill_preserve()
    c.set_source_rgb(*B.INK)
    c.set_line_width(0.7)
    c.stroke()
    c.restore()


def smoke(c):
    """NOT USED: the second failed try (16 Dec, read as beads); the smoke is painted by Tomas in Gemini. cut-out smoke (flat puffs, one ink outline) out of one blown pane of the 6th floor's front glazing,
    rising past the roof edge and leaning left, away from the two men."""
    # the blown pane: one pane of the glazing band, black inside, jagged glass at its edges, a soot tongue above
    x0, x1, z0, z1 = 6.7, 7.9, 20.7, 23.3
    hole = [B.P(x0, 0, z0), B.P(x0 + 0.3, 0, z0 + 0.4), B.P(x0 + 0.1, 0, z0 + 1.2), B.P(x0 + 0.35, 0, z1 - 0.6),
            B.P(x0, 0, z1), B.P(x1, 0, z1), B.P(x1 - 0.3, 0, z1 - 0.5), B.P(x1 - 0.1, 0, z0 + 1.0),
            B.P(x1 - 0.35, 0, z0 + 0.3), B.P(x1, 0, z0)]
    c.new_path()
    c.move_to(*hole[0])
    for p in hole[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(0.13, 0.12, 0.13)
    c.fill_preserve()
    c.set_source_rgb(*B.INK)
    c.set_line_width(1.0)
    c.stroke()
    puffs = []
    for i in range(11):
        t = i / 10
        x = (x0 + x1) / 2 - 2.2 * t + 0.35 * math.sin(t * 7)
        z = 22.6 + 14.0 * t
        r = (0.55 + 2.1 * t) * PX_PER_M * 0.55
        puffs.append((B.P(x, -0.5 - 0.6 * t, z), r))
    # outline first (thick ink), then the two greys on top: the union keeps one outer line
    for (px, py), r in puffs:
        c.new_path()
        c.arc(px, py, r + 1.1, 0, 2 * math.pi)
        c.set_source_rgb(*B.INK)
        c.fill()
    for (px, py), r in puffs:
        c.new_path()
        c.arc(px, py, r, 0, 2 * math.pi)
        c.set_source_rgb(0.42, 0.41, 0.42)
        c.fill()
    for (px, py), r in puffs:
        c.new_path()
        c.arc(px - r * 0.22, py - r * 0.22, r * 0.62, 0, 2 * math.pi)
        c.set_source_rgb(0.55, 0.54, 0.55)
        c.fill()


def frame(state, view=None, scale=2):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * scale, 960 * scale)
    s.set_device_scale(scale, scale)
    c = cairo.Context(s)
    if view:
        cx, cy, z = view
        c.translate(270, 480)
        c.scale(z, z)
        c.translate(-cx, -cy)
    B.scene(c, "day")
    if state == "smoke":
        smoke(c)
    _person(c, "client", *CLIENT)
    _person(c, "father", *FATHER)
    if state == "invoice":
        invoice(c, FATHER[0] - 0.3, 21.6, 0.5)
    return s


def t0_cast_still(out):
    """the terrace's T0 (locked set) with Father and the Client in colour, canon scales: the work frame for the smoke."""
    import tr_set as T
    cam, _ = T.CAMS["T0"]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    s.set_device_scale(2, 2)
    c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1)
    c.paint()
    c.save()
    T.R.view(c, *cam)
    T.scene(c)
    k = Ctx(c, 0)
    with canon_hands.people():
        for _, fn in T.CAST["T0"]:
            fn(k)
    c.restore()
    s.write_to_png(out)


def frame_v2(state, view, paper=(0.0, 21.4, 0.5, 0.55)):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    s.set_device_scale(2, 2)
    c = cairo.Context(s)
    cx, cy, z = view
    c.translate(270, 480)
    c.scale(z, z)
    c.translate(-cx, -cy)
    B.scene(c, "day")
    _person(c, "client", *CLIENT)
    _person(c, "father", *FATHER)
    if state == "invoice":
        dx, zz, tilt, size = paper
        cxp, cyp = B.P(FATHER[0] - 0.3 + dx, -0.6, zz)
        c.save()
        c.translate(cxp, cyp)
        c.rotate(tilt)
        w, h = size * PX_PER_M, size * 0.78 * PX_PER_M
        c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2 + 0.8); c.line_to(w / 2 - 0.6, h / 2)
        c.line_to(-w / 2 + 0.5, h / 2 - 0.5); c.close_path()
        c.set_source_rgb(0.98, 0.97, 0.93); c.fill_preserve()
        c.set_source_rgb(*B.INK); c.set_line_width(0.8); c.stroke()
        # two crumple creases, so it reads as a crumpled sheet and not a window glint
        c.move_to(-w * 0.3, -h * 0.2); c.line_to(w * 0.1, h * 0.05); c.line_to(w * 0.3, -h * 0.25)
        c.set_line_width(0.5); c.stroke()
        c.restore()
    return s


def blown_pane(c, x0=6.15, x1=8.0):
    """the 6th floor's one blown pane (front glass band, z 20.8-23.4, between two mullions): the pane is gone, the
    room inside is dark, three small shards stay in the corners, a soft soot shadow above. Drawn so the smoke has a
    source when Gemini paints it."""
    z0, z1 = 20.8, 23.4
    def poly(pts, rgb, a=1.0, ink=None):
        q = [B.P(x, 0, z) for x, z in pts]
        c.new_path(); c.move_to(*q[0])
        for p in q[1:]:
            c.line_to(*p)
        c.close_path(); c.set_source_rgba(*rgb, a)
        if ink:
            c.fill_preserve(); c.set_source_rgb(*B.INK); c.set_line_width(ink); c.stroke()
        else:
            c.fill()
    # soot above the hole, on the glass band's top strip only
    poly([(x0 + 0.2, z1), (x1 - 0.2, z1), (x1 - 0.5, z1 + 0.35), (x0 + 0.5, z1 + 0.35)], (0.15, 0.14, 0.15), 0.35)
    poly([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], (0.16, 0.15, 0.16), 1.0, ink=1.2)
    glass = B.PAL["day"]["win"]
    for tri in ([(x0, z1), (x0 + 0.45, z1), (x0, z1 - 0.55)],
                [(x1, z0), (x1 - 0.55, z0), (x1, z0 + 0.7)],
                [(x0, z0), (x0 + 0.3, z0), (x0, z0 + 0.35)]):
        poly(tri, glass, 1.0, ink=0.7)


def smoke_work(view):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    s.set_device_scale(2, 2)
    c = cairo.Context(s)
    cx, cy, z = view
    c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)
    B.scene(c, "day")
    blown_pane(c)
    _person(c, "client", *CLIENT)
    _person(c, "father", *FATHER)
    return s


def push_view():
    fx, fy = B.P(FATHER[0] - 0.3, -0.6, 21.4)
    return (fx + 8, fy - 40, 3.4)


if __name__ == "__main__":
    frame("clean", None).write_to_png(os.path.join(OUT, "est_wide_work.png"))
    frame_v2("clean", push_view()).write_to_png(os.path.join(OUT, "est_push_work.png"))
    frame_v2("invoice", push_view()).write_to_png(os.path.join(OUT, "est_push_invoice_v2.png"))
    smoke_work(push_view()).write_to_png(os.path.join(OUT, "smoke_work_push.png"))
    t0_cast_still(os.path.join(OUT, "t0_work.png"))
