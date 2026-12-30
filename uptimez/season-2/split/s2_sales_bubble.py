"""The Sales Bubble (rules-bubbles row `pitch`, 23 Dec): Don's promise as a picture in a held box, four states.
The box and its tail are speech._paint with no rows (the series box, stroke and shadow, no new bubble code); the picture
is painted clipped inside the box. 540 user space.
  states (E04, 3.2 s): empty 0-0.6 · found 0.6-1.3 · queue 1.3-2.6 (+ the queue's line) · pop 2.6-3.2
  paint(c, box, t, shop="bagel")     the picture at time t (s) in the box
  draw(k, box, tip, t, shop)          box + tail + picture; returns the box scale used (POP grows it)"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.normpath(os.path.join(S2, "..", "src")))
sys.path.insert(0, os.path.join(S2, "location-code"))
import speech, kit
from s02_locations.shared import bagel

T_FOUND, T_QUEUE, T_POP, T_END = 0.6, 1.3, 2.6, 3.2
QUEUE_LINE = "Did you hear about UptimeZ?"     # spoken (sound), not painted: the picture passes the WORD instead
LETTERS, LETTERS_DIR, LETTER_H = "UPTIMEZ", "", 22.0
# E04 (Tomas 30 Dec, "A"): SB.LETTERS, SB.LETTERS_DIR, SB.LETTER_H = "BAGELS", "bagels", 28.0. The promise is his bagels' fame;
# the street then talks about UptimeZ (5.4).
T_HOP0, T_HOP = 1.75, 0.09                       # the letters leave the mouths one after another; the last lands at 2.47 s


def _letter(L, _cache={}):
    key = (LETTERS_DIR, L)
    if key not in _cache:
        import cv2, numpy as np
        a = cv2.imread(os.path.join(HERE, "s2_letters", LETTERS_DIR, f"{L}.png"), -1)
        b = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA)
        pre = (b[..., :3].astype(np.float32) * (b[..., 3:4] / 255.)).astype(np.uint8)   # cairo wants premultiplied
        bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], b[..., 3]]).copy()
        import cairo as _c
        s = _c.ImageSurface.create_for_data(memoryview(bgra), _c.FORMAT_ARGB32, bgra.shape[1], bgra.shape[0], bgra.strides[0])
        _cache[key] = (s, bgra)
    return _cache[key][0]
INK = (0.16, 0.11, 0.09)


def _rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def _kiosk(c, x, y, s, lit):
    """A tiny bagel kiosk: awning stripes, counter, the bagel sign. (x, y) = the counter's bottom centre."""
    w, h = 60 * s, 44 * s
    if lit:
        g = c.get_source()
        c.set_source_rgba(1.0, 0.82, 0.35, 0.55); c.arc(x, y - h * 0.6, 52 * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.98, 0.86, 0.55); c.rectangle(x - w / 2, y - h, w, h); c.fill()          # the warm inside
    for i in range(6):                                                                             # the awning
        c.set_source_rgb(*((0.66, 0.16, 0.18) if i % 2 == 0 else (0.97, 0.91, 0.78)))
        c.rectangle(x - w / 2 - 4 * s + i * (w + 8 * s) / 6, y - h - 12 * s, (w + 8 * s) / 6, 12 * s); c.fill()
    c.set_source_rgb(0.66, 0.16, 0.18); c.rectangle(x - w / 2, y - 16 * s, w, 16 * s); c.fill()   # the counter
    c.set_source_rgb(*INK); c.set_line_width(1.6)
    c.rectangle(x - w / 2, y - h, w, h); c.stroke()
    c.rectangle(x - w / 2 - 4 * s, y - h - 12 * s, w + 8 * s, 12 * s); c.stroke()
    bagel(c, x, y - h * 0.58, 11 * s)


def _person(c, x, y, s, col):
    c.set_source_rgb(*col); _rr(c, x - 8 * s, y - 26 * s, 16 * s, 26 * s, 6 * s); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.set_source_rgb(*col); c.arc(x, y - 33 * s, 6.5 * s, 0, 2 * math.pi); c.fill_preserve()
    c.set_source_rgb(*INK); c.stroke()


def _glass(c, x, y, r):
    c.set_source_rgba(0.75, 0.88, 1.0, 0.35); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(6); c.move_to(x + r * 0.72, y + r * 0.72); c.line_to(x + r * 1.45, y + r * 1.45); c.stroke()


def paint(c, box, t, shop="bagel"):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c.save(); c.rectangle(x0 + 2, y0 + 2, w - 4, h - 4); c.clip()
    c.set_source_rgb(0.93, 0.95, 0.98); c.paint()                                   # sky
    c.set_source_rgb(0.72, 0.75, 0.82); c.rectangle(x0, y0 + h * 0.74, w, h); c.fill()   # the street
    kx, ky = x0 + w * 0.66, y0 + h * 0.78
    _kiosk(c, kx, ky, 1.15, lit=t >= T_FOUND)
    if T_FOUND <= t < T_QUEUE:                                                        # the magnifier slides in, stops
        u = min(1.0, (t - T_FOUND) / 0.3)
        gx = x0 + w * 0.15 + (kx - (x0 + w * 0.15)) * (1 - (1 - u) ** 3)
        _glass(c, gx, ky - 32, 30)
    if t >= T_QUEUE:                                                                  # the queue, one by one
        cols = [(0.35, 0.55, 0.80), (0.85, 0.45, 0.40), (0.45, 0.70, 0.45), (0.80, 0.65, 0.30)]
        n = min(4, 1 + int((t - T_QUEUE) / 0.13))
        for i in range(n):
            _person(c, kx - 44 - i * 22, ky, 1.0, cols[i])
        # word of mouth: each letter of the word leaves a mouth in the queue and hops up into the word above them
        mouths = [(kx - 44 - i * 22, ky - 33) for i in range(4)]
        row_y, lh = y0 + 26, LETTER_H
        widths = []
        for L in LETTERS:
            s_ = _letter(L); widths.append(s_.get_width() * lh / s_.get_height())
        gap = 3.0; total = sum(widths) + gap * (len(LETTERS) - 1)
        x = x0 + (w - total) / 2
        for j, L in enumerate(LETTERS):
            t0 = T_HOP0 + j * T_HOP
            if t < t0:
                x += widths[j] + gap; continue
            u = min(1.0, (t - t0) / (2 * T_HOP))
            mx, my = mouths[j % 4]
            tx, ty = x, row_y
            px = mx + (tx - mx) * u; py = my + (ty - my) * u - 26 * math.sin(math.pi * u)   # an arc, up and over
            sc = (0.45 + 0.55 * u) * lh / _letter(L).get_height()
            c.save(); c.translate(px, py - lh * (0.45 + 0.55 * u) / 2); c.scale(sc, sc)
            c.set_source_surface(_letter(L), 0, 0); c.paint(); c.restore()
            x += widths[j] + gap
    c.restore()


def draw(k, box, tip, t, shop="bagel"):
    """The series box and tail (speech._paint, no rows), then the picture. POP: the box grows 1.0 -> 1.12 in two
    drawings and bursts (the caller then shows the contract card in Don's hand)."""
    if t >= T_POP + 2 / 30.0:
        return None
    s = 1.0 if t < T_POP else 1.12
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2                                 # it grows away from the tail: the edge nearest the tip stays put
    if tip is not None and tip[1] >= y1:
        b = (cx - (cx - x0) * s, y1 - (y1 - y0) * s, cx + (x1 - cx) * s, y1)
    else:
        cy = (y0 + y1) / 2
        b = (cx - (cx - x0) * s, cy - (cy - y0) * s, cx + (x1 - cx) * s, cy + (y1 - cy) * s)
    speech._paint(k, b, tip, [], 30, kit.FONT)
    paint(k.c, b, t, shop)
    return b
