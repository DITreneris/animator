"""The politician at 62 (Tomas's Gemini sheet, 23 Dec 15:10) on the walk: the older head of the sheet's two walking figures laid on all eight frames each way.
   python3 politician_walk.py && python3 politician_age.py   (rewrites politician/walk_*.png)"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "politician"); S = cv2.imread(os.path.join(D, "gemini", "40a_sheet_62_picked.jpg")); Q = S.shape[1] / 3186.
SP = lambda s, n: cv2.imread(os.path.join(D, "walk_%s_%02d.png" % (s, n)), -1); G = np.float32((241, 227, 229))


def gray(i):
    a = i[..., 3:] / 255.; return cv2.cvtColor((i[..., :3] * a + G * (1 - a)).astype(np.uint8), cv2.COLOR_BGR2GRAY)


def new(side):
    """the sheet's figure at the sprite's own size and place (it was laid on the board at 1.22, (130, 40) and (130, 920))."""
    k = 1.22 * Q; ox, oy = 130 * Q, (40 if side == "R" else 920) * Q; h, w = SP(side, 1).shape[:2]; r = cv2.warpAffine(S, np.float32([[1 / k, 0, -ox / k], [0, 1 / k, -oy / k]]), (w, h), flags=cv2.INTER_AREA)
    bg = np.median(S[:30].reshape(-1, 3), 0); f = np.zeros((h + 2, w + 2), np.uint8); g = cv2.GaussianBlur(r, (3, 3), 0)
    for p in ((2, 2), (w - 3, 2), (2, h // 2), (w - 3, h // 3)):
        cv2.floodFill(g, f, p, 0, (9,) * 3, (9,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    m = 1 - (f[1:-1, 1:-1] > 0).astype(np.uint8); a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8); return np.dstack([r, (np.clip(a * 1.15, 0, 1) * 255).astype(np.uint8)])


if __name__ == "__main__":
    for s in "RL":
        O = {n: SP(s, n) for n in range(1, 9)}; N = new(s); w = N.shape[1]; X = lambda x: x if s == "R" else w - x; box = sorted((X(96), X(318))); T = gray(O[1])[40:150, box[0]:box[1]]
        for n in range(1, 9):
            r = cv2.matchTemplate(gray(O[n])[10:210, max(0, box[0] - 30):box[1] + 30], T, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); dx, dy = p[0] + max(0, box[0] - 30) - box[0], p[1] + 10 - 40
            m = np.zeros(O[n].shape[:2], np.float32); P = [(80, 0), (335, 0), (335, 150), (300, 170), (278, 236), (236, 252), (196, 244), (150, 214), (130, 170), (80, 150)]; cv2.fillPoly(m, [np.int32([(X(x), y) for x, y in P])], 1.); M = np.float32([[1, 0, dx], [0, 1, dy]]); m = cv2.warpAffine(cv2.GaussianBlur(m, (0, 0), 1.2), M, (w, m.shape[0])); q = cv2.warpAffine(N, M, (w, N.shape[0]))
            a = m[..., None]; pre = lambda i: np.dstack([i[..., :3] * (i[..., 3:] / 255.), i[..., 3]]).astype(np.float32); o = pre(O[n]) * (1 - a) + pre(q) * a; al = o[..., 3:]; o[..., :3] = o[..., :3] / np.maximum(al, 1) * 255; print(s, n, dx, dy, round(v, 3)); cv2.imwrite(os.path.join(D, "walk_%s_%02d.png" % (s, n)), np.clip(o, 0, 255).astype(np.uint8))
