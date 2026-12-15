"""v5 (14 Dec): Gemini's hand as a cut-out (its own pixels, no redraw), the background removed: the hand's and the
handle's skin, yellow and outline only. Writes a 4x RGBA PNG and its placement (3.7i user units from the trace's wrist)."""
import sys, json
import cv2, numpy as np
g = cv2.imread(sys.argv[1])
X0, X1, Y0, Y1 = 445, 1000, 1150, 1600
crop = g[Y0:Y1, X0:X1]
hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
ink = (v < 70).astype(np.uint8) * 255
yellow = ((h >= 15) & (h <= 32) & (s > 110) & (v > 120)).astype(np.uint8) * 255
skin = ((h >= 6) & (h <= 16) & (s > 80) & (s < 145) & (v > 190)).astype(np.uint8) * 255
k3 = np.ones((3, 3), np.uint8)
body = cv2.bitwise_or(skin, yellow)
near = cv2.dilate(body, k3, iterations=16)   # the outlines are up to ~25 px thick here
alpha = cv2.bitwise_and(near, cv2.bitwise_or(body, ink))
alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, k3, iterations=2)
n, lab, st, _ = cv2.connectedComponentsWithStats(alpha)
keep = np.zeros_like(alpha)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 400:
        keep[lab == i] = 255
alpha = cv2.GaussianBlur(keep, (3, 3), 0)
rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA); rgba[:, :, 3] = alpha
cv2.imwrite(sys.argv[2], rgba)
F = 1080 / 1449 * 0.5
CAM = (724.0, 378.0, 5.0)
def user(px, py):
    dx, dy = (px + X0) * F, (py + Y0) * F
    return (CAM[0] + (dx - 270) / CAM[2], CAM[1] + (dy - 480) / CAM[2])
W = user(1000 - X0, 1385 - Y0)
TL = user(0, 0)
json.dump({"wrist_user_37i": W, "tl": [TL[0] - W[0], TL[1] - W[1]], "px_user": F / CAM[2]}, open(sys.argv[3], "w"))
print(W, TL, F / CAM[2])
