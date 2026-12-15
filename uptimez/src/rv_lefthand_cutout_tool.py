"""14 Dec: Gemini's hanging left hand of the Client (4.2b a work frame) as a cut-out, like rv_hook_cutout_tool: its own
pixels, the background removed (the skin and the outline round it only). Placement: relative to the rig's hand anchor,
measured on 4.2b a (device 540 px: anchor (138.5, 529.0), 0.78 px per rig unit).

  python3 rv_lefthand_cutout_tool.py <gemini result> rv_lefthand_cut.png rv_lefthand_cut.json
"""
import sys, json
import cv2, numpy as np
g = cv2.imread(sys.argv[1])
X0, X1, Y0, Y1 = 318, 452, 1294, 1520          # Gemini px: below the sleeve's cuff down past the fingertips
crop = g[Y0:Y1, X0:X1]
hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
ink = (v < 70).astype(np.uint8) * 255
skin = ((h >= 6) & (h <= 20) & (s > 60) & (s < 150) & (v > 170)).astype(np.uint8) * 255
k3 = np.ones((3, 3), np.uint8)
WRIST_ROW = 128                                                  # the fingers start below (Gemini px from Y0)
OUTLINE = [int(sys.argv[4]) if len(sys.argv) > 4 else 6]
skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, k3, iterations=1)
n, lab, st, _ = cv2.connectedComponentsWithStats(skin)
big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
skin = np.where(lab == big, 255, 0).astype(np.uint8)            # the hand only
skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, k3, iterations=3)
top = skin[:WRIST_ROW].copy()                                   # try 6: the wrist's notch filled (the rig's straight
top = cv2.morphologyEx(top, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))   # forearm showed in it)
skin[:WRIST_ROW] = np.maximum(skin[:WRIST_ROW], top)
skin = (cv2.GaussianBlur(skin, (7, 7), 0) > 127).astype(np.uint8) * 255    # smoothed before it grows (try 5: jagged)
ke = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * OUTLINE[0] + 1, 2 * OUTLINE[0] + 1))
alpha = cv2.dilate(skin, ke)          # try 3: the skin grown by the outline's own width,
cnts, _ = cv2.findContours(alpha, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)   # filled: the outline round the hand, no
alpha = np.zeros_like(alpha); cv2.drawContours(alpha, cnts, -1, 255, -1)      # neighbour's ink (the jeans, try 2)
ramp = np.clip((np.arange(alpha.shape[0]) - 0) / 4.0, 0, 1)[:, None]  # a soft top edge onto the rig's forearm
alpha = (cv2.GaussianBlur(alpha, (5, 5), 0) * ramp).astype(np.uint8)
rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA)
inkc = np.median(crop[(ink > 0) & (skin == 0)], axis=0)          # the outline band: every non-skin pixel in Gemini's own
band = (alpha > 0) & (cv2.erode(skin, k3, iterations=1) == 0)     # ink colour (the jacket's red got in at 7 px)
rgba[band, :3] = inkc.astype(np.uint8)
rgba[:, :, 3] = alpha
cv2.imwrite(sys.argv[2], rgba)
F = 1080 / 1449 * 0.5                     # Gemini px -> device px of the 540 still
ANCHOR = (138.5, 529.0); DPU = 0.78       # the rig's hand anchor in 4.2b a, device px per rig unit there
tl = ((X0 * F - ANCHOR[0]) / DPU, (Y0 * F - ANCHOR[1]) / DPU)
json.dump({"tl_rig": tl, "px_rig": F / DPU, "rot_cal": -0.0350}, open(sys.argv[3], "w"))
print(tl, F / DPU)
