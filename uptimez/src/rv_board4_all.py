"""Approved. (E16): board v4, the whole film at 270 px, in film order, one row per act (continuity pass, 15 Dec).

  python3 rv_board4_all.py   ->  ../the-review/rv_board4_all_v1.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import rv_board4_act1 as A1
import rv_board4_act2 as A2
import rv_board4_act3 as A3
import rv_board4_act4 as A4
import rv_board4_act5 as A5
import rv_board4_act6 as A6
import rv_board4_act7 as A7
import rv_board4 as B

ORDER = [
    ["1.1a", "1.1c", "1.1b1", "1.1b2", "1.2", "1.3", "1.4a", "1.4b", "1.5a", "1.5b", "1.6", "1.7h", "1.7a", "1.7b"],
    ["2.1", "2.3", "2.4", "2.5", "2.5i", "2.6a", "2.6b"],
    ["3.1", "3.2", "3.3", "3.4a", "3.4b", "3.5", "3.6", "3.7a", "3.7b", "3.7c", "3.7i", "3.8", "3.9"],
    ["4.2", "4.2b a", "4.2b b", "4.4a", "4.4b"],
    ["5.1", "5.2", "5.3", "5.4", "5.6", "5.7", "5.8", "5.8b", "5.9", "5.10", "5.11", "5.11b"],
    ["6.1", "6.2", "6.3a", "6.3b", "6.4", "6.5", "6.6", "6.7", "6.8", "6.7b", "6.9", "6.9b", "6.10a", "6.10b"],
    ["7.1a1", "7.1a2", "7.1b0", "7.1b1", "7.1b2", "7.2"],
]

for M in (A2, A3, A4, A5, A6, A7):
    A1.SHOTS.update(M.SHOTS); A1.CAMS.update(M.CAMS)
for sid in ("1.4a", "1.6", "4.2"):
    A1.SHOTS.setdefault(sid, B.SHOTS[sid])


def main(out):
    tw, th = 270, 480
    rows = []
    faults_all = {}
    for row in ORDER:
        tiles = []
        for sid in row:
            im, f, n = A6.still(sid)
            faults_all[sid] = f
            tiles.append((sid, im.convert("RGB").resize((tw, th), Image.LANCZOS), f))
            print(sid, "faults:", f or "none", flush=True)
        rows.append(tiles)
    W = 20 + max(len(r) for r in rows) * (tw + 10)
    H = 50 + len(rows) * (th + 40)
    S = Image.new("RGB", (W, H), (246, 244, 238)); d = ImageDraw.Draw(S)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 16); f = ImageFont.truetype("DejaVuSans.ttf", 13)
    d.text((20, 14), "APPROVED. (E16) board v4 · the whole film at 270 px, film order (15 Dec)", fill=(0, 0, 0), font=fb)
    for j, tiles in enumerate(rows):
        y = 50 + j * (th + 40)
        for i, (sid, im, fl) in enumerate(tiles):
            x = 20 + i * (tw + 10)
            S.paste(im, (x, y))
            d.text((x, y + th + 4), sid + ("  FAULT" if fl else ""), fill=(170, 30, 30) if fl else (0, 0, 0), font=f)
    S.save(out)
    print("wrote", out, "faults:", sum(1 for v in faults_all.values() if v))


if __name__ == "__main__":
    main(os.path.join(B.EP, "rv_board4_all_v1.png"))
