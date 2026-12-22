"""The gold sun panel behind the guest chair (E02 Risen, E2-2; implementation plan 2.2): in the broadcast crop it sits
exactly behind the seated guest's head, a halo; in the wide it is plainly a wall panel (and in the paper studio,
ST-BTS, it is foil on cardboard). Drawn over the approved studio v3 "C" without editing it: the studio's backdrop
(furniture off), then the panel, then the studio's own interview layer (interview_v3), so the chairs stay in front.
  python3 studio_sun_panel_v1.py <out dir>
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo
import studio_downtime_s2 as SD
import kit

SUN = (418, 512, 64)          # centre x, y and radius (frame units): over the guest chair (CHAIRS[1], x 418), at the
                              # seated head's height (SEAT_Y 677 minus ~165)
GOLD, GOLD_DK, GOLD_LT = (0.93, 0.74, 0.30), (0.72, 0.52, 0.16), (1.0, 0.90, 0.60)
INK = (0.13, 0.11, 0.12)


def sun_panel(k, x=None, y=None, r=None):
    """a sunburst disc on a stand-off bracket: 16 rays, a rim, a soft shadow on the wall (light from the right)"""
    c = k.c
    x, y, r = x or SUN[0], y or SUN[1], r or SUN[2]
    c.set_source_rgba(0, 0, 0, 0.16); c.arc(x - 6, y + 6, r * 1.02, 0, 2 * math.pi); c.fill()       # its wall shadow
    n = 16
    for i in range(n):                                                                                # rays, alternating
        a0 = 2 * math.pi * i / n; a1 = a0 + 2 * math.pi / n
        c.move_to(x, y); c.arc(x, y, r, a0, a1); c.close_path()
        c.set_source_rgb(*(GOLD if i % 2 else GOLD_LT)); c.fill()
    c.set_source_rgb(*GOLD_DK); c.arc(x, y, r * 0.42, 0, 2 * math.pi); c.fill()                        # the boss
    c.set_source_rgb(*GOLD); c.arc(x, y, r * 0.34, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.5); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(1.6); c.arc(x, y, r * 0.42, 0, 2 * math.pi); c.stroke()


def studio_with_sun(k, variant="C"):
    """the approved studio with the panel, chairs in front (V3 on)"""
    SD.V3[0] = True
    SD.studio(k, variant, furniture=False)
    sun_panel(k)
    SD.interview_v3(k)


def render(variant="C", scale=2):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(SD.W * scale), int(SD.H * scale))
    c = cairo.Context(s); c.scale(scale, scale)
    studio_with_sun(kit.Ctx(c, 0), variant)
    s.flush()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/s2_sun"
    os.makedirs(out, exist_ok=True)
    render().write_to_png(os.path.join(out, "studio_sun_panel_v1.png"))
    print("wrote", out)
