"""E16, 15 Dec (Tomas: "Gemini, kaip Father'io"): Sofía's two hands in 2.5 and 6.8 from Tomas's Gemini pictures, as
patches on the finished still. Only the pixels Gemini changed are taken (a difference mask against the work frame, in a
box round her chest and hip, holes filled, feathered), so the seams fall inside her black jacket. Writes
rv_patch_<sid>.png (RGBA at the work frame's 1080 x 1920).

  python3 rv_sofia_hands_patch_tool.py"""
import os
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-review")
JOBS = {"2.5": (720, 1040, 1010, 1540), "6.8": (600, 1000, 950, 1460)}   # x0, y0, x1, y1 at 1080 x 1920
THRESH = 48


def patch(sid, box):
    w = cv2.imread(os.path.join(EP, "gemini_sofia_hands_%s_work.png" % sid))
    g = cv2.imread(os.path.join(EP, "gemini_sofia_hands_%s_result.jpg" % sid))
    g = cv2.resize(g, (w.shape[1], w.shape[0]), interpolation=cv2.INTER_AREA)
    d = np.abs(g.astype(int) - w.astype(int)).max(axis=2)
    m = (d > THRESH).astype(np.uint8) * 255
    x0, y0, x1, y1 = box
    keep = np.zeros_like(m); keep[y0:y1, x0:x1] = m[y0:y1, x0:x1]
    k3 = np.ones((3, 3), np.uint8)
    keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, k3, iterations=1)
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, k3, iterations=6)
    n, lab, st, _ = cv2.connectedComponentsWithStats(keep)
    big = np.zeros_like(keep)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 300:
            big[lab == i] = 255
    cs, _ = cv2.findContours(big, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    filled = np.zeros_like(big); cv2.drawContours(filled, cs, -1, 255, -1)
    filled = cv2.dilate(filled, k3, iterations=4)
    alpha = cv2.GaussianBlur(filled, (7, 7), 0)
    rgba = cv2.cvtColor(g, cv2.COLOR_BGR2BGRA); rgba[:, :, 3] = alpha
    out = os.path.join(HERE, "rv_patch_%s.png" % sid)
    cv2.imwrite(out, rgba)
    return out, int((filled > 0).sum())


SPLIT = {"2.5": 1300, "6.8": 1190}           # the y (1080 x 1920) between her chest hand and her hip hand
WRIST = {"2.5": (804.0, 1364.0, 22.0), "6.8": (680.0, 1266.0, 24.0)}   # the rig's hip-hand point and hand width (2 x 540)
TRANSPLANT = {"2.5": "6.8"}                     # 15 Dec (Tomas "1"): one prop, one hold: 2.5 takes 6.8's hip hand


def transplant(dst, src):
    """dst's patch = its own chest hand + src's hip hand with the sheet, scaled about the rig's wrist point."""
    a = cv2.imread(os.path.join(HERE, "rv_patch_%s.png" % dst), cv2.IMREAD_UNCHANGED)
    b = cv2.imread(os.path.join(HERE, "rv_patch_%s.png" % src), cv2.IMREAD_UNCHANGED)
    a[SPLIT[dst]:, :, 3] = 0                                            # drop dst's own hip hand
    b = b.copy(); b[:SPLIT[src], :, 3] = 0                              # keep src's hip hand only
    sx, sy, sw = WRIST[src]; dx, dy, dw = WRIST[dst]
    k = dw / sw
    M = np.float32([[k, 0, dx - k * sx], [0, k, dy - k * sy]])
    bw = cv2.warpAffine(b, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_LANCZOS4, borderValue=(0, 0, 0, 0))
    al = bw[:, :, 3:4].astype(float) / 255.0
    out = a.astype(float)
    out[:, :, :3] = bw[:, :, :3] * al + out[:, :, :3] * (1 - al) * (out[:, :, 3:4] / 255.0 > 0) + \
        out[:, :, :3] * (1 - al) * (out[:, :, 3:4] / 255.0 == 0)
    out[:, :, 3:4] = np.maximum(out[:, :, 3:4], bw[:, :, 3:4])
    cv2.imwrite(os.path.join(HERE, "rv_patch_%s.png" % dst), out.clip(0, 255).astype(np.uint8))


if __name__ == "__main__":
    for sid, box in JOBS.items():
        print(sid, patch(sid, box))
    for dst, src in TRANSPLANT.items():
        transplant(dst, src); print("transplant", src, "->", dst)
