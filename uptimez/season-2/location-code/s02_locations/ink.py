"""Small Cairo paths. Dimensions are in shot units, independent of resolution."""
from contextlib import contextmanager
from functools import lru_cache
import math as m

INK = "291c17"
BRASS, GOLD, GLINT = "bc7728", "f5b640", "ffe29a"
CREAM, RED, TEAL = "ffe5af", "ac3939", "305f64"
WINE, SEAM, FELT = "6b0f1f", "420812", "206449"


@lru_cache(None)
def rgb(col):
    return tuple(int(col[n:n + 2], 16) / 255 for n in (0, 2, 4))


def paint(c, col, opacity=1.0):
    c.set_source_rgba(*rgb(col), opacity)


@contextmanager
def local(c, x=0, y=0, scale=1, angle=0, sy=None):
    c.save()
    try:
        c.translate(x, y)
        if angle:
            c.rotate(angle)
        c.scale(scale, scale if sy is None else sy)
        yield
    finally:
        c.restore()


def finish(c, col, edge=INK, width=2.4, opacity=1):
    if col:
        paint(c, col, opacity)
        c.fill_preserve()
    if edge and width:
        paint(c, edge, opacity)
        c.set_line_width(width)
        c.stroke()
    else:
        c.new_path()


def rect(c, x, y, w, h, col, edge=INK, width=2.4, radius=0, opacity=1):
    c.new_path()
    if radius:
        r = min(radius, w / 2, h / 2)
        for i, (a, b) in enumerate(((x+w-r, y+r), (x+w-r, y+h-r),
                                    (x+r, y+h-r), (x+r, y+r))):
            c.arc(a, b, r, (i-1)*m.pi/2, i*m.pi/2)
        c.close_path()
    else:
        c.rectangle(x, y, w, h)
    finish(c, col, edge, width, opacity)


def oval(c, x, y, rx, ry, col, edge=INK, width=2.4, opacity=1):
    c.new_path()
    with local(c, x, y, rx, sy=ry):
        c.arc(0, 0, 1, 0, m.tau)
        c.close_path()
    finish(c, col, edge, width, opacity)


def path(c, points, col=None, edge=INK, width=2.4, closed=True, opacity=1):
    """The first point is a move. Following pairs are lines, sextets cubics."""
    c.new_path()
    c.move_to(*points[0])
    for p in points[1:]:
        if len(p) == 2:
            c.line_to(*p)
        else:
            c.curve_to(*p)
    if closed:
        c.close_path()
    finish(c, col, edge, width, opacity)


def line(c, points, col=INK, width=2.4, opacity=1):
    path(c, points, None, col, width, False, opacity)


def fill(c, col):
    paint(c, col)
    c.paint()


def clip(c, x, y, w, h):
    c.new_path()
    c.rectangle(x, y, w, h)
    c.clip()


def shadow(c, x, y, w, h, opacity=.24):
    oval(c, x, y, w, h, "180f1e", None, opacity=opacity)


def bolt(c, x, y, r=4):
    pts = [(x+r*m.cos(i*m.pi/3), y+r*m.sin(i*m.pi/3)) for i in range(6)]
    path(c, pts, "bfc6ca", INK, max(1.3, .19*r))
    line(c, [(x-r*.4, y+r*.4), (x+r*.4, y-r*.4)], INK, max(1, .2*r))


def brass(c, x, y, w, h):
    rect(c, x, y, w, h, BRASS, INK, 2.4, w*.34)
    rect(c, x+w*.12, y+1, w*.60, h-2, GOLD, None, radius=w*.24)
    rect(c, x+w*.21, y+3, w*.19, h-6, GLINT, None, radius=2)


def ramp(v, low, high):
    return min(1., max(0., (v-low)/(high-low)))


def smooth(v, low=0., high=1.):
    t = ramp(v, low, high)
    return t*t*(3-2*t)
