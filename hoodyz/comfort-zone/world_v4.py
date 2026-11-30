"""Comfort Zone (Hoodyz) - the world, v4 (29 Nov, Tomas 4a): the floor's chalked label is straight, bigger and in two lines,
LEAVE YOUR / COMFORT ZONE! while he says it (the first ~1.6 s), then COMFORT ZONE alone in the same place. The little arrow
starts at the label's left end. While the motto shows, both lines get an ink outline (line 1 crosses the rug's rim). island() is v3's with that label; everything else is world_v3 (untouched)."""
import math, cairo
from world_v3 import *                                                   # noqa: F401,F403 (the rest of the world is v3's)

LX, L1Y, L2Y, LSZ = 715, GL + 94, GL + 146, 46                           # frame 0: line 2's bottom at y 1594 on screen (zone ends at 1600)
CHALK, GOLD = (1, .97, .88), (1, .85, .45)

def label(c, motto=0.0):
    """The diagram's label; motto (0-1) chalks LEAVE YOUR above it and the '!' after it."""
    txt(c, 'COMFORT ZONE', LX, L2Y, LSZ, CHALK, lw=5 if motto > 0 else 0)
    if motto > 0:
        c.push_group()
        txt(c, 'LEAVE YOUR', LX, L1Y, LSZ, GOLD, lw=5)
        txt(c, '!', LX + 160 + 10, L2Y, LSZ, GOLD, lw=5)
        c.pop_group_to_source(); c.paint_with_alpha(motto)
    c.move_to(546, GL + 142); c.curve_to(520, GL + 136, 512, GL + 120, 518, GL + 102); c.set_source_rgba(*CHALK, .8)
    c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(506, GL + 112); c.line_to(518, GL + 100); c.line_to(532, GL + 112); c.stroke()

def island(c, glow=1.0, motto=0.0):
    cx, cy, rx, ry = ISL
    g = cairo.RadialGradient(LAMP, GL - 380, 30, LAMP - 140, GL - 200, 470)                           # the lamp's pool of light
    g.add_color_stop_rgba(0, 1, .78, .42, .6 * glow); g.add_color_stop_rgba(.55, 1, .66, .3, .24 * glow); g.add_color_stop_rgba(1, 1, .6, .25, 0)
    c.rectangle(-600, -200, 2400, 2600); c.set_source(g); c.fill()
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx)
    c.arc(0, 0, rx + 46, 0, 2 * math.pi); c.set_source_rgba(1, .7, .35, .25 * glow); c.fill()
    c.arc(0, 0, rx, 0, 2 * math.pi); c.set_source_rgb(*hx('c9603f')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.arc(0, 0, rx - 34, 0, 2 * math.pi); c.set_source_rgb(*hx('e9a15a')); c.fill()
    c.arc(0, 0, rx - 120, 0, 2 * math.pi); c.set_source_rgb(*hx('f2c27a')); c.fill()
    c.restore()
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.arc(0, 0, rx + 22, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(1, .97, .88); c.set_line_width(7); c.set_dash([26, 18]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])
    label(c, motto)
