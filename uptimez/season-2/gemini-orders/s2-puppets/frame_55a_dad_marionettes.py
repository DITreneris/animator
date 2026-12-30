"""Work frame 55a for Gemini: Dad holds two marionettes, Don and Sofia, on green. Everything is cut from the libraries.
python3 frame_55a_dad_marionettes.py <canon repo> <out.png>"""
import sys, os, cv2, numpy as np
S2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); L = os.path.join(sys.argv[1], "the-blueprint/rough_work/pic_hands")
GREEN = (64, 177, 0); INK = (14, 18, 30); G = lambda r, k: cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
def cell(p, r, c, n=4, m=6):
    i = cv2.imread(p); h, w = i.shape[0] // n, i.shape[1] // n; return i[r * h + m:(r + 1) * h - m, c * w + m:(c + 1) * w - m]
def cut(i, k, tol=26, floor=0, pockets=False):                                                  # off its grey: flood from the edges, largest figure
    i = G(i, k); f = i.copy(); h, w = i.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8)
    for x, y in [(x, 2) for x in range(2, w, 9)] + [(s, y) for s in (2, w - 3) for y in range(2, h, 9)] + [(x, h - 3) for x in range(2, w, 9)]:
        if m[y + 1, x + 1] == 0 and i[y, x].min() > 165 and np.ptp(i[y, x].astype(int)) < 45: cv2.floodFill(f, m, (x, y), 0, (tol,) * 3, (tol,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    a = np.uint8(m[1:-1, 1:-1] == 0)
    lo = np.median(i[4:20], (0, 1)); pk = np.uint8(np.abs(i.astype(int) - lo).max(2) < 14) * a; n, l, s, _ = cv2.connectedComponentsWithStats(pk, connectivity=4)
    if pockets: a[cv2.dilate(np.uint8(np.isin(l, [j for j in range(1, n) if s[j, 4] > 260])), np.ones((5, 5), np.uint8)) > 0] = 0
    if floor: a[int(floor * h):] = 0
    n, l, s, _ = cv2.connectedComponentsWithStats(a); a = np.uint8(l == 1 + s[1:, 4].argmax()); a = cv2.erode(a, np.ones((3, 3), np.uint8)); return i, cv2.GaussianBlur(np.float32(a), (3, 3), 0)
def put(o, i, a, x, y):
    x, y = int(x), int(y); h, w = i.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(o.shape[1], x + w), min(o.shape[0], y + h); a = a[y0 - y:y1 - y, x0 - x:x1 - x, None]; o[y0:y1, x0:x1] = np.uint8(o[y0:y1, x0:x1] * (1 - a) + i[y0 - y:y1 - y, x0 - x:x1 - x] * a)
if __name__ == "__main__":
    o = np.zeros((1920, 1080, 3), np.uint8); o[:] = GREEN
    d, a = cut(cell(L + "/father_gemini/library_v1/father_library_B_gestures.png", 1, 1), 3.4); h, w = d.shape[:2]; X, Y = (1080 - w) // 2, 120
    r = d[int(h * .968)].copy(); c0, c1 = int(w * .232), int(w * .787); body = np.repeat(r[None, c0:c1], 1920 - Y - int(h * .96), 0); o[Y + int(h * .96):, X + c0:X + c1] = body
    put(o, d, a, X, Y)
    e = cv2.imread(S2 + "/characters/gemini_hand_examples/don_E_ceo.png")[1020:1115, 975:1230]; K = 4.1; e = G(e, K)
    P = np.float32([[16, 44], [24, 32], [34, 26], [46, 24], [58, 27], [66, 36], [74, 48], [80, 48], [98, 41], [105, 48], [98, 57], [97, 60], [106, 64], [105, 72], [96, 76], [70, 67], [36, 79], [21, 74], [21, 64], [27, 60], [18, 54]])
    at = {}
    for side, pts, cx, hx in ((0, P, 44, .252), (1, np.float32([[251 - x, y] for x, y in P]), 207, .748)):
        m = np.zeros(e.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts * K)], 1); pale = np.uint8((e.min(2) > 170) & (np.ptp(e.astype(int), axis=2) < 40)); navy = np.uint8((e[..., 0] > e[..., 2].astype(int) + 18) & (e.max(2) < 140)); m[cv2.dilate(pale | navy, np.ones((5, 5), np.uint8)) > 0] = 0; hy = Y + h * .85; hxp = X + w * hx
        cv2.ellipse(o, (int(hxp - 10 + 20 * side), int(hy + 8)), (205, 100), 0, 0, 360, (31, 12, 110), -1); put(o, e, cv2.GaussianBlur(np.float32(m), (3, 3), 0), hxp - cx * K, hy - 45 * K); at[side] = lambda x, y, s=side, a=hxp - cx * K, b=hy - 45 * K: (int(a + (x if s == 0 else 251 - x) * K), int(b + y * K))
    dolls = (cut(cell(S2 + "/characters/gemini_hand_examples/don_W_walk.png", 3, 1, m=5), 2.3, floor=.958, pockets=True), cut(cell(L + "/sofia_gemini/library_v2/sofia_library_T_turn.png", 0, 0, m=4), 2.3, floor=.962, pockets=True))
    for side, (i, a) in enumerate(dolls):
        hh, ww = i.shape[:2]; x = (330, 750)[side] - ww // 2; y = 1210; T = [((.5, .03), (62, 66)), ((.33, .72), (32, 76)), ((.70, .72), (98, 73))] if side == 0 else [((.47, .06), (62, 66)), ((.345, .75), (98, 73)), ((.66, .75), (32, 76))]
        put(o, i, a, x, y)
        for (u, v), b in T: p, q = (int(x + u * ww), int(y + v * hh)), at[side](*b); cv2.line(o, q, p, INK, 7, cv2.LINE_AA); cv2.line(o, q, p, (240, 244, 248), 3, cv2.LINE_AA)
    b = G(cell(L + "/father_gemini/library_v1/father_library_B_gestures.png", 1, 1), 2.4)[590:650, 535:600]; hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); m = np.uint8((hsv[..., 1] > 165) & (hsv[..., 2] > 120)); m = cv2.dilate(m, np.ones((7, 7), np.uint8)); put(o, b, cv2.GaussianBlur(np.float32(m), (3, 3), 0), 785, 955)      # his ring
    cv2.imwrite(sys.argv[2], o)
