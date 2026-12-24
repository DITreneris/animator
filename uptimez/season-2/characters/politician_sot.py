"""The politician's one source sheet (SOT) for every generation: from Tomas's two picked Gemini sheets, no words.   python3 politician_sot.py -> politician/SOT_politician_v1.png"""
import os, cv2, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "politician"); A, B = [cv2.imread(os.path.join(D, "gemini", n)) for n in ("40a_sheet_62_picked.jpg", "40a_sheet_62_b.jpg")]; Q = A.shape[1] / 2576.; W, H = 2752, 1536; BG = np.array((241, 228, 230), np.float32)


def cut(S, x0, y0, x1, y1):
    x0, y0, x1, y1 = [int(v * Q) for v in (x0, y0, x1, y1)]; i = S[y0:y1, x0:x1]; h, w = i.shape[:2]; f = np.zeros((h + 2, w + 2), np.uint8); g = cv2.GaussianBlur(i, (3, 3), 0); bg = np.median(S[:20].reshape(-1, 3), 0)
    for x in range(2, w - 2, 6):
        for y in (2, h - 3):
            if np.abs(g[y, x].astype(int) - bg).max() < 9:
                cv2.floodFill(g, f, (x, y), 0, (8,) * 3, (8,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    m = 1 - (f[1:-1, 1:-1] > 0).astype(np.uint8); hole = (np.abs(i.astype(int) - bg).max(2) < 5).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(hole)
    for k in range(1, n):
        if st[k, 4] > 150:
            m[l == k] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); ys, xs = np.nonzero(m); s = slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1); a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7); return np.dstack([i, (np.clip(a * 1.15, 0, 1) * 255).astype(np.uint8)])[s]


def on(g, i, cx, foot, h):
    k = h / i.shape[0]; p = i.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); hh, w = p.shape[:2]; x, y = int(cx - w / 2), int(foot - hh); a = np.clip(p[..., 3:] / 255, 0, 1); g[y:y + hh, x:x + w] = g[y:y + hh, x:x + w] * (1 - a) + p[..., :3]


def head(S, x0, x1):
    i = cut(S, x0, 975, x1, 1349); a = i[..., 3] > 128; e = int(np.nonzero(a[:int(.35 * a.shape[0])].any(0))[0].max()); r = np.nonzero(a[:, e - 2])[0]; r = r[r < .5 * a.shape[0]]; y0, y1 = int(r.min()), int(r.max()); p = np.full((i.shape[0], i.shape[1] + 24, 4), 0, np.uint8); p[:, :i.shape[1]] = i
    if y1 - y0 > 14:                                                  # the wave was cut flat at the sheet's edge: the same place, a slightly rounded end with its line
        c, ry, rx = (y0 + y1) / 2, (y1 - y0) / 2 + 3, 9
        for y in range(y0, y1 + 1):
            x = int(e - rx + rx * max(0., 1 - ((y - c) / ry) ** 2) ** .5); p[y, x + 1:, 3] = 0; p[y, max(0, x - 4):x + 1] = (30, 26, 40, 255)
    return p


if __name__ == "__main__":
    g = np.empty((H, W, 3), np.float32); g[:] = BG; F = 920; T = 850
    for (S, *b), cx in zip(((A, 125, 55, 500, 704), (A, 110, 765, 480, 1417), (A, 705, 55, 990, 905), (A, 1105, 55, 1365, 905), (A, 1445, 55, 1700, 905), (A, 1835, 55, 2120, 905), (A, 2215, 55, 2500, 905)), (275, 745, 1165, 1500, 1810, 2150, 2520)):
        on(g, cut(S, *b), cx, F, T)
    for (S, x0, x1), cx in zip(((A, 755, 1070), (A, 1215, 1530), (A, 1680, 1990), (A, 2140, 2450), (B, 755, 1070), (B, 2140, 2450)), (260, 706, 1152, 1598, 2044, 2490)):
        on(g, head(S, x0, x1), cx, 1500, 500)
    cv2.imwrite(os.path.join(D, "SOT_politician_v1.png"), np.clip(g, 0, 255).astype(np.uint8))
