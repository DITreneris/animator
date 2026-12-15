"""5.4 (15 Dec, Tomas: "Gemini ranka"): Gemini's hand holding the invoice as a cut-out (its own pixels, no redraw):
the hand's skin, its outlines, the thumb's soft shadow on the paper and the velvet sleeve (the area its outline closes
off at the frame's edge). The paper, the stamp and the background are left out: 5.4 draws its own invoice under it.

  python3 rv_invoicehand_cutout_tool.py ../the-review/gemini_father_invoice_5.4_result.jpg

Writes rv_invoicehand_cut.png (RGBA) and rv_invoicehand_cut.json (its top-left and pixel size in 5.4's user units:
the work frame was 5.4 at 2x, cam (170, 130, 4.2); Gemini returned it at its own size, scaled back here)."""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
X0, X1, Y0, Y1 = 0, None, 0, 2380              # v2: the whole paper with the hand (one piece), in Gemini's pixels
SLEEVE_SEED = (1435, 2200)                      # a point inside the sleeve (Gemini's pixels)
CAM = (170.0, 130.0, 4.2)                       # rv_board4_act5.INS and the insert's zoom
SKIN_TO = (0.93, 0.76, 0.65)                    # dh_cast.SKIN_F
SHADOW = [False]
PAPER = [True]                                  # v2: Gemini's paper and hand as one piece                                # the thumb's grey shadow on Gemini's paper: off (white specks at the seam)


def cut(src):
    g = cv2.imread(src)
    H_, W_ = g.shape[:2]
    x1 = X1 or W_
    crop = g[Y0:Y1, X0:x1]
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0].astype(int), hsv[:, :, 1].astype(int), hsv[:, :, 2].astype(int)
    skin = ((h >= 4) & (h <= 22) & (s > 35) & (s < 130) & (v > 170)).astype(np.uint8) * 255
    ink = ((v < 56) & (s < 135)).astype(np.uint8) * 255
    shadow = ((s < 40) & (v > 150) & (v < 222)).astype(np.uint8) * 255          # grey on the paper, under the thumb
    k3 = np.ones((3, 3), np.uint8)
    near = cv2.dilate(skin, k3, iterations=14)
    edge = ((v < 150) & (s < 140)).astype(np.uint8) * 255                   # the outline's soft jpg rim (no white halo)
    body = cv2.bitwise_or(skin, cv2.bitwise_and(near, cv2.bitwise_or(ink, cv2.bitwise_and(edge, cv2.dilate(ink, k3, iterations=2)))))
    if SHADOW[0]:
        body = cv2.bitwise_or(body, cv2.bitwise_and(near, shadow))
    # the sleeve: the area the outlines close off round the seed (flood fill on everything that is not ink)
    wall = cv2.dilate(ink, k3, iterations=1)
    ff = np.where(wall > 0, 1, 0).astype(np.uint8)
    mask = np.zeros((ff.shape[0] + 2, ff.shape[1] + 2), np.uint8)
    sx, sy = SLEEVE_SEED[0] - X0, SLEEVE_SEED[1] - Y0
    fill = ff.copy()
    cv2.floodFill(fill, mask, (sx, sy), 2)
    sleeve = (fill == 2).astype(np.uint8) * 255
    sleeve_ink = cv2.bitwise_and(cv2.dilate(sleeve, k3, iterations=10), ink)
    alpha = cv2.bitwise_or(cv2.bitwise_or(body, sleeve), sleeve_ink)
    if PAPER[0]:                                   # v2 (Tomas: a gap between the palm and our own invoice): Gemini's paper
        white = ((s < 40) & (v > 200)).astype(np.uint8) * 255          # its largest white area's hull, grown over its outline
        n_, lab_, st_, _ = cv2.connectedComponentsWithStats(white)
        big = 1 + int(np.argmax(st_[1:, cv2.CC_STAT_AREA]))
        ys_, xs_ = np.nonzero(lab_ == big)
        hull = cv2.convexHull(np.stack([xs_, ys_], 1).astype(np.int32))
        paper = np.zeros_like(alpha); cv2.fillConvexPoly(paper, hull, 255)
        paper = cv2.dilate(paper, k3, iterations=12)                   # its dark outline, ~20 px here
        paper = cv2.bitwise_and(paper, cv2.bitwise_not(cv2.bitwise_and(cv2.bitwise_not(ink), cv2.bitwise_not(white)) &
                                                          (cv2.dilate(paper, k3, 0) - cv2.erode(paper, k3, iterations=12))))
        alpha = cv2.bitwise_or(alpha, paper)
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, k3, iterations=2)
    n, lab, st, _ = cv2.connectedComponentsWithStats(alpha)
    keep = np.zeros_like(alpha)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 400:
            keep[lab == i] = 255
    alpha = cv2.GaussianBlur(cv2.erode(keep, k3, iterations=0), (3, 3), 0)
    rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA); rgba[:, :, 3] = alpha
    if SKIN_TO is not None:                                  # Father's rig skin (dh_cast.SKIN_F), so 5.3 and 5.4 match
        m = skin > 0
        med = np.median(crop[m].reshape(-1, 3).astype(float), axis=0)          # BGR
        want = np.array(SKIN_TO[::-1], float) * 255.0
        f = want / np.maximum(med, 1.0)
        soft = cv2.GaussianBlur(cv2.dilate(skin, k3, iterations=2), (5, 5), 0).astype(float)[:, :, None] / 255.0
        rec = np.clip(crop.astype(float) * f, 0, 255)
        rgba[:, :, :3] = (rec * soft + crop.astype(float) * (1 - soft)).astype(np.uint8)
    cv2.imwrite(os.path.join(HERE, "rv_invoicehand_cut.png"), rgba)
    F = 540.0 / W_                                    # Gemini px -> the 540 still's px
    tl = (CAM[0] + (X0 * F - 270) / CAM[2], CAM[1] + (Y0 * F - 480) / CAM[2])
    J = {"tl_user": tl, "px_user": F / CAM[2], "src": os.path.basename(src), "size": [W_, H_],
         "sleeve_area": int((sleeve > 0).sum())}
    json.dump(J, open(os.path.join(HERE, "rv_invoicehand_cut.json"), "w"), indent=1)
    return J


if __name__ == "__main__":
    print(cut(sys.argv[1]))
