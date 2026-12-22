"""The bagel kiosk, E04's set (and R2, R6, Don Sells #3, Sofía Sells): the location pack's own vertical plate
(location-pack/art/01_Bagels.png, reused as it is: D93) at 1080 x 1920, plus the kiosk's sign by the shops' rule
(new-faces-season-map 3b, Tomas 22 Dec "A"): a bagel and one word, BAGELS, on the yellow wall, left of the lamp,
out of the top bar and clear of the baker's head (he stands behind the counter, centre).
  python3 kiosk_set_v1.py [out dir]  ->  bagel_kiosk_v1.png"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "..", "..", "src")
sys.path.insert(0, SRC)
import cv2, numpy as np, cairo
import kit
from kit import Ctx, rect, ellipse, INK
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
ART = os.path.join(HERE, "..", "..", "..", "location-pack", "art", "01_Bagels.png")
W, H = 1080, 1920
RED = (0.62, 0.20, 0.23)
DOUGH = (0.86, 0.55, 0.24)


def bagel(k, x, y, r, seed=0):
    ellipse(k, x, y, r, r * 0.78, DOUGH, seed, lw=3)
    ellipse(k, x, y - r * 0.05, r * 0.32, r * 0.24, (0.98, 0.93, 0.80), seed + 1, shadow=False, lw=2.4)
    k.c.set_source_rgb(1, 1, 1)
    for a in (0.4, 1.3, 2.3, 3.4, 4.4, 5.4):
        k.c.arc(x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.48, r * 0.05, 0, 2 * math.pi); k.c.fill()


def sign(k, x, y, crooked=-0.03):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(crooked)
    rect(k, -190, -62, 380, 124, (0.99, 0.95, 0.84), 9500, lw=4)
    bagel(k, -118, 0, 44, 9501)
    kit.text(k, "BAGELS", 62, 4, 58, RED)
    c.restore()


def plate():
    art = cv2.resize(cv2.imread(ART), (W, H), interpolation=cv2.INTER_CUBIC)
    rgba = np.dstack([art, np.full((H, W), 255, np.uint8)])
    surf = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(rgba)), cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    sign(k, 300, 440)
    surf.flush()
    out = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., :3].copy()
    p = os.path.join(OUT, "bagel_kiosk_v1.png"); cv2.imwrite(p, out); return p


if __name__ == "__main__":
    print(plate())
