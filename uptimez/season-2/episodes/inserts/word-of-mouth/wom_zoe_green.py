"""Ruby R01 (library drawing, clean hands) on a green screen, the one start frame for all her Gemini clips (Tomas, 29 Dec 06:51-06:53).
Her dark outline closes her off; the regions of the studio outside it go green. No limb is repainted."""
import cv2, numpy as np, os, sys
H = os.path.dirname(os.path.abspath(__file__)); GREEN = (64, 177, 0)
def cut(i, p):
    d = cv2.absdiff(cv2.GaussianBlur(i, (3, 3), 0), cv2.GaussianBlur(p, (3, 3), 0)).max(2); fg = np.uint8(d > 26)
    dark = np.uint8(i.max(2) < 90); n, l, s, _ = cv2.connectedComponentsWithStats(1 - dark[:420], connectivity=4)                     # two panes of the sky differ from the plate: whatever reaches the top edge over her hair is studio
    for k in range(1, n):
        if s[k, 1] == 0: fg[:420][l == k] = 0
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); fg |= cv2.dilate(fg, np.ones((7, 7), np.uint8)) & dark; n, l, s, _ = cv2.connectedComponentsWithStats(fg); m = np.uint8(l == 1 + s[1:, 4].argmax())
    n, l, s, _ = cv2.connectedComponentsWithStats(1 - m, connectivity=4)
    for k in range(1, n):
        x, y, w, h, a = s[k]
        if not (x == 0 or y == 0 or x + w == 1080 or y + h == 1920) and not (a > 200 and np.median(d[l == k]) < 6): m[l == k] = 1
    for c, all_ in ((((522, 648), (560, 628), (585, 609), (605, 593), (625, 575), (650, 562), (650, 662), (522, 662)), 0), (((532, 646), (640, 646), (640, 660), (532, 660)), 1), (((711, 521), (726, 517), (726, 538), (711, 538)), 0), (((302, 614), (318, 612), (318, 628), (302, 628)), 0), (((345, 628), (404, 650), (404, 660), (345, 660)), 0), (((365, 645), (398, 645), (398, 652), (365, 652)), 1)):      # crumbs of the wall under her chin
        e = np.zeros_like(m); cv2.fillPoly(e, [np.int32(c)], 1); m[(e > 0) & ((i.max(2) > 78) | bool(all_))] = 0
    return m, d
if __name__ == "__main__":
    i = cv2.imread(H + "/../../../characters/ruby_library/ruby_R01.png"); p = cv2.resize(cv2.imread(H + "/wom_zoe/ruby_studio_plate.png"), (1080, 1920), interpolation=cv2.INTER_AREA); m, d = cut(i, p)
    n, l, s, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))); m = np.uint8(l == 1 + s[1:, 4].argmax()); a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]
    o = np.uint8(i * a + np.float32(GREEN) * (1 - a)); cv2.imwrite("/tmp/out/Ruby zalias fonas.png", o); cv2.imwrite("/tmp/a.png", np.hstack([cv2.resize(o, (900, 1600)), cv2.resize(cv2.applyColorMap(cv2.convertScaleAbs(d, alpha=4), 2), (450, 800)).repeat(2, 0)]))
