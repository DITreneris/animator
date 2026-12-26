"""3.3 (Tomas 22 Dec 10:39, "darom 1"): his 16 frames OS_D7b_01..16 (Don lifts the plan like a trophy, front close-up),
made v32: the tie rubbed out (shirt white + the collar V), his two red dots off, the v32 shirt stain put on
(cut from the rig's own work frame OS-D7b_work.png)."""
import os, sys
import numpy as np, cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "customer-success", "stage5", "d7b_tomas")
OUT = os.path.join(HERE, "..", "customer-success", "stage5", "d7b_v32")
WORK = os.path.join(HERE, "..", "customer-success", "gemini32", "batch2", "OS-D7b_work.png")
SHIRT = (249, 249, 246)
INK = (35, 26, 22)
X0, X1, Y0, Y1 = 488, 588, 1150, 1470          # the tie's column (his frames, 1080 px)
DOTS = [(498, 1525), (498, 1593)]
FIT = 0.88                                      # G3 (stage 5 check, 22 Dec): the whole frame scaled about its top
                                                # centre so the plan at the chest clears the bottom dead zone (y 720)
STAIN_C, STAIN_S = (567, 1585), 1.32            # where the v32 stain sits on his shirt, and its scale


def _stain():
    w = np.array(Image.open(WORK).convert("RGB").resize((1080, 1920)))
    box = w[1260:1410, 290:500].astype(int)
    r, g, b = box[..., 0], box[..., 1], box[..., 2]
    red = (r > 170) & (g < 160) & (r - b > 80)
    blob = cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    near = cv2.dilate(blob, np.ones((9, 9), np.uint8)) > 0
    diff = np.abs(box - np.array(SHIRT)).max(axis=2)
    navy = (b > r + 25) & (b < 140)                  # the rig's vest beside it stays out
    alpha = np.clip(diff / 70.0, 0, 1) * near * ~navy
    alpha[:, :44] = 0; alpha[:, 126:] = 0                               # the rig's vest edge (x 430 on) stays out
    return box.astype(np.uint8), alpha.astype(np.float32)


def fix(im):
    a = np.array(im.convert("RGB"))
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    col = np.zeros(r.shape, bool); col[Y0:Y1, X0:X1] = True
    red = (r > 100) & (g < 60) & (b < 60) & (r - g > 60) & col
    blue = (b > 150) & (r < 120)
    skin = (r > 200) & (g > 150) & (b > 110) & (r - b > 45)
    keep = cv2.dilate((blue | skin).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    tie = np.zeros(r.shape, bool)
    if red.sum() > 50:                             # the tie's hull, widened over its outline and soft edge
        ys, xs = np.nonzero(red)
        hull = cv2.convexHull(np.c_[xs, ys].astype(np.int32))
        hm = np.zeros(r.shape, np.uint8); cv2.fillPoly(hm, [hull], 1)
        hm = cv2.dilate(hm, np.ones((29, 29), np.uint8)) > 0
        tie = hm & col & ~keep
    if tie.any():
        a[tie] = SHIRT
        lines = np.zeros(r.shape, np.uint8)        # the open collar's V where the knot was
        cv2.line(lines, (490, 1196), (538, 1240), 1, 9, cv2.LINE_AA)
        cv2.line(lines, (586, 1196), (538, 1240), 1, 9, cv2.LINE_AA)
        ok = (lines > 0) & tie
        a[ok] = INK
    for x, y in DOTS:                               # his two red dots off (the stain goes there)
        d = np.zeros(r.shape, np.uint8); cv2.circle(d, (x, y), 15, 1, -1)
        sel = (d > 0) & (r > 150) & (g < 120)
        sel = cv2.dilate(sel.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        sel &= ~blue
        a[sel] = SHIRT
    box, al = _stain()
    h, w = al.shape
    nw, nh = int(w * STAIN_S), int(h * STAIN_S)
    box = cv2.resize(box, (nw, nh), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    al = cv2.resize(al, (nw, nh), interpolation=cv2.INTER_LINEAR)
    x0, y0 = STAIN_C[0] - nw // 2, STAIN_C[1] - nh // 2
    reg = a[y0:y0 + nh, x0:x0 + nw].astype(np.float32)
    rr, gg, bb = reg[..., 0], reg[..., 1], reg[..., 2]
    shirt = ((rr > 225) & (gg > 225) & (bb > 215)).astype(np.uint8)   # only on bare shirt: never the plan,
    shirt = cv2.erode(shirt, np.ones((5, 5), np.uint8))                 # a hand or the vest (it tucks under)
    sa = cv2.GaussianBlur(shirt.astype(np.float32), (5, 5), 0)
    k = (al * sa)[..., None]
    a[y0:y0 + nh, x0:x0 + nw] = (reg * (1 - k) + box * k).astype(np.uint8)
    return Image.fromarray(a)


def fit(im):
    a = np.array(im)
    M = np.float32([[FIT, 0, 540 * (1 - FIT)], [0, FIT, 0]])
    return Image.fromarray(cv2.warpAffine(a, M, (1080, 1920), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))


def run():
    os.makedirs(OUT, exist_ok=True)
    for i in range(1, 17):
        fit(fix(Image.open(os.path.join(SRC, "OS_D7b_%02d.png" % i)))).save(os.path.join(OUT, "OS_D7b_%02d.png" % i))


if __name__ == "__main__":
    run()
