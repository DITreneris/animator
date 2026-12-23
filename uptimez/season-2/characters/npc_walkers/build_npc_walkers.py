"""Cut the reusable NPC walk library from Gemini order 31 (picked take 2, Tomas 23 Dec: "the best ones").
Each person: 4 side-walk frames to the LEFT (contact, down, passing, up), phone in front of the face, plus the
mirrored set to the RIGHT. All frames of one person share one scale and one ground line (feet on the bottom edge
of a fixed canvas), so a walk is placed by its foot point. RGBA, 256-colour FASTOCTREE, no dither.
    python3 build_npc_walkers.py"""
import os, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src", "31_take2.jpg")
PEOPLE = {1: "waitress", 2: "yoga_teacher", 3: "mustard_man"}
CANVAS_H = 600          # every frame of a person is drawn on this height; feet at the bottom row


def cut(cell):
    lab = cv2.cvtColor(cell, cv2.COLOR_BGR2LAB).astype(int)
    bg = np.median(np.concatenate([lab[:8].reshape(-1, 3), lab[:, :8].reshape(-1, 3)]), axis=0)
    d = np.sqrt(((lab - bg) ** 2).sum(2))
    fg = (d > 14).astype(np.uint8)
    hsv = cv2.cvtColor(cell, cv2.COLOR_BGR2HSV)
    fg[(d < 45) & (hsv[..., 0] > 110) & (hsv[..., 0] < 150) & (hsv[..., 1] < 70)] = 0   # the soft floor shadow
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(fg)
    big = st[1:, cv2.CC_STAT_AREA].max()
    keep = np.isin(lb, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 0.01 * big]).astype(np.uint8)
    inv = (1 - keep).astype(np.uint8)                                                 # small enclosed holes (eye whites)
    n2, lb2, st2, _ = cv2.connectedComponentsWithStats(inv)
    for i in range(1, n2):
        x, y, w, h, a = st2[i]
        if a < 900 and x > 0 and y > 0 and x + w < keep.shape[1] and y + h < keep.shape[0]:
            keep[lb2 == i] = 1
    a = cv2.GaussianBlur(keep * 255, (3, 3), 0)
    return np.dstack([cell, a])


def quant(rgba):
    im = Image.fromarray(cv2.cvtColor(rgba, cv2.COLOR_BGRA2RGBA))
    return im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)


if __name__ == "__main__":
    sheet = cv2.imread(SRC); H, W = sheet.shape[:2]; ch, cw = H // 3, W // 4
    for r, name in PEOPLE.items():
        frames = []
        for c in range(4):
            cell = sheet[(r - 1) * ch + 14:r * ch - 14, c * cw + 14:(c + 1) * cw - 14]
            rgba = cut(cell)
            ys, xs = np.where(rgba[..., 3] > 128)
            frames.append((rgba, ys.min(), ys.max(), xs.min(), xs.max()))
        tall = max(f[2] - f[1] for f in frames)
        s = CANVAS_H * 0.96 / tall                                   # one scale per person
        wid = int(max(f[4] - f[3] for f in frames) * s) + 40
        out = os.path.join(HERE, name); os.makedirs(out, exist_ok=True)
        for k, (rgba, y0, y1, x0, x1) in enumerate(frames, 1):
            crop = rgba[y0:y1 + 1, x0:x1 + 1]
            crop = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
            can = np.zeros((CANVAS_H, wid, 4), np.uint8)
            h, w = crop.shape[:2]; ox = (wid - w) // 2
            can[CANVAS_H - h:, ox:ox + w] = crop                      # feet on the bottom row
            quant(can).save(os.path.join(out, f"walk_L_{k:02d}.png"))
            quant(can[:, ::-1].copy()).save(os.path.join(out, f"walk_R_{k:02d}.png"))
    print("ok")
