"""Comfort Zone (Hoodyz) - the world, v6 (30 Nov, Tomas all a): ONE medal. The prize on the sign is a gold medal with a "1"
(first place); on the robot it is the same gold medal, alone and centred (no silver no. 1 any more). world_v5.py untouched."""
import math, cairo
from world_v5 import *                                                   # noqa: F401,F403

def prize(c, x, y, k=1.0):
    """The medal hung by its ribbon: gold, "1"."""
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(x + q * 4, y - 26 * k); c.line_to(x + q * 30 * k, y + 34 * k); c.line_to(x + q * 12 * k, y + 40 * k); c.line_to(x - q * 6, y - 20 * k); c.close_path(); fs(c, hx(col), 4)
    ell(c, x, y + 74 * k, 44 * k, 44 * k); fs(c, F.GOLD, 6); ell(c, x, y + 74 * k, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', x, y + 76 * k, 44 * k, hx('a8780f'), lw=0)

def medal_on(c, x, gy, s, glint=0.0):
    """The gold medal on the robot's chest, centred."""
    c.save(); c.translate(x, gy - 280 * s); c.scale(s, s)
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(q * 56, 88); c.line_to(q * 26, 88); c.line_to(q * 4, 150); c.line_to(q * 26, 158); c.close_path(); fs(c, hx(col), 5)
    ell(c, 0, 196, 54, 54); fs(c, F.GOLD, 7); ell(c, 0, 196, 37, 37); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', 0, 198, 54, hx('a8780f'), lw=0); c.restore()
    if glint:
        cx_, cy_ = x, gy - 280 * s + 196 * s
        for a in range(8):
            t = a * math.pi / 4; c.move_to(cx_ + 64 * s * math.cos(t), cy_ + 64 * s * math.sin(t)); c.line_to(cx_ + (64 + 46 * glint) * s * math.cos(t), cy_ + (64 + 46 * glint) * s * math.sin(t))
            c.set_source_rgba(1, .95, .6, .95); c.set_line_width(6 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
