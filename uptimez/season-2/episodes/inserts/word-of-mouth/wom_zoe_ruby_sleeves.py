"""Ruby's sleeves in Tomas's clip (29 Dec 06:39): the generator gave her long ones; her canon sleeves are short. Below the hem the cloth becomes skin, the cuffs go.
python3 wom_zoe_ruby_sleeves.py <dir with NNNN.png of the clip> <out dir> <first> <last>"""
import sys, os, cv2, numpy as np
CREAM, CUFF, SKIN = np.float32([201, 228, 242]), np.float32([155, 187, 207]), np.float32([143, 183, 238])
PLATE = cv2.resize(cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wom_zoe/ruby_studio_plate.png")), (720, 1280), interpolation=cv2.INTER_AREA).astype(np.float32)
def short(i):
    f = i.astype(np.float32); d1 = np.abs(f - CREAM).max(2); d2 = np.abs(f - CUFF).max(2)
    m = np.uint8(d1 < 26); m[:500] = 0; n, l, s, c = cv2.connectedComponentsWithStats(m, connectivity=4); arm = np.zeros(m.shape, np.uint8)
    for k in range(1, n):
        x, y, w, h, a = s[k]; cx, cy = c[k]
        if a < 60 or x == 0 or y < 575: continue
        if np.abs(f - PLATE)[l == k].mean() < 15: continue                                   # the wall and the chair are cream too
        if (cx > 420 and cy > 600 and x + w > 470 and x < 640) or (cx < 260 and cy > 610 and not (cx > 195 and a < 4000)): arm[l == k] = 1
    q = np.uint8(d2 < 24); q[:600] = 0; q[1110:] = 0; q[1000:, 230:] = 0; n, l, s, c = cv2.connectedComponentsWithStats(q, connectivity=4); cuff = np.zeros(m.shape, np.uint8)
    near = cv2.dilate(arm, np.ones((15, 15), np.uint8))
    for k in range(1, n):
        a = s[k, 4]; cx, cy = c[k]
        if np.abs(f - PLATE)[l == k].mean() < 15: continue
        if 420 < a < 3500 and s[k, 0] > (55 if cy > 1000 else 75) and (near[l == k] > 0).any() and (cx > 400 or cx < 290) and s[k, 0] > 0: cuff[l == k] = 1
    al = np.zeros(m.shape, np.float32); o = f.copy()
    for mm, b in ((arm, CREAM), (cuff, CUFF)):
        g = cv2.GaussianBlur(cv2.dilate(mm, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]; o = o * (1 - g) + np.clip(f * (SKIN / b), 0, 255) * g
    hand = np.uint8(np.abs(f - SKIN).max(2) < 30); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)); un = cv2.morphologyEx(np.uint8((arm | cuff | hand) > 0), cv2.MORPH_CLOSE, e)
    ln = un & cv2.dilate(cuff, np.ones((13, 13), np.uint8)) & (1 - (arm | cuff | hand)) & np.uint8(f.max(2) < 215)
    g = cv2.GaussianBlur(cv2.dilate(ln, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]; o = o * (1 - g) + SKIN * g
    return np.uint8(np.clip(o, 0, 255))
if __name__ == "__main__":
    s, d, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); os.makedirs(d, exist_ok=True)
    for k in range(a, b + 1): cv2.imwrite("%s/%03d.jpg" % (d, k), short(cv2.imread("%s/%04d.png" % (s, k))), [1, 95])
