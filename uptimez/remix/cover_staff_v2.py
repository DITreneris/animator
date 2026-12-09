"""MEET THE STAFF (trailer cut) cover v2, 1080x1920.

Tomas 9 Dec, outside review of v1 (6.5/10): two logos and a tagline strip, small neutral characters at the
bottom, an empty middle, the bottom card over their bodies, a busy wall behind the title. v2: comedy first,
characters second, the brand third. One ensemble, faces in the middle: Don in front and in the centre,
clueless (shock: kit's 'confused' reads as angry at phone size); the HR robot behind him far too happy; Pam suspicious ('doubt'), eyes on Don; Sofía knowing. The title as the
trailer's slam; one small lockup; no strip. Office looks only (don_v4, sofia_mf, pam_mf, robot_ss).
Faces and title inside the centre 1080x1440 the profile grid crops to. Usage: python3 cover_staff_v2.py out.png
"""
import math
import os
import sys
import cairo

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import kit  # noqa: E402
import brand  # noqa: E402
import don_v4 as dv  # noqa: E402
import sofia_mf as sm  # noqa: E402
import pam_mf as pm  # noqa: E402
import robot_ss as rs  # noqa: E402

W, H = 1080, 1920
NAVY, GREEN = brand.NAVY, brand.GREEN
WALL = (0.90, 0.85, 0.75)
# head centre on the cover, scale; head centre sits this far over the feet at s=1 (measured on the rigs)
OVER = {"don": 307, "sofia": 280, "pam": 270, "robot": 241}
CAST = {
    "robot": dict(x=540, hy=820, s=2.7, state="proud", look=(0, 0)),
    "sofia": dict(x=240, hy=1010, s=2.9, face="knowing", look=(1, 0)),
    "pam":   dict(x=850, hy=1010, s=2.9, face="doubt", look=(-1, 0.3)),
    "don":   dict(x=540, hy=1200, s=3.4, face="shock", look=(0, 0)),
}


def backdrop(c):
    c.set_source_rgb(*WALL); c.paint()
    g = cairo.RadialGradient(540, 1050, 60, 540, 1050, 900)       # a soft light on the group, the wall falls off
    g.add_color_stop_rgba(0, 1, 1, 1, 0.55)
    g.add_color_stop_rgba(1, 0.55, 0.50, 0.42, 0.35)
    c.set_source(g); c.paint()


def cast(k, c):
    for name in ("robot", "sofia", "pam", "don"):                # back to front
        p = CAST[name]
        feet = p["hy"] + OVER[name] * p["s"]
        c.save(); c.translate(p["x"], feet); c.scale(p["s"], p["s"])
        if name == "don":
            dv.don(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        elif name == "sofia":
            sm.sofia(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        elif name == "pam":
            pm.pam(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        else:
            rs.robot(k, 0, 0, 1.0, "stand", p["state"], look=p["look"])
        c.restore()


def title(c):
    c.save(); c.translate(W / 2, 430); c.rotate(-0.045)
    for txt, size, y, col in (("MEET THE", 120, -40, (1, 1, 1)), ("STAFF", 230, 170, GREEN)):
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        e = c.text_extents(txt)
        c.move_to(-e.x_advance / 2 + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
        c.move_to(-e.x_advance / 2, y); c.text_path(txt)
        c.set_source_rgb(*NAVY); c.set_line_width(size * 0.16); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    c.restore()


def lockup(c):
    """The brand once, small, under the app bar."""
    tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    h = 62
    w = brand.lockup(tmp, 0, 0, h)
    brand.lockup(c, W / 2 - w / 2, 175, h)


def main(out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    k = kit.Ctx(c, 0)
    backdrop(c)
    cast(k, c)
    title(c)
    lockup(c)
    surf.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "uptimez_remix_meet_the_staff_trailer_cover_v2.png")
