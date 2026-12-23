"""The bagel kiosk, work frame v2 (the outside audit of 22 Dec, Tomas: "darom"); v1 kept.
v2 on the location pack's plate, its geometry unchanged (camera, awning, counter, the baker's place in the middle):
  depth: two short wooden shelves of bagels on the back wall (left and right, the middle left free for the baker's
  head), darker inner sides of the kiosk, a flat shadow under the awning;
  the counter: a two-tier glass case (sesame, poppy, plain, one burnt), with the PREMIUM bagel under a glass dome on
  top of it (Don Sells #3 pays it off; no label), paper bags, a napkin holder, a small card terminal on the right;
  the sign: a bagel and BAGELS (one word, the shops' rule).
Refused from the audit: AI BAGEL and every labelled gag (one word per shop), the pigeon (a new character).
This frame is for Tomas's Gemini repaint (paper texture, as Flora's shop). 1080 x 1920.
  python3 kiosk_set_v2.py [out dir]  ->  bagel_kiosk_v2_work.png"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kiosk_set_v1 as K
import cv2, numpy as np, cairo
from kit import Ctx, rect, ellipse, cut, INK
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = K.W, K.H
WOOD = (0.58, 0.38, 0.22)
GLASS = (0.86, 0.94, 0.98)
KRAFT = (0.80, 0.64, 0.42)
SESAME, POPPY, BURNT = (0.86, 0.55, 0.24), (0.80, 0.52, 0.26), (0.28, 0.18, 0.12)


def bagel(k, x, y, r, kind="sesame", seed=0):
    col = {"sesame": SESAME, "poppy": POPPY, "plain": (0.90, 0.66, 0.36), "burnt": BURNT}[kind]
    ellipse(k, x, y, r, r * 0.72, col, seed, lw=2.4)
    ellipse(k, x, y - r * 0.06, r * 0.30, r * 0.20, (0.98, 0.93, 0.80), seed + 1, shadow=False, lw=2)
    dot = {"sesame": (1, 1, 1), "poppy": (0.15, 0.13, 0.14), "plain": None, "burnt": (0.10, 0.07, 0.05)}[kind]
    if dot:
        k.c.set_source_rgb(*dot)
        for a in (0.3, 1.2, 2.2, 3.3, 4.3, 5.3):
            k.c.arc(x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.46, max(1.6, r * 0.06), 0, 2 * math.pi); k.c.fill()


def shelf(k, x0, x1, y, kinds, seed=0):
    rect(k, x0, y, x1 - x0, 16, WOOD, seed, lw=2.6)
    n = len(kinds); step = (x1 - x0) / n
    for i, kd in enumerate(kinds):
        bagel(k, x0 + step * (i + 0.5), y - 22, 28, kd, seed + 10 + i * 3)


def case_two_tier(k, x0, y0, w, h, seed=0):
    c = k.c
    cut(k, [(x0, y0 + h), (x0 + w, y0 + h), (x0 + w - 18, y0), (x0 + 18, y0)], GLASS, lw=3)
    c.set_source_rgba(1, 1, 1, 0.35); c.move_to(x0 + 40, y0 + 10); c.line_to(x0 + 20, y0 + h - 10); c.set_line_width(8); c.stroke()
    rect(k, x0 + 10, y0 + h / 2, w - 20, 8, (0.80, 0.82, 0.84), seed + 1, shadow=False, lw=1.6)
    for i, kd in enumerate(("sesame", "poppy", "sesame", "poppy")):
        bagel(k, x0 + 50 + i * 62, y0 + h / 2 - 22, 26, kd, seed + 20 + i * 3)
    for i, kd in enumerate(("plain", "sesame", "burnt", "plain")):
        bagel(k, x0 + 50 + i * 62, y0 + h - 26, 26, kd, seed + 40 + i * 3)


def dome(k, x, y, seed=0):
    """the PREMIUM bagel on a little stand under a glass bell (no label)."""
    c = k.c
    rect(k, x - 50, y - 10, 100, 12, (0.85, 0.70, 0.30), seed, lw=2)
    bagel(k, x, y - 32, 30, "sesame", seed + 1)
    c.set_source_rgba(*GLASS, 0.45)
    c.new_path(); c.arc(x, y - 52, 52, math.pi, 2 * math.pi); c.line_to(x + 52, y - 10); c.line_to(x - 52, y - 10); c.close_path(); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(3)
    c.new_path(); c.arc(x, y - 52, 52, math.pi, 2 * math.pi); c.move_to(x - 52, y - 52); c.line_to(x - 52, y - 10)
    c.move_to(x + 52, y - 52); c.line_to(x + 52, y - 10); c.stroke()
    ellipse(k, x, y - 108, 8, 8, (0.85, 0.70, 0.30), seed + 2, shadow=False, lw=2)
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5); c.new_path(); c.arc(x - 12, y - 56, 34, 3.6, 4.4); c.stroke()


def paper_bags(k, x, y, seed=0):
    for i in range(3):
        rect(k, x + i * 14, y - 70 - i * 4, 56, 70 + i * 4, KRAFT, seed + i, lw=2.2)
        k.c.set_source_rgb(0.62, 0.48, 0.30); k.c.set_line_width(2)
        k.c.move_to(x + i * 14 + 6, y - 62 - i * 4); k.c.line_to(x + i * 14 + 50, y - 62 - i * 4); k.c.stroke()


def napkins(k, x, y, seed=0):
    rect(k, x - 22, y - 34, 44, 34, (0.70, 0.72, 0.76), seed, lw=2.2)
    cut(k, [(x - 16, y - 34), (x + 16, y - 34), (x + 12, y - 56), (x - 12, y - 56)], (0.99, 0.99, 0.97), lw=1.8)


def terminal(k, x, y, seed=0):
    cut(k, [(x - 22, y), (x + 22, y), (x + 18, y - 64), (x - 18, y - 64)], (0.18, 0.18, 0.20), lw=2.2)
    rect(k, x - 13, y - 56, 26, 20, (0.70, 0.86, 0.80), seed, shadow=False, lw=1.4)


def work_frame():
    art = cv2.resize(cv2.imread(K.ART), (W, H), interpolation=cv2.INTER_CUBIC)
    rgba = np.dstack([art, np.full((H, W), 255, np.uint8)])
    surf = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(rgba)), cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgba(0.35, 0.18, 0.10, 0.18)                                         # inner sides, darker
    c.rectangle(40, 230, 70, 880); c.fill(); c.rectangle(970, 230, 70, 880); c.fill()
    c.set_source_rgba(0.35, 0.18, 0.10, 0.16); c.rectangle(40, 225, 1000, 60); c.fill()  # the awning's shadow
    shelf(k, 70, 330, 600, ["sesame", "poppy", "plain", "sesame"], 9600)
    shelf(k, 70, 330, 720, ["poppy", "sesame", "burnt", "poppy"], 9620)
    shelf(k, 760, 960, 600, ["plain", "sesame", "poppy"], 9640)
    shelf(k, 760, 960, 720, ["sesame", "plain", "sesame"], 9660)
    K.sign(k, 300, 440)
    case_two_tier(k, 30, 860, 300, 240, 9700)                                       # covers the plate's small case
    dome(k, 180, 862, 9720)                                                          # the PREMIUM bagel, on the case
    paper_bags(k, 740, 1104, 9740)
    napkins(k, 860, 1104, 9750)
    terminal(k, 915, 1104, 9760)
    surf.flush()
    out = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., :3].copy()
    p = os.path.join(OUT, "bagel_kiosk_v2_work.png"); cv2.imwrite(p, out); return p


if __name__ == "__main__":
    print(work_frame())
