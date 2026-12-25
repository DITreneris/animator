"""One Star V33i (Tomas 23 Dec, "0:46 vis dar blogai rašo, supjaustytas ekranas"): 5.2 rebuilt. Pam writes her
number on a strip of tape on the Client's plan: a clean blueprint (flat blue, grid, its paper edge) instead of the
zoomed sliced plan; the letters come in where the pen tip is (one stroke a frame group), the Gemini hand
(inserts52/W52_cut.png) moves with the tip. Opt-in: os32_anim.s5 calls frames(). python3 os32_write52.py work"""
import math, os, sys
import cairo
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "customer-success", "gemini32", "inserts52")
W, H = 1080, 1920
BLUE, GRID, INK, TAPE, PEN = (0.17, 0.43, 0.84), (0.42, 0.62, 0.93), (0.16, 0.11, 0.09), (0.98, 0.95, 0.85), (0.12, 0.20, 0.62)
STRIP = (60, 790, 700, 1140)            # the tape on the plan (x0, y0, x1, y1), tilted -4 degrees about its middle
TILT = -4.0
ROWS = (("PAM", 0, 925), ("555 0142", 0, 1060))   # text, its left x, its baseline y (before the tilt)
SIZE = 100


def plan(c):
    c.set_source_rgb(0.55, 0.46, 0.37); c.paint()                        # the desk under the plan's corner
    c.save(); c.translate(540, 960); c.rotate(math.radians(-2)); c.translate(-540, -960)
    c.rectangle(60, 120, 1100, 1900); c.set_source_rgb(*BLUE); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.set_source_rgb(*GRID); c.set_line_width(2)
    for x in range(60, 1160, 70):
        c.move_to(x, 120); c.line_to(x, 2020); c.stroke()
    for y in range(120, 2020, 70):
        c.move_to(60, y); c.line_to(1160, y); c.stroke()
    c.set_source_rgb(0.80, 0.88, 1.0); c.set_line_width(14)               # a bit of the drawing: Court A's circle
    c.arc(330, 1560, 230, 0, 2 * math.pi); c.stroke()
    c.restore()


def strip(c):
    x0, y0, x1, y1 = STRIP
    c.save(); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(math.radians(TILT)); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.move_to(x0, y0)
    for i in range(9):                                                   # torn ends: a few teeth each side
        c.line_to(x0 + (12 if i % 2 else 0), y0 + (y1 - y0) * (i + 1) / 9)
    c.line_to(x1, y1)
    for i in range(9):
        c.line_to(x1 - (12 if i % 2 else 0), y1 - (y1 - y0) * (i + 1) / 9)
    c.close_path(); c.set_source_rgba(*TAPE, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()


def text(c, upto):
    """the letters written so far: upto = how many characters (a float: the last one partly, left to right)"""
    x0, y0, x1, y1 = STRIP
    c.save(); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(math.radians(TILT)); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(SIZE)
    n, tip = 0, None
    for s, lx, by in ROWS:
        ex = c.text_extents(s); x = (x0 + x1) / 2 - ex.x_advance / 2
        for ch in s:
            adv = c.text_extents(ch).x_advance
            if n < upto:
                part = min(1.0, upto - n)
                c.save(); c.rectangle(x - 4, by - SIZE, adv * part + 6, SIZE * 1.3); c.clip()
                c.move_to(x, by); c.set_source_rgb(*PEN); c.show_text(ch); c.restore()
                if ch != " ":
                    tip = (x + adv * part, by - SIZE * (0.25 + 0.45 * abs(math.sin(part * math.pi * 2))))
            n += 1
            x += adv
    pts = None
    if tip:
        m = cairo.Matrix(); m.translate((x0 + x1) / 2, (y0 + y1) / 2); m.rotate(math.radians(TILT)); m.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
        pts = m.transform_point(*tip)
    c.restore()
    return pts


def still(upto):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    plan(c); strip(c); tip = text(c, upto)
    s.flush()
    a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W]
    return Image.fromarray(np.dstack([a[..., 2], a[..., 1], a[..., 0]]).copy(), "RGB"), tip


N_CHARS = 3 + 8


if __name__ == "__main__" and sys.argv[1:2] == ["work"]:
    os.makedirs(D, exist_ok=True)
    im, tip = still(5.0)                                                  # "PAM 55": the pen at the second 5
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)                                               # her purple sleeve and a plain pen, for Gemini to redraw
    tx, ty = tip
    d.polygon([(1080, 380), (1080, 700), (tx + 330, ty - 120), (tx + 230, ty - 260)], fill=(110, 76, 150), outline=(40, 28, 23))
    d.line([(tx, ty), (tx + 210, ty - 230)], fill=(30, 50, 160), width=18)
    d.ellipse((tx + 150, ty - 300, tx + 330, ty - 140), fill=(245, 205, 170), outline=(40, 28, 23), width=6)
    im.save(os.path.join(D, "W52_work.png")); print("tip", tip)


TIP = (360, 1089)                       # the pen tip in W52_gemini_1 / W52_cut (measured)
N = 45                                  # 1.5 s, as 5.2 was (12 + 12 + 21)


def upto_at(i):
    """characters written by frame i: PAM over f2-12, the lift to the next row f12-14, 555 0142 over f14-40"""
    if i < 2:
        return 0.0
    if i < 12:
        return 3.0 * (i - 2) / 10.0
    if i < 14:
        return 3.0
    return min(float(N_CHARS), 4.0 + 7.0 * (i - 14) / 26.0)


_CUT = []


def frames():
    """the 5.2 frames (1080 x 1920 RGB) and labels"""
    import os32_anim as A
    if not _CUT:
        c = Image.open(os.path.join(D, "W52_cut.png")).convert("RGBA")
        a = np.asarray(c).copy(); g = a[..., :3].astype(int)
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        a[(xx < TIP[0] + 40) & (yy < TIP[1] - 60), 3] = 0      # Gemini's own redrawn letters near the hand
        a[(xx < TIP[0] - 14), 3] = 0                           # and the paper left of the tip
        _CUT.append(Image.fromarray(a, "RGBA"))
    cut = _CUT[0]
    fr, lb, last = [], [], still(0.02)[1]
    for i in range(N):
        u = upto_at(i)
        im, tip = still(u)
        if tip is None or (12 <= i < 14):                    # before the first stroke / the lift: the pen rises
            tip = last if tip is None else tip
        lift = -18 if 12 <= i < 14 else 0
        last = tip
        im = im.convert("RGBA")
        im.alpha_composite(cut, (int(round(tip[0] - TIP[0])), int(round(tip[1] - TIP[1] + lift))))
        fr.append(A._hand(im.convert("RGB"), i / 30.0, 3.0, 0.03, 1.5)); lb.append("%.2f 5.2 write %.1f" % (i / 30.0, u))
    return fr, lb
