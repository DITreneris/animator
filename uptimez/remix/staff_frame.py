"""Meet the staff: the badge frame and the opening title, drawn with the series' own
brand marks (src/brand.py: navy, green, the lockup). 1080x1920 logical; pass s for 540.

  badge(path, n, name, title, stamp=None)  -> RGBA PNG with a transparent photo window
  title_plate(path)                        -> RGBA PNG, "MEET THE STAFF" plate at the top
  PHOTO = (x, y, w, h) of the 9:16 photo window at 1080
Text stays under the app bar (y >= 192) and out of the bottom quarter.
"""
import math
import os
import sys
import cairo

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import brand  # noqa: E402

W, H = 1080, 1920
NAVY, GREEN = brand.NAVY, brand.GREEN
CREAM = (0.98, 0.97, 0.94)
INK = (0.12, 0.12, 0.14)
RED = (0.80, 0.16, 0.16)
MUTED = (0.72, 0.77, 0.87)
PHOTO = (145, 466, 790, 1404)


def _surf(s):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * s), int(H * s))
    surf.set_device_scale(s, s)
    return surf, cairo.Context(surf)


def _font(c, size, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def _fit(c, text, size, maxw):
    while size > 20:
        _font(c, size)
        if c.text_extents(text).x_advance <= maxw:
            break
        size -= 2
    return size


def stamp(c, text, cx, cy, maxw=500, rot=-0.09, alpha=1.0, k=1.0):
    """The punchline as a red rubber stamp. k > 1 = the moment it lands (bigger)."""
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(k, k)
    size = _fit(c, text, 62, maxw - 56)
    w = c.text_extents(text).x_advance + 56
    h = size * 1.75
    c.set_source_rgba(*CREAM, 0.94 * alpha)
    brand._rrect(c, -w / 2, -h / 2, w, h, 14)
    c.fill()
    c.set_source_rgba(*RED, alpha)
    c.set_line_width(7)
    brand._rrect(c, -w / 2, -h / 2, w, h, 14)
    c.stroke()
    c.set_line_width(2.5)
    brand._rrect(c, -w / 2 + 11, -h / 2 + 11, w - 22, h - 22, 7)
    c.stroke()
    c.move_to(-w / 2 + 28, size * 0.36)
    c.show_text(text)
    c.restore()


def badge(path, n, name, title, stamp_text=None, total=6, s=1.0, stamp_k=1.0):
    surf, c = _surf(s)
    c.set_source_rgb(*NAVY)
    c.paint()
    # faint diagonal weave so the navy is not flat
    c.set_source_rgba(1, 1, 1, 0.025)
    c.set_line_width(2)
    for x in range(-H, W, 28):
        c.move_to(x, 0)
        c.line_to(x + H, H)
    c.stroke()
    # brand row
    brand.lockup(c, 60, 196, 58, ink=(1, 1, 1), mark_bg=(0.17, 0.23, 0.38))
    _font(c, 44)
    t = "%02d/%02d" % (n, total)
    c.set_source_rgb(*GREEN)
    c.move_to(W - 60 - c.text_extents(t).x_advance, 238)
    c.show_text(t)
    c.set_source_rgb(*GREEN)
    c.rectangle(60, 268, W - 120, 4)
    c.fill()
    # name + title
    size = _fit(c, name, 124, 470)
    c.set_source_rgb(1, 1, 1)
    c.move_to(58, 384)
    c.show_text(name)
    if title:
        _font(c, 40)
        c.set_source_rgb(*MUTED)
        c.move_to(62, 436)
        c.show_text(title)
    # the card with the photo window
    x, y, w, h = PHOTO
    m = 14
    c.set_source_rgba(0, 0, 0, 0.35)
    brand._rrect(c, x - m + 8, y - m + 10, w + 2 * m, h + 2 * m, 30)
    c.fill()
    c.set_source_rgb(*CREAM)
    brand._rrect(c, x - m, y - m, w + 2 * m, h + 2 * m, 30)
    c.fill()
    c.set_operator(cairo.OPERATOR_CLEAR)
    brand._rrect(c, x, y, w, h, 18)
    c.fill()
    c.set_operator(cairo.OPERATOR_OVER)
    c.set_source_rgb(*INK)
    c.set_line_width(5)
    brand._rrect(c, x, y, w, h, 18)
    c.stroke()
    if stamp_text:
        stamp(c, stamp_text.upper(), 790, 372, k=stamp_k)
    surf.write_to_png(path)
    return path


def stamp_png(path, text, k=1.0, s=1.0, alpha=1.0):
    surf, c = _surf(s)
    stamp(c, text.upper(), 790, 372, k=k, alpha=alpha)
    surf.write_to_png(path)
    return path


def _star(c, x, y, r, a):
    """Four-point sparkle."""
    c.save()
    c.translate(x, y)
    c.move_to(0, -r)
    for i in range(1, 8):
        ang = -math.pi / 2 + i * math.pi / 4
        rr = r if i % 2 == 0 else r * 0.22
        c.line_to(rr * math.cos(ang), rr * math.sin(ang))
    c.close_path()
    c.set_source_rgba(1, 0.97, 0.75, a)
    c.fill_preserve()
    c.set_source_rgba(1, 1, 1, a)
    c.set_line_width(max(1.5, r * 0.06))
    c.stroke()
    c.restore()


def bling_png(path, u, s=1.0):
    """The stamp's bling, u = 0..1 over about half a second: a light band sweeps the card
    once and four sparkles pop around the stamp. Nothing covers the name or the stamp text."""
    surf, c = _surf(s)
    x, y, w, h = PHOTO
    m = 14
    if u < 0.8:  # the sweep, clipped to the card
        c.save()
        brand._rrect(c, x - m, y - m, w + 2 * m, h + 2 * m, 30)
        c.clip()
        bx = x - 500 + (w + 900) * (u / 0.8)
        g = cairo.LinearGradient(bx, 0, bx + 300, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0)
        g.add_color_stop_rgba(0.5, 1, 1, 1, 0.55)
        g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.transform(cairo.Matrix(1, 0, -0.45, 1, 0, 0))
        c.set_source(g)
        c.rectangle(-2000, 0, 6000, H)
        c.fill()
        c.restore()
    for i, (sx, sy, r, d) in enumerate([(538, 318, 44, 0.0), (1040, 300, 34, 0.12),
                                         (1012, 446, 50, 0.2), (600, 440, 28, 0.3)]):
        v = (u - d) / 0.5
        if 0 < v < 1:
            _star(c, sx, sy, r * math.sin(math.pi * v) ** 0.7 * 1.15, min(1, 2.2 * (1 - v)))
    surf.write_to_png(path)
    return path


def plate(path, spans, s=1.0):
    """The opening's caption plate: same place and look as the title. spans = [(text, 'w'|'g')]."""
    surf, c = _surf(s)
    _font(c, 66)
    tw = sum(c.text_extents(t).x_advance for t, _ in spans)
    w, h = tw + 190, 118
    x, y = (W - w) / 2, 192
    c.set_source_rgba(0, 0, 0, 0.3)
    brand._rrect(c, x + 6, y + 8, w, h, 24)
    c.fill()
    c.set_source_rgb(*NAVY)
    brand._rrect(c, x, y, w, h, 24)
    c.fill()
    brand.mark(c, x + 22, y + 19, 80, bg=(0.17, 0.23, 0.38))
    _font(c, 66)
    c.move_to(x + 128, y + 82)
    for t, col in spans:
        c.set_source_rgb(*(GREEN if col == "g" else (1, 1, 1)))
        c.show_text(t)
    surf.write_to_png(path)
    return path


def sign_plate(path, s=1.0, y=192):
    """The remix series' sign-off: the lockup and the brand's own tagline (brand.TAGLINE)."""
    surf, c = _surf(s)
    w, h = 900, 214
    x = (W - w) / 2
    c.set_source_rgba(0, 0, 0, 0.3)
    brand._rrect(c, x + 6, y + 8, w, h, 28)
    c.fill()
    c.set_source_rgb(*NAVY)
    brand._rrect(c, x, y, w, h, 28)
    c.fill()
    brand.mark(c, x + 28, y + 30, 154, bg=(0.17, 0.23, 0.38))
    brand.wordmark(c, x + 212, y + 104, 76, ink=(1, 1, 1))
    a, b = brand.TAGLINE.split(". ", 1)
    _font(c, 43)
    c.move_to(x + 214, y + 168)
    c.set_source_rgb(1, 1, 1)
    c.show_text(a + ". ")
    c.set_source_rgb(*GREEN)
    c.show_text(b)
    surf.write_to_png(path)
    return path


def big_title(path, s=1.0, k=1.0, cy=860):
    """The trailer's title slam, across the middle of the frame. k > 1 = landing."""
    surf, c = _surf(s)
    c.translate(W / 2, cy)
    c.scale(k, k)
    c.rotate(-0.045)
    for txt, size, y, col in (("MEET THE", 150, -60, (1, 1, 1)), ("STAFF", 290, 190, GREEN)):
        _font(c, size)
        e = c.text_extents(txt)
        c.move_to(-e.x_advance / 2, y)
        c.text_path(txt)
        c.set_source_rgb(*NAVY)
        c.set_line_width(size * 0.16)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke_preserve()
        c.set_source_rgb(*col)
        c.fill()
    surf.write_to_png(path)
    return path


def title_plate(path, s=1.0):
    surf, c = _surf(s)
    w, h = 820, 118
    x, y = (W - w) / 2, 192
    c.set_source_rgba(0, 0, 0, 0.3)
    brand._rrect(c, x + 6, y + 8, w, h, 24)
    c.fill()
    c.set_source_rgb(*NAVY)
    brand._rrect(c, x, y, w, h, 24)
    c.fill()
    brand.mark(c, x + 22, y + 19, 80, bg=(0.17, 0.23, 0.38))
    _font(c, 66)
    c.set_source_rgb(1, 1, 1)
    c.move_to(x + 128, y + 82)
    c.show_text("MEET THE ")
    c.set_source_rgb(*GREEN)
    c.show_text("STAFF")
    surf.write_to_png(path)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    badge(os.path.join(out, "badge_don.png"), 1, "DON", "CEO")
    badge(os.path.join(out, "badge_don_stamp.png"), 1, "DON", "CEO", "Fully briefed.")
    badge(os.path.join(out, "badge_mom_stamp.png"), 6, "MOM", "Assistant to Don", "Boundaries: none.")
    title_plate(os.path.join(out, "title.png"))
