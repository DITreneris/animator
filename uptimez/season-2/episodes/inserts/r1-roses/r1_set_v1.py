"""Flora's shop, the empty set (Tomas 22 Dec: "only the scene now; I'll repaint it with Gemini").
The same camera and plate as R1 board v4 (r1_board_v4.shop, counter): no people, no held props, no rose heap.
Two states, 1080 x 1920 (drawn at 2x):
  flora_shop_clean.png  the shop as it is every day: window, the FLOWERS sign, the shelf, the counter and till, the
                        bucket with its one crooked rose (E06, R1, R1b, Sofía Sells)
  flora_shop_r1.png     R1's dressing: + the crew's camera (lamp off), the TV on its arm (blank screen)
  python3 r1_set_v1.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv, OUT = [sys.argv[0]], (sys.argv[1] if len(sys.argv) > 1 else HERE)
import r1_board_v4 as B
import cairo
from kit import Ctx


def plate(name, live=None, tv=None):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, B.W * 2, B.H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.translate(B.W / 2, 470); c.scale(B.CAM, B.CAM); c.translate(-B.W / 2, -590)
    B.shop(k, live=live, tv=tv)
    B.counter(k, 820)
    B.bucket(k, 310, 776, 7, 9100, crooked=6)
    p = os.path.join(OUT, name); surf.write_to_png(p); return p


if __name__ == "__main__":
    print(plate("flora_shop_clean.png"), plate("flora_shop_r1.png", live=False, tv="blank"))
