"""The series' tear-off wall calendar, v2 (21 Dec; Tomas: "kalendorių taisom ir kitame filme": One Star v32 now, First
Search in its next version). Opt-in: fs_film30.calendar is not changed; a film calls this one instead.

From the outside prop audit (21 Dec): the rings and the red header belong to the PAD, not to a page, so a page torn off
leaves them on the wall; the nail hangs the pad by a string (no black dot in the air); each page has a perforated top
edge where it tears; the falling page curls a little and its shadow moves on the wall. Same size and footprint as
fs_film30.calendar (-32..32 x -40..40 at s 1), the same fonts and reds, so a film's camera and sign boxes still hold.

  calendar(k, x, y, s, day, num, fall=None, t=0.0)    # fall = (day, num, u 0-1), as fs_film30
"""
import math
import cairo
from kit import INK, rect

RED_ = (0.86, 0.15, 0.16)
PAPER = (0.99, 0.99, 0.97)
TOP = -22.0                                   # the pages start under the pad's header (header -34..-22)


def _perf(c, x0, x1, y, teeth=12, h=1.6):
    c.move_to(x0, y)
    for i in range(teeth):
        xa = x0 + (x1 - x0) * (i + 0.5) / teeth; xb = x0 + (x1 - x0) * (i + 1) / teeth
        c.line_to(xa, y + (h if i % 2 else h * 0.4)); c.line_to(xb, y)


def _page(c, d_, n_, curl=0.0):
    """one page: white, a perforated top edge, the day big and red, the date big and dark. curl 0-1: its lower right
    corner lifts toward us."""
    c.new_path(); _perf(c, -30, 30, TOP)
    c.line_to(30, 34 - 10 * curl); c.curve_to(30 - 4 * curl, 34, 22 - 6 * curl, 34 + 3 * curl, 16 - 10 * curl, 34)
    c.line_to(-30, 34); c.close_path()
    c.set_source_rgb(*PAPER); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    if curl > 0:                                                                   # the back of the lifted corner
        c.new_path(); c.move_to(30, 34 - 10 * curl); c.curve_to(30 - 4 * curl, 34, 22 - 6 * curl, 34 + 3 * curl, 16 - 10 * curl, 34)
        c.line_to(30 - 12 * curl, 34 - 12 * curl); c.close_path()
        c.set_source_rgb(0.86, 0.85, 0.82); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    d3 = d_[:3]
    c.set_font_size(24); e = c.text_extents(d3)
    f_ = min(1.0, 54.0 / e.width)
    c.save(); c.scale(f_, 1.0)
    c.set_source_rgb(*RED_); c.move_to(-e.x_bearing - e.width / 2, 9); c.show_text(d3)
    c.restore()
    c.set_font_size(19); e = c.text_extents(str(n_))
    c.set_source_rgb(*INK); c.move_to(-e.x_bearing - e.width / 2, 30); c.show_text(str(n_))


def calendar(k, x, y, s=1.0, day="MONDAY", num=1, fall=None, t=0.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_line_cap(1); c.set_line_join(1)
    c.set_source_rgb(*INK); c.set_line_width(1.0)                                  # the string from the nail to the pad
    c.move_to(-14, -34); c.line_to(0, -44); c.line_to(14, -34); c.stroke()
    c.new_path(); c.arc(0, -44.5, 2.2, 0, 2 * math.pi); c.set_source_rgb(0.62, 0.62, 0.66); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()                       # the nail, a head with a rim
    rect(k, -32, -36, 64, 76, (0.80, 0.78, 0.74), 1601, lw=1.6)                     # the pad's back
    for i in range(3):                                                              # the pages under, at the edge
        c.set_source_rgb(0.90, 0.89, 0.86); c.rectangle(-30, 34 + i * 1.6, 60, 1.2); c.fill()
    lf = 0.18 + 0.12 * math.sin(2 * math.pi * 0.7 * t)                             # today's corner lifts, breathing
    _page(c, day, num, curl=lf)
    c.set_source_rgb(*RED_); c.rectangle(-30, -34, 60, 12); c.fill()               # the pad's header and its rings
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.rectangle(-30, -34, 60, 12); c.stroke()
    for i_ in range(4):
        c.new_path(); c.arc(-21 + i_ * 14, -34, 2.6, math.pi, 2 * math.pi); c.set_line_width(1.4); c.stroke()
    if fall:
        d_, n_, u = fall
        dx, dy = -10 * u + 8 * math.sin(u * 9), 150 * u * u
        rot = 0.9 * u + 0.25 * math.sin(u * 12)
        sq = max(0.25, 1 - 0.5 * abs(math.sin(u * 7)))
        off = 4 + 10 * u                                                           # the shadow falls away from it
        for shadow in (True, False):
            c.save(); c.translate(dx + (off if shadow else 0), dy + (off * 0.6 if shadow else 0)); c.rotate(rot)
            c.translate(0, TOP); c.scale(1, sq); c.translate(0, -TOP)              # it hinges at its torn top
            if shadow:
                c.push_group(); _page(c, d_, n_, curl=0.5 + 0.4 * math.sin(u * 5)); pat = c.pop_group()
                c.set_source_rgba(0.25, 0.18, 0.10, 0.22 * (1 - 0.6 * u)); c.mask(pat)
            else:
                _page(c, d_, n_, curl=0.5 + 0.4 * math.sin(u * 5))
            c.restore()
    c.restore()
