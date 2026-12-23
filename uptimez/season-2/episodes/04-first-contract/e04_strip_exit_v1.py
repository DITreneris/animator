"""E04 5.2 (Don walks out screen-left, the contract trailing) and 5.3 (Benny alone watches the last of it go). Stills.
Plates (all Gemini, picked by Tomas 23 Dec, all register to each other at ECC 0.9997+):
  42_take2  Don mid-step at the left edge, the ribbon from his fist (5.2 start)
  43_take2  the same kiosk without Don or paper (5.2 tail, 5.3)
  44_take2  the same with the ribbon's last stretch on the floor, its rolled end right of the middle (order 44)
The ribbon is Gemini's (Tomas, 23 Dec: two code strips did not match 42). It is cut out of 44 as the difference to 43
on the floor and only TRANSLATED screen-left over 43: its left part leaves the left edge, then the end follows.
Benny's face stays 43's (the ribbon layer carries nothing above the floor).
LIFT: every plate is raised by D (540 units) so the card in Don's hand clears the caption line (y 720) and the BAGELS
sign stays under the top bar (sign top 180 -> 100); the floor band below y 900 (under every shoe) is stretched to fill
the bottom, which keeps the tile lines straight."""
import os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
IC = os.path.join(HERE, "set/set_gemini/ic")
W, H = 1080, 1920
D, BAND = 80, 900
FLOOR_Y = 780              # 540 units, source: the floor's top edge (the counter's base ends above it)


def lift(img):
    yo = np.arange(H, dtype=np.float32) / 2
    ys = np.where(yo < BAND - D, yo + D, BAND + (yo - (BAND - D)) * (960 - BAND) / (960 - BAND + D))
    my = np.tile((ys * 2)[:, None], (1, W)).astype(np.float32)
    mx = np.tile(np.arange(W, dtype=np.float32)[None, :], (H, 1))
    return cv2.remap(img, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def load(name):
    return cv2.resize(cv2.imread(os.path.join(IC, name)), (W, H), interpolation=cv2.INTER_AREA)


def ribbon_layer():
    """(colour, alpha) of the ribbon and its shadow: 44 minus 43, on the floor only (unlifted)."""
    a, e = load("44_take2.jpg").astype(np.float32), load("43_take2.jpg").astype(np.float32)
    d = np.abs(a - e).max(2)
    al = np.clip((d - 10) / 40, 0, 1)
    al[: FLOOR_Y * 2] = 0
    al = cv2.GaussianBlur(al, (3, 3), 0)
    return a, al[..., None]


def tail_frame(shift, e, layer):
    """43 with the ribbon slid `shift` px (540 units) screen-left; unlifted."""
    col, al = layer
    M = np.float32([[1, 0, -shift * 2], [0, 1, 0]])
    c2 = cv2.warpAffine(col, M, (W, H), borderMode=cv2.BORDER_CONSTANT)
    a2 = cv2.warpAffine(al[..., 0], M, (W, H), borderMode=cv2.BORDER_CONSTANT)[..., None]
    return np.clip(e * (1 - a2) + c2 * a2, 0, 255).astype(np.uint8)


def crop_ms(img, zoom=1.3, cx=330, cy=560):
    M = np.float32([[zoom, 0, W / 2 - cx * 2 * zoom], [0, zoom, H / 2 - cy * 2 * zoom]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def stills():
    e, layer = load("43_take2.jpg"), ribbon_layer()
    return {"52a_don_exits": lift(load("42_take2.jpg")),
            "52b_strip_slides": lift(tail_frame(0, e, layer)),
            "52c_end_going": lift(tail_frame(220, e, layer)),
            "53_benny_alone": crop_ms(lift(tail_frame(300, e, layer)))}


if __name__ == "__main__":
    s = stills()
    for name, f in s.items():
        cv2.imwrite(os.path.join(HERE, "s2-e04", name + ".png"), f)
    print("wrote", ", ".join(s))
