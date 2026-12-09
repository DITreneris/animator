"""UptimeZ Inc. YouTube channel banner, 2560x1440 (YouTube: 2560x1440, under 6 MB; the part every device shows is
the centre 1546x423, x 507-2053, y 508-931).

Layout (Tomas, 9 Dec): the UptimeZ lockup and the line "Corporate Life. System Failure." in the middle, two big busts
on each side so the faces still read on a phone: Don and Sofía on the left, Pam and the robot on the right, each
looking in toward the name. Office looks only (characters/README: an episode's costume stays in its episode):
don_v4, sofia_mf, pam_mf, the HR robot without a costume. Usage: python3 yt_banner.py out.png [--guides]
"""
import sys
import math
import cairo
import kit
import brand
import don_v4 as dv
import sofia_mf as sm
import pam_mf as pm
import robot_ss as rs

W, H = 2560, 1440
SAFE = (507, 508, 1546, 423)                  # x, y, w, h: shown on every device
FADE = (960, 1130)                            # the busts fade out here, just under the safe zone
SLOGAN = ("Corporate Life.", "System Failure.")
RED = (0.95, 0.33, 0.33)

# x on the banner, feet y, scale, and what each one does
CAST = {                                      # heads ~225 px; every face inside the safe zone, none behind another
    "don":   dict(x=608, feet=1300, s=2.2, face="smug", look=(1, 0)),
    "sofia": dict(x=830, feet=1271, s=2.2, face="knowing", look=(1, 0)),
    "pam":   dict(x=1730, feet=1249, s=2.2, face="stare", look=(-1, 0)),
    "robot": dict(x=1942, feet=1175, s=2.2, state="eager", look=(-1, 0)),
}


def backdrop(c):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.09, 0.13, 0.22)
    g.add_color_stop_rgb(0.75, *brand.NAVY)
    g.add_color_stop_rgb(1, *brand.NAVY)
    c.set_source(g); c.paint()
    c.set_source_rgba(*brand.GREEN, 0.10); c.set_line_width(10); c.set_line_join(1)   # the uptime pulse, faint, across
    y = 720
    c.move_to(0, y)
    for x0 in range(0, W, 320):
        c.line_to(x0 + 120, y); c.line_to(x0 + 150, y - 70); c.line_to(x0 + 185, y + 60); c.line_to(x0 + 215, y)
        c.line_to(x0 + 320, y)
    c.stroke()


def busts(k, c):
    c.save()                                               # whole figures: TV shows them standing
    for name in ("don", "sofia", "robot", "pam"):          # back to front: the outer two behind the inner two
        p = CAST[name]
        c.save(); c.translate(p["x"], p["feet"]); c.scale(p["s"], p["s"])
        if name == "don":
            dv.don(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        elif name == "sofia":
            sm.sofia(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        elif name == "pam":
            pm.pam(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        else:
            rs.robot(k, 0, 0, 1.0, "stand", p["state"], look=p["look"], side=-1)
        c.restore()
    c.restore()
    g = cairo.LinearGradient(0, FADE[0], 0, FADE[1])          # the bodies fade into the navy under the safe zone:
    g.add_color_stop_rgba(0, *brand.NAVY, 0.0)                 # no floor to mismatch, no hard cut on TV
    g.add_color_stop_rgba(1, *brand.NAVY, 1.0)
    c.set_source(g); c.rectangle(0, FADE[0], W, H - FADE[0]); c.fill()


def title(c):
    h = 120                                                # the lockup, white on the navy
    c.save()
    w = brand.lockup(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0, 0, h)
    x = W / 2 - w / 2
    brand.lockup(c, x, 590, h, ink=(1, 1, 1), mark_bg=(0.06, 0.09, 0.16))
    c.restore()
    c.select_font_face("Lilita One"); c.set_font_size(42)
    a, b = SLOGAN
    wa, wb, gap = c.text_extents(a).x_advance, c.text_extents(b).x_advance, 26
    x = W / 2 - (wa + gap + wb) / 2 + 20             # centred in the gap between Sofía's hoop and Pam's hair
    y = 790
    c.move_to(x, y); c.set_source_rgb(1, 1, 1); c.show_text(a)
    c.move_to(x + wa + gap, y); c.set_source_rgb(*RED); c.show_text(b)


def guides(c):
    x, y, w, h = SAFE
    c.set_source_rgba(1, 0.2, 0.6, 0.9); c.set_line_width(4); c.rectangle(x, y, w, h); c.stroke()
    c.set_source_rgba(0.2, 0.8, 1, 0.8); c.rectangle(0, y, W, h); c.stroke()     # desktop: full width, same band


def main(out, show_guides=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    k = kit.Ctx(c, 0)
    backdrop(c)
    busts(k, c)
    title(c)
    if show_guides:
        guides(c)
    surf.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "uptimez_yt_banner.png", "--guides" in sys.argv)
