"""trace Gemini's hand (14 Dec, E16 3.7i) into three colour layers of polygons, in 3.7i user units relative to the
trace's wrist point; run: python3 -I trace.py <gemini.jpg> <out.json>"""
import sys, json
import cv2, numpy as np
g = cv2.imread(sys.argv[1])
X0, X1, Y0, Y1 = 445, 1000, 1150, 1600            # the hand and the handle's near half (the mug body is left of 445)
crop = g[Y0:Y1, X0:X1]
hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
v = hsv[:, :, 2]; s = hsv[:, :, 1]; h = hsv[:, :, 0]
ink = ((v < 70)).astype(np.uint8) * 255
yellow = ((h >= 15) & (h <= 32) & (s > 110) & (v > 120)).astype(np.uint8) * 255
skin = ((h >= 6) & (h <= 16) & (s > 80) & (s < 145) & (v > 190)).astype(np.uint8) * 255
k3 = np.ones((3, 3), np.uint8)
def clean(m, o=1):
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k3, iterations=o)
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, k3, iterations=2)
skin, yellow, ink = clean(skin), clean(yellow), clean(ink, 0)
vert = cv2.morphologyEx(ink, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, 70)))   # v4: the room's
hori = cv2.morphologyEx(ink, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (90, 1)))   # long straight edges
lines = cv2.dilate(cv2.bitwise_or(vert, hori), np.ones((3, 3), np.uint8), iterations=2)          # (the desk's lower
lines = cv2.bitwise_and(lines, cv2.bitwise_not(cv2.dilate(cv2.bitwise_or(skin, yellow), np.ones((3, 3), np.uint8), iterations=2)))
ink = cv2.bitwise_and(ink, cv2.bitwise_not(lines))  # edge, its leg) out of the hand's ink; the hand's outline stays
skin = cv2.dilate(skin, k3, iterations=2)          # under the ink lines: no gaps
yellow = cv2.dilate(yellow, k3, iterations=2)
F = 1080 / 1449 * 0.5                              # gemini px -> 540 frame px
CAM = (724.0, 378.0, 5.0)                          # 3.7i's camera
def user(px, py):
    dx, dy = (px + X0) * F, (py + Y0) * F
    return (CAM[0] + (dx - 270) / CAM[2], CAM[1] + (dy - 480) / CAM[2])
WRIST_G = (1000, 1385)                             # the trace's wrist: at the watch's left edge, mid forearm
W = user(WRIST_G[0] - X0, WRIST_G[1] - Y0)
def polys(m, min_area=30, x_min=None):
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for i, c in enumerate(cs):
        if cv2.contourArea(c) < min_area:
            continue
        if x_min is not None:                                  # (v2: the desk leg's beige read as skin, left of the handle)
            mo = cv2.moments(c)
            if mo["m00"] and mo["m10"] / mo["m00"] + X0 < x_min:
                continue
        c = cv2.approxPolyDP(c, 1.2, True)
        pts = [user(float(p[0][0]), float(p[0][1])) for p in c]
        out.append([[round(x - W[0], 3), round(y - W[1], 3)] for x, y in pts])
    return out
J = {"wrist_user_37i": W, "skin": polys(skin), "yellow": polys(yellow), "ink": polys(ink, 12)}
json.dump(J, open(sys.argv[2], "w"))
print({k: len(v) for k, v in J.items() if k != "wrist_user_37i"}, W)
