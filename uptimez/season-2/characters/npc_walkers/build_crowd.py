"""Cut the NPC crowd library from Tomas's four crowd sheets (23 Dec): 12 people, 3 rows x 8 cells per sheet.
Cells 1-4 of a row walk to the LEFT, cells 5-8 to the RIGHT (drawn both ways, the phone in the same hand).
Same cutter, scale and canvas rule as build_npc_walkers.py (feet on the bottom row of a 600-px canvas).
    python3 build_crowd.py"""
import os, cv2, numpy as np
from build_npc_walkers import quant, CANVAS_H
HERE = os.path.dirname(os.path.abspath(__file__))
SHEETS = {1: ("cap_guy", "burglar", "mobster"), 2: ("pink_sweater_girl", "green_coat_woman", "red_coat_woman"),
          3: ("blonde_trench", "gym_guy", "baby_mom"), 4: ("businessman", "hipster", "biker")}


def cut(cell):
    """Ground = everything flood-connected to the cell border within a small colour range; light props inside
    outlines (totes, coats, the baby's blanket) are never reached, so they don't leak."""
    h, w = cell.shape[:2]
    mask = np.zeros((h + 2, w + 2), np.uint8)
    flags = 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8)
    for x in range(0, w, 12):
        for y in (0, h - 1):
            if mask[y + 1, x + 1] == 0: cv2.floodFill(cell, mask, (x, y), 0, (9, 9, 9), (9, 9, 9), flags)
    for y in range(0, h, 12):
        for x in (0, w - 1):
            if mask[y + 1, x + 1] == 0: cv2.floodFill(cell, mask, (x, y), 0, (9, 9, 9), (9, 9, 9), flags)
    fg = (mask[1:-1, 1:-1] == 0).astype(np.uint8)
    bg = np.median(cell[mask[1:-1, 1:-1] > 0].reshape(-1, 3), axis=0)                  # ground pockets between legs or
    near = (np.abs(cell.astype(int) - bg).max(2) <= 6).astype(np.uint8) & fg          # arm and body: exactly the ground
    n0, l0, s0, _ = cv2.connectedComponentsWithStats(near)                             # colour, enclosed, big enough
    for i in range(1, n0):
        if s0[i, cv2.CC_STAT_AREA] > 200: fg[l0 == i] = 0
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(fg)
    big = st[1:, cv2.CC_STAT_AREA].max()
    keep = np.isin(lb, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 0.01 * big]).astype(np.uint8)
    return np.dstack([cell, cv2.GaussianBlur(keep * 255, (3, 3), 0)])


def cells(im):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    m = cv2.morphologyEx((g < 248).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    b = [tuple(int(v) for v in st[k][:4]) for k in range(1, n) if st[k][4] > 40000]
    b.sort(key=lambda r: (r[1] // 200, r[0]))
    return [b[i * 8:(i + 1) * 8] for i in range(3)]


if __name__ == "__main__":
    for s, names in SHEETS.items():
        im = cv2.imread(os.path.join(HERE, "src", "crowd", f"crowd_sheet_{s}.jpg"))
        for name, row in zip(names, cells(im)):
            fr = []
            for (x, y, w, h) in row:
                c = im[y + 6:y + h - 12, x + 6:x + w - 6]          # the drawn ground line at the cell's foot is left out
                rgba = cut(c)
                ys, xs = np.where(rgba[..., 3] > 128)
                fr.append((rgba, ys.min(), ys.max(), xs.min(), xs.max()))
            s_ = CANVAS_H * 0.96 / max(f[2] - f[1] for f in fr)
            wid = int(max(f[4] - f[3] for f in fr) * s_) + 40
            out = os.path.join(HERE, "crowd", name); os.makedirs(out, exist_ok=True)
            for k, (rgba, y0, y1, x0, x1) in enumerate(fr):
                crop = cv2.resize(rgba[y0:y1 + 1, x0:x1 + 1], None, fx=s_, fy=s_, interpolation=cv2.INTER_AREA)
                can = np.zeros((CANVAS_H, wid, 4), np.uint8); hh, ww = crop.shape[:2]; ox = (wid - ww) // 2
                can[CANVAS_H - hh:, ox:ox + ww] = crop
                side, n = ("L", k + 1) if k < 4 else ("R", k - 3)
                quant(can).save(os.path.join(out, f"walk_{side}_{n:02d}.png"))
    print("ok")
