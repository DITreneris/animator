import film as g
from kit import *

LABEL = 'ITS PROBLEM'

def series_bar():
    g.box(71, 248, 877, 108, 40, WHITE, 8)
    g.box(86, 266, 168, 72, 34, INK, 0)
    g.label('HOODYZ', 170, 302, 30, WHITE, 150)
    g.label('ME + MY AI', 400, 302, 44, INK, 250)
    g.box(618, 262, 310, 80, 40, YEL, 6)
    g.label(LABEL, 773, 302, 38, INK, 280)

for name, i, cx, cy, scale, bg in [
    ('A', 279, 521, 1033, 1.21, 'ffbb48'),
    ('B', 175, 553, 1045, 1.08, 'ff7259'),
    ('C', 129, 500, 1120, 1.28, '82d9e3'),
]:
    g.f = i
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    g.c = c = cairo.Context(surface)
    c.set_line_cap(1)
    c.set_line_join(1)
    c.set_source_rgb(*hx(bg))
    c.paint()
    c.save()
    g.rr(c, 34, 560, 1012, 1108, 84)
    c.clip()
    c.translate(540, 1140)
    c.scale(scale, scale)
    c.translate(-cx, -cy)
    g.scene()
    c.restore()
    g.rr(c, 34, 560, 1012, 1108, 84)
    c.set_source_rgb(*INK)
    c.set_line_width(18)
    c.stroke()
    series_bar()
    g.label('FIVE MORE.', 540, 430, 148, INK, 860)
    g.clock(540, 620, 1.05, '7:00')
    surface.write_to_png('HOODYZ_Five_More_' + name + '.png')
